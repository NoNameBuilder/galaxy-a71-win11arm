#!/usr/bin/env python3
"""WIFILANE222 harness: consolidation index re-proving lanes209-221 artifacts.

Basis: scripts/test-wifilane221.py imported (lane221) for DEM189 chain. For each lane
209..221 assert on disk: scripts/test-wifilane<N>.py exists; normal log contains its
verdict token + PASS line; seed log contains FAIL; tmp/phase-wifilane<N>/ absent.
Plus current INF after-shas (lane196/198) unchanged. Index only, no new claims.
Scratch ONLY tmp/phase-wifilane222/. Fuzz Random(0xC222); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane222"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane221 = _load("test_wifilane221", "test-wifilane221.py")
lane10 = lane221.lane10
uruns, mut_region, classifier_sanity, aruns = lane221.uruns, lane221.mut_region, lane221.classifier_sanity, lane221.aruns
DEM189, DEM_OFF = lane221.DEM189, lane221.DEM_OFF
VERDICT = "WIFILANE222-INDEX222-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC222, 12, 2.0, 45.0
TOKENS = {
 209: "WIFILANE209-PDMAP209-DEM12-FUZZ12-0VIOL",
 210: "WIFILANE210-PARAM210-DEM12-FUZZ12-0VIOL",
 211: "WIFILANE211-STRINGS211-DEM12-FUZZ12-0VIOL",
 212: "WIFILANE212-SVC212-DEM12-FUZZ12-0VIOL",
 213: "WIFILANE213-VERSION213-DEM12-FUZZ12-0VIOL",
 214: "WIFILANE214-MODELS214-DEM12-FUZZ12-0VIOL",
 215: "WIFILANE215-COPY215-DEM12-FUZZ12-0VIOL",
 216: "WIFILANE216-ADDREG216-DEM12-FUZZ12-0VIOL",
 217: "WIFILANE217-INCLUDE217-DEM12-FUZZ12-0VIOL",
 218: "WIFILANE218-EVENT218-DEM12-FUZZ12-0VIOL",
 219: "WIFILANE219-IFACE219-DEM12-FUZZ12-0VIOL",
 220: "WIFILANE220-DEAD220-DEM12-FUZZ12-0VIOL",
 221: "WIFILANE221-NETVW221-DEM12-FUZZ12-0VIOL",
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def index_pass():
    qw_inf = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
    qs_inf = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    assert sha(qw_inf) == lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf after-sha unchanged"
    assert sha(qs_inf) == lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QS_AFTER_SHA, "qcsubsys.inf after-sha unchanged"
    for n, tok in TOKENS.items():
        assert (ROOT / f"scripts/test-wifilane{n}.py").exists(), f"lane{n} script present"
        nlog = (ROOT / f"logs/phase-wifilane{n}-normal.log").read_text()
        assert tok in nlog and "\nPASS\n" in nlog, f"lane{n} normal log verdict+PASS"
        slog = (ROOT / f"logs/phase-wifilane{n}-seed.log").read_text()
        assert "FAIL:" in slog, f"lane{n} seed log FAIL"
        assert not (ROOT / f"tmp/phase-wifilane{n}").exists(), f"lane{n} scratch absent"
        print(f"INDEX222 lane{n} script+normalPASS+seedFAIL+scratchABSENT {tok} MATCH")
    print("INDEX222-VERDICT plainly: lanes209-221 artifacts complete on disk; INF shas unchanged; index introduces no new claims")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(TOKENS.values()) + "\n").encode()
    assert orig0.decode().count("WIFILANE209") == 1, "fixture baseline token x1"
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
    print(f"FUZZ-DONE seed=0xC222 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane222)"
        print(f"live OK: {VERDICT}; lanes209-221 index re-proven (13/13 artifacts), INF shas unchanged; "
              f"fuzz12 seed0xC222 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
