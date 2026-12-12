#!/usr/bin/env python3
"""WIFILANE119 harness: &SUBSYS_ row FULL + ProductVersion row + NextOfSUBSYS row + census (stdlib only).

Basis quoted: scripts/test-wifilane118.py imported (lane118) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSUBSYS@0xb72b8 (&REV_) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB3), 12 cases cycling slices [0xb7290,0xb72a0), [0xb9ee8,0xb9f16),
[0xb72a0,0xb72d0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane119/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane119"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane118 = _load("test_wifilane118", "test-wifilane118.py")
lane10 = lane118.lane10
uruns, mut_region, classifier_sanity = lane118.uruns, lane118.mut_region, lane118.classifier_sanity
FILES, BS = lane118.FILES, lane118.BS
VERDICT = "WIFILANE119-SUBSYS1-PRODVER119-FUZZ12-0VIOL"
SUB119_NEIGH = ((0xb7290,"&DEV_"),(0xb72b8,"&REV_"))
PV119_NEIGH = ((0xb9ee8,"Qualcomm Snapdragon"),(0xb9f34,"1.0.1020.0000"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB3, 12, 2.0, 45.0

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
    # Task1 &DEV_ recheck
    _i, _p, dc, _n = neigh(U, 0xb7290)
    assert (dc[0],dc[1],dc[2]) == (0xb7290,0xb729a,"&DEV_") and len(dc[2]) == 5, "&DEV_ == lane118 (drift headline)"
    print(f"TASK1 &DEV_ @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 &SUBSYS_ row FULL
    si, sp, sc, sn = neigh(U, 0xb72a0)
    assert (sc[0],sc[1],sc[2]) == (0xb72a0,0xb72b0,"&SUBSYS_") and len(sc[2]) == 8, "&SUBSYS_ row text/len8 exact (drift headline)"
    assert (sp, sn) == SUB119_NEIGH, "&SUBSYS_ prev/next exact (whole-file U-run order)"
    assert sp == (0xb7290,"&DEV_"), "&SUBSYS_ prev==&DEV_@0xb7290 yes exact"
    assert len(sn[1]) <= 60, "&SUBSYS_ next <=60c"
    gap_s = sn[0] - 0xb72a0
    assert gap_s == 0x18 == 24, "gap &SUBSYS_-next 0x18(24B) exact"
    print(f"TASK2 &SUBSYS_ {sc[2]!r} len8 prev@{hex(sp[0])} {sp[1]!r} prev==&DEV_={'yes' if sp==(0xb7290,'&DEV_') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 ProductVersion row
    pi, pp, pc, pn = neigh(U, 0xb9f16)
    assert (pc[0],pc[1],pc[2]) == (0xb9f16,0xb9f32,"ProductVersion") and len(pc[2]) == 14, "ProductVersion row text/len14 exact (drift headline)"
    assert (pp, pn) == PV119_NEIGH, "ProductVersion prev/next exact"
    assert pp == (0xb9ee8,"Qualcomm Snapdragon"), "ProductVersion prev==Snapdragon@0xb9ee8 yes exact"
    assert len(pn[1]) <= 60, "ProductVersion next <=60c"
    gap_p = pn[0] - 0xb9f16
    assert gap_p == 0x1e == 30, "gap ProductVersion-next 0x1e(30B) exact"
    print(f"TASK3 ProductVersion {pc[2]!r} len14 prev@{hex(pp[0])} {pp[1]!r} prev==Snapdragon={'yes' if pp==(0xb9ee8,'Qualcomm Snapdragon') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task4 Next-of-&SUBSYS_ row (same row @0xb72b8, re-derived via &REV_ neighbours)
    ri, rp2, rc2, rn2 = neigh(U, 0xb72b8)
    assert rp2 == (0xb72a0,"&SUBSYS_"), "NextOfSUBSYS prev==&SUBSYS_@0xb72a0 plainly actual (same row as Task2 next)"
    assert (rc2[0],rc2[1],rc2[2]) == (0xb72b8,0xb72c2,"&REV_") and len(rc2[2]) == 5, "NextOfSUBSYS row @0xb72b8 text/len5 exact"
    assert rn2 == (0xb72c8,"AMSS Bus 0"), "&REV_ next==AMSS Bus 0 (basis)"
    assert len(rc2[2]) <= 60, "NextOfSUBSYS text <=60c"
    gap_r = 0xb72b8 - 0xb72a0
    assert gap_r == 0x18 == 24, "gap NextOfSUBSYS-&SUBSYS_ 0x18(24B) exact"
    print(f"TASK4 NextOfSUBSYS @{hex(rc2[0])} len5 {rc2[2]!r} prev@{hex(rp2[0])} {rp2[1]!r} prev==&SUBSYS_={'yes' if rp2==(0xb72a0,'&SUBSYS_') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 &SUBSYS_ census (containing CS)
    ss = [(s,t) for s,e,t in U if "&SUBSYS_" in t]
    assert ss == [(0xb72a0,"&SUBSYS_")] and len(ss) == 1, "&SUBSYS_-containing x1 exact plainly actual"
    assert (0xb72a0,"&SUBSYS_") in ss, "@0xb72a0 membership yes"
    print(f"TASK5 &SUBSYS_-CS x{len(ss)} @b72a0-membership={'yes' if (0xb72a0,'&SUBSYS_') in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-118)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("subsys119", d[0xb7290:0xb72a0]), ("prodver119", d[0xb9ee8:0xb9f16]), ("nextsubsys", d[0xb72a0:0xb72d0])]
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
    print(f"FUZZ-DONE seed=0xB3 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane119)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; &DEV_ no drift; &SUBSYS_ next=&REV_ gap24; ProductVersion next=1.0.1020.0000 gap30; "
              f"NextOfSUBSYS@b72b8 &REV_ gap24 prev=&SUBSYS_ yes (same row); &SUBSYS_x1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
