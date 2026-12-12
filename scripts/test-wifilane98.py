#!/usr/bin/env python3
"""WIFILANE98 harness: LPMEnabled row FULL + winInfo row + NextOfLPM row + LPM census (stdlib only).

Basis quoted: scripts/test-wifilane97.py imported (lane97) for FILES, WAITVOL_TEXT/COMBSUB_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfLPM@0xb6fc0 (DeviceAMSSStats) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x98), 12 cases cycling slices [0xb6f60,0xb6fb0), [0xb9a84,0xb9af8),
[0xb6fa0,0xb6fc0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane98/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane98"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane97 = _load("test_wifilane97", "test-wifilane97.py")
lane10 = lane97.lane10
uruns, mut_region, classifier_sanity = lane97.uruns, lane97.mut_region, lane97.classifier_sanity
FILES, BS, WAITVOL_TEXT, COMBSUB_TEXT = lane97.FILES, lane97.BS, lane97.WAITVOL_TEXT, lane97.COMBSUB_TEXT
DEVAMSS_TEXT = BS + "Device" + BS + "AMSSStats"
VERDICT = "WIFILANE98-LPM1-WININFO98-FUZZ12-0VIOL"
LPM98_NEIGH = ((0xb6f60,WAITVOL_TEXT),(0xb6fc0,DEVAMSS_TEXT))
WIN98_NEIGH = ((0xb9a84,COMBSUB_TEXT),(0xb9b24,"win:Error"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x98, 12, 2.0, 45.0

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
    # Task1 WaitVol recheck
    _i, _p, wc, _n = neigh(U, 0xb6f60)
    assert (wc[0],wc[1],wc[2]) == (0xb6f60,0xb6f98,WAITVOL_TEXT) and len(wc[2]) == 28, "WaitVol == lane97 (drift headline)"
    print(f"TASK1 WaitVol @{hex(wc[0])} len{len(wc[2])} MATCH")
    # Task2 LPMEnabled row FULL
    li, lp, lc, ln = neigh(U, 0xb6fa0)
    assert (lc[0],lc[1],lc[2]) == (0xb6fa0,0xb6fb4,"LPMEnabled") and len(lc[2]) == 10, "LPMEnabled row text/len10 exact (drift headline)"
    assert (lp, ln) == LPM98_NEIGH, "LPMEnabled prev/next exact (whole-file U-run order)"
    assert lp == (0xb6f60,WAITVOL_TEXT), "LPMEnabled prev==WaitVol@0xb6f60 yes exact"
    assert len(ln[1]) <= 60, "LPMEnabled next <=60c"
    gap_l = ln[0] - 0xb6fa0
    assert gap_l == 0x20 == 32, "gap LPMEnabled-next 0x20(32B) exact"
    print(f"TASK2 LPMEnabled {lc[2]!r} len10 prev@{hex(lp[0])} {lp[1]!r} prev==WaitVol={'yes' if lp==(0xb6f60,WAITVOL_TEXT) else 'no'} "
          f"next@{hex(ln[0])} {ln[1][:60]!r} gap={hex(gap_l)}({gap_l}B)")
    # Task3 winInfo row
    wi, wp, wc2, wn = neigh(U, 0xb9ae8)
    assert (wc2[0],wc2[1],wc2[2]) == (0xb9ae8,0xb9af8,"win:Info") and len(wc2[2]) == 8, "winInfo row text/len8 exact (drift headline)"
    assert (wp, wn) == WIN98_NEIGH, "winInfo prev/next exact"
    assert wp == (0xb9a84,COMBSUB_TEXT), "winInfo prev==CombSubsys@0xb9a84 yes exact"
    assert len(wn[1]) <= 60, "winInfo next <=60c"
    gap_w = wn[0] - 0xb9ae8
    assert gap_w == 0x3c == 60, "gap winInfo-next 0x3c(60B) exact"
    print(f"TASK3 winInfo {wc2[2]!r} len8 prev@{hex(wp[0])} {wp[1][:60]!r} prev==CombSubsys={'yes' if wp==(0xb9a84,COMBSUB_TEXT) else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task4 Next-of-LPMEnabled row (same row @0xb6fc0, re-derived via DeviceAMSSStats neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb6fc0)
    assert dp2 == (0xb6fa0,"LPMEnabled"), "NextOfLPM prev==LPMEnabled@0xb6fa0 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb6fc0,0xb6fe2,DEVAMSS_TEXT) and len(dc2[2]) == 17, "NextOfLPM row @0xb6fc0 text/len17 exact"
    assert dn2 == (0xb6fe8,BS+"DosDevices"+BS+"AMSSStats"), "DeviceAMSSStats next==DosDevicesAMSSStats (basis)"
    assert len(dc2[2]) <= 60, "NextOfLPM text <=60c"
    gap_d = 0xb6fc0 - 0xb6fa0
    assert gap_d == 0x20 == 32, "gap NextOfLPM-LPMEnabled 0x20(32B) exact"
    print(f"TASK4 NextOfLPM @{hex(dc2[0])} len17 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==LPMEnabled={'yes' if dp2==(0xb6fa0,'LPMEnabled') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 LPMEnabled census
    lm = [(s,t) for s,e,t in U if "LPMEnabled" in t]
    assert lm == [(0xb6fa0,"LPMEnabled")] and len(lm) == 1, "LPMEnabled-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6fa0,"LPMEnabled") in lm, "@0xb6fa0 membership yes"
    print(f"TASK5 LPMEnabled-CS x{len(lm)} @b6fa0-membership={'yes' if (0xb6fa0,'LPMEnabled') in lm else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-97)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("lpm98", d[0xb6f60:0xb6fb0]), ("wininfo98", d[0xb9a84:0xb9af8]), ("nextlpm", d[0xb6fa0:0xb6fc0])]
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
    print(f"FUZZ-DONE seed=0x98 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane98)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; WaitVol no drift; LPMEnabled next=DeviceAMSSStats gap32; winInfo next=winError gap60; "
              f"NextOfLPM@b6fc0 DeviceAMSSStats gap32 prev=LPMEnabled yes (same row); LPMEnabledx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
