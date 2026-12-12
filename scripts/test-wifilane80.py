#!/usr/bin/env python3
"""WIFILANE80 harness: QCOM row + Information row + Resources row + QCOM census (stdlib only).

Basis quoted: scripts/test-wifilane79.py imported (lane79) for FILES, TAUDIO_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order, whole-file); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x80), 12 cases cycling slices [0xb6ba0,0xb6bd0), [0xb97c0,0xb97f0),
[0xb7010,0xb7040) of base, mut_region kinds i%7, scratch tmp/phase-wifilane80/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane80"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane79 = _load("test_wifilane79", "test-wifilane79.py")
lane10 = lane79.lane10
uruns, mut_region, classifier_sanity = lane79.uruns, lane79.mut_region, lane79.classifier_sanity
FILES, BS, TAUDIO_TEXT = lane79.FILES, lane79.BS, lane79.TAUDIO_TEXT
VERDICT = "WIFILANE80-QCOM1-INFORMATION-FUZZ12-0VIOL"
QCOM_NEIGH = ((0xb6b9e,TAUDIO_TEXT),(0xb6c20,"ADSP"))
INFO80_NEIGH = ((0xb97c0,"Error"),(0xb97f4,"System"))
RES_NEIGH = ((0xb7018,"AMSS"),(0xb7040,"BinaryPath"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x80, 12, 2.0, 45.0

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
    # Task1 tAUDIO recheck
    _i, _p, tc, _n = neigh(U, 0xb6b9e)
    assert (tc[0],tc[1],tc[2]) == (0xb6b9e,0xb6bbe,TAUDIO_TEXT) and len(tc[2]) == 16, "tAUDIO == lane79 (drift headline)"
    print(f"TASK1 tAUDIO @{hex(tc[0])} len{len(tc[2])} MATCH")
    # Task2 QCOM row
    qi, qp, qc, qn = neigh(U, 0xb6bc0)
    assert (qc[0],qc[1],qc[2]) == (0xb6bc0,0xb6bc8,"QCOM") and len(qc[2]) == 4, "QCOM row text/len4 exact (drift headline)"
    assert (qp, qn) == QCOM_NEIGH, "QCOM prev/next exact (whole-file U-run order)"
    assert qp == (0xb6b9e,TAUDIO_TEXT), "QCOM prev==tAUDIO@0xb6b9e yes exact"
    assert len(qn[1]) <= 60, "QCOM next <=60c"
    gap_q = qn[0] - 0xb6bc0
    assert gap_q == 0x60 == 96, "gap QCOM-next 0x60(96B) exact"
    print(f"TASK2 QCOM {qc[2]!r} len4 prev@{hex(qp[0])} {qp[1]!r} prev==tAUDIO={'yes' if qp==(0xb6b9e,TAUDIO_TEXT) else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 Information row
    ii, ip, ic, in_ = neigh(U, 0xb97d4)
    assert (ic[0],ic[1],ic[2]) == (0xb97d4,0xb97ea,"Information") and len(ic[2]) == 11, "Information row text/len11 exact (drift headline)"
    assert (ip, in_) == INFO80_NEIGH, "Information prev/next exact"
    assert ip == (0xb97c0,"Error"), "Information prev==Error@0xb97c0 yes exact"
    assert len(in_[1]) <= 60, "Information next <=60c"
    gap_i = in_[0] - 0xb97d4
    assert gap_i == 0x20 == 32, "gap Information-next 0x20(32B) exact"
    print(f"TASK3 Information {ic[2]!r} len11 prev@{hex(ip[0])} {ip[1]!r} prev==Error={'yes' if ip==(0xb97c0,'Error') else 'no'} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task4 Resources row
    ri, rp, rc, rn = neigh(U, 0xb7028)
    assert (rc[0],rc[1],rc[2]) == (0xb7028,0xb703a,"Resources") and len(rc[2]) == 9, "Resources row @0xb7028 text/len9 exact"
    assert (rp, rn) == RES_NEIGH, "Resources prev/next exact"
    assert rn == (0xb7040,"BinaryPath"), "Resources next==BinaryPath@0xb7040 yes exact"
    assert len(rp[1]) <= 60, "Resources prev <=60c"
    gap_r = 0xb7040 - 0xb7028
    assert gap_r == 0x18 == 24, "gap BinaryPath-Resources 0x18(24B) exact"
    print(f"TASK4 Resources @{hex(rc[0])} len9 {rc[2]!r} prev@{hex(rp[0])} {rp[1][:60]!r} "
          f"next@{hex(rn[0])} {rn[1]!r} next==BinaryPath={'yes' if rn==(0xb7040,'BinaryPath') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 QCOM census
    qc_ = [(s,t) for s,e,t in U if "QCOM" in t]
    assert qc_ == [(0xb6bc0,"QCOM")] and len(qc_) == 1, "QCOM-containing x1 exact plainly actual"
    assert (0xb6bc0,"QCOM") in qc_, "@0xb6bc0 membership yes"
    print(f"TASK5 QCOM-CS x{len(qc_)} @b6bc0-membership={'yes' if (0xb6bc0,'QCOM') in qc_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-79)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qcom", d[0xb6ba0:0xb6bd0]), ("information", d[0xb97c0:0xb97f0]), ("resources", d[0xb7010:0xb7040])]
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
    print(f"FUZZ-DONE seed=0x80 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane80)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; tAUDIO no drift; QCOM next=ADSP gap96; Information next=System gap32; "
              f"Resources@b7028 gap24 next=BinaryPath yes; QCOMx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
