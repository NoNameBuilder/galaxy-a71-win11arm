#!/usr/bin/env python3
"""Proof harness for patches/a71-dsl-gpio-completion.patch. Stdlib only.

Applies the GPIO-completion patch to a TEMP copy of acpi/a71.dsl (under
tmp/phase-gpio/, removed unless --keep-tmp), then checks:
  1. patched copy compiles with iasl: 0 errors (hard gate)
  2. iasl warning count not increased vs base DSL (both counts printed)
  3. every GpioInt/GpioIo pin number added by the patch exists in the
     parsed DTS GPIO/pinctrl set (mainline <&tlmm N>/<&*_gpios N> refs,
     pins="gpioN", tlmm valid-gpio bit lists). Downstream overlay
     <0xffffffff N flags> placeholder-phandle entries are NOT parsed:
     their phandle is only resolvable via __fixups__, never guessed.
  4. no duplicate Device/Name/Method/Alias full paths in patched DSL

Usage: python3 scripts/test-gpio-acpi.py [--patch P] [--dts PATH]... [--keep-tmp]
Exit 1 on any FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

counts = {"PASS": 0, "FAIL": 0, "WARN": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def blank_comments(text):
    """Blank /* */ and // comments, preserving newlines (line numbers stay true)."""
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str = False
        cut = len(line)
        i = 0
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def parse_int(tok):
    tok = tok.strip()
    if re.fullmatch(r"0[xX][0-9a-fA-F]+", tok):
        return int(tok, 16)
    if re.fullmatch(r"\d+", tok):
        return int(tok, 10)
    return None


# ---------------- DTS GPIO set ----------------

def parse_dts_gpios(files):
    """TLMM/PMIC GPIO numbers referenced as GPIO-API or pinctrl pins in DTS."""
    pins = set()
    for path in files:
        text = blank_comments(Path(path).read_text(errors="ignore"))
        # <&tlmm 88 ...>, <&pm6150l_gpios 2 ...>, <&lpass_tlmm 24 ...>
        for label, num in re.findall(r"<&([\w]+)\s+(\d+)\b", text):
            if "tlmm" in label or "gpio" in label:
                pins.add(int(num))
        # pins = "gpio88", "sdc2_clk" (mux names without number ignored)
        for body in re.findall(r'\bpins\s*=\s*((?:"[^"]*"\s*,?\s*)+);', text):
            for n in re.findall(r'"gpio(\d+)"', body):
                pins.add(int(n))
        # gpios = /bits/ 16 <4 5 ... 119>;  (tlmm valid-gpio list)
        for body in re.findall(r"/bits/\s*16\s*<([^>]*)>", text, re.S):
            for tok in body.split():
                v = parse_int(tok)
                if v is not None:
                    pins.add(v)
        # gpio-ranges = <&tlmm 0 0 120>; -> range 0..119
        for body in re.findall(r"gpio-ranges\s*=\s*<([^>]*)>;", text):
            toks = body.split()
            nums = [parse_int(t) for t in toks[1:] if parse_int(t) is not None]
            if len(nums) >= 3 and 0 < nums[2] <= 512:
                pins.update(range(nums[1], nums[1] + nums[2]))
    return pins


# ---------------- DSL duplicate paths (scope-aware) ----------------

TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|Name|Method|Scope)\s*\(\s*([^,\)]+)"
    r"|([{}])"
)


