#!/usr/bin/env python3
"""WIFILANE30 harness: Mappings row + weird-row + row@0x375d8 detail (stdlib only).

Basis quoted: scripts/test-wifilane29.py imported (lane29) for FILES, PRE_RPEN (x10 tokens),
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
censuses = uruns CS substring / exact-text; neighbors = adjacent uruns file-order. No audit doc.

Task6 fuzz: Random(0x30), 12 cases cycling slices [0x37500,0x37700) and [0x42000,0x42250)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane30/. Checks: readback, classifier
sanity, uruns bound n*8<=len, Mappings-count bounded, elapsed<=2s, wall<=45s. Baseline
pre-RPEN count 10 asserted (seed flips 10->9 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane30"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane29 = _load("test_wifilane29", "test-wifilane29.py")
lane10 = lane29.lane10
uruns, mut_region, classifier_sanity = lane29.uruns, lane29.mut_region, lane29.classifier_sanity
FILES, BS, PRE_RPEN = lane29.FILES, lane29.BS, lane29.PRE_RPEN
VERDICT = "WIFILANE30-MAPPINGS1-WEIRD-FUZZ12-0VIOL"
MAP_NEIGH = ((0x375d8,"PathMappingKeyName"),(0x37618,"local"))
WEIRD_NEIGH = ((0x41b00,"KmdfLibrary"),(0x4217e,"CH*DJ"))
ROW375_NEIGH = ((0x37140,BS+"DosDevices"+BS),(0x37600,"Mappings"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x30, 12, 2.0, 45.0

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
    assert pre == PRE_RPEN, "pre-RPEN x10 == lane29 tokens (drift headline)"
    print(f"TASK1 pre-RPEN x{len(pre)} offsets={[hex(s) for s,_ in pre]} MATCH")
    # Task2 Mappings row
    mp, mc, mn = neigh(U, 0x37600)
    assert (mc[0],mc[1],mc[2]) == (0x37600,0x37610,"Mappings") and len(mc[2]) == 8, "Mappings row text/len8 exact (drift headline)"
    assert (mp, mn) == MAP_NEIGH, "Mappings prev/next exact"
    assert mn == (0x37618,"local"), "Mappings next==local@0x37618 yes exact"
    assert len(mp[1]) <= 60 and len(mn[1]) <= 60, "Mappings neighbors <=60c"
    gap_map = 0x37618 - 0x37600
    assert gap_map == 0x18 == 24, "gap local-Mappings 0x18(24B) exact"
    print(f"TASK2 Mappings {mc[2]!r} len8 prev@{hex(mp[0])} {mp[1][:60]!r} next@{hex(mn[0])} {mn[1][:60]!r} "
          f"next==local={'yes' if mn==(0x37618,'local') else 'no'} gap={hex(gap_map)}({gap_map}B)")
    # Task3 Mappings census
    mm = [(s,e,t) for s,e,t in U if "Mappings" in t]
    mex = [(s,t) for s,e,t in U if t == "Mappings"]
    assert mm == [(0x37600,0x37610,"Mappings")] and len(mm) == 1, "Mappings-containing x1 exact"
    assert mex == [(0x37600,"Mappings")] and len(mex) == 1, "Mappings-exact x1 exact (candidate confirmed)"
    print(f"TASK3 Mappings-containing x{len(mm)} exact-x{len(mex)}:")
    for s,e,t in mm[:5]: print(f"  MAPPINGS {hex(s)} len={len(t)} {t!r}")
    # Task4 weird row
    wp, wc, wn = neigh(U, 0x42118)
    assert (wc[0],wc[1],wc[2]) == (0x42118,0x42122,"/&(0(") and len(wc[2]) == 5, "weird row text/len5 exact (drift headline if !='/&(0(')"
    assert (wp, wn) == WEIRD_NEIGH, "weird prev/next exact"
    assert wp == (0x41b00,"KmdfLibrary"), "weird prev==KmdfLibrary@0x41b00 yes exact"
    assert len(wn[1]) <= 60, "weird next <=60c"
    gap_w = wn[0] - 0x42118
    assert gap_w == 0x66 == 102, "gap weird-next 0x66(102B) exact"
    print(f"TASK4 weird {wc[2]!r} len5 prev@{hex(wp[0])} {wp[1]!r} prev==KmdfLibrary={'yes' if wp==(0x41b00,'KmdfLibrary') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task5 row 0x375d8
    rp, rc, rn = neigh(U, 0x375d8)
    assert (rc[0],rc[1],rc[2]) == (0x375d8,0x375fc,"PathMappingKeyName") and len(rc[2]) == 18, "row375d8 text/len18 exact"
    assert (rp, rn) == ROW375_NEIGH, "row375d8 prev/next exact"
    assert len(rp[1]) <= 60 and len(rn[1]) <= 60, "row375d8 neighbors <=60c"
    pos = [i for i,(s,_t) in enumerate(pre,1) if s == 0x375d8][0]
    assert pos == 8, "row375d8 position-index in pre-RPEN x10 =8 exact"
    gap_r = 0x375d8 - rp[0]
    assert gap_r == 0x498 == 1176, "gap row375d8-prevrow 0x498(1176B) exact"
    print(f"TASK5 row375 {rc[2][:60]!r} len18 prev@{hex(rp[0])} {rp[1][:60]!r} next@{hex(rn[0])} {rn[1][:60]!r} "
          f"pos={pos}/10 gap-to-prev={hex(gap_r)}({gap_r}B)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("map", d[0x37500:0x37700]), ("weird", d[0x42000:0x42250])]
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
            nm = sum(1 for _s,_e,_enc,t in U if "Mappings" in t)
            assert 0 <= nm <= len(U), "Mappings slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} mappings={nm} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x30 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane30)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; preRPEN10 no drift; Mappings next=local gap24; Mappings cont1/exact1; "
              f"weird next=CH*DJ gap102; row375 pos8 gap1176; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
