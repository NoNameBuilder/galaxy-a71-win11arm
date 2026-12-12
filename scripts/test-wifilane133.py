#!/usr/bin/env python3
"""WIFILANE133 harness: ScssRestartEnabled row FULL + SubC-last + NextOfRestart row + census (stdlib only).

Basis quoted: scripts/test-wifilane132.py imported (lane132) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfRestart@0xb74b0 (Parameters) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC1), 12 cases cycling slices [0xb7468,0xb7488), [0xbdfe4,0xbee60),
[0xb7488,0xb74b8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane133/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane133"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane132 = _load("test_wifilane132", "test-wifilane132.py")
lane10 = lane132.lane10
uruns, mut_region, classifier_sanity = lane132.uruns, lane132.mut_region, lane132.classifier_sanity
FILES, BS = lane132.FILES, lane132.BS
DEVQSM_TEXT = BS+"Device"+BS+"QSM"
VERDICT = "WIFILANE133-SCSSRST1-SUBCLAST133-FUZZ12-0VIOL"
RST133_NEIGH = ((0xb7468,"ScssImagePath"),(0xb74b0,"Parameters"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC1, 12, 2.0, 45.0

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
    # Task1 ScssImagePath recheck
    _i, _p, pc, _n = neigh(U, 0xb7468)
    assert (pc[0],pc[1],pc[2]) == (0xb7468,0xb7482,"ScssImagePath") and len(pc[2]) == 13, "ScssImagePath == lane132 (drift headline)"
    print(f"TASK1 ScssImagePath @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 ScssRestartEnabled row FULL
    ri, rp, rc, rn = neigh(U, 0xb7488)
    assert (rc[0],rc[1],rc[2]) == (0xb7488,0xb74ac,"ScssRestartEnabled") and len(rc[2]) == 18, "ScssRestartEnabled row text/len18 exact (drift headline)"
    assert (rp, rn) == RST133_NEIGH, "ScssRestartEnabled prev/next exact (whole-file U-run order)"
    assert rp == (0xb7468,"ScssImagePath"), "ScssRestartEnabled prev==ScssImagePath@0xb7468 yes exact"
    assert len(rn[1]) <= 60, "ScssRestartEnabled next <=60c"
    gap_r = rn[0] - 0xb7488
    assert gap_r == 0x28 == 40, "gap ScssRestartEnabled-next 0x28(40B) exact"
    print(f"TASK2 ScssRestartEnabled {rc[2]!r} len18 prev@{hex(rp[0])} {rp[1]!r} prev==ScssImagePath={'yes' if rp==(0xb7468,'ScssImagePath') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 SubC-last recheck (lane132 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-132 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane132 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-ScssRestartEnabled row (same row @0xb74b0, re-derived via Parameters neighbours)
    pi, pp2, pc2, pn2 = neigh(U, 0xb74b0)
    assert pp2 == (0xb7488,"ScssRestartEnabled"), "NextOfRestart prev==ScssRestartEnabled@0xb7488 plainly actual (same row as Task2 next)"
    assert (pc2[0],pc2[1],pc2[2]) == (0xb74b0,0xb74c4,"Parameters") and len(pc2[2]) == 10, "NextOfRestart row @0xb74b0 text/len10 exact"
    assert pn2 == (0xb74c8,DEVQSM_TEXT), "Parameters next==\\Device\\QSM (basis)"
    assert len(pc2[2]) <= 60, "NextOfRestart text <=60c"
    gap_p = 0xb74b0 - 0xb7488
    assert gap_p == 0x28 == 40, "gap NextOfRestart-ScssRestartEnabled 0x28(40B) exact"
    print(f"TASK4 NextOfRestart @{hex(pc2[0])} len10 {pc2[2]!r} prev@{hex(pp2[0])} {pp2[1]!r} prev==ScssRestartEnabled={'yes' if pp2==(0xb7488,'ScssRestartEnabled') else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 ScssRestartEnabled census (containing CS)
    rr = [(s,t) for s,e,t in U if "ScssRestartEnabled" in t]
    assert rr == [(0xb7488,"ScssRestartEnabled")] and len(rr) == 1, "ScssRestartEnabled-containing x1 exact plainly actual"
    assert (0xb7488,"ScssRestartEnabled") in rr, "@0xb7488 membership yes"
    print(f"TASK5 ScssRestartEnabled-CS x{len(rr)} @b7488-membership={'yes' if (0xb7488,'ScssRestartEnabled') in rr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-132)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("rst133", d[0xb7468:0xb7488]), ("subcl133", d[0xbdfe4:0xbee60]), ("nextrst", d[0xb7488:0xb74b8])]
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
    print(f"FUZZ-DONE seed=0xC1 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane133)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ScssImagePath no drift; ScssRestartEnabled next=Parameters gap40; SubClast next=None gap=n/a; "
              f"NextOfRestart@b74b0 Parameters gap40 prev=ScssRestartEnabled yes (same row); ScssRestartEnabledx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
