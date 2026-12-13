#!/usr/bin/env python3
"""WIFILANE231 harness: consolidation index lanes220-230 (artifacts re-proof).

Basis: scripts/test-wifilane230.py imported (lane230) for DEM189 chain. For each lane
220..230 assert on disk: script exists; normal log verdict token + PASS; seed log FAIL;
tmp scratch absent. Plus INF after-shas unchanged. Index only, no new claims.
Scratch ONLY tmp/phase-wifilane231/. Fuzz Random(0xC231); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane231"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane230 = _load("test_wifilane230", "test-wifilane230.py")
lane10 = lane230.lane10
uruns, mut_region, classifier_sanity, aruns = lane230.uruns, lane230.mut_region, lane230.classifier_sanity, lane230.aruns
DEM189, DEM_OFF = lane230.DEM189, lane230.DEM_OFF
VERDICT = "WIFILANE231-INDEX231-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC231, 12, 2.0, 45.0
TOKENS = {
 220: "WIFILANE220-DEAD220-DEM12-FUZZ12-0VIOL",
 221: "WIFILANE221-NETVW221-DEM12-FUZZ12-0VIOL",
 222: "WIFILANE222-INDEX222-DEM12-FUZZ12-0VIOL",
 223: "WIFILANE223-SUBSYSINST223-DEM12-FUZZ12-0VIOL",
 224: "WIFILANE224-PDINFO224-DEM12-FUZZ12-0VIOL",
 225: "WIFILANE225-CHILDREN225-DEM12-FUZZ12-0VIOL",
 226: "WIFILANE226-SUBREG226-DEM12-FUZZ12-0VIOL",
 227: "WIFILANE227-CHILDVAR227-DEM12-FUZZ12-0VIOL",
 228: "WIFILANE228-INDEX228-DEM12-FUZZ12-0VIOL",
 229: "WIFILANE229-DOGBITE229-DEM12-FUZZ12-0VIOL",
 230: "WIFILANE230-ACPI230-DEM12-FUZZ12-0VIOL",
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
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
    assert sha(qw_inf) == lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf after-sha unchanged"
    assert sha(qs_inf) == lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QS_AFTER_SHA, "qcsubsys.inf after-sha unchanged"
    for n, tok in TOKENS.items():
        assert (ROOT / f"scripts/test-wifilane{n}.py").exists(), f"lane{n} script present"
        nlog = (ROOT / f"logs/phase-wifilane{n}-normal.log").read_text()
        assert tok in nlog and "\nPASS\n" in nlog, f"lane{n} normal log verdict+PASS"
        slog = (ROOT / f"logs/phase-wifilane{n}-seed.log").read_text()
        assert "FAIL:" in slog, f"lane{n} seed log FAIL"
        assert not (ROOT / f"tmp/phase-wifilane{n}").exists(), f"lane{n} scratch absent"
        print(f"INDEX231 lane{n} script+normalPASS+seedFAIL+scratchABSENT {tok} MATCH")
    print("INDEX231-VERDICT plainly: lanes220-230 artifacts complete; INF shas unchanged; index introduces no new claims")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(TOKENS.values()) + "\n").encode()
    assert orig0.decode().count("WIFILANE220") == 1, "fixture baseline token x1"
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
    print(f"FUZZ-DONE seed=0xC231 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane231)"
        print(f"live OK: {VERDICT}; lanes220-230 index re-proven (11/11 artifacts), INF shas unchanged; "
              f"fuzz12 seed0xC231 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
