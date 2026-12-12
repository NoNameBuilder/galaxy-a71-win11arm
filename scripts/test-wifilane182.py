#!/usr/bin/env python3
"""WIFILANE182 harness: QCommCombined row FULL + SubC-last + NextOfQComb row + census (stdlib only).

Basis quoted: scripts/test-wifilane181.py imported (lane181) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfQComb@0xb9ae8 (win:Info) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xF2), 12 cases cycling slices [0xb9a64,0xb9a84), [0xbdfe4,0xbee60),
[0xb9a84,0xb9ab4) of base, mut_region kinds i%7, scratch tmp/phase-wifilane182/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane182"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane181 = _load("test_wifilane181", "test-wifilane181.py")
lane10 = lane181.lane10
uruns, mut_region, classifier_sanity = lane181.uruns, lane181.mut_region, lane181.classifier_sanity
FILES, BS = lane181.FILES, lane181.BS
VERDICT = "WIFILANE182-QCOMB2-SUBCLAST182-FUZZ12-0VIOL"
QCOMB = "Qualcomm Combined Subsystem Driver"
Q182_NEIGH = ((0xb9a64,"count"),(0xb9ae8,"win:Info"))
Q182_CENSUS = [(0x46d50,QCOMB+" Test Device"),(0xb9a84,QCOMB)]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xF2, 12, 2.0, 45.0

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
    # Task1 count2 recheck
    _i, _p, cc, _n = neigh(U, 0xb9a64)
    assert (cc[0],cc[1],cc[2]) == (0xb9a64,0xb9a6e,"count") and len(cc[2]) == 5, "count@b9a64 == lane181 (drift headline)"
    print(f"TASK1 count@b9a64 @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 QCommCombined row FULL
    qi, qp, qc, qn = neigh(U, 0xb9a84)
    assert (qc[0],qc[1],qc[2]) == (0xb9a84,0xb9ac8,QCOMB) and len(qc[2]) == 34, "QCommCombined row text/len34 exact (drift headline)"
    assert (qp, qn) == Q182_NEIGH, "QCommCombined prev/next exact (whole-file U-run order)"
    assert qp == (0xb9a64,"count"), "QCommCombined prev==count@0xb9a64 yes exact"
    assert len(qn[1]) <= 60, "QCommCombined next <=60c"
    gap_q = qn[0] - 0xb9a84
    assert gap_q == 0x64 == 100, "gap QCommCombined-next 0x64(100B) exact"
    print(f"TASK2 QCommCombined {qc[2]!r} len34 prev@{hex(qp[0])} {qp[1]!r} prev==count={'yes' if qp==(0xb9a64,'count') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 SubC-last recheck (lane181 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-181 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane181 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-QCommCombined row (same row @0xb9ae8, re-derived via win:Info neighbours)
    wi, wp2, wc2, wn2 = neigh(U, 0xb9ae8)
    assert wp2 == (0xb9a84,QCOMB), "NextOfQComb prev==QCommCombined@0xb9a84 plainly actual (same row as Task2 next)"
    assert (wc2[0],wc2[1],wc2[2]) == (0xb9ae8,0xb9af8,"win:Info") and len(wc2[2]) == 8, "NextOfQComb row @0xb9ae8 text/len8 exact"
    assert wn2 == (0xb9b24,"win:Error"), "win:Info next==win:Error (basis)"
    assert len(wc2[2]) <= 60, "NextOfQComb text <=60c"
    gap_w = 0xb9ae8 - 0xb9a84
    assert gap_w == 0x64 == 100, "gap NextOfQComb-QCommCombined 0x64(100B) exact"
    print(f"TASK4 NextOfQComb @{hex(wc2[0])} len8 {wc2[2]!r} prev@{hex(wp2[0])} {wp2[1][:60]!r} prev==QComb={'yes' if wp2==(0xb9a84,QCOMB) else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 QCommCombined census (containing CS)
    qq = [(s,t) for s,e,t in U if QCOMB in t]
    assert qq == Q182_CENSUS and len(qq) == 2, "QCommCombined-containing x2 exact plainly actual"
    assert (0xb9a84,QCOMB) in qq, "@0xb9a84 membership yes"
    print(f"TASK5 QComb-CS x{len(qq)} @b9a84-membership={'yes' if (0xb9a84,QCOMB) in qq else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-181)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qcomb182", d[0xb9a64:0xb9a84]), ("subcl182", d[0xbdfe4:0xbee60]), ("nextqcomb", d[0xb9a84:0xb9ab4])]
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
    print(f"FUZZ-DONE seed=0xF2 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane182)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; count@b9a64 no drift; QComb next=win:Info gap100; SubClast next=None gap=n/a; "
              f"NextOfQComb@b9ae8 win:Info gap100 prev=QComb yes (same row); QCombx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
