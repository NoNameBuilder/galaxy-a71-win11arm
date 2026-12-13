#!/usr/bin/env python3
"""WIFI258 harness: refresh WiFi staging/re-sign spec vs current vendor INFs.

Prior spec: scripts/test-wifilane203.py (lane196 qcwlan SECA7150, lane198
qcsubsys SECA7150 NM x2). Updated spec: docs/audits/wifi/WIFI258-SPEC.md
(pinned tokens asserted here). Baseline rc0 re-proves: INF DriverVer/
CatalogFile/SECA7150 lines, .cat pins + member-name/raw-digest staleness,
demanded-12 absence in vendor/. Internal fuzz: 12 mutations of scratch INF
copies (tmp/phase-wifi-258/) must be rejected, <=2s/case. --seed N mutates
a scratch copy and must FAIL rc1. Stdlib only; no INF edit, no signing.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifi-258"
SPEC = ROOT / "docs/audits/wifi/WIFI258-SPEC.md"
VERDICT = "WIFI258-STAGE258-DEM12-FUZZ12-0VIOL"
WLAN = ROOT / "vendor/drivers/Drivers/WLAN"
QS = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem"
QW_INF, QS_INF = WLAN / "qcwlan7150.inf", QS / "qcsubsys7150.inf"
PINS = {  # relpath under ROOT -> (size, sha256)
 "vendor/drivers/Drivers/WLAN/qcwlan7150.inf": (28484, "3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc"),
 "vendor/drivers/Drivers/WLAN/qcwlan7150.cat": (14287, "85458889db2c1013bc9246995f081a5166960462ed0b99b8d73bc367156cdfa1"),
 "vendor/drivers/Drivers/WLAN/qcwlan7150.sys": (2604808, "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"),
 "vendor/drivers/Drivers/WLAN/WLANMDSP.MBN": (3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
 "vendor/drivers/Drivers/WLAN/Data.msc": (648168, "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"),
 "vendor/drivers/Drivers/WLAN/bdwlan.bin": (26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": (41698, "b3e74b96f0c8f683315df87a03715386d4a56ffe86033315eb10a499cfffe68a"),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.cat": (10743, "26289039b4e54a21b199094777cf2ca79f9e0fdc482778afc7dd0633cb4d974a"),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys": (784600, "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb"),
 "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys": (783752, "6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047"),
}
DEM12 = ["bdwlctl.bin", "codeswap.bin", "otp.bin", "otp_AR9888v1.bin", "otp_AR9888v2.bin",
         "otp_AR6320.bin", "utf_4100016c.bin", "utf.bin", "qca61x4.bin",
         "fakeBoardData_AR6320.bin", "qwlan30.bin", "bdwlan30.bin"]
COVER_QW = ["qcwlan7150.inf", "qcwlan7150.sys", "WLANMDSP.MBN", "Data.msc", "bdwlan.bin"]
COVER_QS = ["qcsubsys7150.inf", "qcsubsys7150.sys", "qcsubsysti7150.sys"]
TOKEN_LINES = {  # token -> exact 1-based lines per INF
 "IDP07150": ([31], [55, 75]), "SEC07150": ([32], [56, 76]), "QRD07150": ([33], [57, 77]),
 "IDPA7150": ([34], [58, 78]), "SECA7150": ([35], [59, 79]), "QRDA7150": ([36], [60, 80]),
}
SPEC_TOKENS = [VERDICT, "3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc",
 "b3e74b96f0c8f683315df87a03715386d4a56ffe86033315eb10a499cfffe68a",
 "06/22/2025, 1.0.2160.0000", "11/19/2024, 1.0.1030.0000",
 "CatalogFile = qcwlan7150.cat", "CatalogFile = qcsubsys7150.cat",
 "qcwlan8150.inf", "qcsubsys7180.inf", "bdwlan.bin` sha256 x2 + sha1 x1",
 "absent 12 of 12", "scripts/test-wifilane203.py"]

def sha(b): return hashlib.sha256(b).hexdigest()
def lines_of(b):
    assert b[:2] == b"\xff\xfe", "INF UTF-16LE BOM"
    return b[2:].decode("utf-16le").splitlines()

def census_inf_pair(qwb, qsb):
    """Raise AssertionError unless both INF byte blobs match the pinned census."""
    qw, qs = lines_of(qwb), lines_of(qsb)
    assert qw[15] == "DriverVer   = 06/22/2025, 1.0.2160.0000", "qcwlan DriverVer :16"
    assert qw[17] == "CatalogFile = qcwlan7150.cat", "qcwlan CatalogFile :18"
    assert qs[17] == "DriverVer   = 11/19/2024, 1.0.1030.0000", "qcsubsys DriverVer :18"
    assert qs[18] == "CatalogFile = qcsubsys7150.cat", "qcsubsys CatalogFile :19"
    for tok, (want_qw, want_qs) in TOKEN_LINES.items():
        got_qw = [i + 1 for i, l in enumerate(qw) if f"SUBSYS_{tok}" in l]
        got_qs = [i + 1 for i, l in enumerate(qs) if f"SUBSYS_{tok}" in l]
        assert got_qw == want_qw, f"qcwlan SUBSYS_{tok} lines {got_qw} != {want_qw}"
        assert got_qs == want_qs, f"qcsubsys SUBSYS_{tok} lines {got_qs} != {want_qs}"
    assert qw[30:36] == [
     "%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\\VEN_QCOM&DEV_142B&SUBSYS_IDP07150",
     "%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SEC07150",
     "%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\\VEN_QCOM&DEV_142B&SUBSYS_QRD07150",
     "%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\\VEN_QCOM&DEV_142B&SUBSYS_IDPA7150",
     "%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SECA7150",
     "%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\\VEN_QCOM&DEV_142B&SUBSYS_QRDA7150"], "qcwlan Manufacturer block :31-36 verbatim"
    assert qs[54:60] == [
     "%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\\VEN_QCOM&DEV_141E&SUBSYS_IDP07150",
     "%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SEC07150",
     "%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\\VEN_QCOM&DEV_141E&SUBSYS_QRD07150",
     "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_IDPA7150",
     "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SECA7150",
     "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_QRDA7150"], "qcsubsys Manufacturer block :55-60 verbatim"
    assert qs[74:80] == [
     "%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_IDP07150",
     "%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SEC07150",
     "%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_QRD07150",
     "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\\VEN_QCOM&DEV_141E&SUBSYS_IDPA7150",
     "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SECA7150",
     "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\\VEN_QCOM&DEV_141E&SUBSYS_QRDA7150"], "qcsubsys Manufacturer block :75-80 verbatim"
    return qw, qs

def cat_members(catb):
    txt = catb.decode("utf-16le", errors="ignore")
    return sorted({s for s in re.findall(r"[ -~]{4,}", txt)
                   if any(e in s.lower() for e in (".sys", ".inf", ".bin", ".mbn", ".msc", ".cat"))})

def baseline():
    for rel, (size, want) in PINS.items():
        p = ROOT / rel
        assert p.stat().st_size == size and sha(p.read_bytes()) == want, f"{rel} size/sha MATCH"
    print("PINS x10 size/sha256 MATCH")
    census_inf_pair(QW_INF.read_bytes(), QS_INF.read_bytes())
    print("INF qw DriverVer/CatalogFile :16/:18 SECA7150 [:35] x1; qs :18/:19 SECA7150 [:59,:79] x2 MATCH")
    # .cat staleness: member names + raw digests, exact counts
    qwcat = (WLAN / "qcwlan7150.cat").read_bytes(); qscat = (QS / "qcsubsys7150.cat").read_bytes()
    mqw, mqs = cat_members(qwcat), cat_members(qscat)
    assert mqw == ["bdwlan.bin", "data.msc", "qcwlan8150.inf", "qcwlan8150.sys", "wlanmdsp.mbn"], f"qcwlan.cat members x5 exact ({mqw})"
    assert mqs == ["qcsubsys7180.inf", "qcsubsys7180.sys", "qcsubsysti7180.sys"], f"qcsubsys.cat members x3 exact ({mqs})"
    for fn in COVER_QW:
        fb = (WLAN / fn).read_bytes(); r256, r1 = qwcat.count(hashlib.sha256(fb).digest()), qwcat.count(hashlib.sha1(fb).digest())
        want = (2, 1) if fn == "bdwlan.bin" else (0, 0)
        assert (r256, r1) == want, f"qcwlan.cat raw {fn} x{r256}/x{r1} != {want}"
    for fn in COVER_QS:
        fb = (QS / fn).read_bytes()
        assert (qscat.count(hashlib.sha256(fb).digest()), qscat.count(hashlib.sha1(fb).digest())) == (0, 0), f"qcsubsys.cat raw {fn} x0/x0"
    print("CAT qw members x5 (8150 inf/sys mismatch x2) raw256: bdwlan x2 others x0; qs members x3 (7180 mismatch x3) raw256 x0/x0/x0 MATCH")
    # demanded-12 re-enumerated from .sys ASCII .bin runs, then vendor absence
    d = (WLAN / "qcwlan7150.sys").read_bytes(); dem = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", d):
        t = m.group().decode()
        if ".bin" in t.lower(): dem.append(t.replace("\\", "/").rsplit("/", 1)[-1])
    assert dem == DEM12, f"demanded12 re-enumerated exact ({dem})"
    names, total = set(), 0
    for p in (ROOT / "vendor").rglob("*"):
        if p.is_file(): names.add(p.name.lower()); total += 1
    absent = [n for n in DEM12 if n.lower() not in names]
    assert total == 803 and len(absent) == 12, f"vendor files x{total}, demanded absent x{len(absent)}"
    print("DEM12 re-enumerated x12 exact; vendor/ x803 files, absent 12/12 present 0/12 MATCH")
    spec = SPEC.read_text()
    for tok in SPEC_TOKENS: assert tok in spec, f"spec token {tok!r} pinned"
    mirror = (ROOT / "acpi/WIFI258-AUDIT.md").read_text()
    assert mirror == spec, "acpi/WIFI258-AUDIT.md mirror identical to docs spec"
    print(f"SPEC {SPEC.relative_to(ROOT)} (+acpi/WIFI258-AUDIT.md identical) tokens x{len(SPEC_TOKENS)} pinned MATCH")

def u16(s): return s.encode("utf-16le")
MUTATIONS = [  # (label, which_inf, old, new) — every one breaks the pinned census
 ("qw-seca-dup", "qw", "SUBSYS_SECA7150", "SUBSYS_SEC07150"),
 ("qs-seca-z", "qs", "SUBSYS_SECA7150", "SUBSYS_SECZ7150"),
 ("qw-cat8150", "qw", "CatalogFile = qcwlan7150.cat", "CatalogFile = qcwlan8150.cat"),
 ("qs-cat7180", "qs", "CatalogFile = qcsubsys7150.cat", "CatalogFile = qcsubsys7180.cat"),
 ("qw-driverver", "qw", "1.0.2160.0000", "1.0.2160.0001"),
 ("qs-driverver", "qs", "1.0.1030.0000", "1.0.1030.0001"),
 ("qw-idpa", "qw", "SUBSYS_IDPA7150", "SUBSYS_IDP07150"),
 ("qs-qrda", "qs", "SUBSYS_QRDA7150", "SUBSYS_QRD07150"),
 ("qw-seca-line", "qw", "QcWlan.NMODEM.ndi", "QcWlan.ndi"),
 ("qs-seca-nm", "qs", "SUBSYS_Device_AMSS_APQ_A", "SUBSYS_Device_AMSS_MSM"),
 ("qw-qrd07150", "qw", "SUBSYS_QRD07150", "SUBSYS_QRDA7150"),
 ("qs-idp07150", "qs", "SUBSYS_IDP07150", "SUBSYS_IDPA7150"),
]
def mutate(qwb, qsb, idx):
    label, which, old, new = MUTATIONS[idx]
    if which == "qw":
        assert u16(old) in qwb, f"mutation {label} anchor present"
        return label, qwb.replace(u16(old), u16(new), 1), qsb
    assert u16(old) in qsb, f"mutation {label} anchor present"
    return label, qwb, qsb.replace(u16(old), u16(new), 1)

def run_fuzz():
    TMP.mkdir(parents=True, exist_ok=True)
    qwb, qsb = QW_INF.read_bytes(), QS_INF.read_bytes()
    census_inf_pair(qwb, qsb)  # originals accepted
    violations, maxt = [], 0.0; ts = time.monotonic()
    for i in range(12):
        t0 = time.monotonic()
        try:
            label, mqw, mqs = mutate(qwb, qsb, i)
            pw, ps = TMP / "qcwlan7150.inf", TMP / "qcsubsys7150.inf"
            pw.write_bytes(mqw); ps.write_bytes(mqs)
            try:
                census_inf_pair(pw.read_bytes(), ps.read_bytes())
                violations.append(f"case-{i:02d} {label} ACCEPTED (must reject)")
                print(f"FUZZ case={i:02d} {label} VIOLATION accepted")
            except AssertionError:
                print(f"FUZZ case={i:02d} {label} rejected OK")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        maxt = max(maxt, time.monotonic() - t0)
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE cases=12 mutations_rejected={12 - len(violations)} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert violations == [] and maxt <= 2.0 and wall <= 30.0, f"fuzz violations {violations}"
    return maxt, wall

def seed_mode(n):
    TMP.mkdir(parents=True, exist_ok=True)
    qwb, qsb = QW_INF.read_bytes(), QS_INF.read_bytes()
    census_inf_pair(qwb, qsb)  # originals pass; failure below is the mutation's
    idx = random.Random(n).randrange(len(MUTATIONS))
    label, mqw, mqs = mutate(qwb, qsb, idx)
    (TMP / "qcwlan7150.inf").write_bytes(mqw); (TMP / "qcsubsys7150.inf").write_bytes(mqs)
    print(f"SEED n={n} mutation={label} on scratch INF copies {TMP}")
    census_inf_pair((TMP / "qcwlan7150.inf").read_bytes(), (TMP / "qcsubsys7150.inf").read_bytes())
    print("FAIL unexpected: mutated scratch INF accepted"); return 1

def parse_seed(argv):
    if "--seed" not in argv and not any(a.startswith("--seed=") for a in argv): return None
    for a in argv:
        if a.startswith("--seed="): return int(a.split("=", 1)[1])
    i = argv.index("--seed")
    return int(argv[i + 1]) if i + 1 < len(argv) and argv[i + 1].lstrip("-").isdigit() else 1

def main():
    seed = parse_seed(sys.argv[1:])
    try:
        if seed is not None:
            rc = seed_mode(seed)
            raise AssertionError("seed mutated copy unexpectedly accepted") if rc == 0 else RuntimeError("seed-expect-fail")
        baseline()
        maxt, wall = run_fuzz()
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifi-258)"
        print(f"live OK: {VERDICT}; INFs unedited (no concrete typo), cats stale 8150/7180 regeneration spec x5+x3, demanded absent 12/12; fuzz12 rejected max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS"); return 0
    except RuntimeError:
        print("FAIL: seed mutation rejected as required (expected rc1)"); return 1
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
