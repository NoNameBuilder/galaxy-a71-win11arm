#!/usr/bin/env python3
"""WIFILANE92 harness: qcadsp row FULL + Data3 row + PrevOfLoadTimer row + qcadsp census (stdlib only).

Basis quoted: scripts/test-wifilane91.py imported (lane91) for FILES, QCADSP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: qcadsp@0xb6e78 IS prev-of-LoadTimer row (Task4 recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x92), 12 cases cycling slices [0xb6e20,0xb6e88), [0xb99dc,0xb9a05),
[0xb6e88,0xb6eb8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane92/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane92"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane91 = _load("test_wifilane91", "test-wifilane91.py")
lane10 = lane91.lane10
uruns, mut_region, classifier_sanity = lane91.uruns, lane91.mut_region, lane91.classifier_sanity
FILES, BS, QCADSP_TEXT = lane91.FILES, lane91.BS, lane91.QCADSP_TEXT
VERDICT = "WIFILANE92-QCADSP1-DATA3B-FUZZ12-0VIOL"
SUBSYTEM_TEXT = "SubsytemRestartCrashDetection"
QC67_NEIGH = ((0xb6e20,SUBSYTEM_TEXT),(0xb6eb8,"LoadTimer"))
QCADSP_NEIGH = ((0xb6e20,SUBSYTEM_TEXT),(0xb6eb8,"LoadTimer"))
DATA92_NEIGH = ((0xb99dc,"data"),(0xb9a08,"Name"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x92, 12, 2.0, 45.0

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
    # Task1 Subsytem recheck
    _i, _p, sc, _n = neigh(U, 0xb6e20)
    assert (sc[0],sc[1],sc[2]) == (0xb6e20,0xb6e5a,SUBSYTEM_TEXT) and len(sc[2]) == 29, "Subsytem == lane91 (drift headline)"
    print(f"TASK1 Subsytem @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 qcadsp row FULL
    qi, qp, qc, qn = neigh(U, 0xb6e78)
    assert (qc[0],qc[1],qc[2]) == (0xb6e78,0xb6eb6,QCADSP_TEXT) and len(qc[2]) == 31, "qcadsp row text/len31 exact (drift headline)"
    assert (qp, qn) == QCADSP_NEIGH, "qcadsp prev/next exact (whole-file U-run order)"
    assert qp == (0xb6e20,SUBSYTEM_TEXT), "qcadsp prev==Subsytem@0xb6e20 yes exact"
    assert len(qn[1]) <= 60, "qcadsp next <=60c"
    gap_q = qn[0] - 0xb6e78
    assert gap_q == 0x40 == 64, "gap qcadsp-next 0x40(64B) exact"
    print(f"TASK2 qcadsp {qc[2]!r} len31 prev@{hex(qp[0])} {qp[1]!r} prev==Subsytem={'yes' if qp==(0xb6e20,SUBSYTEM_TEXT) else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 Data3 row
    di, dp, dc, dn = neigh(U, 0xb99f5)
    assert (dc[0],dc[1],dc[2]) == (0xb99f5,0xb99fd,"Data") and len(dc[2]) == 4, "Data3 row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA92_NEIGH, "Data3 prev/next exact"
    assert dp == (0xb99dc,"data"), "Data3 prev==data3@0xb99dc yes exact"
    assert len(dn[1]) <= 60, "Data3 next <=60c"
    gap_d = dn[0] - 0xb99f5
    assert gap_d == 0x13 == 19, "gap Data3-next 0x13(19B) exact"
    print(f"TASK3 Data3 {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==data3={'yes' if dp==(0xb99dc,'data') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 Prev-of-LoadTimer row (same row @0xb6e78, re-derived via LoadTimer neighbours)
    li, lp2, lc2, ln2 = neigh(U, 0xb6eb8)
    assert lp2 == (0xb6e78,QCADSP_TEXT), "PrevOfLoadTimer == qcadsp@0xb6e78 plainly actual (same row as Task2)"
    assert ln2 == (0xb6ed0,"IsBugCheckEnabled"), "LoadTimer next==IsBugCheckEnabled (basis)"
    gap_l = 0xb6eb8 - 0xb6e78
    assert gap_l == 0x40 == 64, "gap LoadTimer-PrevOfLoadTimer 0x40(64B) exact"
    print(f"TASK4 PrevOfLoadTimer @{hex(lp2[0])} len{len(lp2[1])} {lp2[1]!r} next==LoadTimer={'yes' if lp2==(0xb6e78,QCADSP_TEXT) else 'no'} gap={hex(gap_l)}({gap_l}B)")
    # Task5 qcadsp.mbn census
    qc_ = [(s,t) for s,e,t in U if "qcadsp.mbn" in t]
    assert qc_ == [(0xb6e78,QCADSP_TEXT)] and len(qc_) == 1, "qcadsp-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6e78,QCADSP_TEXT) in qc_, "@0xb6e78 membership yes"
    print(f"TASK5 qcadsp-CS x{len(qc_)} @b6e78-membership={'yes' if (0xb6e78,QCADSP_TEXT) in qc_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-91)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qcadsp92", d[0xb6e20:0xb6e88]), ("data3b", d[0xb99dc:0xb9a05]), ("prevload", d[0xb6e88:0xb6eb8])]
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
    print(f"FUZZ-DONE seed=0x92 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane92)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Subsytem no drift; qcadsp next=LoadTimer gap64; Data3 next=Name gap19; "
              f"PrevOfLoadTimer@b6e78 gap64 next=LoadTimer yes (same row); qcadspx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
