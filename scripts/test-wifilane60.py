#!/usr/bin/env python3
"""WIFILANE60 harness: run@0x4217e + CDSP-short row + PDInfo row + CDSP census (stdlib only).

Basis quoted: scripts/test-wifilane59.py imported (lane59) for FILES, CDSP_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x60), 12 cases cycling slices [0x42110,0x42190), [0xb76b0,0xb76e0),
[0xb72f0,0xb7330) of base, mut_region kinds i%7, scratch tmp/phase-wifilane60/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane60"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane59 = _load("test_wifilane59", "test-wifilane59.py")
lane10 = lane59.lane10
uruns, mut_region, classifier_sanity = lane59.uruns, lane59.mut_region, lane59.classifier_sanity
FILES, BS, CDSP_TEXT = lane59.FILES, lane59.BS, lane59.CDSP_TEXT
VERDICT = "WIFILANE60-RUN4217E-CDSP2-FUZZ12-0VIOL"
QCCDSP_TEXT = BS+"SystemRoot"+BS+"system32"+BS+"qccdsp.mbn"
RUN_NEIGH = ((0x42118,"/&(0("),(0x42202,"`u aw"))
CDSP_NEIGH = ((0xb7696,CDSP_TEXT),(0xb76d8,QCCDSP_TEXT))
PDINFO_NEIGH = ((0xb72e0,"AMSS_Child%02u"),(0xb7310,"NumPDs"))
CDSP_OFFS = [0xb7696,0xb76c0]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x60, 12, 2.0, 45.0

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
    # Task1 run42118 recheck
    _i, _p, rc, _n = neigh(U, 0x42118)
    assert (rc[0],rc[1],rc[2]) == (0x42118,0x42122,"/&(0(") and len(rc[2]) == 5, "run42118 == lane59 (drift headline)"
    print(f"TASK1 run42118 @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 run@0x4217e
    ri, rp, rc2, rn = neigh(U, 0x4217e)
    assert (rc2[0],rc2[1],rc2[2]) == (0x4217e,0x42188,"CH*DJ") and len(rc2[2]) == 5, "run CH*DJ text/len5 exact (lane59 next-token, drift headline)"
    assert (rp, rn) == RUN_NEIGH, "run4217e prev/next exact (U-run order)"
    assert rp == (0x42118,"/&(0("), "run4217e prev==run42118 yes exact"
    assert len(rn[1]) <= 60, "run4217e next <=60c"
    gap_r = rn[0] - 0x4217e
    assert gap_r == 0x84 == 132, "gap run4217e-next 0x84(132B) exact"
    print(f"TASK2 run {rc2[2]!r} len5 prev@{hex(rp[0])} {rp[1]!r} prev==run42118={'yes' if rp==(0x42118,'/&(0(') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 CDSP-short row
    ci, cp, cc, cn = neigh(U, 0xb76c0)
    assert (cc[0],cc[1],cc[2]) == (0xb76c0,0xb76c8,"CDSP") and len(cc[2]) == 4, "CDSP-short row text/len4 exact (drift headline)"
    assert (cp, cn) == CDSP_NEIGH, "CDSP-short prev/next exact"
    assert cp == (0xb7696,CDSP_TEXT), "CDSP-short prev==CDSP@0xb7696 yes exact"
    assert len(cn[1]) <= 60, "CDSP-short next <=60c"
    gap_c = cn[0] - 0xb76c0
    assert gap_c == 0x18 == 24, "gap CDSPshort-next 0x18(24B) exact"
    print(f"TASK3 CDSPshort {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==CDSP={'yes' if cp==(0xb7696,CDSP_TEXT) else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 PDInfo row
    pi, pp, pc, pn = neigh(U, 0xb7300)
    assert (pc[0],pc[1],pc[2]) == (0xb7300,0xb730c,"PDInfo") and len(pc[2]) == 6, "PDInfo row @0xb7300 text/len6 exact"
    assert (pp, pn) == PDINFO_NEIGH, "PDInfo prev/next exact"
    assert pn == (0xb7310,"NumPDs"), "PDInfo next==NumPDs@0xb7310 yes exact"
    assert len(pp[1]) <= 60, "PDInfo prev <=60c"
    gap_p = 0xb7310 - 0xb7300
    assert gap_p == 0x10 == 16, "gap NumPDs-PDInfo 0x10(16B) exact"
    print(f"TASK4 PDInfo @{hex(pc[0])} len6 {pc[2]!r} prev@{hex(pp[0])} {pp[1][:60]!r} "
          f"next@{hex(pn[0])} {pn[1]!r} next==NumPDs={'yes' if pn==(0xb7310,'NumPDs') else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 CDSP census
    cd = [(s,t) for s,e,t in U if "CDSP" in t]
    assert [s for s,_t in cd] == CDSP_OFFS and len(cd) == 2, "CDSP-containing x2 offsets exact plainly actual (long+short subset x2)"
    print(f"TASK5 CDSP-CS x{len(cd)} offsets={[hex(s) for s,_ in cd]} subset-longshort=2/2")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-59)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("run4217e", d[0x42110:0x42190]), ("cdsp", d[0xb76b0:0xb76e0]), ("pdinfo", d[0xb72f0:0xb7330])]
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
    print(f"FUZZ-DONE seed=0x60 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane60)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; run42118 no drift; run4217e next=uaw gap132; CDSPshort next=qccdsp gap24; "
              f"PDInfo@b7300 gap16 next=NumPDs yes; CDSPx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
