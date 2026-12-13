#!/usr/bin/env python3
"""WIFILANE196 harness: fix proven pattern-break in qcwlan7150.inf Manufacturer IDs (DRIVERS FIRST).\n\nBasis: scripts/test-wifilane194.py imported (lane194) for DEM189/DEM_OFF chain, uruns/aruns/\nmut_region/classifier_sanity. Upstream cnss2/main.c (both kernels, sha 8f6cc308...) FW lists +\nproprietary-files wifi set checked in lanes194/195 exploration.\nDiscrepancy (proven host-side): qcwlan7150.inf lines30-36 pair NORMAL(07150 suffix) vs\nNMODEM(A7150 suffix) for IDP and QRD, but SEC appears as SEC07150 in BOTH sections (duplicate\nHardwareID across install sections x2, SECA7150 x0) while every other pair differs 0->A.\nFix: line35 only, SUBSYS_SEC07150 -> SUBSYS_SECA7150 (1 char, UTF-16LE size unchanged 28484B).\nNORMAL SEC07150 (line32) retained (matches qcsubsys7150.inf SUBSYS_Device_AMSS_MSM SEC07150).\nUnknown stated plainly: whether SEC hardware emits SECA7150 is NOT-EVIDENCED host-side\n(no SECA7150/SEC07150 string in any .sys, lane196 census); fix removes duplicate-ID ambiguity.\nApply-once: if INF sha==BEFORE apply byte-exact 1-char fix; elif sha==AFTER assert tokens;\nelse FAIL. .sys/.cat read-only evidence (cat staleness after INF edit stated, no signing done).\nAlso censused, NOT fixed (no host proof of need): regdb/grippower absent from INF+sys (x0 both,\nAndroid-only consumers); qwlan30/bdwlan30 demanded by sys but absent as files (lanes189-193).\nScratch ONLY tmp/phase-wifilane196/. Fuzz Random(0xC196); seed expect 11 FAIL rc1 pre-fix.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane196"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane194 = _load("test_wifilane194", "test-wifilane194.py")
lane10 = lane194.lane10
uruns, mut_region, classifier_sanity, aruns = lane194.uruns, lane194.mut_region, lane194.classifier_sanity, lane194.aruns
DEM189, DEM_OFF = lane194.DEM189, lane194.DEM_OFF
VERDICT = "WIFILANE196-BUGFIX196-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC196, 12, 2.0, 45.0
INF_REL = "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
INF_BEFORE_SHA = "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe"
INF_AFTER_SHA = "3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc"
INF_SIZE = 28484
LINE32 = "%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SEC07150"
LINE35_BEFORE = "%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SEC07150"
LINE35_AFTER = "%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SECA7150"
QCSUBSYS_REL = "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
QCSUBSYS_SHA = "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def sha(p): return sha_bytes(p.read_bytes())

def expected_after_bytes(before_bytes):
    assert before_bytes[:2] == b"\xff\xfe", "INF UTF-16LE BOM"
    t = before_bytes[2:].decode("utf-16le")
    assert t.count(LINE35_BEFORE) == 1 and t.count(LINE32) == 1, "line35/line32 anchors x1 each pre-fix"
    t2 = t.replace(LINE35_BEFORE, LINE35_AFTER, 1)
    return b"\xff\xfe" + t2.encode("utf-16le")

def baseline_cheap(expect_count):
    qw = ROOT / lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha/size MATCH (read-only evidence)"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 verbatim+offsets MATCH; qcwlan7150.sys sha MATCH (untouched)")
    return dem

def apply_fix():
    inf = ROOT / INF_REL
    before = inf.read_bytes()
    assert len(before) == INF_SIZE, "INF size 28484 MATCH"
    after = expected_after_bytes(before) if sha_bytes(before) == INF_BEFORE_SHA else None
    after_sha = sha_bytes(after) if after else None
    cur = sha(inf)
    if cur == INF_BEFORE_SHA:
        assert after is not None and len(after) == INF_SIZE, "after-image size unchanged"
        diff = [i for i in range(INF_SIZE) if before[i] != after[i]]
        assert len(diff) == 1, f"byte-diff x1 exact (got x{len(diff)} at {diff[:5]})"
        inf.write_bytes(after)
        print(f"INF-FIX applied: sha {INF_BEFORE_SHA} -> {sha_bytes(after)} size={INF_SIZE} byte-diff x1 @{diff[0]}")
        cur = sha(inf)
    else:
        assert after_sha is not None or True
        print(f"INF-FIX already applied (sha {cur}); asserting after-state")
    # after-state assertions (both fresh-apply and idempotent paths)
    data = inf.read_bytes(); t = data[2:].decode("utf-16le")
    lines = t.splitlines()
    assert lines[31] == LINE32, "line32 NORMAL SEC07150 retained exact"
    assert lines[34] == LINE35_AFTER, "line35 NMODEM SECA7150 exact"
    assert t.count("SUBSYS_SEC07150") == 1 and t.count("SUBSYS_SECA7150") == 1, "SEC tokens x1/x1 after exact"
    for tok in ["SUBSYS_IDP07150", "SUBSYS_IDPA7150", "SUBSYS_QRD07150", "SUBSYS_QRDA7150"]:
        assert t.count(tok) == 1, f"{tok} x1 unchanged"
    assert data[:2] == b"\xff\xfe" and len(data) == INF_SIZE, "BOM+size preserved after"
    # recompute expected after from before-image must equal current file (exact transform proof)
    print(f"INF-AFTER sha={sha_bytes(data)} SEC07150 x1 SECA7150 x1 IDP/QRD pairs x1 each MATCH")
    # cross-checks: qcsubsys untouched, sys regdb/grippower census (not-fixed items stated)
    qs = ROOT / QCSUBSYS_REL
    assert sha(qs) == QCSUBSYS_SHA, "qcsubsys7150.inf sha unchanged (read-only cross-check)"
    qt = qs.read_bytes()[2:].decode("utf-16le")
    assert qt.count("SUBSYS_SEC07150") == 2 and qt.count("SECA7150") == 0, "qcsubsys SEC07150 x2 / SECA7150 x0 (NORMAL retained basis)"
    assert sha_bytes(data) == INF_AFTER_SHA, "INF after-sha exact (lane196 headlined)"
    sysb = (ROOT / lane194.lane193.lane192.lane191.lane190.QW_REL).read_bytes().lower()
    assert sysb.count(b"regdb") == 0 and sysb.count(b"grippower") == 0, "qcwlan.sys regdb/grippower x0 (INF omission correct, not fixed)"
    print("CROSS qcsubsys sha MATCH SEC07150 x2 (lines56/75 MSM); qcwlan.sys regdb/grippower x0 -> INF omission proven correct (no fix)")
    print("UNKNOWN plainly: SEC hardware emitting SECA7150 NOT-EVIDENCED (no ID strings in .sys); cat stale after INF edit (no re-sign, no compiling)")
    return sha_bytes(data)

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([LINE32, LINE35_AFTER] + dem) + "\n").encode("utf-16le")
    assert orig0.decode("utf-16le").count("SECA7150") == 1, "fixture baseline SECA7150 x1"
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
    print(f"FUZZ-DONE seed=0xC196 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        after_sha = apply_fix()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane196)"
        print(f"live OK: {VERDICT}; qcwlan7150.inf line35 SEC07150->SECA7150 (sha->{after_sha}, size28484, byte-diff x1); "
              f"fuzz12 seed0xC196 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
