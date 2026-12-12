#!/usr/bin/env python3
"""WIFILANE84 harness: AdspImagePath row + Data row + LPMEnabled row + census (stdlib only).

Basis quoted: scripts/test-wifilane83.py imported (lane83) for FILES, DEVADSP_TEXT/DEVAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x84), 12 cases cycling slices [0xb6d10,0xb6d40), [0xb98f0,0xb9920),
[0xb6f90,0xb6fc0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane84/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane84"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane83 = _load("test_wifilane83", "test-wifilane83.py")
lane10 = lane83.lane10
uruns, mut_region, classifier_sanity = lane83.uruns, lane83.mut_region, lane83.classifier_sanity
FILES, BS, DEVADSP_TEXT, DEVAMSS_TEXT = lane83.FILES, lane83.BS, lane83.DEVADSP_TEXT, lane83.DEVAMSS_TEXT
VERDICT = "WIFILANE84-ADSPIMG84-DATA-FUZZ12-0VIOL"
ADSPIMG_NEIGH = ((0xb6cc0,DEVADSP_TEXT),(0xb6d50,"AdspRestartEnabled"))
DATA_NEIGH = ((0xb98ef,"EventData"),(0xb9922,"Name"))
LPM_NEIGH = ((0xb6f60,"WaitForVolStartupAppComplete"),(0xb6fc0,DEVAMSS_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x84, 12, 2.0, 45.0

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
    # Task1 SUBSYSADSP recheck
    _i, _p, sc, _n = neigh(U, 0xb6cc0)
    assert (sc[0],sc[1],sc[2]) == (0xb6cc0,0xb6ce6,DEVADSP_TEXT) and len(sc[2]) == 19, "SUBSYSADSP == lane83 (drift headline)"
    print(f"TASK1 SUBSYSADSP @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 AdspImagePath row
    ai, ap, ac, an = neigh(U, 0xb6d30)
    assert (ac[0],ac[1],ac[2]) == (0xb6d30,0xb6d4a,"AdspImagePath") and len(ac[2]) == 13, "AdspImagePath row text/len13 exact (drift headline)"
    assert (ap, an) == ADSPIMG_NEIGH, "AdspImagePath prev/next exact (whole-file U-run order)"
    assert ap == (0xb6cc0,DEVADSP_TEXT), "AdspImagePath prev==SUBSYSADSP@0xb6cc0 yes exact"
    assert len(an[1]) <= 60, "AdspImagePath next <=60c"
    gap_a = an[0] - 0xb6d30
    assert gap_a == 0x20 == 32, "gap AdspImagePath-next 0x20(32B) exact"
    print(f"TASK2 AdspImagePath {ac[2]!r} len13 prev@{hex(ap[0])} {ap[1]!r} prev==SUBSYSADSP={'yes' if ap==(0xb6cc0,DEVADSP_TEXT) else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 Data row
    di, dp, dc, dn = neigh(U, 0xb990f)
    assert (dc[0],dc[1],dc[2]) == (0xb990f,0xb9917,"Data") and len(dc[2]) == 4, "Data row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA_NEIGH, "Data prev/next exact"
    assert dp == (0xb98ef,"EventData"), "Data prev==EventData@0xb98ef yes exact"
    assert len(dn[1]) <= 60, "Data next <=60c"
    gap_d = dn[0] - 0xb990f
    assert gap_d == 0x13 == 19, "gap Data-next 0x13(19B) exact"
    print(f"TASK3 Data {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==EventData={'yes' if dp==(0xb98ef,'EventData') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 LPMEnabled row
    li, lp, lc, ln = neigh(U, 0xb6fa0)
    assert (lc[0],lc[1],lc[2]) == (0xb6fa0,0xb6fb4,"LPMEnabled") and len(lc[2]) == 10, "LPMEnabled row @0xb6fa0 text/len10 exact"
    assert (lp, ln) == LPM_NEIGH, "LPMEnabled prev/next exact"
    assert ln == (0xb6fc0,DEVAMSS_TEXT), "LPMEnabled next==DeviceAMSSStats@0xb6fc0 yes exact"
    assert len(lp[1]) <= 60, "LPMEnabled prev <=60c"
    gap_l = 0xb6fc0 - 0xb6fa0
    assert gap_l == 0x20 == 32, "gap DeviceAMSSStats-LPMEnabled 0x20(32B) exact"
    print(f"TASK4 LPMEnabled @{hex(lc[0])} len10 {lc[2]!r} prev@{hex(lp[0])} {lp[1][:60]!r} "
          f"next@{hex(ln[0])} {ln[1][:60]!r} next==DeviceAMSSStats={'yes' if ln==(0xb6fc0,DEVAMSS_TEXT) else 'no'} gap={hex(gap_l)}({gap_l}B)")
    # Task5 AdspImagePath census
    ai2 = [(s,t) for s,e,t in U if "AdspImagePath" in t]
    assert ai2 == [(0xb6d30,"AdspImagePath")] and len(ai2) == 1, "AdspImagePath-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6d30,"AdspImagePath") in ai2, "@0xb6d30 membership yes"
    print(f"TASK5 AdspImagePath-CS x{len(ai2)} @b6d30-membership={'yes' if (0xb6d30,'AdspImagePath') in ai2 else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-83)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("adspimg84", d[0xb6d10:0xb6d40]), ("data", d[0xb98f0:0xb9920]), ("lpm", d[0xb6f90:0xb6fc0])]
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
    print(f"FUZZ-DONE seed=0x84 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane84)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SUBSYSADSP no drift; AdspImagePath next=AdspRestart gap32; Data next=Name gap19; "
              f"LPMEnabled@b6fa0 gap32 next=DeviceAMSSStats yes; AdspImagePathx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
