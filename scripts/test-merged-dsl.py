#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged/a71-merged.dsl (stdlib only).

Compiles the committed merged DSL via iasl (asserts 0 errors / 0 warnings),
parses it scope-aware for duplicate Device/Method/Name/Alias paths, asserts
every device named by a present acpi/extra-*.dsl fragment is in the merged
file, and asserts SEC07150 PSUB + the GPU _CLS replacement are present.
Fragments that appear after the merge was built fail the presence check
until the merge is rebuilt -- that is the point. Prints PASS/FAIL lines;
exits nonzero on any failure. Scratch goes to tmp/phase-merge/harness/.
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED = ROOT / "acpi/merged/a71-merged.dsl"
TMP = ROOT / "tmp/phase-merge/harness"
FRAGMENTS = ["extra-wlan-bt.dsl", "extra-amss-deps.dsl", "extra-pep0.dsl",
             "extra-gpu.dsl", "extra-power.dsl", "extra-usb-sdc-fix.dsl"]
fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)

def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        for i, ch in enumerate(line):
            if ch == '"':
                in_str = not in_str
            elif not in_str and line[i:i+2] == "//":
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)

TOK = re.compile(r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
                 r"|\b(Device|Name|Method|Scope)\s*\(\s*([^,\)]+)"
                 r"|([{}])")

def scan_paths(text):
    clean = blank_comments(text)
    registry, dups, stack, pending = {}, [], [], None
    def cur():
        return stack[-1] if stack and stack[-1] else ""
    def reg(path, line):
        if path in registry:
            dups.append(f"{path} lines {registry[path]}+{line}")
        else:
            registry[path] = line
    for m in TOK.finditer(clean):
        line = clean.count("\n", 0, m.start()) + 1
        if m.group(0) in "{}":
            if m.group(0) == "{":
                stack.append(pending); pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):
            b = cur(); reg(f"{b}.{m.group(1)}" if b else m.group(1), line); continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            p = arg.lstrip("\\")
            pending = p if arg.startswith("\\") or not cur() else f"{cur()}.{p}"
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        b = cur(); path = f"{b}.{name}" if b else name
        reg(path, line)
        if kind in ("Device", "Method"):
            pending = path
    return registry, dups

def main():
    check("merged exists", MERGED.is_file(), str(MERGED))
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    text = MERGED.read_text()
    check("SEC07150 PSUB present", re.search(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', text) is not None)
    check("GPU _CLS pkg3 applied", "Package (0x03) { 0x01, 0x03, 0x00 }" in text)
    check("GPU _CLS pkg4 removed", "Package (0x04) { 0x01, 0x03, 0x00, 0x00 }" not in text)

    registry, dups = scan_paths(text)
    devpaths = {p for p in registry}
    check("duplicate paths = 0", not dups, "; ".join(dups[:5]) if dups else f"({len(registry)} objects)")

    for frag in FRAGMENTS:
        p = ROOT / "acpi" / frag
        if not p.is_file():
            print(f"PASS fragment-pending {frag} absent (not expected in merged)")
            continue
        names = re.findall(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", p.read_text())
        missing = [n for n in names if not any(q == n or q.endswith("." + n) for q in devpaths)]
        check(f"fragment {frag} devices present", not missing,
              f"missing={missing}" if missing else f"({len(names)} devices: {', '.join(names)})")

    if (ROOT / "acpi/extra-usb-sdc-fix.dsl").is_file():
        check("SDC2 _PRS/_SRS present (usb-sdc fragment)",
              "_SB.SDC2._PRS" in devpaths and "_SB.SDC2._SRS" in devpaths)
    if (ROOT / "acpi/extra-pep0.dsl").is_file():
        n_lpi = sum(1 for q in devpaths if q.endswith("._LPI"))
        check("CPU _LPI present x8 (pep0 fragment)", n_lpi == 8, f"({n_lpi})")
        check("PEP0 NPUR/THTZ present (pep0 fragment)",
              "_SB.PEP0.NPUR" in devpaths and "_SB.PEP0.THTZ" in devpaths)

    if (ROOT / "patches/a71-dsl-gpio-completion.patch").is_file():
        check("GPIO patch applied (UFS0 _DEP+TLMM119 reset)",
              "Package (0x02) { \\_SB.PEP0, \\_SB.GIO0 }" in text
              and re.search(r"GpioIo[^)]*\"\\\\_SB\.GIO0\"[^)]*\)\s*\{\s*119\s*\}", text, re.S) is not None)

    TMP.mkdir(parents=True, exist_ok=True)
    work = TMP / "a71-merged.dsl"
    shutil.copyfile(MERGED, work)
    r = subprocess.run(["iasl", "-p", str(TMP / "DSDT"), str(work)],
                       capture_output=True, text=True)
    log = r.stdout + r.stderr
    (TMP / "iasl.log").write_text(log)
    errs = re.findall(r"^Error\s+\d+", log, re.M)
    warns = re.findall(r"^Warning\s+(\d+)", log, re.M)
    rems = re.findall(r"^Remark\s+(\d+)", log, re.M)
    check("iasl 0 errors", not errs, f"({len(errs)})" if errs else "")
    check("iasl 0 warnings", not warns, f"({len(warns)}: {warns[:5]})" if warns else "")
    print(f"INFO iasl remarks={len(rems)} codes={sorted(set(rems))}")
    check("aml produced", (TMP / "DSDT.aml").is_file())
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
