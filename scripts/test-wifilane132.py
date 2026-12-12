#!/usr/bin/env python3
"""WIFILANE132 harness: ScssImagePath row FULL + SubC-last recheck + NextOfPath row + Path census (stdlib only).

Basis quoted: scripts/test-wifilane131.py imported (lane131) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfPath@0xb7488 (ScssRestartEnabled) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC0), 12 cases cycling slices [0xb7450,0xb7468), [0xbdfe4,0xbee60),
[0xb7468,0xb7498) of base, mut_region kinds i%7, scratch tmp/phase-wifilane132/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane132"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane131 = _load("test_wifilane131", "test-wifilane131.py")
lane10 = lane131.lane10
uruns, mut_region, classifier_sanity = lane131.uruns, lane131.mut_region, lane131.classifier_sanity
FILES, BS = lane131.FILES, lane131.BS
VERDICT = "WIFILANE132-SCSSPATH1-SUBCLAST132-FUZZ12-0VIOL"
PATH132_NEIGH = ((0xb7450,"SCSS"),(0xb7488,"ScssRestartEnabled"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC0, 12, 2.0, 45.0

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
    # Task1 SCSS recheck
    _i, _p, sc, _n = neigh(U, 0xb7450)
    assert (sc[0],sc[1],sc[2]) == (0xb7450,0xb7458,"SCSS") and len(sc[2]) == 4, "SCSS == lane131 (drift headline)"
    print(f"TASK1 SCSS @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 ScssImagePath row FULL
    pi, pp, pc, pn = neigh(U, 0xb7468)
    assert (pc[0],pc[1],pc[2]) == (0xb7468,0xb7482,"ScssImagePath") and len(pc[2]) == 13, "ScssImagePath row text/len13 exact (drift headline)"
    assert (pp, pn) == PATH132_NEIGH, "ScssImagePath prev/next exact (whole-file U-run order)"
    assert pp == (0xb7450,"SCSS"), "ScssImagePath prev==SCSS@0xb7450 yes exact"
    assert len(pn[1]) <= 60, "ScssImagePath next <=60c"
    gap_p = pn[0] - 0xb7468
    assert gap_p == 0x20 == 32, "gap ScssImagePath-next 0x20(32B) exact"
    print(f"TASK2 ScssImagePath {pc[2]!r} len13 prev@{hex(pp[0])} {pp[1]!r} prev==SCSS={'yes' if pp==(0xb7450,'SCSS') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SubC-last recheck (lane131 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-131 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane131 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-ScssImagePath row (same row @0xb7488, re-derived via ScssRestartEnabled neighbours)
    ri, rp2, rc2, rn2 = neigh(U, 0xb7488)
    assert rp2 == (0xb7468,"ScssImagePath"), "NextOfPath prev==ScssImagePath@0xb7468 plainly actual (same row as Task2 next)"
    assert (rc2[0],rc2[1],rc2[2]) == (0xb7488,0xb74ac,"ScssRestartEnabled") and len(rc2[2]) == 18, "NextOfPath row @0xb7488 text/len18 exact"
    assert rn2 == (0xb74b0,"Parameters"), "ScssRestartEnabled next==Parameters (basis)"
    assert len(rc2[2]) <= 60, "NextOfPath text <=60c"
    gap_r = 0xb7488 - 0xb7468
    assert gap_r == 0x20 == 32, "gap NextOfPath-ScssImagePath 0x20(32B) exact"
    print(f"TASK4 NextOfPath @{hex(rc2[0])} len18 {rc2[2]!r} prev@{hex(rp2[0])} {rp2[1]!r} prev==ScssImagePath={'yes' if rp2==(0xb7468,'ScssImagePath') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 ScssImagePath census (containing CS)
    pp_ = [(s,t) for s,e,t in U if "ScssImagePath" in t]
    assert pp_ == [(0xb7468,"ScssImagePath")] and len(pp_) == 1, "ScssImagePath-containing x1 exact plainly actual"
    assert (0xb7468,"ScssImagePath") in pp_, "@0xb7468 membership yes"
    print(f"TASK5 ScssImagePath-CS x{len(pp_)} @b7468-membership={'yes' if (0xb7468,'ScssImagePath') in pp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-131)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("path132", d[0xb7450:0xb7468]), ("subcl132", d[0xbdfe4:0xbee60]), ("nextpath", d[0xb7468:0xb7498])]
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
    print(f"FUZZ-DONE seed=0xC0 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane132)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SCSS no drift; ScssImagePath next=ScssRestartEnabled gap32; SubClast next=None gap=n/a; "
              f"NextOfPath@b7488 ScssRestartEnabled gap32 prev=ScssImagePath yes (same row); ScssImagePathx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
