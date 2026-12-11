#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged4/a71-merged4.dsl (stdlib only).

Merged4 = merged3 base (sha in MERGE4-REPORT.md) + BTNS BP manual transplant
(patches/btns-pon-complete.patch vs perfect3: 3-pin PM01 _CRS/_DSD replaces
merged3 btns-complete single-pin; extra-pon-win.dsl NOT inserted) +
pep0-lpi-fix verified comment-only no-op (skipped) + fragments inserted
before \\_SB close in order: extra-adspcdsp verbatim (ARPC/ADSP/CDSP),
extra-auds-clean verbatim if present at build snapshot else extra-auds
minus ARPC device (SEN2 trimmed {IPC0,ARPC}; clean restores full
{IPC0,ADSP,ARPC}), extra-ipa verbatim (GSI/TREE/IPA), extra-bam verbatim
(BAM1/BAME/QGP0/QGP1/LLC), extra-rmnt/vfe/dbus verbatim only if present
at build snapshot (marker-conditional INFO otherwise; see report).

Checks: iasl 0/0; duplicates=0 (+seed); each new device once incl
ARPC-once; HIDs/windows per segment; BTNS pins 0/2/1 order + PullUp;
inherited SDC2 _CID/_LPI spot checks; validator (check-acpi.py sha
printed) subprocess merged3 vs merged4 -- merged4 exit0/fail=0 expected,
honest FAIL with exact lines otherwise. Scratch tmp/phase-merge4/harness
removed on exit. Exit 0=PASS, 1=FAIL.
"""
import hashlib, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED4 = ROOT / "acpi/merged4/a71-merged4.dsl"
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
CHECKER = ROOT / "scripts/check-acpi.py"
TMP = ROOT / "tmp/phase-merge4/harness"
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
    m = re.search(rf"\b{kind}\s*\(\s*{name}\s*(?:\)|,)", text)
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
    check("merged4 exists", MERGED4.is_file(), str(MERGED4))
    check("merged3 exists (validator comparison)", MERGED3.is_file())
    check("checker exists", CHECKER.is_file())
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    checker_sha = hashlib.sha256(CHECKER.read_bytes()).hexdigest()
    print(f"INFO validator scripts/check-acpi.py sha256={checker_sha}")
    # v8 (phase-ipa-check): checker 5e split-node refinement adjudicates the
    # IPA/GSI dispute (single DT ipa node owns SPI311+432; reg-name/interrupt-
    # name stemming splits expected sets per DSL device). v7 sha was
    # ac4d5fe1...; the two former validator FAILs now PASS (see ACPI-CHECK.md
    # "Validator v8 IPA/GSI adjudication"). Exit0 asserts below unchanged.
    print(f"INFO checker v8 expected 2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f match={checker_sha=='2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f'}")
    for rel in ("patches/btns-pon-complete.patch", "patches/pep0-lpi-fix.patch",
                "acpi/extra-auds-clean.dsl", "acpi/extra-vfe.dsl",
                "acpi/extra-rmnt.dsl", "acpi/extra-dbus.dsl", "acpi/extra-pon-win.dsl"):
        print(f"INFO snapshot-file {rel} present_now={(ROOT/rel).is_file()} (build-time verdict in MERGE4-REPORT.md)")
    text = MERGED4.read_text()
    clean = blank_comments(text)
    check("SEC07150 PSUB once (inherited)", len(re.findall(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', clean)) == 1)

    registry, dups = scan_paths(text)
    check("duplicate paths = 0", not dups, "; ".join(dups[:5]) if dups else f"({len(registry)} objects)")
    seed = text[:text.rfind("\n    }\n}")] + '\n    Scope (\\_SB.ARPC) { Name (_HID, "SEEDDUP") }\n    }\n}\n'
    _, seed_dups = scan_paths(seed)
    check("seed duplicate detected", any("_SB.ARPC._HID" in d for d in seed_dups), f"({seed_dups[:2]})")

    # each round-4 device exactly once
    for dv in ("ARPC", "ADSP", "CDSP", "AUDS", "QSM", "SEN2", "GSI", "TREE", "IPA",
               "BAM1", "BAME", "QGP0", "QGP1", "LLC",
               "RMNT", "MBRG", "RMAT", "CCID", "GPS", "RVRM"):
        check(f"Device {dv} once", len(re.findall(rf"Device\s*\(\s*{dv}\s*\)", clean)) == 1)
    check("ARPC exactly once (BS dedup)", clean.count("Device (ARPC)") == 1)
    for group, paths in (
        ("adspcdsp", ["_SB.ARPC", "_SB.ADSP", "_SB.CDSP"]),
        ("auds", ["_SB.AUDS", "_SB.QSM", "_SB.SEN2"]),
        ("ipa", ["_SB.GSI", "_SB.TREE", "_SB.IPA"]),
        ("bam", ["_SB.BAM1", "_SB.BAME", "_SB.QGP0", "_SB.QGP1", "_SB.LLC"]),
        ("rmnt", ["_SB.RMNT", "_SB.MBRG", "_SB.RMAT", "_SB.CCID", "_SB.GPS", "_SB.RVRM"]),
    ):
        missing = [p for p in paths if p not in registry]
        check(f"fragment {group} paths present", not missing, f"missing={missing}" if missing else f"({len(paths)} paths)")

    def hid(name, want):
        s = seg(clean, "Device", name)
        return s.count(f'Name (_HID, "{want}")') == 1, s
    for dv, want in (("ARPC", "QCOM1460"), ("ADSP", "QCOM141D"), ("CDSP", "QCOM1423"),
                     ("AUDS", "QCOM14D2"), ("QSM", "QCOM1420"), ("SEN2", "QCOM149F"),
                     ("GSI", "QCOM1483"), ("TREE", "QCOM1476"), ("IPA", "QCOM1470"),
                     ("BAM1", "QCOM140A"), ("BAME", "QCOM140A"),
                     ("QGP0", "QCOM1493"), ("QGP1", "QCOM1493"), ("LLC", "QCOM148C"),
                     ("RMNT", "QCOM14A1"), ("MBRG", "QCOM1407"), ("RMAT", "QCOM1408"),
                     ("CCID", "QCOM14A7"), ("GPS", "QCOM1472"), ("RVRM", "QCOM14A8")):
        ok, _ = hid(dv, want)
        check(f"{dv} HID {want} once", ok)
    arpc = seg(clean, "Device", "ARPC")
    check("ARPC _DEP {MMU0,GLNK,SCM0} (BS copy)", "Package (0x03) { \\_SB.MMU0, \\_SB.GLNK, \\_SB.SCM0 }" in arpc)
    check("ARPC _SUB Alias present (BS copy kept)", "Alias (\\_SB.PSUB, _SUB)" in arpc)
    adsp, cdsp = seg(clean, "Device", "ADSP"), seg(clean, "Device", "CDSP")
    check("ADSP wdog IRQ 0xC2 + _DEP ARPC", "{ 0x000000C2 }" in adsp and "\\_SB.ARPC" in adsp)
    check("CDSP wdog IRQ 0x262 + _DEP ARPC", "{ 0x00000262 }" in cdsp and "\\_SB.ARPC" in cdsp)
    qsm, sen2 = seg(clean, "Device", "QSM"), seg(clean, "Device", "SEN2")
    check("QSM _CRS 0x97F00000/0x600000", "0x97F00000" in qsm and "0x00600000" in qsm)
    check("SEN2 _CID QCOM146C", 'Name (_CID, "QCOM146C")' in sen2)
    clean_marker = "MERGED4: acpi/extra-auds-clean.dsl" in text
    orig_marker = "MERGED4: acpi/extra-auds.dsl (" in text
    check("auds mode exactly one (clean xor original)", clean_marker != orig_marker,
          f"clean={clean_marker} orig={orig_marker}")
    if clean_marker:
        check("SEN2 _DEP full {IPC0,ADSP,ARPC} (clean restored)",
              "Package (0x03) { \\_SB.IPC0, \\_SB.ADSP, \\_SB.ARPC }" in sen2)
        check("SEN2 trimmed _DEP absent", "Package (0x02) { \\_SB.IPC0, \\_SB.ARPC }" not in sen2)
    elif orig_marker:
        check("SEN2 _DEP trimmed {IPC0,ARPC} (original, clean absent at build)",
              "Package (0x02) { \\_SB.IPC0, \\_SB.ARPC }" in sen2)
    gsi, tree, ipa = seg(clean, "Device", "GSI"), seg(clean, "Device", "TREE"), seg(clean, "Device", "IPA")
    check("GSI _CRS window + IRQ 0x1D0 Level", "0x01E04000" in gsi and "{ 0x000001D0 }" in gsi)
    check("TREE header-only (no _CRS)", "Method (_CRS" not in tree)
    check("IPA _CRS windows + IRQ 0x157 + _DEP TREE/GSI", "0x01E40000" in ipa and "{ 0x00000157 }" in ipa and "\\_SB.TREE" in ipa and "\\_SB.GSI" in ipa)
    bam1, bame = seg(clean, "Device", "BAM1"), seg(clean, "Device", "BAME")
    qgp0, qgp1, llc = seg(clean, "Device", "QGP0"), seg(clean, "Device", "QGP1"), seg(clean, "Device", "LLC")
    check("BAM1 _UID One + 0x01DC4000", "Name (_UID, One)" in bam1 and "0x01DC4000" in bam1)
    check("BAME _UID 0x0E + 0x06064000", "Name (_UID, 0x0E)" in bame and "0x06064000" in bame)
    check("QGP0 _UID Zero + 0x00804000", "Name (_UID, Zero)" in qgp0 and "0x00804000" in qgp0)
    check("QGP1 _UID One + 0x00A04000", "Name (_UID, One)" in qgp1 and "0x00A04000" in qgp1)
    check("LLC _HRV 0x0001 + 0x09600000", "Name (_HRV, 0x0001)" in llc and "0x09600000" in llc)
    gps = seg(clean, "Device", "GPS")
    check("GPS _DEP {GLNK}", "Package (One) { \\_SB.GLNK }" in gps)
    for frag in ("extra-adspcdsp.dsl", "extra-ipa.dsl", "extra-bam.dsl", "extra-rmnt.dsl"):
        check(f"{frag} merged marker", f"MERGED4: acpi/{frag}" in text)

    # BTNS BP transplant
    btns = seg(clean, "Device", "BTNS")
    pins = re.findall(r"\{\s*(0x0000|0x0002|0x0001)\s*\}", btns)
    check("BTNS pin order [0,2,1]", pins == ["0x0000", "0x0002", "0x0001"], str(pins))
    check("BTNS PullUp x1 (pin2)", btns.count("PullUp") == 1)
    check("BTNS PullDown x2 (pins 0/1)", btns.count("PullDown") == 2)
    check("BTNS ActiveBoth x2 / ActiveLow x1", btns.count("ActiveBoth") == 2 and btns.count("ActiveLow") == 1)
    check("BTNS ExclusiveAndWake x2 + Exclusive x1", btns.count("ExclusiveAndWake") == 2 and len(re.findall(r"Exclusive,", btns)) == 1)
    check("BTNS _DSD Package 0x04", "Package (0x04)" in btns)
    for entry in ("Package (0x05) { Zero, One, Zero, One, 0x0D }",
                  "Package (0x05) { One, Zero, One, One, 0x81 }",
                  "Package (0x05) { One, One, One, 0x0C, 0xE9 }",
                  "Package (0x05) { One, 0x02, One, 0x0C, 0xEA }"):
        check(f"BTNS _DSD entry {entry[:38]}...", btns.count(entry) == 1)
    check("BTNS old single entry absent", "{ Zero, Zero, One, 0x0C, 0xE9 }" not in btns and "{ 2 }" not in btns)
    check("BTNS BP comment present", "Buttons on PM01 (QCOM1430" in text)
    check("BTNS MERGED4 transplant marker", "MERGED4: BTNS manual transplant from patches/btns-pon-complete.patch" in text)
    check("BTNS old btns-complete comment gone", "Volume-down and power are NOT PMIC/TLMM GPIOs" not in text)
    check("extra-pon-win NOT inserted (BP supersedes)", "MERGED4: acpi/extra-pon-win.dsl" not in text)

    # pep0-lpi no-op proof + inherited spot checks
    lp = ROOT / "patches/pep0-lpi-fix.patch"
    if lp.is_file():
        ll = lp.read_text().splitlines()
        adds = [l[1:] for l in ll if l.startswith("+") and not l.startswith("+++")]
        dels = [l for l in ll if l.startswith("-") and not l.startswith("---")]
        noncomment = [l for l in adds if l.strip() and not l.strip().startswith("//")]
        check("pep0-lpi comment-only no-op (skip verified)", not noncomment and not dels,
              f"adds={len(adds)} noncomment={len(noncomment)} dels={len(dels)}")
    else:
        print("INFO pep0-lpi-fix.patch absent now (PENDING, see report)")
    check("SDC2 _CID PNP0D40 once (inherited)", clean.count('Name (_CID, "PNP0D40")') == 1)
    n_lpi = sum(1 for q in registry if q.endswith("._LPI"))
    check("CPU _LPI x8 (inherited)", n_lpi == 8, f"({n_lpi})")

    # conditional fragments: build-snapshot markers govern; INFO if landed/absent later
    for frag in ("extra-vfe.dsl", "extra-dbus.dsl"):
        marker = f"MERGED4: acpi/{frag}" in text
        exists_now = (ROOT / "acpi" / frag).is_file()
        print(f"INFO conditional {frag} included_marker={marker} present_now={exists_now} (verdict in MERGE4-REPORT.md)")
        if marker:
            check(f"{frag} included marker present", True)

    TMP.mkdir(parents=True, exist_ok=True)
    work = TMP / "a71-merged4.dsl"
    shutil.copyfile(MERGED4, work)
    try:
        rc_i, out_i = run(["iasl", "-p", str(TMP / "DSDT"), str(work)])
        m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out_i)
        e, w, rmk = (int(x) for x in m.groups()) if m else (-1, -1, -1)
        print(f"INFO iasl rc={rc_i} errors={e} warnings={w} remarks={rmk}")
        check("iasl 0 errors", rc_i == 0 and e == 0)
        check("iasl 0 warnings", w == 0)
        check("aml produced", (TMP / "DSDT.aml").is_file())
        rc1, out1 = run([sys.executable, str(CHECKER), str(MERGED3)])
        rc2, out2 = run([sys.executable, str(CHECKER), str(MERGED4)])
        s1, s2 = summary(out1), summary(out2)
        print(f"INFO validator merged3 exit={rc1} summary={s1}")
        print(f"INFO validator merged4 exit={rc2} summary={s2}")
        check("validator summaries captured", s1 is not None and s2 is not None)
        fails2 = [l for l in out2.splitlines() if l.startswith("FAIL ")]
        if fails2:
            for l in fails2: print(f"INFO validator merged4 {l}")
        check("validator merged4 exit0", rc2 == 0, f"(exit={rc2})")
        check("validator merged4 fail=0", s2 is not None and s2[1] == 0,
              "; ".join(fails2[:3]) if fails2 else "")
        si = re.search(r"^PASS iasl .*", out2, re.M)
        check("validator iasl PASS line on merged4", si is not None, si.group(0)[:80] if si else "")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
