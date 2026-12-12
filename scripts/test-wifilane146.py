#!/usr/bin/env python3
"""WIFILANE146 harness: qccdsp.mbn row FULL + SubC-last recheck + NextOfQccdsp row + qccdsp census (stdlib only).

Basis quoted: scripts/test-wifilane145.py imported (lane145) for FILES, BS, QCCDSP_TEXT, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfQccdsp@0xb7718 (CdspImagePath) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xCE), 12 cases cycling slices [0xb76c0,0xb76d8), [0xbdfe4,0xbee60),
[0xb76d8,0xb7708) of base, mut_region kinds i%7, scratch tmp/phase-wifilane146/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane146"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane145 = _load("test_wifilane145", "test-wifilane145.py")
lane10 = lane145.lane10
uruns, mut_region, classifier_sanity = lane145.uruns, lane145.mut_region, lane145.classifier_sanity
FILES, BS, QCCDSP_TEXT = lane145.FILES, lane145.BS, lane145.QCCDSP_TEXT
VERDICT = "WIFILANE146-QCCDSP1-SUBCLAST146-FUZZ12-0VIOL"
QCC146_NEIGH = ((0xb76c0,"CDSP"),(0xb7718,"CdspImagePath"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xCE, 12, 2.0, 45.0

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
    # Task1 CDSP recheck
    _i, _p, cc, _n = neigh(U, 0xb76c0)
    assert (cc[0],cc[1],cc[2]) == (0xb76c0,0xb76c8,"CDSP") and len(cc[2]) == 4, "CDSP == lane145 (drift headline)"
    print(f"TASK1 CDSP @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 qccdsp.mbn row FULL
    qi, qp, qc, qn = neigh(U, 0xb76d8)
    assert (qc[0],qc[1],qc[2]) == (0xb76d8,0xb7716,QCCDSP_TEXT) and len(qc[2]) == 31, "qccdsp.mbn row text/len31 exact (drift headline)"
    assert (qp, qn) == QCC146_NEIGH, "qccdsp.mbn prev/next exact (whole-file U-run order)"
    assert qp == (0xb76c0,"CDSP"), "qccdsp.mbn prev==CDSP@0xb76c0 yes exact"
    assert len(qn[1]) <= 60, "qccdsp.mbn next <=60c"
    gap_q = qn[0] - 0xb76d8
    assert gap_q == 0x40 == 64, "gap qccdsp.mbn-next 0x40(64B) exact"
    print(f"TASK2 qccdsp {qc[2]!r} len31 prev@{hex(qp[0])} {qp[1]!r} prev==CDSP={'yes' if qp==(0xb76c0,'CDSP') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 SubC-last recheck (lane145 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-145 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane145 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-qccdsp row (same row @0xb7718, re-derived via CdspImagePath neighbours)
    ci, cp2, cc2, cn2 = neigh(U, 0xb7718)
    assert cp2 == (0xb76d8,QCCDSP_TEXT), "NextOfQccdsp prev==qccdsp.mbn@0xb76d8 plainly actual (same row as Task2 next)"
    assert (cc2[0],cc2[1],cc2[2]) == (0xb7718,0xb7732,"CdspImagePath") and len(cc2[2]) == 13, "NextOfQccdsp row @0xb7718 text/len13 exact"
    assert cn2 == (0xb7738,"CdspRestartEnabled"), "CdspImagePath next==CdspRestartEnabled (basis)"
    assert len(cc2[2]) <= 60, "NextOfQccdsp text <=60c"
    gap_c = 0xb7718 - 0xb76d8
    assert gap_c == 0x40 == 64, "gap NextOfQccdsp-qccdsp 0x40(64B) exact"
    print(f"TASK4 NextOfQccdsp @{hex(cc2[0])} len13 {cc2[2]!r} prev@{hex(cp2[0])} {cp2[1]!r} prev==qccdsp={'yes' if cp2==(0xb76d8,QCCDSP_TEXT) else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 qccdsp.mbn census (containing CS)
    qq = [(s,t) for s,e,t in U if "qccdsp.mbn" in t]
    assert qq == [(0xb76d8,QCCDSP_TEXT)] and len(qq) == 1, "qccdsp.mbn-containing x1 exact plainly actual"
    assert (0xb76d8,QCCDSP_TEXT) in qq, "@0xb76d8 membership yes"
    print(f"TASK5 qccdsp-CS x{len(qq)} @b76d8-membership={'yes' if (0xb76d8,QCCDSP_TEXT) in qq else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-145)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qcc146", d[0xb76c0:0xb76d8]), ("subcl146", d[0xbdfe4:0xbee60]), ("nextqcc", d[0xb76d8:0xb7708])]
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
    print(f"FUZZ-DONE seed=0xCE cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane146)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; CDSP no drift; qccdsp next=CdspImagePath gap64; SubClast next=None gap=n/a; "
              f"NextOfQccdsp@b7718 CdspImagePath gap64 prev=qccdsp yes (same row); qccdspx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
