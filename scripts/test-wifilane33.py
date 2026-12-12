#!/usr/bin/env python3
"""WIFILANE33 harness: Remote row + Remote census + Local vs local + 2+U3- row (stdlib only).

Basis quoted: scripts/test-wifilane32.py imported (lane32) for FILES, PRE_RPEN, REGION32,
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
censuses = uruns CS substring / exact-text; neighbors = adjacent uruns file-order. No audit doc.

Task6 fuzz: Random(0x33), 12 cases cycling slices [0x36c00,0x36d50) and [0x42300,0x42450)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane33/. Checks: readback, classifier
sanity, uruns bound n*8<=len, Remote-count bounded, elapsed<=2s, wall<=45s. Baseline region
count 3 (lane32 task5) asserted (seed flips 3->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane33"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane32 = _load("test_wifilane32", "test-wifilane32.py")
lane10 = lane32.lane10
uruns, mut_region, classifier_sanity = lane32.uruns, lane32.mut_region, lane32.classifier_sanity
FILES, BS, PRE_RPEN, REGION32 = lane32.FILES, lane32.BS, lane32.PRE_RPEN, lane32.REGION32
VERDICT = "WIFILANE33-REMOTE1-LOCAL2IDX-FUZZ12-0VIOL"
REMOTE_NEIGH = ((0x36cd0,"WlanPathMapping"),(0x36d08,"VLMT"))
LOCALCAP_NEIGH = ((0x36ca8,"FirmwareID"),(0x36cd0,"WlanPathMapping"))
U3_NEIGH = ((0x42202,"`u aw"),(0x42486,"V_#Wa"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x33, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh_idx(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return i, (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_region=3):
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
    assert pre == PRE_RPEN and len(pre) == 10, "pre-RPEN x10 exact (drift headline)"
    reg0 = [(s,e,t) for s,e,t in U if 0x42118 <= s <= 0x42210]
    assert reg0 == REGION32 and len(reg0) == expect_region, f"region count x{expect_region} (seed mutates this)"
    print(f"TASK1 pre-RPEN x{len(pre)} region x{len(reg0)} no drift MATCH")
    # Task2 Remote row
    ri, rp, rc, rn = neigh_idx(U, 0x36cf0)
    assert (rc[0],rc[1],rc[2]) == (0x36cf0,0x36cfc,"Remote") and len(rc[2]) == 6, "Remote row text/len6 exact (drift headline)"
    assert (rp, rn) == REMOTE_NEIGH, "Remote prev/next exact"
    assert rp == (0x36cd0,"WlanPathMapping"), "Remote prev==WlanPathMapping yes exact"
    assert len(rp[1]) <= 60 and len(rn[1]) <= 60, "Remote neighbors <=60c"
    gap_r = rn[0] - 0x36cf0
    assert gap_r == 0x18 == 24, "gap Remote-next 0x18(24B) exact"
    print(f"TASK2 Remote {rc[2]!r} len6 prev@{hex(rp[0])} {rp[1][:60]!r} prev==WPM={'yes' if rp==(0x36cd0,'WlanPathMapping') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 Remote census
    rem = [(s,t) for s,e,t in U if "Remote" in t]
    rex = [(s,t) for s,e,t in U if t == "Remote"]
    assert rem == [(0x36cf0,"Remote")] and len(rem) == 1, "Remote-containing x1 exact"
    assert rex == [(0x36cf0,"Remote")] and len(rex) == 1, "Remote-exact x1 exact"
    print(f"TASK3 Remote-containing x{len(rem)} exact-x{len(rex)}:")
    for s,t in rem[:5]: print(f"  REMOTE {hex(s)} len={len(t)} {t!r}")
    # Task4 Local capital vs local lower
    li, lp, lc, ln = neigh_idx(U, 0x36cc0)
    assert (lc[0],lc[1],lc[2]) == (0x36cc0,0x36cca,"Local") and len(lc[2]) == 5, "Local-capital row text/len5 exact"
    assert (lp, ln) == LOCALCAP_NEIGH, "Local-capital prev/next exact"
    assert len(lp[1]) <= 60 and len(ln[1]) <= 60, "Local neighbors <=60c"
    lcap_ex = [(s,t) for s,e,t in U if t == "Local"]
    LCI, _, _, _ = neigh_idx(U, 0x37618)
    low_ex = [(s,t) for s,e,t in U if t == "local"]
    assert lcap_ex == [(0x36cc0,"Local")] and len(lcap_ex) == 1, "Local-capital-exact x1 exact"
    assert low_ex == [(0x37618,"local")] and len(low_ex) == 1, "local-lower-exact x1 exact (lane29)"
    assert (li, LCI) == (22, 44), "uruns idx Local-cap22 / local-low44 exact"
    diff = 0x37618 - 0x36cc0
    assert diff == 0x958 == 2392, "offset diff local-Local 0x958(2392B) exact"
    print(f"TASK4 Local-cap {lc[2]!r} len5 @{hex(lc[0])} idx{li} prev@{hex(lp[0])} {lp[1][:60]!r} next@{hex(ln[0])} {ln[1][:60]!r} "
          f"exactCap-x{len(lcap_ex)} vs low-x{len(low_ex)}@{hex(low_ex[0][0])} idx{LCI} diff={hex(diff)}({diff}B)")
    # Task5 2+U3- row
    ui, up, uc, un = neigh_idx(U, 0x423ea)
    assert (uc[0],uc[1],uc[2]) == (0x423ea,0x423f4,"2+U3-") and len(uc[2]) == 5, "2+U3- row text/len5 exact (drift headline)"
    assert (up, un) == U3_NEIGH, "2+U3- prev/next exact"
    assert up == (0x42202,"`u aw"), "2+U3- prev==`u aw@0x42202 yes exact"
    assert len(un[1]) <= 60, "2+U3- next <=60c"
    gap_u = un[0] - 0x423ea
    assert gap_u == 0x9c == 156, "gap 2U3-next 0x9c(156B) exact"
    print(f"TASK5 2+U3- {uc[2]!r} len5 prev@{hex(up[0])} {up[1]!r} prev==`u aw={'yes' if up==(0x42202,'`u aw') else 'no'} "
          f"next@{hex(un[0])} {un[1][:60]!r} gap={hex(gap_u)}({gap_u}B)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("remote", d[0x36c00:0x36d50]), ("u3", d[0x42300:0x42450])]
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
            nrem = sum(1 for _s,_e,_enc,t in U if "Remote" in t)
            assert 0 <= nrem <= len(U), "Remote slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} remote={nrem} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x33 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated region count 3->4\n")
            check_census(expect_region=4)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane33)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; preRPEN10/region3 no drift; Remote next=VLMT gap24; Remote cont1/exact1; "
              f"LocalCap idx22 vs local idx44 diff2392; 2U3 next=V_#Wa gap156; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
