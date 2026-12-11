#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged8/a71-merged8.dsl (stdlib only).

Merged8 = merged7 (sha 315e300a...) + acpi/extra-taswin.dsl verbatim
(SPK1 TAS256X, Scope(\\_SB) before Device(IC10)). CAMP lane fragment
(acpi/extra-campfix.dsl) was NEGATIVE zero-scope/comment-only when it
landed mid-lane, so no CAMP change is applied (see MERGE8-REPORT.md).

Known validator delta vs merged7 baseline: validator runs plain iasl
(no -vw 6035), so TAS256X HID raises Error 6035 inside the validator
and merged8 gains exactly one FAIL "FAIL iasl ... 6035". With
`iasl -vw 6035` merged8 compiles 0/0. CAMP FAIL (491) is identical.

Checks: SPK1 once w/ tokens; merged7->merged8 diff = frag insert only;
dup scan 0 (+seed dup SPK1 detected); iasl -vw6035 AML sha/size embedded;
validator FAIL sets (merged7={CAMP}, merged8={CAMP,iasl6035}).
Scratch tmp/phase-merge8/harness removed on exit. Exit 0=PASS.
"""
import difflib, hashlib, pathlib, re, shutil, subprocess, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED8 = ROOT / "acpi/merged8/a71-merged8.dsl"
TMP = ROOT / "tmp/phase-merge8/harness"
B = chr(92)
DSL_SHA = "4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4"
AML_SHA = "76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b"
AML_SIZE = 16357
CHECKER_SHA = "2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f"
fails, npass = [], [0]

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if ok: npass[0] += 1
    else: fails.append(name)

def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "".join("\n" if c == "\n" else " " for c in m.group(0)), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i = False, len(line), 0
        while i < len(line) - 1:
            c = line[i]
            if c == '"': in_str = not in_str
            elif not in_str and line[i:i+2] == "//": cut = i; break
            i += 1
        out.append(line[:cut] + " " * (len(line) - cut))
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")

TOK = re.compile(r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
                 r"|\b(Device|ThermalZone|PowerResource|Name|Method|Scope)\s*\(\s*([^,\)]+)"
                 r"|([{}])")

def scan_paths(text):
    clean = blank_comments(text)
    registry, dups, stack, pending = {}, [], [], None
    def cur(): return stack[-1] if stack and stack[-1] else ""
    def reg(path, line):
        if path in registry: dups.append(f"{path} lines {registry[path]}+{line}")
        else: registry[path] = line
    for m in TOK.finditer(clean):
        line = clean.count("\n", 0, m.start()) + 1
        if m.group(0) in "{}":
            if m.group(0) == "{": stack.append(pending); pending = None
            elif stack: stack.pop()
            continue
        if m.group(1):
            b = cur(); reg(f"{b}.{m.group(1)}" if b else m.group(1), line); continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            p = arg.lstrip(B)
            pending = p if arg.startswith(B) or not cur() else f"{cur()}.{p}"
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        b = cur(); path = f"{b}.{name}" if b else name
        reg(path, line)
        if kind in ("Device", "ThermalZone", "Method", "PowerResource"): pending = path
    return registry, dups

def seg(text, kind, name):
    m = re.search(rf"\b{kind}\s*\(\s*{name}\s*(?:\)|,)", text)
    if not m: return ""
    o, depth, i = text.index("{", m.start()), 0, text.index("{", m.start())
    while i < len(text):
        if text[i] == "{": depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0: return text[m.start():i + 1]
        i += 1
    return ""

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

def sha_of(p): return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None

def git_extract(rel, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["git", "cat-file", "-p", f"HEAD:{rel}"], capture_output=True, timeout=60, cwd=str(ROOT))
    if r.returncode != 0: return None
    dest.write_bytes(r.stdout); return dest

def resolve(rel):
    p = ROOT / rel
    if p.is_file(): return p, "worktree"
    got = git_extract(rel, TMP / "mirror" / rel)
    return (got, "git-HEAD") if got else (p, "MISSING")

def norm_fail(line):
    line = re.sub(r"sm7150\.dtsi:\d+", "sm7150.dtsi:N", line)
    line = re.sub(r"\(codes \[.*\]\)", "(codes [...])", line)
    return line

def fail_kinds(out):
    kinds = set()
    for l in out.splitlines():
        if l.startswith("FAIL iasl") and "6035" in l: kinds.add("iasl6035")
        elif l.startswith("FAIL irq-complete extra-_SB.CAMP") and "491" in l: kinds.add("CAMP491")
        elif l.startswith("FAIL"): kinds.add("OTHER:" + norm_fail(l)[:80])
    return kinds

def main():
    check("merged8 exists", MERGED8.is_file(), str(MERGED8))
    m7_r, m7_src = resolve("acpi/merged7/a71-merged7.dsl")
    frag_r, frag_src = resolve("acpi/extra-taswin.dsl")
    chk_r, chk_src = resolve("scripts/check-acpi.py")
    print(f"INFO resolved merged7={m7_src} frag={frag_src} checker={chk_src}")
    check("merged7+frag+checker resolved", all(p.is_file() for p in (m7_r, frag_r, chk_r)))
    if fails: print("RESULT FAIL"); return 1
    check("checker sha v8", sha_of(chk_r) == CHECKER_SHA, sha_of(chk_r))
    check("merged8 DSL sha embedded", sha_of(MERGED8) == DSL_SHA, sha_of(MERGED8))

    text7, text8, frag = m7_r.read_text(), MERGED8.read_text(), frag_r.read_text()
    clean7, clean8 = blank_comments(text7), blank_comments(text8)
    def dev(c, n): return len(re.findall(rf"\bDevice\s*\(\s*{n}\s*\)", c))
    check("merged7 no SPK1/TAS256X code", dev(clean7, "SPK1") == 0 and "TAS256X" not in clean7)
    check("SPK1 Device exactly once", dev(clean8, "SPK1") == 1)
    spk = seg(clean8, "Device", "SPK1")
    check("SPK1 seg found", bool(spk))
    for tok in ('Name (_HID, "TAS256X")', "0x004C", "0x000186A0", '"\\\\_SB.I2C1"',
                "GpioInt", "0x0059", "GpioIo", "Shared", "0x0008", f"{B}_SB.GIO0", f"{B}_SB.I2C1"):
        check(f"SPK1 token {tok}", tok in spk)
    check("SPK1 placement before IC10, after I2C1+GIO0",
          clean8.index("Device (I2C1)") < clean8.index("Device (SPK1)") < clean8.index("Device (IC10)")
          and clean8.index("Device (GIO0)") < clean8.index("Device (SPK1)"))
    check("fragment verbatim in merged8", frag.strip() in text8)
    check("no AFT1/0x004D second addr", dev(clean8, "AFT1") == 0 and "0x004D" not in spk)

    # diff confined: only inserts, inserted == frag lines + one blank
    ops = difflib.SequenceMatcher(a=text7.splitlines(), b=text8.splitlines(), autojunk=False).get_opcodes()
    inserted = []
    confined = True
    for tag, i1, i2, j1, j2 in ops:
        if tag == "equal": continue
        if tag == "insert": inserted += text8.splitlines()[j1:j2]
        else: confined = False
    check("diff confined to SPK1 insert (insert-only)", confined)
    check("inserted == blank separator + fragment", inserted == [""] + frag.splitlines(),
          f"inserted={len(inserted)} frag={len(frag.splitlines())}")

    reg, dups = scan_paths(text8)
    check("duplicate paths = 0", not dups, "; ".join(dups[:3]) if dups else f"({len(reg)} objects)")
    check("_SB.SPK1 path registered once", "_SB.SPK1" in reg)
    # seed: duplicate SPK1 block in tmp copy must be detected by dup scan
    TMP.mkdir(parents=True, exist_ok=True)
    seed_text = text8.replace("        Device (IC10)\n", spk + "\n\n        Device (IC10)\n", 1)
    (TMP / "seed.dsl").write_text(seed_text)
    _, seed_dups = scan_paths(seed_text)
    check("seed duplicate SPK1 detected (dup assert would FAIL on seed)",
          any("SPK1" in d for d in seed_dups), f"({seed_dups[:2]})")

    try:
        w = TMP / "merged8.dsl"; shutil.copyfile(MERGED8, w)
        rc, out = run(["iasl", "-vw", "6035", "-p", str(TMP / "DSDT8"), str(w)])
        m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
        e = tuple(int(x) for x in m.groups()) if m else (-1, -1, -1)
        aml = TMP / "DSDT8.aml"
        check("iasl -vw6035 merged8 0 errors 0 warnings", rc == 0 and e[0] == 0 and e[1] == 0, f"rc={rc} {e}")
        check("AML size embedded", aml.is_file() and aml.stat().st_size == AML_SIZE,
              str(aml.stat().st_size if aml.is_file() else None))
        check("AML sha embedded (recompile match)", aml.is_file() and sha_of(aml) == AML_SHA, sha_of(aml) or "")
        rc_p, out_p = run(["iasl", "-p", str(TMP / "DSDT8plain"), str(w)])
        check("plain iasl fails only 6035 (validator/FD script must adapt)", rc_p != 0 and "6035" in out_p)

        rc7, out7 = run([sys.executable, str(chk_r), str(m7_r)])
        rc8, out8 = run([sys.executable, str(chk_r), str(MERGED8)])
        k7, k8 = fail_kinds(out7), fail_kinds(out8)
        print(f"INFO validator merged7 exit={rc7} kinds={sorted(k7)}")
        print(f"INFO validator merged8 exit={rc8} kinds={sorted(k8)}")
        check("validator merged7 = CAMP491 only (baseline)", k7 == {"CAMP491"}, str(k7))
        check("validator merged8 = CAMP491 + iasl6035 only (zero other new FAIL)",
              k8 == {"CAMP491", "iasl6035"}, str(k8))
        check("validator exits both 1", rc7 == 1 and rc8 == 1)
        s7 = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out7)
        s8 = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out8)
        print(f"INFO summaries merged7={s7.groups() if s7 else None} merged8={s8.groups() if s8 else None}")
        check("validator duplicate PASS on merged8 (655 objects)",
              bool(re.search(r"^PASS duplicate 0 duplicate paths among 655 objects", out8, re.M)))
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({npass[0]} PASS / {len(fails)} FAIL)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
