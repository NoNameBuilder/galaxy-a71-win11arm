#!/usr/bin/env python3
"""WIFILANE156 harness: FASTRPC row FULL + SubC-last recheck + NextOfFASTRPC row + FASTRPC census (stdlib only).

Basis quoted: scripts/test-wifilane155.py imported (lane155) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfFASTRPC@0xb7968 (TFTP) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD8), 12 cases cycling slices [0xb7868,0xb7958), [0xbdfe4,0xbee60),
[0xb7958,0xb7988) of base, mut_region kinds i%7, scratch tmp/phase-wifilane156/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane156"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane155 = _load("test_wifilane155", "test-wifilane155.py")
lane10 = lane155.lane10
uruns, mut_region, classifier_sanity = lane155.uruns, lane155.mut_region, lane155.classifier_sanity
FILES, BS = lane155.FILES, lane155.BS
VERDICT = "WIFILANE156-FASTRPC1-SUBCLAST156-FUZZ12-0VIOL"
FR156_NEIGH = ((0xb7868,"DisableTimeoutForWaitStates"),(0xb7968,"TFTP"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD8, 12, 2.0, 45.0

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
    # Task1 DisableTimeoutForWaitStates recheck
    _i, _p, dc, _n = neigh(U, 0xb7868)
    assert (dc[0],dc[1],dc[2]) == (0xb7868,0xb789e,"DisableTimeoutForWaitStates") and len(dc[2]) == 27, "DisableTimeoutForWaitStates == lane155 (drift headline)"
    print(f"TASK1 DisableTimeoutForWaitStates @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 FASTRPC row FULL
    fi, fp, fc, fn = neigh(U, 0xb7958)
    assert (fc[0],fc[1],fc[2]) == (0xb7958,0xb7966,"FASTRPC") and len(fc[2]) == 7, "FASTRPC row text/len7 exact (drift headline)"
    assert (fp, fn) == FR156_NEIGH, "FASTRPC prev/next exact (whole-file U-run order)"
    assert fp == (0xb7868,"DisableTimeoutForWaitStates"), "FASTRPC prev==DisableTimeoutForWaitStates@0xb7868 yes exact"
    assert len(fn[1]) <= 60, "FASTRPC next <=60c"
    gap_f = fn[0] - 0xb7958
    assert gap_f == 0x10 == 16, "gap FASTRPC-next 0x10(16B) exact"
    print(f"TASK2 FASTRPC {fc[2]!r} len7 prev@{hex(fp[0])} {fp[1]!r} prev==DisableTimeoutForWaitStates={'yes' if fp==(0xb7868,'DisableTimeoutForWaitStates') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task3 SubC-last recheck (lane155 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-155 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane155 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-FASTRPC row (same row @0xb7968, re-derived via TFTP neighbours)
    ti, tp2, tc2, tn2 = neigh(U, 0xb7968)
    assert tp2 == (0xb7958,"FASTRPC"), "NextOfFASTRPC prev==FASTRPC@0xb7958 plainly actual (same row as Task2 next)"
    assert (tc2[0],tc2[1],tc2[2]) == (0xb7968,0xb7970,"TFTP") and len(tc2[2]) == 4, "NextOfFASTRPC row @0xb7968 text/len4 exact"
    assert tn2 == (0xb79de,"nTestMode"), "TFTP next==nTestMode (basis)"
    assert len(tc2[2]) <= 60, "NextOfFASTRPC text <=60c"
    gap_t = 0xb7968 - 0xb7958
    assert gap_t == 0x10 == 16, "gap NextOfFASTRPC-FASTRPC 0x10(16B) exact"
    print(f"TASK4 NextOfFASTRPC @{hex(tc2[0])} len4 {tc2[2]!r} prev@{hex(tp2[0])} {tp2[1]!r} prev==FASTRPC={'yes' if tp2==(0xb7958,'FASTRPC') else 'no'} gap={hex(gap_t)}({gap_t}B)")
    # Task5 FASTRPC census (containing CS)
    ff = [(s,t) for s,e,t in U if "FASTRPC" in t]
    assert ff == [(0xb7958,"FASTRPC")] and len(ff) == 1, "FASTRPC-containing x1 exact plainly actual"
    assert (0xb7958,"FASTRPC") in ff, "@0xb7958 membership yes"
    print(f"TASK5 FASTRPC-CS x{len(ff)} @b7958-membership={'yes' if (0xb7958,'FASTRPC') in ff else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-155)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("fastrpc156", d[0xb7868:0xb7958]), ("subcl156", d[0xbdfe4:0xbee60]), ("nextfastrpc", d[0xb7958:0xb7988])]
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
    print(f"FUZZ-DONE seed=0xD8 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane156)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DisableTimeoutForWaitStates no drift; FASTRPC next=TFTP gap16; SubClast next=None gap=n/a; "
              f"NextOfFASTRPC@b7968 TFTP gap16 prev=FASTRPC yes (same row); FASTRPCx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
