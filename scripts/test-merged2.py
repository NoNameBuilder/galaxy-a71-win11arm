#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged2/a71-merged2.dsl (stdlib only).

Merged2 = perfect2 base (cls-fix + gpu0-crs already in, NOT re-applied)
+ gpio/btns patches on temp base + fragments inserted before \\_SB close:
wlan-bt verbatim, amss-deps verbatim+amss-pilc-subsys (temp copy),
usb-sdc-fix verbatim, power verbatim (comment-only), pep0 trimmed
re-derived vs perfect2 (+pep0-thtz-table temp patch), thermal verbatim,
abd verbatim, display/tmp/gpu-clean verbatim (comment-only).
extra-gpu.dsl omitted (delta 0 vs perfect2). USB-SDC patch N/A (not applied).

Checks: iasl 0 errors / 0 warnings (remarks INFO); ThermalZone-aware
scope scan duplicates=0 (+ seed duplicate detected); SEC07150 once;
fragment device presence checklist per merge2 snapshot; GPIO/BTNS/THTZ/
PILC patch effects; SDC2 no _DIS; validator (scripts/check-acpi.py at
whatever version is present, sha256 printed) subprocess on merged1 and
merged2 with summaries captured -- merged2 FAILs, if any, must all be
the checker's ThermalZone-blind `duplicate _SB.*` false-positive class
(checker Device regex has no ThermalZone token; iasl is the namespace
authority). Scratch tmp/phase-merge2/harness/, removed on exit.
Exit 0=PASS, 1=FAIL.
"""
import hashlib, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED2 = ROOT / "acpi/merged2/a71-merged2.dsl"
MERGED1 = ROOT / "acpi/merged/a71-merged.dsl"
CHECKER = ROOT / "scripts/check-acpi.py"
TMP = ROOT / "tmp/phase-merge2/harness"
fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok: fails.append(name)

def blank_comments(text):
    def rep(m): return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", rep, text, flags=re.S)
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
            p = arg.lstrip("\\")
            pending = p if arg.startswith("\\") or not cur() else f"{cur()}.{p}"
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        b = cur(); path = f"{b}.{name}" if b else name
        reg(path, line)
        if kind in ("Device", "ThermalZone", "Method", "PowerResource"): pending = path
    return registry, dups

def seg(text, kind, name):
    m = re.search(rf"\b{kind}\s*\(\s*{name}\s*\)", text)
    if not m: return ""
    o = text.index("{", m.start()); depth, i = 0, o
    while i < len(text):
        if text[i] == "{": depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0: return text[m.start():i + 1]
        i += 1
    return ""

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

def summary(out):
    m = re.search(r"^SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out, re.M)
    return tuple(int(x) for x in m.groups()) if m else None

def main():
    check("merged2 exists", MERGED2.is_file(), str(MERGED2))
    check("merged1 exists (validator comparison)", MERGED1.is_file())
    check("checker exists", CHECKER.is_file())
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    checker_sha = hashlib.sha256(CHECKER.read_bytes()).hexdigest()
    print(f"INFO validator scripts/check-acpi.py sha256={checker_sha} (version present at harness time)")
    text = MERGED2.read_text()
    clean = blank_comments(text)
    check("SEC07150 PSUB once", len(re.findall(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', clean)) == 1)
    check("GPU _CLS len3 once", clean.count("Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })") == 1)
    check("GPU _CLS len4 absent", "Package (0x04) { 0x01, 0x03, 0x00, 0x00 }" not in clean)
    check("GPU0 _CRS MDSS window once", clean.count("Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)") == 1)
    check("GPU0 _CRS IRQ 0x73 once", clean.count("{ 0x73 }") == 1 and "Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }" in clean)
    check("GPU0 device once", len(re.findall(r"Device\s*\(\s*GPU0\s*\)", clean)) == 1)
    check("MMU1 device once", len(re.findall(r"Device\s*\(\s*MMU1\s*\)", clean)) == 1)

    registry, dups = scan_paths(text)
    check("duplicate paths = 0", not dups, "; ".join(dups[:5]) if dups else f"({len(registry)} objects)")
    # seed: scanner must catch an injected duplicate
    seed = text[:text.rfind("\n    }\n}")] + '\n    Scope (\\_SB.UAR4) { Name (_HID, "SEEDDUP") }\n    }\n}\n'
    _, seed_dups = scan_paths(seed)
    check("seed duplicate detected", any("_SB.UAR4._HID" in d for d in seed_dups), f"({seed_dups[:2]})")

    def has(p): return p in registry
    for group, paths in (
        ("wlan-bt", ["_SB.UAR4", "_SB.BTH0", "_SB.AMSS", "_SB.AMSS.QWLN",
                     "_SB.AMSS.QWLN.WRST", "_SB.COEX"]),
        ("amss-deps", ["_SB.RPEN", "_SB.GLNK", "_SB.IPC0", "_SB.PILC", "_SB.PDSR",
                       "_SB.TFTP", "_SB.SSDD", "_SB.RFS0"]),
        ("pep0-trimmed kept", ["_SB.PEP0._DEP", "_SB.PEP0.NPUR", "_SB.PEP0.INTR",
                       "_SB.PEP0.STND", "_SB.PEP0.CTPM", "_SB.PEP0.DCVS",
                       "_SB.PEP0.PGDS", "_SB.PEP0.PPPP", "_SB.PEP0.PPPM",
                       "_SB.PEP0.PRRP", "_SB.PEP0.PPRR", "_SB.PEP0.FPDP",
                       "_SB.PEP0.FPMD", "_SB.PEP0.DPRF", "_SB.PEP0.DMRF",
                       "_SB.PEP0.MPRF", "_SB.PEP0.MMRF", "_SB.PEP0.S2ZN",
                       "_SB.PEP0.THTZ"]),
        ("pep0 base-owned kept once", ["_SB.PEP0._SUB", "_SB.PEP0._CRS",
                       "_SB.PEP0.GEPT", "_SB.PEP0.ROST", "_SB.SPMI._CRS",
                       "_SB.SPMI.CONF", "_SB.PMIC.PMCF", "_SB.PM01._CRS",
                       "_SB.PM01._DSM", "_SB.PMAP._STA", "_SB.PMAP.GEPT",
                       "_SB.PMAP._CRS", "_SB.AGR0"]),
        ("thermal", [f"_SB.TZ{n}" for n in (1, 3, 5, 9, 15, 18, 40)]),
        ("usb-sdc", ["_SB.SDC2._PRS", "_SB.SDC2._SRS"]),
    ):
        missing = [p for p in paths if not has(p)]
        check(f"fragment {group} paths present", not missing, f"missing={missing}" if missing else f"({len(paths)} paths)")
    n_lpi = sum(1 for q in registry if q.endswith("._LPI"))
    check("CPU _LPI x8", n_lpi == 8, f"({n_lpi})")
    check("thermal _TMP x7", sum(1 for q in registry if re.fullmatch(r"_SB\.TZ\d+\._TMP", q)) == 7)
    # abd: PEP0 FLD0 Field over ABD.ROP1, exactly one 168-bit field decl
    check("abd PEP0 FLD0 field", len(re.findall(r"FLD0,\s+168\b", clean)) == 1
          and "Field (\\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)" in clean
          and "OperationRegion (ROP1" in clean)
    check("abd FLD0 scope is PEP0", "Scope (\\_SB.PEP0)" in clean)
    # zero-scope fragments: comment-only sources, markers in merged2
    for frag, marker in (("extra-power.dsl", "extra-power.dsl (verbatim; comment-only"),
                         ("extra-display.dsl", "extra-display.dsl (verbatim; comment-only"),
                         ("extra-tmp.dsl", "extra-tmp.dsl (verbatim; comment-only"),
                         ("extra-gpu-clean.dsl", "extra-gpu-clean.dsl (verbatim; comment-only")):
        p = ROOT / "acpi" / frag
        check(f"{frag} comment-only source", p.is_file() and blank_comments(p.read_text()).strip() == "")
        check(f"{frag} merged marker", marker in text)
    check("extra-gpu.dsl omitted", "extra-gpu.dsl (verbatim" not in text and "MERGED2: acpi/extra-gpu.dsl" not in text)

    # patches
    check("GPIO patch (UFS0 _DEP + TLMM119 GpioIo)",
          "Package (0x02) { \\_SB.PEP0, \\_SB.GIO0 }" in clean
          and re.search(r"GpioIo[^)]*\"\\\\_SB\.GIO0\"[^)]*\)\s*\{\s*119\s*\}", clean, re.S) is not None)
    btns = seg(clean, "Device", "BTNS")
    check("BTNS patch (PullUp, no PullDown in BTNS)", "PullUp" in btns and "PullDown" not in btns)
    check("BTNS patch comment", "Volume-down and power are NOT PMIC/TLMM GPIOs" in text)
    check("THTZ table patch (S2ZN + TZ40 branch, stub gone)",
          "Name (S2ZN, Package (0x07)" in clean and "\\_SB.TZ40._PSV" in clean
          and "Method (THTZ, 4, NotSerialized) { Return (0xFFFF) }" not in clean)
    pilc = seg(clean, "Device", "PILC")
    check("PILC subsys patch (Alias _SUB in PILC)", "Alias (\\_SB.PSUB, _SUB)" in pilc)
    sdc2 = seg(clean, "Device", "SDC2")
    check("USB-SDC patch N/A (SDC2 no _DIS method)", "Method (_DIS" not in sdc2)

    # iasl
    TMP.mkdir(parents=True, exist_ok=True)
    work = TMP / "a71-merged2.dsl"
    shutil.copyfile(MERGED2, work)
    try:
        rc_i, out_i = run(["iasl", "-p", str(TMP / "DSDT"), str(work)])
        m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out_i)
        e, w, rmk = (int(x) for x in m.groups()) if m else (-1, -1, -1)
        print(f"INFO iasl rc={rc_i} errors={e} warnings={w} remarks={rmk}")
        check("iasl 0 errors", rc_i == 0 and e == 0)
        check("iasl 0 warnings", w == 0)
        check("aml produced", (TMP / "DSDT.aml").is_file())
        # validator: merged1 vs merged2, summaries captured
        rc1, out1 = run([sys.executable, str(CHECKER), str(MERGED1)])
        rc2, out2 = run([sys.executable, str(CHECKER), str(MERGED2)])
        s1, s2 = summary(out1), summary(out2)
        print(f"INFO validator merged1 exit={rc1} summary={s1}")
        print(f"INFO validator merged2 exit={rc2} summary={s2}")
        check("validator summaries captured", s1 is not None and s2 is not None)
        fails2 = [l for l in out2.splitlines() if l.startswith("FAIL ")]
        non_dup = [l for l in fails2 if not l.startswith("FAIL duplicate _SB.")]
        print(f"INFO validator merged2 FAIL lines={len(fails2)} all-duplicate-class={not non_dup}")
        check("validator merged2 no non-ThermalZone-blind FAILs", not non_dup,
              "; ".join(non_dup[:3]) if non_dup else "")
        si = re.search(r"^PASS iasl .*", out2, re.M)
        check("validator iasl PASS line on merged2", si is not None, si.group(0)[:80] if si else "")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
        try: TMP.parent.rmdir()
        except OSError: pass
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
