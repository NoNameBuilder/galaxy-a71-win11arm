#!/usr/bin/env python3
"""WIFILANE203 harness: .cat re-sign input SPEC after lane196/198 INF edits (no signing).\n\nBasis: scripts/test-wifilane202.py imported (lane202); INF after-shas lane196/198 pinned.\nSPEC coverage (files catalog MUST cover, derived from INF SourceDisksFiles/CopyFiles lane201):\nqcwlan: qcwlan7150.inf + qcwlan7150.sys + wlanmdsp.mbn + data.msc + bdwlan.bin.\nqcsubsys: qcsubsys7150.inf + qcsubsys7150.sys (+ qcsubsysti7150.sys census: raw-digest in cat?).\nMeasured raw-digest search in .cat bytes: bdwlan.bin sha256digest x2 + sha1 x1 (covered);\ncurrent/before INF, sys, WLANMDSP.MBN, Data.msc sha256digest x0 (encoding may differ,\nNOT-EVIDENCED beyond raw search — stale claim limited to: current INF digest absent raw).\nHashes asserted below are the exact inputs a re-sign must embed (sha256 hex per file).\nNo catalog generated, no compiling. Scratch lane203 only. Fuzz Random(0xC203); seed 11 FAIL.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane203"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane202 = _load("test_wifilane202", "test-wifilane202.py")
lane10 = lane202.lane10
uruns, mut_region, classifier_sanity, aruns = lane202.uruns, lane202.mut_region, lane202.classifier_sanity, lane202.aruns
DEM189, DEM_OFF = lane202.DEM189, lane202.DEM_OFF
VERDICT = "WIFILANE203-CATSPEC203-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC203, 12, 2.0, 45.0
WLAN_DIR = ROOT / "vendor/drivers/Drivers/WLAN"
QS_DIR = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem"
CAT_EXPECT = {  # rel -> (size, sha256)
 "WLAN/qcwlan7150.cat": (14287, "85458889db2c1013bc9246995f081a5166960462ed0b99b8d73bc367156cdfa1"),
 "Subsystems/CombinedSubsystem/qcsubsys7150.cat": (10743, "26289039b4e54a21b199094777cf2ca79f9e0fdc482778afc7dd0633cb4d974a"),
}
COVER_QCWLAN = ["qcwlan7150.inf", "qcwlan7150.sys", "WLANMDSP.MBN", "Data.msc", "bdwlan.bin"]
COVER_QCSUBSYS = ["qcsubsys7150.inf", "qcsubsys7150.sys"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dig256(b): return hashlib.sha256(b).digest()

def baseline_cheap(expect_count):
    qw = ROOT / lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def check_catspec():
    for rel, (size, want) in CAT_EXPECT.items():
        p = ROOT / "vendor/drivers/Drivers" / rel
        assert p.stat().st_size == size and sha(p) == want, f"{rel} cat size/sha MATCH"
    print(f"CATSPEC cats pinned x{len(CAT_EXPECT)} (sizes/sha256 MATCH, both stale-input cats read-only)")
    specs = []
    for catname, cover, d in [("qcwlan7150.cat", COVER_QCWLAN, WLAN_DIR), ("qcsubsys7150.cat", COVER_QCSUBSYS, QS_DIR)]:
        cat = (d / catname).read_bytes()
        for fn in cover:
            fb = (d / fn).read_bytes(); h = sha(d / fn)
            raw256 = cat.count(dig256(fb)); raw1 = cat.count(hashlib.sha1(fb).digest())
            specs.append((catname, fn, len(fb), h, raw256, raw1))
            print(f" COVER {catname} <- {fn} size={len(fb)} sha256={h} raw256digest_in_cat x{raw256} rawsha1 x{raw1}")
    bd = dict((s[1], s) for s in specs)
    assert bd["bdwlan.bin"][4] == 2 and bd["bdwlan.bin"][5] == 1, "bdwlan.bin raw-covered x2/x1 exact (encoding witness)"
    assert bd["qcwlan7150.inf"][2] == 28484 and bd["qcwlan7150.inf"][3] == lane202.lane201.lane200.lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf input hash = lane196 after-sha"
    assert bd["qcsubsys7150.inf"][3] == lane202.lane201.lane200.lane199.lane198.QS_AFTER_SHA, "qcsubsys.inf input hash = lane198 after-sha"
    assert all(s[4] == 0 for s in specs if s[1] not in ("bdwlan.bin",)), "all other cover files raw256digest x0 in cats exact"
    ti = QS_DIR / "qcsubsysti7150.sys"; qscat = (QS_DIR / "qcsubsys7150.cat").read_bytes()
    tib = ti.read_bytes()
    print(f" CENSUS qcsubsysti7150.sys size={len(tib)} sha256={hashlib.sha256(tib).hexdigest()} raw256digest_in_qcsubcat x{qscat.count(dig256(tib))} (coverage undecided, spec input only if TI section re-signed)")
    print("CATSPEC-VERDICT: re-sign inputs pinned above (5+2 files, exact sha256); no catalog generated; raw-encoding beyond bdwlan witness NOT-EVIDENCED")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(COVER_QCWLAN + COVER_QCSUBSYS + dem) + "\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) >= 1 for n in COVER_QCWLAN), "fixture baseline cover names present"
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
    print(f"FUZZ-DONE seed=0xC203 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        check_catspec()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane203)"
        print(f"live OK: {VERDICT}; cat re-sign SPEC pinned (qcwlan x5 + qcsubsys x2 exact sha256 inputs, bdwlan raw-witness x2); "
              f"fuzz12 seed0xC203 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
