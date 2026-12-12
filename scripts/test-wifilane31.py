#!/usr/bin/env python3
"""WIFILANE31 harness: PathMapping census + CH*DJ row + DosDevices recheck (stdlib only).

Basis quoted: scripts/test-wifilane30.py imported (lane30) for FILES, PRE_RPEN (x10 tokens),
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
censuses = uruns CS substring; U>=8 start-in interval subset [0x42118,0x4217e). Neighbors =
adjacent uruns file-order. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x31), 12 cases cycling slices [0x37000,0x37700) and [0x42100,0x42200)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane31/. Checks: readback, classifier
sanity, uruns bound n*8<=len, PathMapping-count bounded, elapsed<=2s, wall<=45s. Baseline
pre-RPEN count 10 asserted (seed flips 10->9 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane31"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane30 = _load("test_wifilane30", "test-wifilane30.py")
lane10 = lane30.lane10
uruns, mut_region, classifier_sanity = lane30.uruns, lane30.mut_region, lane30.classifier_sanity
FILES, BS, PRE_RPEN = lane30.FILES, lane30.BS, lane30.PRE_RPEN
VERDICT = "WIFILANE31-PATHMAP2-CHDJ1-FUZZ12-0VIOL"
PMK_NEIGH = ((0x37140,BS+"DosDevices"+BS),(0x37600,"Mappings"))
CHDJ_NEIGH = ((0x42118,"/&(0("),(0x42202,"`u aw"))
DOS_NEIGH = ((0x370e8,"pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"),(0x375d8,"PathMappingKeyName"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x31, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_pre=10):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 pre-RPEN recheck
    pre = [(s,t) for s,e,t in U if 0x37000 <= s < 0x37fb0]
    assert len(pre) == expect_pre, f"pre-RPEN count x{expect_pre} (seed mutates this)"
    assert pre == PRE_RPEN, "pre-RPEN x10 == lane29/30 tokens (drift headline)"
    print(f"TASK1 pre-RPEN x{len(pre)} offsets={[hex(s) for s,_ in pre]} MATCH")
    # Task2 PathMapping censuses
    pmk = [(s,t) for s,e,t in U if "PathMappingKeyName" in t]
    pm = [(s,t) for s,e,t in U if "PathMapping" in t]
    kn = [(s,t) for s,e,t in U if "KeyName" in t]
    assert pmk == [(0x375d8,"PathMappingKeyName")] and len(pmk) == 1, "PathMappingKeyName x1 exact (candidate confirmed)"
    assert pm == [(0x36cd0,"WlanPathMapping"),(0x375d8,"PathMappingKeyName")] and len(pm) == 2, "PathMapping-containing x2 exact"
    assert kn == [(0x375d8,"PathMappingKeyName")] and len(kn) == 1, "KeyName-containing x1 exact"
    print(f"TASK2 PathMappingKeyName x{len(pmk)} PathMapping x{len(pm)} KeyName x{len(kn)}:")
    for label, rr in (("PMK",pmk),("PM",pm),("KN",kn)):
        for s,t in rr[:3]: print(f"  {label} {hex(s)} len={len(t)} {t!r}")
    # Task3 CH*DJ row
    cp, cc, cn = neigh(U, 0x4217e)
    assert (cc[0],cc[1],cc[2]) == (0x4217e,0x42188,"CH*DJ") and len(cc[2]) == 5, "CH*DJ row text/len5 exact (drift headline)"
    assert (cp, cn) == CHDJ_NEIGH, "CH*DJ prev/next exact"
    assert cp == (0x42118,"/&(0("), "CH*DJ prev==weird@0x42118 yes exact"
    assert len(cn[1]) <= 60, "CH*DJ next <=60c"
    gap_c = cn[0] - 0x4217e
    assert gap_c == 0x84 == 132, "gap CHDJ-next 0x84(132B) exact"
    print(f"TASK3 CH*DJ {cc[2]!r} len5 prev@{hex(cp[0])} {cp[1]!r} prev==weird={'yes' if cp==(0x42118,'/&(0(') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 CH*DJ census + mid-region >=8
    ch = [(s,t) for s,e,t in U if "CH*DJ" in t]
    assert ch == [(0x4217e,"CH*DJ")] and len(ch) == 1, "CH*DJ-containing x1 exact (candidate confirmed)"
    mid = [(s,t) for s,e,t in U if len(t) >= 8 and 0x42118 <= s < 0x4217e]
    assert mid == [], "U>=8 start-in [0x42118,0x4217e) x0 exact (candidate confirmed plainly)"
    print(f"TASK4 CH*DJ-containing x{len(ch)}: {[(hex(s),t) for s,t in ch]}; U>=8-mid-interval x{len(mid)}")
    # Task5 DosDevices recheck
    dp, dc, dn = neigh(U, 0x37140)
    assert (dc[0],dc[1],dc[2]) == (0x37140,0x37158,BS+"DosDevices"+BS) and len(dc[2]) == 12, "DosDevices@0x37140 text/len12 exact (lane23 drift headline)"
    assert (dp, dn) == DOS_NEIGH, "DosDevices prev/next exact"
    assert dn == (0x375d8,"PathMappingKeyName"), "DosDevices next==PathMappingKeyName@0x375d8 yes exact"
    gap_d = 0x375d8 - 0x37140
    assert gap_d == 0x498 == 1176, "gap 0x375d8-0x37140 0x498(1176B) exact (lane30 candidate confirmed)"
    print(f"TASK5 DosDevices {dc[2]!r} len12 prev@{hex(dp[0])} {dp[1][:60]!r} next@{hex(dn[0])} {dn[1][:60]!r} "
          f"next==PMK={'yes' if dn==(0x375d8,'PathMappingKeyName') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("pre", d[0x37000:0x37700]), ("chdj", d[0x42100:0x42200])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            npm = sum(1 for _s,_e,_enc,t in U if "PathMapping" in t)
            assert 0 <= npm <= len(U), "PathMapping slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} pathmap={npm} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x31 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated pre-RPEN count 10->9\n")
            check_census(expect_pre=9)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane31)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; preRPEN10 no drift; PMK1/PM2/KN1; CHDJ next=`u aw gap132; CHDJx1 mid0; "
              f"Dos gap1176; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
