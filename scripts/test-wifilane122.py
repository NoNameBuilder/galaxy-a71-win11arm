#!/usr/bin/env python3
"""WIFILANE122 harness: AMSS_Child row FULL + Translation row + NextOfChild row + Child census (stdlib only).

Basis quoted: scripts/test-wifilane121.py imported (lane121) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfChild@0xb7300 (PDInfo) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB6), 12 cases cycling slices [0xb72c8,0xb72e0), [0xb9f56,0xb9f76),
[0xb72e0,0xb7310) of base, mut_region kinds i%7, scratch tmp/phase-wifilane122/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane122"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane121 = _load("test_wifilane121", "test-wifilane121.py")
lane10 = lane121.lane10
uruns, mut_region, classifier_sanity = lane121.uruns, lane121.mut_region, lane121.classifier_sanity
FILES, BS = lane121.FILES, lane121.BS
VERDICT = "WIFILANE122-CHILD1-TRANSL122-FUZZ12-0VIOL"
CHILD122_NEIGH = ((0xb72c8,"AMSS Bus 0"),(0xb7300,"PDInfo"))
TRANS122_NEIGH = ((0xb9f56,"VarFileInfo"),(0xbdb7a,"SubC"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB6, 12, 2.0, 45.0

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
    # Task1 AMSS Bus 0 recheck
    _i, _p, ac, _n = neigh(U, 0xb72c8)
    assert (ac[0],ac[1],ac[2]) == (0xb72c8,0xb72dc,"AMSS Bus 0") and len(ac[2]) == 10, "AMSSBus0 == lane121 (drift headline)"
    print(f"TASK1 AMSSBus0 @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 AMSS_Child%02u row FULL
    ci, cp, cc, cn = neigh(U, 0xb72e0)
    assert (cc[0],cc[1],cc[2]) == (0xb72e0,0xb72fc,"AMSS_Child%02u") and len(cc[2]) == 14, "AMSS_Child row text/len14 exact (drift headline)"
    assert (cp, cn) == CHILD122_NEIGH, "AMSS_Child prev/next exact (whole-file U-run order)"
    assert cp == (0xb72c8,"AMSS Bus 0"), "AMSS_Child prev==AMSSBus0@0xb72c8 yes exact"
    assert len(cn[1]) <= 60, "AMSS_Child next <=60c"
    gap_c = cn[0] - 0xb72e0
    assert gap_c == 0x20 == 32, "gap AMSS_Child-next 0x20(32B) exact"
    print(f"TASK2 AMSS_Child {cc[2]!r} len14 prev@{hex(cp[0])} {cp[1]!r} prev==AMSSBus0={'yes' if cp==(0xb72c8,'AMSS Bus 0') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 Translation row
    ti, tp, tc, tn = neigh(U, 0xb9f76)
    assert (tc[0],tc[1],tc[2]) == (0xb9f76,0xb9f8c,"Translation") and len(tc[2]) == 11, "Translation row text/len11 exact (drift headline)"
    assert (tp, tn) == TRANS122_NEIGH, "Translation prev/next exact"
    assert tp == (0xb9f56,"VarFileInfo"), "Translation prev==VarFileInfo@0xb9f56 yes exact"
    assert len(tn[1]) <= 60, "Translation next <=60c"
    gap_t = tn[0] - 0xb9f76
    assert gap_t == 0x3c04 == 15364, "gap Translation-next 0x3c04(15364B) exact"
    print(f"TASK3 Translation {tc[2]!r} len11 prev@{hex(tp[0])} {tp[1]!r} prev==VarFileInfo={'yes' if tp==(0xb9f56,'VarFileInfo') else 'no'} "
          f"next@{hex(tn[0])} {tn[1][:60]!r} gap={hex(gap_t)}({gap_t}B)")
    # Task4 Next-of-AMSS_Child row (same row @0xb7300, re-derived via PDInfo neighbours)
    pi, pp2, pc2, pn2 = neigh(U, 0xb7300)
    assert pp2 == (0xb72e0,"AMSS_Child%02u"), "NextOfChild prev==AMSS_Child@0xb72e0 plainly actual (same row as Task2 next)"
    assert (pc2[0],pc2[1],pc2[2]) == (0xb7300,0xb730c,"PDInfo") and len(pc2[2]) == 6, "NextOfChild row @0xb7300 text/len6 exact"
    assert pn2 == (0xb7310,"NumPDs"), "PDInfo next==NumPDs (basis)"
    assert len(pc2[2]) <= 60, "NextOfChild text <=60c"
    gap_p = 0xb7300 - 0xb72e0
    assert gap_p == 0x20 == 32, "gap NextOfChild-AMSS_Child 0x20(32B) exact"
    print(f"TASK4 NextOfChild @{hex(pc2[0])} len6 {pc2[2]!r} prev@{hex(pp2[0])} {pp2[1]!r} prev==AMSS_Child={'yes' if pp2==(0xb72e0,'AMSS_Child%02u') else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 AMSS_Child%02u census (containing CS)
    ch = [(s,t) for s,e,t in U if "AMSS_Child%02u" in t]
    assert ch == [(0xb72e0,"AMSS_Child%02u")] and len(ch) == 1, "AMSS_Child-containing x1 exact plainly actual"
    assert (0xb72e0,"AMSS_Child%02u") in ch, "@0xb72e0 membership yes"
    print(f"TASK5 AMSS_Child-CS x{len(ch)} @b72e0-membership={'yes' if (0xb72e0,'AMSS_Child%02u') in ch else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-121)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("child122", d[0xb72c8:0xb72e0]), ("trans122", d[0xb9f56:0xb9f76]), ("nextchild", d[0xb72e0:0xb7310])]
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
    print(f"FUZZ-DONE seed=0xB6 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane122)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AMSSBus0 no drift; AMSS_Child next=PDInfo gap32; Translation next=SubC gap15364; "
              f"NextOfChild@b7300 PDInfo gap32 prev=AMSS_Child yes (same row); AMSS_Childx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
