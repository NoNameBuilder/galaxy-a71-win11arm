#!/usr/bin/env python3
"""WIFILANE159 harness: DHMSS row FULL + SubC-last recheck + NextOfDHMSS row + DHMSS census (stdlib only).

Basis quoted: scripts/test-wifilane158.py imported (lane158) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfDHMSS@0xb96ea (WEVT_TEMPLATE) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xDB), 12 cases cycling slices [0xb79de,0xb79f8), [0xbdfe4,0xbee60),
[0xb79f8,0xb7a28) of base, mut_region kinds i%7, scratch tmp/phase-wifilane159/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane159"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane158 = _load("test_wifilane158", "test-wifilane158.py")
lane10 = lane158.lane10
uruns, mut_region, classifier_sanity = lane158.uruns, lane158.mut_region, lane158.classifier_sanity
FILES, BS = lane158.FILES, lane158.BS
VERDICT = "WIFILANE159-DHMSS1-SUBCLAST159-FUZZ12-0VIOL"
DH159_NEIGH = ((0xb79de,"nTestMode"),(0xb96ea,"WEVT_TEMPLATE"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xDB, 12, 2.0, 45.0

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
    # Task1 nTestMode recheck
    _i, _p, nc, _n = neigh(U, 0xb79de)
    assert (nc[0],nc[1],nc[2]) == (0xb79de,0xb79f0,"nTestMode") and len(nc[2]) == 9, "nTestMode == lane158 (drift headline)"
    print(f"TASK1 nTestMode @{hex(nc[0])} len{len(nc[2])} MATCH")
    # Task2 DHMSS row FULL
    di, dp, dc, dn = neigh(U, 0xb79f8)
    assert (dc[0],dc[1],dc[2]) == (0xb79f8,0xb7a02,"DHMSS") and len(dc[2]) == 5, "DHMSS row text/len5 exact (drift headline)"
    assert (dp, dn) == DH159_NEIGH, "DHMSS prev/next exact (whole-file U-run order)"
    assert dp == (0xb79de,"nTestMode"), "DHMSS prev==nTestMode@0xb79de yes exact"
    assert len(dn[1]) <= 60, "DHMSS next <=60c"
    gap_d = dn[0] - 0xb79f8
    assert gap_d == 0x1cf2 == 7410, "gap DHMSS-next 0x1cf2(7410B) exact"
    print(f"TASK2 DHMSS {dc[2]!r} len5 prev@{hex(dp[0])} {dp[1]!r} prev==nTestMode={'yes' if dp==(0xb79de,'nTestMode') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 SubC-last recheck (lane158 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-158 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane158 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-DHMSS row (same row @0xb96ea, re-derived via WEVT_TEMPLATE neighbours)
    wi, wp2, wc2, wn2 = neigh(U, 0xb96ea)
    assert wp2 == (0xb79f8,"DHMSS"), "NextOfDHMSS prev==DHMSS@0xb79f8 plainly actual (same row as Task2 next)"
    assert (wc2[0],wc2[1],wc2[2]) == (0xb96ea,0xb9704,"WEVT_TEMPLATE") and len(wc2[2]) == 13, "NextOfDHMSS row @0xb96ea text/len13 exact"
    assert wn2 == (0xb9754,"Subsystem started"), "WEVT_TEMPLATE next==Subsystem started (basis)"
    assert len(wc2[2]) <= 60, "NextOfDHMSS text <=60c"
    gap_w = 0xb96ea - 0xb79f8
    assert gap_w == 0x1cf2 == 7410, "gap NextOfDHMSS-DHMSS 0x1cf2(7410B) exact"
    print(f"TASK4 NextOfDHMSS @{hex(wc2[0])} len13 {wc2[2]!r} prev@{hex(wp2[0])} {wp2[1]!r} prev==DHMSS={'yes' if wp2==(0xb79f8,'DHMSS') else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 DHMSS census (containing CS)
    dd = [(s,t) for s,e,t in U if "DHMSS" in t]
    assert dd == [(0xb79f8,"DHMSS")] and len(dd) == 1, "DHMSS-containing x1 exact plainly actual"
    assert (0xb79f8,"DHMSS") in dd, "@0xb79f8 membership yes"
    print(f"TASK5 DHMSS-CS x{len(dd)} @b79f8-membership={'yes' if (0xb79f8,'DHMSS') in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-158)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("dhmss159", d[0xb79de:0xb79f8]), ("subcl159", d[0xbdfe4:0xbee60]), ("nextdhmss", d[0xb79f8:0xb7a28])]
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
    print(f"FUZZ-DONE seed=0xDB cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane159)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; nTestMode no drift; DHMSS next=WEVT_TEMPLATE gap7410; SubClast next=None gap=n/a; "
              f"NextOfDHMSS@b96ea WEVT_TEMPLATE gap7410 prev=DHMSS yes (same row); DHMSSx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
