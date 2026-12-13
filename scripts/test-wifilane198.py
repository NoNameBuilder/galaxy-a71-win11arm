#!/usr/bin/env python3
"""WIFILANE198 harness: qcsubsys7150.inf NM SECA7150 consistency fix (mirrors lane196).\n\nBasis: scripts/test-wifilane197.py imported (lane197); lane196 fix qcwlan7150.inf line35\nSEC07150->SECA7150 (after sha 3cda3eaa... asserted unchanged here).\nDiscrepancy: qcsubsys7150.inf BOTH Manufacturer sections (NTARM64.10.0...16299 lines55-59,\n...18912 lines74-78) pair IDP/QRD 07150<->A7150 but NM blocks lack SECA7150 (x0), while\nNORMAL blocks carry SEC07150 x1 each. Fix: insert SECA7150 NM line between IDPA7150 and\nQRDA7150 in both blocks (order mirrors NORMAL IDP/SEC/QRD), UTF-16LE BOM preserved.\nUnknown stated: SEC hardware emitting SECA7150 NOT-EVIDENCED (lane196); dead-entry harmless\nif never emitted; qcsubsys .cat stale after edit (no re-sign, no compiling). WLAN sections\n(WLAN_Hashmapping line466 etc.) untouched, asserted verbatim.\nApply-once by sha. Scratch ONLY tmp/phase-wifilane198/. Fuzz Random(0xC198); seed 11 FAIL rc1.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane198"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane197 = _load("test_wifilane197", "test-wifilane197.py")
lane196 = lane197.lane196
lane10 = lane197.lane10
uruns, mut_region, classifier_sanity, aruns = lane197.uruns, lane197.mut_region, lane197.classifier_sanity, lane197.aruns
DEM189, DEM_OFF = lane197.DEM189, lane197.DEM_OFF
VERDICT = "WIFILANE198-BUGFIX198-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC198, 12, 2.0, 45.0
QS_REL = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
QS_BEFORE_SHA = "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"
QS_AFTER_SHA = "b3e74b96f0c8f683315df87a03715386d4a56ffe86033315eb10a499cfffe68a"
QS_SIZE = 41340
QS_AFTER_SIZE = 41698
QW_INF_REL = "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
QW_INF_AFTER_SHA = "3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc"
IDPA1 = "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_IDPA7150"
SECA1 = "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SECA7150"
IDPA2 = "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\\VEN_QCOM&DEV_141E&SUBSYS_IDPA7150"
SECA2 = "%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SECA7150"
WLAN_HASHMAP_LINE = "HKR, WlanPathMapping, Remote, %REG_SZ%, \\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha(p): return sha_bytes(p.read_bytes())

def expected_after(before_bytes):
    assert before_bytes[:2] == b"\xff\xfe", "qcsubsys INF BOM"
    t = before_bytes[2:].decode("utf-16le")
    assert t.count(IDPA1) == 1 and t.count(IDPA2) == 1 and t.count("SECA7150") == 0, "NM anchors x1/x1, SECA7150 x0 pre-fix"
    t2 = t.replace(IDPA1 + "\n", IDPA1 + "\n" + SECA1 + "\n", 1).replace(IDPA2 + "\n", IDPA2 + "\n" + SECA2 + "\n", 1)
    return b"\xff\xfe" + t2.encode("utf-16le")

def baseline_cheap(expect_count):
    qw = ROOT / lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    assert sha(ROOT / QW_INF_REL) == QW_INF_AFTER_SHA, "qcwlan7150.inf lane196 after-sha unchanged"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH; qcwlan.inf lane196 after-sha MATCH")
    return dem

def apply_fix():
    inf = ROOT / QS_REL; before = inf.read_bytes()
    cur = sha(inf)
    assert (cur == QS_BEFORE_SHA and len(before) == QS_SIZE) or (cur == QS_AFTER_SHA and len(before) == QS_AFTER_SIZE), "qcsubsys INF sha/size MATCH (before or after state)"
    if cur == QS_BEFORE_SHA:
        after = expected_after(before)
        inf.write_bytes(after)
        print(f"QS-FIX applied x2 inserts: sha {QS_BEFORE_SHA} -> {sha_bytes(after)} size {QS_SIZE}->{len(after)}")
        cur = sha(inf)
    else:
        print(f"QS-FIX already applied (sha {cur}); asserting after-state")
    data = inf.read_bytes(); t = data[2:].decode("utf-16le"); lines = t.splitlines()
    assert t.count("SECA7150") == 2, "SECA7150 x2 after (both manufacturer sections)"
    assert t.count("SUBSYS_SEC07150") == 2, "SEC07150 x2 retained (NORMAL blocks)"
    assert SECA1 in lines and SECA2 in lines, "inserted lines verbatim (block spacing differs)"
    i1 = lines.index(IDPA1); assert lines[i1+1] == SECA1, "block1 SECA7150 immediately after IDPA7150"
    i2 = lines.index(IDPA2); assert lines[i2+1] == SECA2, "block2 SECA7150 immediately after IDPA7150"
    assert WLAN_HASHMAP_LINE in t, "WLAN_Hashmapping Remote wlanmdsp line verbatim untouched"
    assert sha_bytes(data) == QS_AFTER_SHA and len(data) == QS_AFTER_SIZE, "qcsubsys after-sha/size exact (lane198 headlined)"
    print(f"QS-AFTER sha={sha_bytes(data)} SECA7150 x2 SEC07150 x2 WLAN_Hashmapping MATCH; size={len(data)}")
    print("UNKNOWN plainly: SECA7150 emission NOT-EVIDENCED; qcsubsys cat stale (no re-sign, no compiling)")
    return sha_bytes(data), len(data)

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([IDPA1, SECA1, IDPA2, SECA2] + dem) + "\n").encode("utf-16le")
    assert orig0.decode("utf-16le").count("SECA7150") == 2, "fixture baseline SECA7150 x2"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE seed=0xC198 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        after_sha, after_size = apply_fix()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane198)"
        print(f"live OK: {VERDICT}; qcsubsys7150.inf SECA7150 x2 inserts (sha->{after_sha}, size->{after_size}); "
              f"fuzz12 seed0xC198 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
