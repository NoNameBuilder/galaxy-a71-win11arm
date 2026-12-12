#!/usr/bin/env python3
"""WIFILANE141 harness: SUBSYS_SPSS row FULL + SubC-last recheck + NextOfSPSS row + SPSS census (stdlib only).

Basis quoted: scripts/test-wifilane140.py imported (lane140) for FILES, BS, DEVSPSS_TEXT, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSPSS@0xb7588 (SPSS) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC9), 12 cases cycling slices [0xb7550,0xb7560), [0xbdfe4,0xbee60),
[0xb7560,0xb7590) of base, mut_region kinds i%7, scratch tmp/phase-wifilane141/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane141"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane140 = _load("test_wifilane140", "test-wifilane140.py")
lane10 = lane140.lane10
uruns, mut_region, classifier_sanity = lane140.uruns, lane140.mut_region, lane140.classifier_sanity
FILES, BS, DEVSPSS_TEXT = lane140.FILES, lane140.BS, lane140.DEVSPSS_TEXT
VERDICT = "WIFILANE141-SPSSDEV1-SUBCLAST141-FUZZ12-0VIOL"
SPSS141_NEIGH = ((0xb7550,"QSMG"),(0xb7588,"SPSS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC9, 12, 2.0, 45.0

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
    # Task1 QSMG recheck
    _i, _p, qc, _n = neigh(U, 0xb7550)
    assert (qc[0],qc[1],qc[2]) == (0xb7550,0xb7558,"QSMG") and len(qc[2]) == 4, "QSMG == lane140 (drift headline)"
    print(f"TASK1 QSMG @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 SUBSYS_SPSS row FULL
    si, sp, sc, sn = neigh(U, 0xb7560)
    assert (sc[0],sc[1],sc[2]) == (0xb7560,0xb7586,DEVSPSS_TEXT) and len(sc[2]) == 19, "SUBSYS_SPSS row text/len19 exact (drift headline)"
    assert (sp, sn) == SPSS141_NEIGH, "SUBSYS_SPSS prev/next exact (whole-file U-run order)"
    assert sp == (0xb7550,"QSMG"), "SUBSYS_SPSS prev==QSMG@0xb7550 yes exact"
    assert len(sn[1]) <= 60, "SUBSYS_SPSS next <=60c"
    gap_s = sn[0] - 0xb7560
    assert gap_s == 0x28 == 40, "gap SUBSYS_SPSS-next 0x28(40B) exact"
    print(f"TASK2 SUBSYS_SPSS {sc[2]!r} len19 prev@{hex(sp[0])} {sp[1]!r} prev==QSMG={'yes' if sp==(0xb7550,'QSMG') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 SubC-last recheck (lane140 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-140 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane140 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-SUBSYS_SPSS row (same row @0xb7588, re-derived via SPSS neighbours)
    ni, np2, nc2, nn2 = neigh(U, 0xb7588)
    assert np2 == (0xb7560,DEVSPSS_TEXT), "NextOfSPSS prev==SUBSYS_SPSS@0xb7560 plainly actual (same row as Task2 next)"
    assert (nc2[0],nc2[1],nc2[2]) == (0xb7588,0xb7590,"SPSS") and len(nc2[2]) == 4, "NextOfSPSS row @0xb7588 text/len4 exact"
    assert nn2 == (0xb75a0,"SpssRestartEnabled"), "SPSS next==SpssRestartEnabled (basis)"
    assert len(nc2[2]) <= 60, "NextOfSPSS text <=60c"
    gap_n = 0xb7588 - 0xb7560
    assert gap_n == 0x28 == 40, "gap NextOfSPSS-SUBSYS_SPSS 0x28(40B) exact"
    print(f"TASK4 NextOfSPSS @{hex(nc2[0])} len4 {nc2[2]!r} prev@{hex(np2[0])} {np2[1]!r} prev==SUBSYS_SPSS={'yes' if np2==(0xb7560,DEVSPSS_TEXT) else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 SUBSYS_SPSS census (containing CS)
    ss = [(s,t) for s,e,t in U if DEVSPSS_TEXT in t]
    assert ss == [(0xb7560,DEVSPSS_TEXT)] and len(ss) == 1, "SUBSYS_SPSS-containing x1 exact plainly actual"
    assert (0xb7560,DEVSPSS_TEXT) in ss, "@0xb7560 membership yes"
    print(f"TASK5 SUBSYS_SPSS-CS x{len(ss)} @b7560-membership={'yes' if (0xb7560,DEVSPSS_TEXT) in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-140)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("spss141", d[0xb7550:0xb7560]), ("subcl141", d[0xbdfe4:0xbee60]), ("nextspss", d[0xb7560:0xb7590])]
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
    print(f"FUZZ-DONE seed=0xC9 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane141)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; QSMG no drift; SUBSYS_SPSS next=SPSS gap40; SubClast next=None gap=n/a; "
              f"NextOfSPSS@b7588 SPSS gap40 prev=SUBSYS_SPSS yes (same row); SUBSYS_SPSSx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
