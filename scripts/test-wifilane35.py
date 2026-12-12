#!/usr/bin/env python3
"""WIFILANE35 harness: QMIDeviceName row+census + AMSS@0x46978 + AMSS-exact x3 (stdlib only).

Basis quoted: scripts/test-wifilane34.py imported (lane34) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS; AMSS_EXACT_OFFS via lane25 basis chain
(lane34.lane33...lane25) re-derived plainly. Method stated: censuses = uruns CS substring /
exact-text; neighbors = adjacent uruns file-order. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x35), 12 cases cycling slices [0x36d00,0x36e00) and [0x46900,0x46a00)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane35/. Checks: readback, classifier
sanity, uruns bound n*8<=len, VLMT-count bounded, elapsed<=2s, wall<=45s. Baseline
VLMT-containing count 1 asserted (seed flips 1->2 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane35"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane34 = _load("test_wifilane34", "test-wifilane34.py")
lane10 = lane34.lane10
uruns, mut_region, classifier_sanity = lane34.uruns, lane34.mut_region, lane34.classifier_sanity
FILES, BS = lane34.FILES, lane34.BS
VERDICT = "WIFILANE35-QMI1-AMSS3-FUZZ12-0VIOL"
QMI_NEIGH = ((0x36d08,"VLMT"),(0x36d40,"NumChildren"))
AMSS_NEIGH = ((0x42486,"V_#Wa"),(0x46988,"AMSS_MPTM"))
AMSS_OFFS = [0x36ac8,0x46978,0xb7018]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x35, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_vlmt=1):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 VLMT recheck
    _p, vc, _n = neigh(U, 0x36d08)
    assert (vc[0],vc[1],vc[2]) == (0x36d08,0x36d10,"VLMT") and len(vc[2]) == 4, "VLMT row == lane34 (drift headline)"
    print(f"TASK1 VLMT @{hex(vc[0])} len{len(vc[2])} MATCH")
    # Task2 QMIDeviceName row
    qp, qc, qn = neigh(U, 0x36d18)
    assert (qc[0],qc[1],qc[2]) == (0x36d18,0x36d32,"QMIDeviceName") and len(qc[2]) == 13, "QMIDeviceName row text/len13 exact (drift headline)"
    assert (qp, qn) == QMI_NEIGH, "QMIDeviceName prev/next exact"
    assert qp == (0x36d08,"VLMT"), "QMI prev==VLMT@0x36d08 yes exact"
    assert len(qn[1]) <= 60, "QMI next <=60c"
    gap_q = qn[0] - 0x36d18
    assert gap_q == 0x28 == 40, "gap QMI-next 0x28(40B) exact"
    print(f"TASK2 QMIDeviceName {qc[2]!r} len13 prev@{hex(qp[0])} {qp[1]!r} prev==VLMT={'yes' if qp==(0x36d08,'VLMT') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 census
    qd = [(s,t) for s,e,t in U if "QMIDeviceName" in t]
    qq = [(s,t) for s,e,t in U if "QMI" in t]
    assert qd == [(0x36d18,"QMIDeviceName")] and len(qd) == 1, "QMIDeviceName-containing x1 exact (candidate confirmed)"
    assert qq == [(0x36d18,"QMIDeviceName")] and len(qq) == 1, "QMI-containing x1 exact plainly"
    print(f"TASK3 QMIDeviceName x{len(qd)} QMI-containing x{len(qq)}:")
    for s,t in qd[:5]: print(f"  QMIDEV {hex(s)} len={len(t)} {t!r}")
    for s,t in qq[:5]: print(f"  QMI {hex(s)} len={len(t)} {t!r}")
    # Task4 AMSS@0x46978 row
    ap, ac, an = neigh(U, 0x46978)
    assert (ac[0],ac[1],ac[2]) == (0x46978,0x46980,"AMSS") and len(ac[2]) == 4, "AMSS@46978 row text/len4 exact (drift headline)"
    assert (ap, an) == AMSS_NEIGH, "AMSS@46978 prev/next exact (U-run order)"
    assert ap == (0x42486,"V_#Wa"), "AMSS prev==V_#Wa@0x42486 yes exact"
    assert len(an[1]) <= 60, "AMSS next <=60c"
    gap_a = an[0] - 0x46978
    assert gap_a == 0x10 == 16, "gap AMSS-next 0x10(16B) exact"
    print(f"TASK4 AMSS {ac[2]!r} len4 prev@{hex(ap[0])} {ap[1]!r} prev==Vwa={'yes' if ap==(0x42486,'V_#Wa') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task5 AMSS-exact x3 recheck
    am = [s for s,e,t in U if t == "AMSS"]
    assert am == AMSS_OFFS and len(am) == 3, "AMSS-exact x3 offsets exact (lane25 candidates plainly actual)"
    diffs = [am[i+1]-am[i] for i in range(len(am)-1)]
    assert diffs == [65200,460448] == [0xfeb0,0x706a0], "AMSS consecutive diffs 65200/460448 exact"
    print(f"TASK5 AMSS-exact x{len(am)} offsets={[hex(s) for s in am]} diffs={diffs} {[hex(x) for x in diffs]}")
    # baseline VLMT count
    vl = [(s,t) for s,e,t in U if "VLMT" in t]
    assert len(vl) == expect_vlmt, f"VLMT-containing x{expect_vlmt} (seed mutates this)"
    assert vl == [(0x36d08,"VLMT")], "VLMT-containing x1 exact (lane34)"
    print(f"  VLMT-BASELINE x{len(vl)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qmi", d[0x36d00:0x36e00]), ("amss", d[0x46900:0x46a00])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            nv = sum(1 for _s,_e,_enc,t in U if "VLMT" in t)
            assert 0 <= nv <= len(U), "VLMT slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} vlmt={nv} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x35 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated VLMT count 1->2\n")
            check_census(expect_vlmt=2)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane35)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; VLMT no drift; QMI next=NumChildren gap40; QMI1/QMIDEV1; "
              f"AMSS46978 next=AMSS_MPTM gap16; AMSSx3 diffs65200/460448; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
