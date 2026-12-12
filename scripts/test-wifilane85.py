#!/usr/bin/env python3
"""WIFILANE85 harness: AdspRestart row + Name row + WaitVol row + WaitVol census (stdlib only).

Basis quoted: scripts/test-wifilane84.py imported (lane84) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis). No audit doc.
Binaries read-only.

Task6 fuzz: Random(0x85), 12 cases cycling slices [0xb6d30,0xb6d60), [0xb9900,0xb9932),
[0xb6f70,0xb6fa0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane85/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane85"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane84 = _load("test_wifilane84", "test-wifilane84.py")
lane10 = lane84.lane10
uruns, mut_region, classifier_sanity = lane84.uruns, lane84.mut_region, lane84.classifier_sanity
FILES, BS = lane84.FILES, lane84.BS
VERDICT = "WIFILANE85-ADSPRST85-WAITVOL2-FUZZ12-0VIOL"
WAITVOL_TEXT = "WaitForVolStartupAppComplete"
ADRST_NEIGH = ((0xb6d30,"AdspImagePath"),(0xb6d78,"MaxRestartCount"))
NAME85_NEIGH = ((0xb990f,"Data"),(0xb9930,"data"))
WAITVOL_NEIGH = ((0xb6f40,"Force9fBugcheck"),(0xb6fa0,"LPMEnabled"))
WAITVOL_OFFS = [0x36c68,0xb6f60]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x85, 12, 2.0, 45.0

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
    # Task1 AdspImagePath recheck
    _i, _p, ac, _n = neigh(U, 0xb6d30)
    assert (ac[0],ac[1],ac[2]) == (0xb6d30,0xb6d4a,"AdspImagePath") and len(ac[2]) == 13, "AdspImagePath == lane84 (drift headline)"
    print(f"TASK1 AdspImagePath @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 AdspRestartEnabled row
    ai, ap, ac2, an = neigh(U, 0xb6d50)
    assert (ac2[0],ac2[1],ac2[2]) == (0xb6d50,0xb6d74,"AdspRestartEnabled") and len(ac2[2]) == 18, "AdspRestart row text/len18 exact (drift headline)"
    assert (ap, an) == ADRST_NEIGH, "AdspRestart prev/next exact (whole-file U-run order)"
    assert ap == (0xb6d30,"AdspImagePath"), "AdspRestart prev==AdspImagePath@0xb6d30 yes exact"
    assert len(an[1]) <= 60, "AdspRestart next <=60c"
    gap_a = an[0] - 0xb6d50
    assert gap_a == 0x28 == 40, "gap AdspRestart-next 0x28(40B) exact"
    print(f"TASK2 AdspRestart {ac2[2]!r} len18 prev@{hex(ap[0])} {ap[1]!r} prev==AdspImagePath={'yes' if ap==(0xb6d30,'AdspImagePath') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 Name row
    ni, np_, nc, nn = neigh(U, 0xb9922)
    assert (nc[0],nc[1],nc[2]) == (0xb9922,0xb992a,"Name") and len(nc[2]) == 4, "Name row text/len4 exact (drift headline)"
    assert (np_, nn) == NAME85_NEIGH, "Name prev/next exact"
    assert np_ == (0xb990f,"Data"), "Name prev==Data@0xb990f yes exact"
    assert len(nn[1]) <= 60, "Name next <=60c"
    gap_n = nn[0] - 0xb9922
    assert gap_n == 0xe == 14, "gap Name-next 0xe(14B) exact"
    print(f"TASK3 Name {nc[2]!r} len4 prev@{hex(np_[0])} {np_[1]!r} prev==Data={'yes' if np_==(0xb990f,'Data') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task4 WaitVol row (prev-of-LPMEnabled)
    wi, wp, wc, wn = neigh(U, 0xb6f60)
    assert (wc[0],wc[1],wc[2]) == (0xb6f60,0xb6f98,WAITVOL_TEXT) and len(wc[2]) == 28, "WaitVol row @0xb6f60 text/len28 exact"
    assert (wp, wn) == WAITVOL_NEIGH, "WaitVol prev/next exact"
    assert wn == (0xb6fa0,"LPMEnabled"), "WaitVol next==LPMEnabled@0xb6fa0 yes exact"
    assert len(wp[1]) <= 60, "WaitVol prev <=60c"
    gap_w = 0xb6fa0 - 0xb6f60
    assert gap_w == 0x40 == 64, "gap LPMEnabled-WaitVol 0x40(64B) exact"
    print(f"TASK4 WaitVol @{hex(wc[0])} len28 {wc[2]!r} prev@{hex(wp[0])} {wp[1][:60]!r} "
          f"next@{hex(wn[0])} {wn[1]!r} next==LPMEnabled={'yes' if wn==(0xb6fa0,'LPMEnabled') else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 WaitForVolStartupAppComplete census
    wv = [(s,t) for s,e,t in U if WAITVOL_TEXT in t]
    assert [s for s,_t in wv] == WAITVOL_OFFS and len(wv) == 2, "WaitVol-containing x2 exact plainly actual (@0x36c68 basis + @0xb6f60)"
    assert (0xb6f60,WAITVOL_TEXT) in wv, "prev-of-LPMEnabled @0xb6f60 membership yes"
    print(f"TASK5 WaitVol-CS x{len(wv)} offsets={[hex(s) for s,_ in wv]} prevOfLPM-membership={'yes' if (0xb6f60,WAITVOL_TEXT) in wv else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-84)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("adsprst85", d[0xb6d30:0xb6d60]), ("name", d[0xb9900:0xb9932]), ("waitvol", d[0xb6f70:0xb6fa0])]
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
    print(f"FUZZ-DONE seed=0x85 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane85)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AdspImagePath no drift; AdspRestart next=MaxRestartCount gap40; Name next=data gap14; "
              f"WaitVol@b6f60 gap64 next=LPMEnabled yes; WaitVolx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
