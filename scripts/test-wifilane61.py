#!/usr/bin/env python3
"""WIFILANE61 harness: run@0x42202 + qccdsp row + AMSS_Child row + qccdsp census (stdlib only).

Basis quoted: scripts/test-wifilane60.py imported (lane60) for FILES, QCCDSP_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x61), 12 cases cycling slices [0x421f0,0x42220), [0xb76c0,0xb7700),
[0xb72e0,0xb7320) of base, mut_region kinds i%7, scratch tmp/phase-wifilane61/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane61"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane60 = _load("test_wifilane60", "test-wifilane60.py")
lane10 = lane60.lane10
uruns, mut_region, classifier_sanity = lane60.uruns, lane60.mut_region, lane60.classifier_sanity
FILES, BS, QCCDSP_TEXT = lane60.FILES, lane60.BS, lane60.QCCDSP_TEXT
VERDICT = "WIFILANE61-RUN42202-QCCDSP1-FUZZ12-0VIOL"
RUN_NEIGH = ((0x4217e,"CH*DJ"),(0x423ea,"2+U3-"))
QCC_NEIGH = ((0xb76c0,"CDSP"),(0xb7718,"CdspImagePath"))
CHILD_NEIGH = ((0xb72c8,"AMSS Bus 0"),(0xb7300,"PDInfo"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x61, 12, 2.0, 45.0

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
    # Task1 run4217e recheck
    _i, _p, rc, _n = neigh(U, 0x4217e)
    assert (rc[0],rc[1],rc[2]) == (0x4217e,0x42188,"CH*DJ") and len(rc[2]) == 5, "run4217e == lane60 (drift headline)"
    print(f"TASK1 run4217e @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 run@0x42202
    ri, rp, rc2, rn = neigh(U, 0x42202)
    assert (rc2[0],rc2[1],rc2[2]) == (0x42202,0x4220c,"`u aw") and len(rc2[2]) == 5, "run `u aw text/len5 exact (lane60 next-token, drift headline)"
    assert (rp, rn) == RUN_NEIGH, "run42202 prev/next exact (U-run order)"
    assert rp == (0x4217e,"CH*DJ"), "run42202 prev==run4217e yes exact"
    assert len(rn[1]) <= 60, "run42202 next <=60c"
    gap_r = rn[0] - 0x42202
    assert gap_r == 0x1e8 == 488, "gap run42202-next 0x1e8(488B) exact"
    print(f"TASK2 run {rc2[2]!r} len5 prev@{hex(rp[0])} {rp[1]!r} prev==run4217e={'yes' if rp==(0x4217e,'CH*DJ') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 qccdsp row
    qi, qp, qc, qn = neigh(U, 0xb76d8)
    assert (qc[0],qc[1],qc[2]) == (0xb76d8,0xb7716,QCCDSP_TEXT) and len(qc[2]) == 31, "qccdsp row text/len31 exact (drift headline)"
    assert (qp, qn) == QCC_NEIGH, "qccdsp prev/next exact"
    assert qp == (0xb76c0,"CDSP"), "qccdsp prev==CDSPshort@0xb76c0 yes exact"
    assert len(qn[1]) <= 60, "qccdsp next <=60c"
    gap_q = qn[0] - 0xb76d8
    assert gap_q == 0x40 == 64, "gap qccdsp-next 0x40(64B) exact"
    print(f"TASK3 qccdsp {qc[2]!r} len31 prev@{hex(qp[0])} {qp[1]!r} prev==CDSPshort={'yes' if qp==(0xb76c0,'CDSP') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task4 AMSS_Child row
    ci, cp, cc, cn = neigh(U, 0xb72e0)
    assert (cc[0],cc[1],cc[2]) == (0xb72e0,0xb72fc,"AMSS_Child%02u") and len(cc[2]) == 14, "AMSS_Child row @0xb72e0 text/len14 exact"
    assert (cp, cn) == CHILD_NEIGH, "AMSS_Child prev/next exact"
    assert cn == (0xb7300,"PDInfo"), "AMSS_Child next==PDInfo@0xb7300 yes exact"
    assert cc[2].count("%02u") == 1, "%02u substring count x1 exact plainly numbers"
    assert len(cp[1]) <= 60, "AMSS_Child prev <=60c"
    gap_c = 0xb7300 - 0xb72e0
    assert gap_c == 0x20 == 32, "gap PDInfo-AMSSChild 0x20(32B) exact"
    print(f"TASK4 AMSS_Child @{hex(cc[0])} len14 {cc[2]!r} pct02u={cc[2].count('%02u')} prev@{hex(cp[0])} {cp[1][:60]!r} "
          f"next@{hex(cn[0])} {cn[1]!r} next==PDInfo={'yes' if cn==(0xb7300,'PDInfo') else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 qccdsp census
    qc_ = [(s,t) for s,e,t in U if "qccdsp" in t]
    assert qc_ == [(0xb76d8,QCCDSP_TEXT)] and len(qc_) == 1, "qccdsp-containing x1 exact (candidate x1 confirmed)"
    assert (0xb76d8,QCCDSP_TEXT) in qc_, "@0xb76d8 membership yes"
    print(f"TASK5 qccdsp-CS x{len(qc_)} @b76d8-membership={'yes' if (0xb76d8,QCCDSP_TEXT) in qc_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-60)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("run42202", d[0x421f0:0x42220]), ("qccdsp", d[0xb76c0:0xb7700]), ("amsschild", d[0xb72e0:0xb7320])]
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
    print(f"FUZZ-DONE seed=0x61 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane61)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; run4217e no drift; run42202 next=2U3 gap488; qccdsp next=CdspImage gap64; "
              f"AMSSChild@b72e0 gap32 next=PDInfo yes pct02ux1; qccdspx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
