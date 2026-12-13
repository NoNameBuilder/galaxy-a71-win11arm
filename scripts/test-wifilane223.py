#!/usr/bin/env python3
"""WIFILANE223 harness: qcsubsys SUBSYSINST params vs both .sys strings (no edit).

Basis: scripts/test-wifilane222.py imported (lane222) for DEM189 chain. Measured:
[SUBSYSINST] entries x8 lines453-460. Both qcsubsys7150.sys + qcsubsysti7150.sys:
exact-U x4 (FreeReservedMemory/CdspRestartEnabled/SpssRestartEnabled/
AMSSIgnoreWdogEnabled), CI-U x2 (ADSPRestartEnabled/AMSSRestartEnabled case-var),
raw-absent x2 (DogBiteRegDump/DebugSmp2pTimeout, A+U16 x0). No edit (lane210 method).
Scratch ONLY tmp/phase-wifilane223/. Fuzz Random(0xC223); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane223"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane222 = _load("test_wifilane222", "test-wifilane222.py")
lane10 = lane222.lane10
uruns, mut_region, classifier_sanity, aruns = lane222.uruns, lane222.mut_region, lane222.classifier_sanity, lane222.aruns
DEM189, DEM_OFF = lane222.DEM189, lane222.DEM_OFF
VERDICT = "WIFILANE223-SUBSYSINST223-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC223, 12, 2.0, 45.0
PARAMS = ["FreeReservedMemory", "DogBiteRegDump", "DebugSmp2pTimeout", "ADSPRestartEnabled",
          "AMSSRestartEnabled", "CdspRestartEnabled", "SpssRestartEnabled", "AMSSIgnoreWdogEnabled"]
EXACT_U = ["FreeReservedMemory", "CdspRestartEnabled", "SpssRestartEnabled", "AMSSIgnoreWdogEnabled"]
CI_U = ["ADSPRestartEnabled", "AMSSRestartEnabled"]
ABSENT = ["DogBiteRegDump", "DebugSmp2pTimeout"]
QS_DIR = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def subsysinst_pass():
    qs = QS_DIR / "qcsubsys7150.inf"
    assert sha(qs) == lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QS_AFTER_SHA, "qcsubsys.inf after-sha MATCH"
    lines = qs.read_bytes()[2:].decode("utf-16le").splitlines()
    assert lines[451] == "[SUBSYSINST]", "SUBSYSINST header line452 exact"
    vals = []
    for j in range(452, len(lines)):
        if lines[j].strip().startswith("["): break
        m = re.match(r'HKR,\s*([^,]+),\s*"?([^",]+)"?', lines[j])
        if m: vals.append(m.group(2).strip())
    assert vals == PARAMS, f"SUBSYSINST params x8 lines453-460 exact (got {vals})"
    for fn in ["qcsubsys7150.sys", "qcsubsysti7150.sys"]:
        d = (QS_DIR / fn).read_bytes()
        uni = {u.decode("utf-16le") for u in re.findall(rb"(?:[\x20-\x7e]\x00){3,40}", d)}
        unil = {x.lower() for x in uni}
        for n in EXACT_U: assert n in uni, f"{fn} {n} exact-U present"
        for n in CI_U: assert n not in uni and n.lower() in unil, f"{fn} {n} CI-U only (case-var)"
        low = d.lower(); lowu = d.decode("utf-16le", "ignore").lower()
        for n in ABSENT:
            assert low.count(n.lower().encode()) == 0 and lowu.count(n.lower()) == 0, f"{fn} {n} raw-CI x0 A+U16"
        print(f"SUBSYSINST223 {fn} exact-U x4 CI-U x2 raw-absent x2 MATCH")
    print("SUBSYSINST223-VERDICT plainly: x2 params unreferenced by name in both binaries; runtime NOT-EVIDENCED; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(PARAMS + dem) + "\n").encode()
    assert orig0.decode().count("DogBiteRegDump") == 1, "fixture baseline DogBite x1"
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
    print(f"FUZZ-DONE seed=0xC223 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        subsysinst_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane223)"
        print(f"live OK: {VERDICT}; SUBSYSINST x8 vs both sys pinned (exact x4/CI x2/absent x2, no edit); "
              f"fuzz12 seed0xC223 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
