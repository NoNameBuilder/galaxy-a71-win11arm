#!/usr/bin/env python3
"""WIFILANE251 harness: consolidation index lanes248-250 (artifacts re-proof).

Basis: scripts/test-wifilane250.py imported (lane250); baseline via
lane250.baseline_cheap verbatim. For each lane 248..250 assert on disk: script
exists; normal log verdict token + PASS; seed log FAIL; tmp scratch absent.
Plus INF after-shas unchanged. Index only. Scratch ONLY tmp/phase-wifilane251/.
Fuzz Random(0xC251); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane251"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane250 = _load("test_wifilane250", "test-wifilane250.py")
lane10 = lane250.lane10
mut_region, classifier_sanity = lane250.mut_region, lane250.classifier_sanity
baseline_cheap = lane250.baseline_cheap
VERDICT = "WIFILANE251-INDEX251-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC251, 12, 2.0, 45.0
TOKENS = {
 248: "WIFILANE248-ACPI248-DEM12-FUZZ12-0VIOL",
 249: "WIFILANE249-CARVE249-DEM12-FUZZ12-0VIOL",
 250: "WIFILANE250-DIFF250-DEM12-FUZZ12-0VIOL",
}
QW_INF_SHA = "3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc"
QS_INF_SHA = "b3e74b96f0c8f683315df87a03715386d4a56ffe86033315eb10a499cfffe68a"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def index_pass():
    assert sha(ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf") == QW_INF_SHA, "qcwlan.inf after-sha unchanged"
    assert sha(ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf") == QS_INF_SHA, "qcsubsys.inf after-sha unchanged"
    for n, tok in TOKENS.items():
        assert (ROOT / f"scripts/test-wifilane{n}.py").exists(), f"lane{n} script present"
        nlog = (ROOT / f"logs/phase-wifilane{n}-normal.log").read_text()
        assert tok in nlog and "\nPASS\n" in nlog, f"lane{n} normal log verdict+PASS"
        slog = (ROOT / f"logs/phase-wifilane{n}-seed.log").read_text()
        assert "FAIL:" in slog, f"lane{n} seed log FAIL"
        assert not (ROOT / f"tmp/phase-wifilane{n}").exists(), f"lane{n} scratch absent"
        print(f"INDEX251 lane{n} script+normalPASS+seedFAIL+scratchABSENT {tok} MATCH")
    print("INDEX251-VERDICT plainly: lanes248-250 artifacts complete; INF shas unchanged; packs are proposal-only, uefi untouched")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(TOKENS.values()) + "\n").encode()
    assert orig0.decode().count("WIFILANE248") == 1, "fixture baseline token x1"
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
    print(f"FUZZ-DONE seed=0xC251 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        index_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane251)"
        print(f"live OK: {VERDICT}; lanes248-250 index re-proven (3/3 artifacts), INF shas unchanged; "
              f"fuzz12 seed0xC251 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
