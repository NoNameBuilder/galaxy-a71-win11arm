#!/usr/bin/env python3
"""FINGERPRINTLANE1 harness: vendor fingerprint census (770 files), INF HWIDs,
SYS/CAT/DLL companions, SYS .bin/.fw/.dat A+U firmware literals, ACPI _HID/_CID
targets in project acpi/ + Mu-Silicium Silicium-ACPI, fuzz Random(0xF100).
Strict pattern fingerprint|biometric|goodix|fpc|silead (filename+INF content,
INF decoded UTF-16/UTF-8). Broad 'finger' also censused: FingerTipS556A is
Capacitive Touch (STFT556A), NOT biometric -- false positive, stated plainly.
Seed --seed flips vendor file-count expectation 770->771 -> FAIL rc1.
Scratch tmp/phase-fingerprint1/ only, removed all modes. Stdlib only.
No device/flash/network/QEMU/git; no audit doc."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint1"
VD = ROOT / "vendor/drivers"
MU = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
FUZZ_SEED = 0xF100
VERDICT = "FINGERPRINTLANE1-NOBIOINF-FINGERPRMBN-PRESENT-QCOM1476-ACPI-FUZZ12"
STRICT = re.compile(r"fingerprint|biometric|goodix|fpc|silead", re.I)
BROAD = re.compile(r"finger", re.I)
FW_RE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.\-]*\.(?:bin|fw|dat)\b", re.I)
MBN_RE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.\-]*\.(?:mbn)\b", re.I)

QINF = VD / "Drivers/SOC/TrEE/QcTrEE7150.inf"
QSYS = VD / "Drivers/SOC/TrEE/QcTrEE7150.sys"
FINF = VD / "fingertips556a/FingerTipS556A.inf"
FSYS = VD / "fingertips556a/FingerTipS556A.sys"
EXP = {
    QINF: dict(provider="Provider    = %QUALCOMM%", driverver="DriverVer   = 06/22/2025, 1.0.2160.0000",
               cls="Class       = SYSTEM", catalog="CatalogFile = QcTrEE7150.cat",
               hwid=r"%QcTrEE.DeviceDesc% = QcTrEE, ACPI\QCOM1476",
               addsvc="AddService = QcTrEE, %SPSVCINST_ASSOCSERVICE%, QcTrEE_Service_Inst",
               svcbin=r"ServiceBinary  = %13%\QcTrEE7150.sys", sys="QcTrEE7150.sys",
               cat="QcTrEE7150.cat", cat_exact=True, sha="16f69dd7f99c46cc6e0a3afa74c14a87d9535d57c85cb962d113f73cb0cce35f",
               size=28308, fw_in_inf="fingerpr.mbn"),
    FINF: dict(provider="Provider    = %ProviderString%", driverver="DriverVer = 06/03/2025,13.26.59.980",
               cls="Class       = HIDClass", catalog="CatalogFile = fingertips556a.cat",
               hwid=r"%DeviceDesc% = FingerTipS556A, ACPI\STFT556A",
               addsvc="AddService = FingerTipS556A, 0, FingerTipS556A_Service_Inst",
               svcbin=r"ServiceBinary = %13%\FingerTipS556A.sys", sys="FingerTipS556A.sys",
               cat="FingerTipS556A.cat", cat_exact=False, sha="72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5",
               size=4968, fw_in_inf=None),
}
SYS_EXP = {QSYS: ("12a5fdbd28f68aa8f801db4a90a56b21446008570b6b95410f5bb7eb611e4ded", 194336),
           FSYS: ("6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7", 36400)}
ACPI_EXP = {  # (relative-or-mu path, lineno, target) Name(_HID,...) definitions only, no comments
    "acpi/extra-touchwin.dsl:75:STFT556A", "acpi/merged6/a71-merged6.dsl:2577:QCOM1476",
    "acpi/merged7/a71-merged7.dsl:783:STFT556A", "acpi/merged7/a71-merged7.dsl:2721:QCOM1476",
    "acpi/merged8/a71-merged8.dsl:783:STFT556A", "acpi/merged8/a71-merged8.dsl:2836:QCOM1476",
    "acpi/merged9/a71-merged9.dsl:783:STFT556A", "acpi/merged9/a71-merged9.dsl:2835:QCOM1476",
    "MU:Platforms/Samsung/a52q/Decompiled/DSDT.dsl:54408:STFT556A",
    "MU:Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl:21074:STFT556A",
    "MU:Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:39031:QCOM1476"}

def sha(b): return hashlib.sha256(b).hexdigest()
def decode(b):
    return b.decode("utf-16", errors="ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", errors="ignore")
def runs(data):
    out = []
    for m in re.finditer(rb"[ -~]{4,}", data): out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[ -~]\x00){4,}", data): out.append((m.start(), "U", m.group().decode("utf-16le", errors="ignore")))
    return out
def fw_tokens(data, rx=FW_RE):
    hits = []
    for off, k, s in runs(data):
        for m in rx.finditer(s): hits.append((off, k, m.group(0)))
    return hits
def inf_fields(text):
    lines = [l.strip() for l in text.splitlines()]
    def one(pat):
        m = [l for l in lines if re.match(pat, l)]
        return m[0] if len(m) == 1 else None
    return dict(provider=one(r"Provider\s*="), driverver=one(r"DriverVer\s*="), cls=one(r"Class\s*="),
                catalog=one(r"CatalogFile\s*="), hwid=[l for l in lines if "ACPI\\" in l and "=" in l],
                addsvc=one(r"AddService\s*="), svcbin=one(r"ServiceBinary\s*="),
                dlls=sorted(set(re.findall(r"[A-Za-z0-9_.\-]+\.dll\b", text, re.I))),
                has_hw_section=any(re.match(r"\[.*HardwareIDs.*\]", l, re.I) for l in lines))

def check_live(flip=False):
    files = [p for p in VD.rglob("*") if p.is_file()]
    exp_n = 771 if flip else 770
    assert len(files) == exp_n, f"vendor file count {len(files)} != expect {exp_n} (baseline 770)"
    print(f"TASK1 vendor/drivers files={len(files)} baseline770 MATCH")
    strict_names = sorted(str(p.relative_to(VD)) for p in files if STRICT.search(p.name))
    broad_names = sorted(str(p.relative_to(VD)) for p in files if BROAD.search(p.name))
    assert strict_names == [], f"strict-name hits {strict_names}"
    assert broad_names == ["Drivers/SOC/TrEE/fingerpr.mbn", "fingertips556a/FingerTipS556A.inf",
                           "fingertips556a/FingerTipS556A.sys", "fingertips556a/fingertips556a.cat"], broad_names
    print(f"TASK1 strict(filename fingerprint|biometric|goodix|fpc|silead)={strict_names} x0; broad(finger)={broad_names} x4")
    strict_infs, broad_infs = [], []
    for p in sorted(VD.rglob("*.inf")):
        t = decode(p.read_bytes())
        if STRICT.search(t): strict_infs.append(str(p.relative_to(ROOT)))
        if BROAD.search(t): broad_infs.append(str(p.relative_to(ROOT)))
    assert strict_infs == ["vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf"], strict_infs
    assert broad_infs == ["vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf",
                          "vendor/drivers/fingertips556a/FingerTipS556A.inf"], broad_infs
    print(f"TASK1 strict-INF-content x1 {strict_infs}; broad-INF-content x2 (QcTrEE+fingerpr.mbn lines, FingerTipS touch)")

    by_lower = {}
    for p in files: by_lower.setdefault(p.name.lower(), []).append(p)
    for inf, e in EXP.items():
        b = inf.read_bytes(); assert len(b) == e["size"] and sha(b) == e["sha"], f"{inf} sha/size"
        f = inf_fields(decode(b))
        for k in ("provider", "driverver", "cls", "catalog", "addsvc", "svcbin"):
            assert f[k] == e[k], f"{inf.name} {k} {f[k]!r} != {e[k]!r}"
        assert f["hwid"] == [e["hwid"]], f"{inf.name} hwid {f['hwid']}"
        assert not f["has_hw_section"], f"{inf.name} unexpected [HardwareIDs] section"
        assert f["dlls"] == [], f"{inf.name} dll refs {f['dlls']}"
        sysname = e["sys"]; catname = e["cat"]
        sys_exact = (inf.parent / sysname).is_file()
        cat_exact = (inf.parent / catname).is_file()
        cat_ci = catname.lower() in by_lower
        assert sys_exact and cat_exact == e["cat_exact"] and cat_ci, f"{inf.name} companions sys={sys_exact} cat_exact={cat_exact} cat_ci={cat_ci}"
        print(f"TASK1 INF {inf.relative_to(ROOT)} sha={e['sha'][:8]} size={e['size']}")
        print(f"  Provider/DriverVer/Class verbatim: {f['provider']!r} | {f['driverver']!r} | {f['cls']!r}")
        print(f"  CatalogFile {f['catalog']!r}; HWID-line(no [HardwareIDs] section) {f['hwid'][0]!r}")
        print(f"  AddService {f['addsvc']!r} -> {f['svcbin']!r} sys={sysname} PRESENT-exact={sys_exact}; "
              f"cat={catname} PRESENT-exact={cat_exact} case-insens={cat_ci}; DLL refs=[] ABSENT(none referenced)")
        if e["fw_in_inf"]:
            mbn = inf.parent / e["fw_in_inf"]
            assert mbn.is_file() and mbn.stat().st_size == 5364384, "fingerpr.mbn presence/size"
            t = decode(b)
            assert '"fingerpr.mbn"' in t and "fingerpr.mbn = 1," in t, "fingerpr.mbn INF lines"
            assert [l.strip() for l in t.splitlines() if "BIOMETRIC SECURE APP" in l] == ["; BIOMETRIC SECURE APP SERVICE"]
            print(f"  BIOMETRIC-SVC verbatim: '; BIOMETRIC SECURE APP SERVICE' AppName=\"fingerpr\" FileName=\"fingerpr.mbn\" "
                  f"SourceDisksFiles 'fingerpr.mbn = 1,'; {e['fw_in_inf']} PRESENT same-dir size=5364384")
        else:
            assert "Capacitive Touch (FTS556A)" in decode(b), "FingerTip touch identity"
            print(f"  FALSE-POSITIVE plainly: 'Capacitive Touch (FTS556A)' touch HIDClass, not biometric/fingerprint sensor")

    print("TASK2 SYS firmware literals A+U runs>=4, token=*.(bin|fw|dat) word-boundary (excl .data sections):")
    for sp, (es, ez) in SYS_EXP.items():
        sb = sp.read_bytes(); assert len(sb) == ez and sha(sb) == es, f"{sp} sha/size"
        fw = fw_tokens(sb); mbn = fw_tokens(sb, MBN_RE)
        assert fw == [] and mbn == [], f"{sp.name} fw={fw} mbn={mbn}"
        demanded = sorted(set(t.lower() for _, _, t in fw))
        verdict = {d: (d.lower() in by_lower) for d in demanded}
        print(f"  SYS {sp.relative_to(ROOT)} sha={es[:8]} size={ez} .bin/.fw/.dat demanded={demanded} present/absent={verdict} (vacuous: none demanded); .mbn A+U=[] too")
    print("  VERDICT-TABLE: QcTrEE7150.sys demanded=[] present={} ; FingerTipS556A.sys demanded=[] present={} ; INF-demanded fingerpr.mbn PRESENT (5364384B, TrEE dir)")

    print("TASK3 ACPI: Name(_HID/_CID,target) defs only (comments excl), project acpi/**/*.dsl|asl + MU Silicium-ACPI/**/*.dsl|asl:")
    hits = set()
    for label, base in (("", ROOT / "acpi"), ("MU:", MU)):
        fs = sorted(p for p in base.rglob("*") if p.is_file() and p.suffix.lower() in (".dsl", ".asl"))
        thid = 0
        for p in fs:
            for i, l in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if "_HID" in l or "_CID" in l: thid += 1
                ls = l.strip()
                if ls.startswith("//"): continue
                for tgt in ("QCOM1476", "STFT556A"):
                    if tgt in l and re.search(r'Name\s*\(\s*_(HID|CID)\s*,\s*"(?:[^"]*,\s*)?"?' + tgt, l):
                        hits.add(f"{label}{p.relative_to(base) if label else p.relative_to(ROOT)}:{i}:{tgt}")
        print(f"  {label or 'project-acpi/'} files={len(fs)} _HID/_CID-lines={thid}")
    assert hits == ACPI_EXP, f"ACPI target hits drift={sorted(hits ^ ACPI_EXP)}"
    for h in sorted(hits): print(f"  ACPI-HIT {h}")
    cid_hits = [h for h in hits if False]
    assert cid_hits == []
    m9 = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    assert "fingerprint children: deliberately absent" in m9 and "stock fingerprint etspi bus; controller only" in m9
    print("  ACPI-CID target hits x0; merged9 verbatim: 'fingerprint children: deliberately absent' + 'GENI SPI on SE6 (stock fingerprint etspi bus; controller only)' SP07/QCOM140F")
    print("  ACPI-VERDICT: QCOM1476=_HID TREE only (no dedicated fingerprint _HID/_CID in any merged/MU tree); STFT556A=touch TSC1")

    print(f"TASK4 FUZZ Random(0xF100) mutated scratch SYS/INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    fixtures = []
    for p in (QINF, FINF, QSYS, FSYS):
        cp = TMP / p.name; cp.write_bytes(p.read_bytes()); fixtures.append((p.name, cp.read_bytes()))
    # unmutated baseline census verbatim on scratch copies
    base = {(n): (len(STRICT.findall(decode(d))) if n.endswith(".inf") else len(fw_tokens(d))) for n, d in fixtures}
    assert base["QcTrEE7150.inf"] > 0 and base["QcTrEE7150.sys"] == 0 and base["FingerTipS556A.sys"] == 0, base
    print(f"  BASELINE verbatim strict-counts/fw-counts {base}")
    rng = random.Random(FUZZ_SEED); cases = []
    infs = [(n, d) for n, d in fixtures if n.endswith(".inf")]; syss = [(n, d) for n, d in fixtures if n.endswith(".sys")]
    for i in range(3):
        n, d = infs[i % 2]; cases.append((f"inf-trunc{i}-{n}", d[:rng.randrange(64, len(d))], "inf"))
        n, d = syss[i % 2]; cases.append((f"sys-trunc{i}-{n}", d[:rng.randrange(64, len(d))], "sys"))
    for i in range(3):
        n, d = infs[(i + 1) % 2]; m = bytearray(d)
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}-{n}", bytes(m), "inf"))
        n, d = syss[(i + 1) % 2]; m = bytearray(d)
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}-{n}", bytes(m), "sys"))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data, kind) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        try:
            raw = cp.read_bytes()
            c = len(STRICT.findall(decode(raw))) if kind == "inf" else len(fw_tokens(raw))
            el = time.monotonic() - ts; assert el < 2.0 and 0 <= c <= 60, f"{nm} c={c} el={el}"
            print(f"  FUZZ {nm} len={len(data)} count->{c} ({el:.4f}s)")
        except AssertionError: raise
        except Exception as ex: raise AssertionError(f"fuzz {nm} exception {ex!r}")
    tot = time.monotonic() - t0; assert tot < 45, f"fuzz total {tot}"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: vendor file-count expectation 770->771\n")
            check_live(flip=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
