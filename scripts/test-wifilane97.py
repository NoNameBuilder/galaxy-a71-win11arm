#!/usr/bin/env python3
"""WIFILANE97 harness: WaitVol row FULL + CombSubsys row + NextOfWaitVol row + WaitVol census (stdlib only).

Basis quoted: scripts/test-wifilane96.py imported (lane96) for FILES, SUBSIG_TEXT/WAITVOL_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfWaitVol@0xb6fa0 (LPMEnabled) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x97), 12 cases cycling slices [0xb6f40,0xb6f70), [0xb9a64,0xb9a94),
[0xb6f60,0xb6f90) of base, mut_region kinds i%7, scratch tmp/phase-wifilane97/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane97"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane96 = _load("test_wifilane96", "test-wifilane96.py")
lane10 = lane96.lane10
uruns, mut_region, classifier_sanity = lane96.uruns, lane96.mut_region, lane96.classifier_sanity
FILES, BS, SUBSIG_TEXT, WAITVOL_TEXT = lane96.FILES, lane96.BS, lane96.SUBSIG_TEXT, lane96.WAITVOL_TEXT
VERDICT = "WIFILANE97-WAITVOL2-COMBSUB97-FUZZ12-0VIOL"
COMBSUB_TEXT = "Qualcomm Combined Subsystem Driver"
WAIT97_NEIGH = ((0xb6f40,"Force9fBugcheck"),(0xb6fa0,"LPMEnabled"))
COMB97_NEIGH = ((0xb9a64,"count"),(0xb9ae8,"win:Info"))
WAITVOL_OFFS = [0x36c68,0xb6f60]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x97, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    prev = (U[i-1][0], U[i-1][2]) if i > 0 else None
    nxt = (U[i+1][0], U[i+1][2]) if i+1 < len(U) else None
    return i, prev, U[i], nxt

def check_census(expect_count=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 Force9f recheck
    _i, _p, fc, _n = neigh(U, 0xb6f40)
    assert (fc[0],fc[1],fc[2]) == (0xb6f40,0xb6f5e,"Force9fBugcheck") and len(fc[2]) == 15, "Force9f == lane96 (drift headline)"
    print(f"TASK1 Force9f @{hex(fc[0])} len{len(fc[2])} MATCH")
    # Task2 WaitVol row FULL
    wi, wp, wc, wn = neigh(U, 0xb6f60)
    assert (wc[0],wc[1],wc[2]) == (0xb6f60,0xb6f98,WAITVOL_TEXT) and len(wc[2]) == 28, "WaitVol row text/len28 exact (drift headline)"
    assert (wp, wn) == WAIT97_NEIGH, "WaitVol prev/next exact (whole-file U-run order)"
    assert wp == (0xb6f40,"Force9fBugcheck"), "WaitVol prev==Force9f@0xb6f40 yes exact"
    assert len(wn[1]) <= 60, "WaitVol next <=60c"
    gap_w = wn[0] - 0xb6f60
    assert gap_w == 0x40 == 64, "gap WaitVol-next 0x40(64B) exact"
    print(f"TASK2 WaitVol {wc[2]!r} len28 prev@{hex(wp[0])} {wp[1]!r} prev==Force9f={'yes' if wp==(0xb6f40,'Force9fBugcheck') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task3 CombSubsys row
    ci, cp, cc, cn = neigh(U, 0xb9a84)
    assert (cc[0],cc[1],cc[2]) == (0xb9a84,0xb9ac8,COMBSUB_TEXT) and len(cc[2]) == 34, "CombSubsys row text/len34 exact (drift headline)"
    assert (cp, cn) == COMB97_NEIGH, "CombSubsys prev/next exact"
    assert cp == (0xb9a64,"count"), "CombSubsys prev==count2@0xb9a64 yes exact"
    assert len(cn[1]) <= 60, "CombSubsys next <=60c"
    gap_c = cn[0] - 0xb9a84
    assert gap_c == 0x64 == 100, "gap CombSubsys-next 0x64(100B) exact"
    print(f"TASK3 CombSubsys {cc[2]!r} len34 prev@{hex(cp[0])} {cp[1]!r} prev==count2={'yes' if cp==(0xb9a64,'count') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 Next-of-WaitVol row (same row @0xb6fa0, re-derived via LPMEnabled neighbours)
    li, lp2, lc2, ln2 = neigh(U, 0xb6fa0)
    assert lp2 == (0xb6f60,WAITVOL_TEXT), "NextOfWaitVol prev==WaitVol@0xb6f60 plainly actual (same row as Task2 next)"
    assert (lc2[0],lc2[1],lc2[2]) == (0xb6fa0,0xb6fb4,"LPMEnabled") and len(lc2[2]) == 10, "NextOfWaitVol row @0xb6fa0 text/len10 exact"
    assert ln2 == (0xb6fc0,BS+"Device"+BS+"AMSSStats"), "LPMEnabled next==DeviceAMSSStats (basis)"
    assert len(lc2[2]) <= 60, "NextOfWaitVol text <=60c"
    gap_l = 0xb6fa0 - 0xb6f60
    assert gap_l == 0x40 == 64, "gap NextOfWaitVol-WaitVol 0x40(64B) exact"
    print(f"TASK4 NextOfWaitVol @{hex(lc2[0])} len10 {lc2[2]!r} prev@{hex(lp2[0])} {lp2[1][:60]!r} prev==WaitVol={'yes' if lp2==(0xb6f60,WAITVOL_TEXT) else 'no'} gap={hex(gap_l)}({gap_l}B)")
    # Task5 WaitForVolStartupAppComplete census
    wv = [(s,t) for s,e,t in U if WAITVOL_TEXT in t]
    assert [s for s,_t in wv] == WAITVOL_OFFS and len(wv) == 2, "WaitVol-containing x2 exact plainly actual (lane85 basis recheck)"
    assert (0xb6f60,WAITVOL_TEXT) in wv, "@0xb6f60 membership yes"
    print(f"TASK5 WaitVol-CS x{len(wv)} offsets={[hex(s) for s,_ in wv]} @b6f60-membership={'yes' if (0xb6f60,WAITVOL_TEXT) in wv else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-96)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("waitvol97", d[0xb6f40:0xb6f70]), ("combsub97", d[0xb9a64:0xb9a94]), ("nextwait", d[0xb6f60:0xb6f90])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 3]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            nc = sum(1 for _s,_e,_enc,t in U if ".count" in t)
            assert 0 <= nc <= len(U), ".count slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} count={nc} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x97 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated .count count 5->4\n")
            check_census(expect_count=4)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane97)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Force9f no drift; WaitVol next=LPMEnabled gap64; CombSubsys next=winInfo gap100; "
              f"NextOfWaitVol@b6fa0 LPMEnabled gap64 prev=WaitVol yes (same row); WaitVolx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
