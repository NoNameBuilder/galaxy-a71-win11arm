#!/usr/bin/env python3
"""WIFILANE46 harness: QCPD row + NULL row + Parameters row + QCPD/Parameters censuses (stdlib only).

Basis quoted: scripts/test-wifilane45.py imported (lane45) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x46), 12 cases cycling slices [0x368f0,0x369d0), [0x36c00,0x36c90),
[0x37080,0x37100) of base, mut_region kinds i%7, scratch tmp/phase-wifilane46/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane46"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane45 = _load("test_wifilane45", "test-wifilane45.py")
lane10 = lane45.lane10
uruns, mut_region, classifier_sanity = lane45.uruns, lane45.mut_region, lane45.classifier_sanity
FILES, BS, MBN2 = lane45.FILES, lane45.BS, lane45.MBN2
VERDICT = "WIFILANE46-QCPD1-PARAM2-FUZZ12-0VIOL"
QCPD_NEIGH = ((0x37088,"pd_dump_sensor_process.count"),(0x370d8,"8998"))
NULL_NEIGH = ((0x36778,"(null)"),(0x369b0,"AmssSwImagePath"))
PARAM_NEIGH = ((0x36c10,MBN2),(0x36c68,"WaitForVolStartupAppComplete"))
PAR_OFFS = [0x36c50,0xb74b0]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x46, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_count=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 sensor-count recheck
    _p, sc, _n = neigh(U, 0x37088)
    assert (sc[0],sc[1],sc[2]) == (0x37088,0x370c0,"pd_dump_sensor_process.count") and len(sc[2]) == 28, "sensor-count == lane45 (drift headline)"
    print(f"TASK1 sensor-count @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 QCPD row
    qp, qc, qn = neigh(U, 0x370c8)
    assert (qc[0],qc[1],qc[2]) == (0x370c8,0x370d0,"QCPD") and len(qc[2]) == 4, "QCPD row text/len4 exact (drift headline)"
    assert (qp, qn) == QCPD_NEIGH, "QCPD prev/next exact (U-run order)"
    assert qp == (0x37088,"pd_dump_sensor_process.count"), "QCPD prev==sensor-count@0x37088 yes exact"
    assert len(qn[1]) <= 60, "QCPD next <=60c"
    gap_q = qn[0] - 0x370c8
    assert gap_q == 0x10 == 16, "gap QCPD-next 0x10(16B) exact"
    print(f"TASK2 QCPD {qc[2]!r} len4 prev@{hex(qp[0])} {qp[1]!r} prev==sensorcount={'yes' if qp==(0x37088,'pd_dump_sensor_process.count') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 NULL row
    np_, nc, nn = neigh(U, 0x36918)
    assert (nc[0],nc[1],nc[2]) == (0x36918,0x36920,"NULL") and len(nc[2]) == 4, "NULL row @0x36918 text/len4 exact"
    assert (np_, nn) == NULL_NEIGH, "NULL prev/next exact"
    assert nn == (0x369b0,"AmssSwImagePath"), "NULL next==AmssSw@0x369b0 yes exact"
    assert len(np_[1]) <= 60, "NULL prev <=60c"
    gap_n = 0x369b0 - 0x36918
    assert gap_n == 0x98 == 152, "gap AmssSw-NULL 0x98(152B) exact"
    print(f"TASK3 NULL @{hex(nc[0])} len4 {nc[2]!r} prev@{hex(np_[0])} {np_[1][:60]!r} "
          f"next@{hex(nn[0])} {nn[1]!r} next==AmssSw={'yes' if nn==(0x369b0,'AmssSwImagePath') else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task4 Parameters row
    pp, pc, pn = neigh(U, 0x36c50)
    assert (pc[0],pc[1],pc[2]) == (0x36c50,0x36c64,"Parameters") and len(pc[2]) == 10, "Parameters row text/len10 exact (drift headline)"
    assert (pp, pn) == PARAM_NEIGH, "Parameters prev/next exact"
    assert pp == (0x36c10,MBN2), "Parameters prev==qcdsp2@0x36c10 yes exact"
    assert len(pn[1]) <= 60, "Parameters next <=60c"
    gap_p = pn[0] - 0x36c50
    assert gap_p == 0x18 == 24, "gap Parameters-next 0x18(24B) exact"
    print(f"TASK4 Parameters {pc[2]!r} len10 prev@{hex(pp[0])} prev==qcdsp2={'yes' if pp==(0x36c10,MBN2) else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task5 censuses
    qpd = [(s,t) for s,e,t in U if "QCPD" in t]
    par = [(s,t) for s,e,t in U if "Parameters" in t]
    assert qpd == [(0x370c8,"QCPD")] and len(qpd) == 1, "QCPD-containing x1 exact (candidate x1 confirmed)"
    assert [s for s,_t in par] == PAR_OFFS and len(par) == 2, "Parameters-containing x2 exact plainly actual"
    print(f"TASK5 QCPD-CS x{len(qpd)} Parameters-CS x{len(par)} offsets={[hex(s) for s,_ in par]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-45)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("null", d[0x368f0:0x369d0]), ("param", d[0x36c00:0x36c90]), ("qcpd", d[0x37080:0x37100])]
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
    print(f"FUZZ-DONE seed=0x46 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane46)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; sensorcount no drift; QCPD next=8998 gap16; NULL@36918 gap152 next=AmssSw yes; "
              f"Params next=WaitForVol gap24; QCPD1/Params2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