def scan_dups(text):
    clean = blank_comments(text)
    registry, dups = {}, []
    stack, pending = [], None

    def cur():
        parts = [p for p in stack if p]
        return parts[-1] if parts else ""

    def register(path, line):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line

    for m in TOKEN_RE.finditer(clean):
        tok = m.group(0)
        line = line_of(clean, m.start())
        if tok in "{}":
            if tok == "{":
                stack.append(pending)
                pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):
            base = cur()
            register(f"{base}.{m.group(1)}" if base else m.group(1), line)
            continue
        kind, arg = m.group(2), m.group(3).strip()
        arg = arg.strip('<>\\').strip() if kind == "Scope" else re.sub(r"[^A-Za-z0-9_]", "", arg)
        if kind in ("Device", "Method"):
            base = cur()
            path = f"{base}.{arg}" if base else arg
            register(path, line)
            pending = path
        elif kind == "Name":
            base = cur()
            register(f"{base}.{arg}" if base else arg, line)
        elif kind == "Scope":
            full = arg if arg.startswith("_") or not cur() else f"{cur()}.{arg.lstrip('\\')}"
            pending = full.lstrip("\\")
            if pending.startswith("_SB"):
                pending = "_SB" + pending[3:]
    return dups


# ---------------- patch GPIO extraction ----------------

def patch_gpios(patch_text):
    """Pin numbers from GpioInt/GpioIo blocks on '+' lines of the patch."""
    added = "\n".join(l[1:] for l in patch_text.splitlines()
                      if l.startswith("+") and not l.startswith("+++"))
    added = blank_comments(added)
    pins = []
    for m in re.finditer(r"\bGpio(?:Int|Io)\s*\(", added):
        depth, i = 0, added.index("(", m.start())
        while i < len(added):  # scan to matching ')' of descriptor args
            if added[i] == "(":
                depth += 1
            elif added[i] == ")":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        brace = added.find("{", i)
        if brace < 0:
            continue
        end = added.find("}", brace)
        for tok in re.findall(r"0[xX][0-9a-fA-F]+|\d+", added[brace:end]):
            pins.append(int(tok, 16) if tok.lower().startswith("0x") else int(tok))
    return pins


# ---------------- iasl ----------------

def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if not m:
        return None, out
    return tuple(int(x) for x in m.groups()), out


