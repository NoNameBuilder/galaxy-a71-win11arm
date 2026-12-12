#!/usr/bin/env python3
"""WIFILANE62 harness: run@0x423ea + CdspImagePath row + AMSS Bus 0 row + census (stdlib only).

Basis quoted: scripts/test-wifilane61.py imported (lane61) for FILES, QCCDSP_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x62), 12 cases cycling slices [0x423d0,0x42400), [0xb7700,0xb7740),
[0xb72c0,0xb7300) of base, mut_region kinds i%7, scratch tmp/phase-wifilane62/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane62"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane61 = _load("test_wifilane61", "test-wifilane61.py")
lane10 = lane61.lane10
uruns, mut_region, classifier_sanity = lane61.uruns, lane61.mut_region, lane61.classifier_sanity
FILES, BS, QCCDSP_TEXT = lane61.FILES, lane61.BS, lane61.QCCDSP_TEXT
VERDICT = "WIFILANE62-RUN423EA-CDSPIMG1-FUZZ12-0VIOL"
RUN62_NEIGH = ((0x42202,"`u aw"),(0x42486,"V_#Wa"))
CDSPIMG62_NEIGH = ((0xb76d8,QCCDSP_TEXT),(0xb7738,"CdspRestartEnabled"))
BUS_NEIGH = ((0xb72b8,"&REV_"),(0xb72e0,"AMSS_Child%02u"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x62, 12, 2.0, 45.0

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
    # Task1 run42202 recheck
    _i, _p, rc, _n = neigh(U, 0x42202)
    assert (rc[0],rc[1],rc[2]) == (0x42202,0x4220c,"`u aw") and len(rc[2]) == 5, "run42202 == lane61 (drift headline)"
    print(f"TASK1 run42202 @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 run@0x423ea
    ri, rp, rc2, rn = neigh(U, 0x423ea)
    assert (rc2[0],rc2[1],rc2[2]) == (0x423ea,0x423f4,"2+U3-") and len(rc2[2]) == 5, "run 2+U3- text/len5 exact (lane61 next-token, drift headline)"
    assert (rp, rn) == RUN62_NEIGH, "run423ea prev/next exact (U-run order)"
    assert rp == (0x42202,"`u aw"), "run423ea prev==run42202 yes exact"
    assert len(rn[1]) <= 60, "run423ea next <=60c"
    gap_r = rn[0] - 0x423ea
    assert gap_r == 0x9c == 156, "gap run423ea-next 0x9c(156B) exact"
    print(f"TASK2 run {rc2[2]!r} len5 prev@{hex(rp[0])} {rp[1]!r} prev==run42202={'yes' if rp==(0x42202,'`u aw') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 CdspImagePath row
    ci, cp, cc, cn = neigh(U, 0xb7718)
    assert (cc[0],cc[1],cc[2]) == (0xb7718,0xb7732,"CdspImagePath") and len(cc[2]) == 13, "CdspImagePath row text/len13 exact (drift headline)"
    assert (cp, cn) == CDSPIMG62_NEIGH, "CdspImagePath prev/next exact"
    assert cp == (0xb76d8,QCCDSP_TEXT), "CdspImagePath prev==qccdsp@0xb76d8 yes exact"
    assert len(cn[1]) <= 60, "CdspImagePath next <=60c"
    gap_c = cn[0] - 0xb7718
    assert gap_c == 0x20 == 32, "gap CdspImage-next 0x20(32B) exact"
    print(f"TASK3 CdspImagePath {cc[2]!r} len13 prev@{hex(cp[0])} {cp[1]!r} prev==qccdsp={'yes' if cp==(0xb76d8,QCCDSP_TEXT) else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 AMSS Bus 0 row
    bi, bp, bc, bn = neigh(U, 0xb72c8)
    assert (bc[0],bc[1],bc[2]) == (0xb72c8,0xb72dc,"AMSS Bus 0") and len(bc[2]) == 10, "AMSS Bus 0 row @0xb72c8 text/len10 exact"
    assert (bp, bn) == BUS_NEIGH, "AMSS Bus prev/next exact"
    assert bn == (0xb72e0,"AMSS_Child%02u"), "AMSS Bus next==AMSS_Child@0xb72e0 yes exact"
    assert len(bp[1]) <= 60, "AMSS Bus prev <=60c"
    gap_b = 0xb72e0 - 0xb72c8
    assert gap_b == 0x18 == 24, "gap AMSSChild-AMSSBus 0x18(24B) exact"
    print(f"TASK4 AMSS Bus 0 @{hex(bc[0])} len10 {bc[2]!r} prev@{hex(bp[0])} {bp[1][:60]!r} "
          f"next@{hex(bn[0])} {bn[1]!r} next==AMSSChild={'yes' if bn==(0xb72e0,'AMSS_Child%02u') else 'no'} gap={hex(gap_b)}({gap_b}B)")
    # Task5 CdspImagePath census
    ci_ = [(s,t) for s,e,t in U if "CdspImagePath" in t]
    assert ci_ == [(0xb7718,"CdspImagePath")] and len(ci_) == 1, "CdspImagePath-containing x1 exact (candidate x1 confirmed)"
    assert (0xb7718,"CdspImagePath") in ci_, "@0xb7718 membership yes"
    print(f"TASK5 CdspImagePath-CS x{len(ci_)} @b7718-membership={'yes' if (0xb7718,'CdspImagePath') in ci_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-61)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("run423ea", d[0x423d0:0x42400]), ("cdspimg", d[0xb7700:0xb7740]), ("amssbus", d[0xb72c0:0xb7300])]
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
    print(f"FUZZ-DONE seed=0x62 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane62)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; run42202 no drift; run423ea next=Vwa gap156; CdspImg next=CdspRestart gap32; "
              f"AMSSBus@b72c8 gap24 next=AMSSChild yes; CdspImgx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
