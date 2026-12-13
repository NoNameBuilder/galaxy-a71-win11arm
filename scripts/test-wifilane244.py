#!/usr/bin/env python3
"""WIFILANE244 harness: consolidation index lanes240-243 (artifacts re-proof).

Basis: scripts/test-wifilane243.py imported (lane243); baseline via lane243
baseline_cheap verbatim (compact chain, same asserts). For each lane 240..243
assert on disk: script exists; normal log verdict token + PASS; seed log FAIL;
tmp scratch absent. Plus INF after-shas (lane196/198 literals) unchanged.
Index only, no new claims. Scratch ONLY tmp/phase-wifilane244/.
Fuzz Random(0xC244); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane244"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane243 = _load("test_wifilane243", "test-wifilane243.py")
lane10 = lane243.lane10
mut_region, classifier_sanity = lane243.mut_region, lane243.classifier_sanity
VERDICT = "WIFILANE244-INDEX244-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC244, 12, 2.0, 45.0
TOKENS = {
 240: "WIFILANE240-MUINV240-DEM12-FUZZ12-0VIOL",
 241: "WIFILANE241-SISTER241-DEM12-FUZZ12-0VIOL",
 242: "WIFILANE242-MEMMAP242-DEM12-FUZZ12-0VIOL",
 243: "WIFILANE243-FDF243-DEM12-FUZZ12-0VIOL",
}
QW_INF_SHA = "3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc"
QS_INF_SHA = "b3e74b96f0c8f683315df87a03715386d4a56ffe86033315eb10a499cfffe68a"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def index_pass():
    qw_inf = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
    qs_inf = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    assert sha(qw_inf) == QW_INF_SHA, "qcwlan.inf after-sha unchanged"
    assert sha(qs_inf) == QS_INF_SHA, "qcsubsys.inf after-sha unchanged"
    for n, tok in TOKENS.items():
        assert (ROOT / f"scripts/test-wifilane{n}.py").exists(), f"lane{n} script present"
        nlog = (ROOT / f"logs/phase-wifilane{n}-normal.log").read_text()
        assert tok in nlog and "\nPASS\n" in nlog, f"lane{n} normal log verdict+PASS"
        slog = (ROOT / f"logs/phase-wifilane{n}-seed.log").read_text()
        assert "FAIL:" in slog, f"lane{n} seed log FAIL"
        assert not (ROOT / f"tmp/phase-wifilane{n}").exists(), f"lane{n} scratch absent"
        print(f"INDEX244 lane{n} script+normalPASS+seedFAIL+scratchABSENT {tok} MATCH")
    print("INDEX244-VERDICT plainly: lanes240-243 artifacts complete; INF shas unchanged; index introduces no new claims")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(TOKENS.values()) + "\n").encode()
    assert orig0.decode().count("WIFILANE240") == 1, "fixture baseline token x1"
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
    print(f"FUZZ-DONE seed=0xC244 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            lane243.baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = lane243.baseline_cheap(expect_count=12)
        index_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane244)"
        print(f"live OK: {VERDICT}; lanes240-243 index re-proven (4/4 artifacts), INF shas unchanged; "
              f"fuzz12 seed0xC244 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