def default_dts(root):
    qcom = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
    cands = [qcom / "sm7150.dtsi", qcom / "sm7150-samsung-a71.dts",
             qcom / "sm7150-samsung-a715f.dts",
             Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/"
                  "sm7150-sec-a71-eur-overlay-r07.dts")]
    return [str(p) for p in cands if p.exists()]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dsl", nargs="?", help="DSL path (default: <root>/acpi/a71.dsl)")
    ap.add_argument("--patch", help="patch path (default: <root>/patches/a71-dsl-gpio-completion.patch)")
    ap.add_argument("--dts", action="append", metavar="PATH|DIR",
                    help="DTS/DTSI file or dir; repeatable (default: auto-located mainline + overlay r07)")
    ap.add_argument("--keep-tmp", action="store_true", help="keep temp workdir under tmp/phase-gpio/")
    args = ap.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    if not (root / "acpi" / "a71.dsl").exists():
        root = Path.cwd()
    dsl_path = Path(args.dsl).resolve() if args.dsl else root / "acpi" / "a71.dsl"
    patch_path = Path(args.patch) if args.patch else root / "patches" / "a71-dsl-gpio-completion.patch"
    if not patch_path.is_absolute():
        patch_path = Path.cwd() / patch_path if not patch_path.exists() else patch_path.resolve()

    for p, what in ((dsl_path, "dsl"), (patch_path, "patch")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1
    print(f"INFO dsl={dsl_path}")
    print(f"INFO patch={patch_path}")

    if args.dts:
        dts_files = []
        for p in args.dts:
            pp = Path(p)
            if pp.is_dir():
                dts_files += [str(x) for x in sorted(pp.glob("*.dts")) + sorted(pp.glob("*.dtsi"))]
            elif pp.exists():
                dts_files.append(str(pp))
            else:
                emit("FAIL", "input", f"--dts not found: {p}")
    else:
        dts_files = default_dts(root)
    if not dts_files:
        emit("FAIL", "input", "no DTS reference files located (pass --dts)")
    for f in dts_files:
        print(f"INFO dts={f}")

    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH; install acpica-tools")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1

    scratch = root / "tmp" / "phase-gpio"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        # --- apply patch to temp copy (acpi/a71.dsl layout under td/work) ---
        work = td / "work"
        (work / "acpi").mkdir(parents=True)
        shutil.copyfile(dsl_path, work / "acpi" / "a71.dsl")
        applied = False
        for cmd in (["patch", "-p1", "-d", str(work), "-i", str(patch_path)],
                    ["git", "-C", str(work), "apply", str(patch_path)]):
            if shutil.which(cmd[0]):
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
                if r.returncode == 0:
                    applied = True
                    print(f"INFO applied patch via: {' '.join(cmd[:2])} rc=0")
                    break
                print(f"INFO patch attempt failed cmd={' '.join(cmd[:3])} rc={r.returncode} "
                      f"out={(r.stdout + r.stderr).strip()[:200]}")
                shutil.copyfile(dsl_path, work / "acpi" / "a71.dsl")  # reset for retry
        if not applied:
            emit("FAIL", "patch", "patch/git-apply both failed on temp copy")
        patched_dsl = work / "acpi" / "a71.dsl"

        # --- iasl base vs patched ---
        base_counts, _ = iasl_counts(iasl, dsl_path, td / "base")
        pat_counts, pat_out = iasl_counts(iasl, patched_dsl, td / "patched")
        if base_counts is None:
            emit("FAIL", "iasl-base", "no iasl summary line for base DSL")
        if pat_counts is None:
            emit("FAIL", "iasl", "no iasl summary line for patched DSL; tail: " +
                 " | ".join(pat_out.strip().splitlines()[-3:]))
        if base_counts and pat_counts:
            be, bw, br = base_counts
            pe, pw, pr = pat_counts
            print(f"INFO iasl base:     errors={be} warnings={bw} remarks={br}")
            print(f"INFO iasl patched:  errors={pe} warnings={pw} remarks={pr}")
            if pe > 0:
                emit("FAIL", "iasl", f"patched DSL has {pe} compile errors (must be 0)")
            else:
                emit("PASS", "iasl", "patched DSL compiles 0 errors")
            if pw > bw:
                emit("FAIL", "iasl-warnings", f"warnings increased {bw} -> {pw}")
            else:
                emit("PASS", "iasl-warnings", f"warnings not increased ({bw} -> {pw})")
            if pr > br:
                emit("WARN", "iasl-remarks", f"remarks increased {br} -> {pr}")
            else:
                emit("PASS", "iasl-remarks", f"remarks not increased ({br} -> {pr})")

        # --- every patch GPIO traced in DTS ---
        gpios = patch_gpios(patch_path.read_text(errors="ignore"))
        if not gpios:
            emit("FAIL", "patch-gpio", "patch adds no GpioInt/GpioIo pins (nothing to prove)")
        dts_pins = parse_dts_gpios(dts_files) if dts_files else set()
        print(f"INFO dts gpio/pinctrl set: {len(dts_pins)} distinct numbers")
        for pin in sorted(set(gpios)):
            if pin in dts_pins:
                emit("PASS", "gpio-traced", f"GPIO {pin} present in parsed DTS gpio/pinctrl set")
            else:
                emit("FAIL", "gpio-traced", f"GPIO {pin} NOT in parsed DTS gpio/pinctrl set")

        # --- duplicate names in patched DSL ---
        if patched_dsl.exists():
            dups = scan_dups(patched_dsl.read_text(errors="ignore"))
            if dups:
                for path, l1, l2 in dups:
                    emit("FAIL", "dup-names", f"duplicate {path} (lines {l1}, {l2})")
            else:
                emit("PASS", "dup-names", "no duplicate Device/Name/Method/Alias paths")
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    total = sum(counts.values())
    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
    result = "FAIL" if counts["FAIL"] else "PASS"
    print(f"RESULT {result}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
