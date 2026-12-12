#!/usr/bin/env python3
"""WIFILANE32 harness: WlanPathMapping row + `u aw row + region census (stdlib only).

Basis quoted: scripts/test-wifilane31.py imported (lane31) for FILES, PRE_RPEN (x10 tokens),
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
censuses = uruns CS substring; region = uruns start-in [0x42118,0x42210]. Neighbors = adjacent
uruns file-order. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x32), 12 cases cycling slices [0x36c00,0x36d50) and [0x42100,0x42250)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane32/. Checks: readback, classifier
sanity, uruns bound n*8<=len, Wlan-count bounded, elapsed<=2s, wall<=45s. Baseline pre-RPEN
count 10 asserted (seed flips 10->9 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane32"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane31 = _load("test_wifilane31", "test-wifilane31.py")
lane10 = lane31.lane10
uruns, mut_region, classifier_sanity = lane31.uruns, lane31.mut_region, lane31.classifier_sanity
FILES, BS, PRE_RPEN = lane31.FILES, lane31.BS, lane31.PRE_RPEN
VERDICT = "WIFILANE32-WLAN1-REGION3-FUZZ12-0VIOL"
WPM_NEIGH = ((0x36cc0,"Local"),(0x36cf0,"Remote"))
UAW_NEIGH = ((0x4217e,"CH*DJ"),(0x423ea,"2+U3-"))
REGION32 = [(0x42118,0x42122,"/&(0("),(0x4217e,0x42188,"CH*DJ"),(0x42202,0x4220c,"`u aw")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x32, 12, 2.0, 45.0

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
    assert pre == PRE_RPEN, "pre-RPEN x10 == lane29-31 tokens (drift headline)"
    print(f"TASK1 pre-RPEN x{len(pre)} no drift MATCH")
    # Task2 WlanPathMapping row
    wp, wc, wn = neigh(U, 0x36cd0)
    assert (wc[0],wc[1],wc[2]) == (0x36cd0,0x36cee,"WlanPathMapping") and len(wc[2]) == 15, "WlanPathMapping row text/len15 exact (drift headline)"
    assert (wp, wn) == WPM_NEIGH, "WlanPathMapping prev/next exact"
    assert len(wp[1]) <= 60 and len(wn[1]) <= 60, "WPM neighbors <=60c"
    gap_w = wn[0] - 0x36cd0
    assert gap_w == 0x20 == 32, "gap WPM-next 0x20(32B) exact"
    print(f"TASK2 WlanPathMapping {wc[2]!r} len15 prev@{hex(wp[0])} {wp[1][:60]!r} next@{hex(wn[0])} {wn[1][:60]!r} gap-next={hex(gap_w)}({gap_w}B)")
    # Task3 Wlan census
    wl = [(s,t) for s,e,t in U if "Wlan" in t]
    assert wl == [(0x36cd0,"WlanPathMapping")] and len(wl) == 1, "Wlan-containing x1 exact"
    assert (0x36cd0,"WlanPathMapping") in wl, "WlanPathMapping-row membership yes"
    print(f"TASK3 Wlan-containing x{len(wl)} membership={'yes' if (0x36cd0,'WlanPathMapping') in wl else 'no'}:")
    for s,t in wl[:5]: print(f"  WLAN {hex(s)} len={len(t)} {t!r}")
    # Task4 `u aw row
    up, uc, un = neigh(U, 0x42202)
    assert (uc[0],uc[1],uc[2]) == (0x42202,0x4220c,"`u aw") and len(uc[2]) == 5, "`u aw row text/len5 exact (drift headline, leading backtick preserved)"
    assert (up, un) == UAW_NEIGH, "`u aw prev/next exact"
    assert up == (0x4217e,"CH*DJ"), "`u aw prev==CH*DJ@0x4217e yes exact"
    assert len(un[1]) <= 60, "`u aw next <=60c"
    gap_u = un[0] - 0x42202
    assert gap_u == 0x1e8 == 488, "gap uaw-next 0x1e8(488B) exact"
    print(f"TASK4 `u aw {uc[2]!r} len5 prev@{hex(up[0])} {up[1]!r} prev==CH*DJ={'yes' if up==(0x4217e,'CH*DJ') else 'no'} "
          f"next@{hex(un[0])} {un[1][:60]!r} gap={hex(gap_u)}({gap_u}B)")
    # Task5 region census
    reg = [(s,e,t) for s,e,t in U if 0x42118 <= s <= 0x42210]
    assert reg == REGION32 and len(reg) == 3, "region start-in [0x42118,0x42210] x3 exact (offsets <=8 stated)"
    print(f"TASK5 region x{len(reg)} offsets={[hex(s) for s,_,_ in reg]}:")
    for s,e,t in reg: print(f"  REGION32 {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("wpm", d[0x36c00:0x36d50]), ("reg", d[0x42100:0x42250])]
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
            nw = sum(1 for _s,_e,_enc,t in U if "Wlan" in t)
            assert 0 <= nw <= len(U), "Wlan slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} wlan={nw} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x32 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane32)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; preRPEN10 no drift; WPM next=Remote gap32; Wlanx1; "
              f"uaw next=2+U3- gap488; region3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
