#!/usr/bin/env python3
"""WIFILANE154 harness: DebugSS row FULL + SubC-last recheck + NextOfDebugSS row + DebugSS census (stdlib only).

Basis quoted: scripts/test-wifilane153.py imported (lane153) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfDebugSS@0xb7868 (DisableTimeoutForWaitStates) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD6), 12 cases cycling slices [0xb7838,0xb7858), [0xbdfe4,0xbee60),
[0xb7858,0xb7888) of base, mut_region kinds i%7, scratch tmp/phase-wifilane154/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane154"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane153 = _load("test_wifilane153", "test-wifilane153.py")
lane10 = lane153.lane10
uruns, mut_region, classifier_sanity = lane153.uruns, lane153.mut_region, lane153.classifier_sanity
FILES, BS = lane153.FILES, lane153.BS
VERDICT = "WIFILANE154-DEBUGSS1-SUBCLAST154-FUZZ12-0VIOL"
DBG154_NEIGH = ((0xb7838,"EtwUnregister"),(0xb7868,"DisableTimeoutForWaitStates"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD6, 12, 2.0, 45.0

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
    # Task1 EtwUnregister recheck
    _i, _p, uc, _n = neigh(U, 0xb7838)
    assert (uc[0],uc[1],uc[2]) == (0xb7838,0xb7852,"EtwUnregister") and len(uc[2]) == 13, "EtwUnregister == lane153 (drift headline)"
    print(f"TASK1 EtwUnregister @{hex(uc[0])} len{len(uc[2])} MATCH")
    # Task2 DebugSS row FULL
    di, dp, dc, dn = neigh(U, 0xb7858)
    assert (dc[0],dc[1],dc[2]) == (0xb7858,0xb7866,"DebugSS") and len(dc[2]) == 7, "DebugSS row text/len7 exact (drift headline)"
    assert (dp, dn) == DBG154_NEIGH, "DebugSS prev/next exact (whole-file U-run order)"
    assert dp == (0xb7838,"EtwUnregister"), "DebugSS prev==EtwUnregister@0xb7838 yes exact"
    assert len(dn[1]) <= 60, "DebugSS next <=60c"
    gap_d = dn[0] - 0xb7858
    assert gap_d == 0x10 == 16, "gap DebugSS-next 0x10(16B) exact"
    print(f"TASK2 DebugSS {dc[2]!r} len7 prev@{hex(dp[0])} {dp[1]!r} prev==EtwUnregister={'yes' if dp==(0xb7838,'EtwUnregister') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 SubC-last recheck (lane153 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-153 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane153 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-DebugSS row (same row @0xb7868, re-derived via DisableTimeoutForWaitStates neighbours)
    ni, np2, nc2, nn2 = neigh(U, 0xb7868)
    assert np2 == (0xb7858,"DebugSS"), "NextOfDebugSS prev==DebugSS@0xb7858 plainly actual (same row as Task2 next)"
    assert (nc2[0],nc2[1],nc2[2]) == (0xb7868,0xb789e,"DisableTimeoutForWaitStates") and len(nc2[2]) == 27, "NextOfDebugSS row @0xb7868 text/len27 exact"
    assert nn2 == (0xb7958,"FASTRPC"), "DisableTimeoutForWaitStates next==FASTRPC (basis)"
    assert len(nc2[2]) <= 60, "NextOfDebugSS text <=60c"
    gap_n = 0xb7868 - 0xb7858
    assert gap_n == 0x10 == 16, "gap NextOfDebugSS-DebugSS 0x10(16B) exact"
    print(f"TASK4 NextOfDebugSS @{hex(nc2[0])} len27 {nc2[2]!r} prev@{hex(np2[0])} {np2[1]!r} prev==DebugSS={'yes' if np2==(0xb7858,'DebugSS') else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 DebugSS census (containing CS)
    dd = [(s,t) for s,e,t in U if "DebugSS" in t]
    assert dd == [(0xb7858,"DebugSS")] and len(dd) == 1, "DebugSS-containing x1 exact plainly actual"
    assert (0xb7858,"DebugSS") in dd, "@0xb7858 membership yes"
    print(f"TASK5 DebugSS-CS x{len(dd)} @b7858-membership={'yes' if (0xb7858,'DebugSS') in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-153)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("debugss154", d[0xb7838:0xb7858]), ("subcl154", d[0xbdfe4:0xbee60]), ("nextdebugss", d[0xb7858:0xb7888])]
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
    print(f"FUZZ-DONE seed=0xD6 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane154)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; EtwUnregister no drift; DebugSS next=DisableTimeoutForWaitStates gap16; SubClast next=None gap=n/a; "
              f"NextOfDebugSS@b7868 DisableTimeoutForWaitStates gap16 prev=DebugSS yes (same row); DebugSSx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
