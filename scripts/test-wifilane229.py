#!/usr/bin/env python3
"""WIFILANE229 harness: SUBSYSINST absent-x2 fragment census both subsys sys (no edit).

Basis: scripts/test-wifilane228.py imported (lane228) for DEM189 chain. Measured
(lane223 follow-up): in BOTH qcsubsys7150.sys + qcsubsysti7150.sys exact names
DogBiteRegDump/DebugSmp2pTimeout raw-CI x0 (A+U16); fragments dogbite x0,
regdump x0, 'dog bite' A x1 (string 'watch dog bite'), smp2p A x24 (Smp2pRead/
monitor strings, not param name). No edit (string absence != runtime proof).
Scratch ONLY tmp/phase-wifilane229/. Fuzz Random(0xC229); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane229"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane228 = _load("test_wifilane228", "test-wifilane228.py")
lane10 = lane228.lane10
uruns, mut_region, classifier_sanity, aruns = lane228.uruns, lane228.mut_region, lane228.classifier_sanity, lane228.aruns
DEM189, DEM_OFF = lane228.DEM189, lane228.DEM_OFF
VERDICT = "WIFILANE229-DOGBITE229-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC229, 12, 2.0, 45.0
QS_DIR = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def frag_pass():
    for fn in ["qcsubsys7150.sys", "qcsubsysti7150.sys"]:
        d = (QS_DIR / fn).read_bytes()
        low = d.lower(); lowu = d.decode("utf-16le", "ignore").lower()
        for frag, want_a, want_u in [("dogbiteregdump", 0, 0), ("debugsmp2ptimeout", 0, 0),
                                     ("dogbite", 0, 0), ("regdump", 0, 0),
                                     ("dog bite", 1, 0), ("smp2p", 24, 0)]:
            ga = low.count(frag.encode()); gu = lowu.count(frag)
            assert ga == want_a and gu == want_u, f"{fn} frag {frag!r} A x{want_a}/U x{want_u} exact (got A x{ga}/U x{gu})"
        strs = [m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{4,60}", d) if b"dog bite" in m.group().lower()]
        assert strs == ["watch dog bite"], f"{fn} 'dog bite' string witness exact (got {strs})"
        smp_strs = [m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{4,60}", d) if b"smp2p" in m.group().lower() or b"dog" in m.group().lower()]
        assert len(smp_strs) == 26, f"{fn} smp2p/dog strings x26 exact (got x{len(smp_strs)})"
        print(f"DOGBITE229 {fn} exact x0 A+U16, dogbite/regdump x0, 'dog bite' x1, smp2p A x24 strings x26 MATCH")
    print("DOGBITE229-VERDICT plainly: param names absent as strings in both binaries; fragments are unrelated log/monitor strings; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["DogBiteRegDump", "DebugSmp2pTimeout", "watch dog bite", "Smp2pRead"] + dem) + "\n").encode()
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
    print(f"FUZZ-DONE seed=0xC229 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        frag_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane229)"
        print(f"live OK: {VERDICT}; DogBite/DebugSmp fragments pinned both sys (exact x0, no edit); "
              f"fuzz12 seed0xC229 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
