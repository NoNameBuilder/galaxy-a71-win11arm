#!/usr/bin/env python3
"""WIFILANE121 harness: AMSSBus0 row FULL + VarFileInfo row + NextOfAMSS row + census (stdlib only).

Basis quoted: scripts/test-wifilane120.py imported (lane120) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfAMSS@0xb72e0 (AMSS_Child%02u) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB5), 12 cases cycling slices [0xb72b8,0xb72c8), [0xb9f34,0xb9f56),
[0xb72c8,0xb72f8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane121/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane121"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane120 = _load("test_wifilane120", "test-wifilane120.py")
lane10 = lane120.lane10
uruns, mut_region, classifier_sanity = lane120.uruns, lane120.mut_region, lane120.classifier_sanity
FILES, BS = lane120.FILES, lane120.BS
VERDICT = "WIFILANE121-AMSSBUS1-VARFILE121-FUZZ12-0VIOL"
AMSS121_NEIGH = ((0xb72b8,"&REV_"),(0xb72e0,"AMSS_Child%02u"))
VAR121_NEIGH = ((0xb9f34,"1.0.1020.0000"),(0xb9f76,"Translation"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB5, 12, 2.0, 45.0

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
    # Task1 &REV_ recheck
    _i, _p, rc, _n = neigh(U, 0xb72b8)
    assert (rc[0],rc[1],rc[2]) == (0xb72b8,0xb72c2,"&REV_") and len(rc[2]) == 5, "&REV_ == lane120 (drift headline)"
    print(f"TASK1 &REV_ @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 AMSS Bus 0 row FULL
    ai, ap, ac, an = neigh(U, 0xb72c8)
    assert (ac[0],ac[1],ac[2]) == (0xb72c8,0xb72dc,"AMSS Bus 0") and len(ac[2]) == 10, "AMSSBus0 row text/len10 exact (drift headline)"
    assert (ap, an) == AMSS121_NEIGH, "AMSSBus0 prev/next exact (whole-file U-run order)"
    assert ap == (0xb72b8,"&REV_"), "AMSSBus0 prev==&REV_@0xb72b8 yes exact"
    assert len(an[1]) <= 60, "AMSSBus0 next <=60c"
    gap_a = an[0] - 0xb72c8
    assert gap_a == 0x18 == 24, "gap AMSSBus0-next 0x18(24B) exact"
    print(f"TASK2 AMSSBus0 {ac[2]!r} len10 prev@{hex(ap[0])} {ap[1]!r} prev==&REV_={'yes' if ap==(0xb72b8,'&REV_') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 VarFileInfo row
    vi, vp, vc, vn = neigh(U, 0xb9f56)
    assert (vc[0],vc[1],vc[2]) == (0xb9f56,0xb9f6c,"VarFileInfo") and len(vc[2]) == 11, "VarFileInfo row text/len11 exact (drift headline)"
    assert (vp, vn) == VAR121_NEIGH, "VarFileInfo prev/next exact"
    assert vp == (0xb9f34,"1.0.1020.0000"), "VarFileInfo prev==Version1020@0xb9f34 yes exact"
    assert len(vn[1]) <= 60, "VarFileInfo next <=60c"
    gap_v = vn[0] - 0xb9f56
    assert gap_v == 0x20 == 32, "gap VarFileInfo-next 0x20(32B) exact"
    print(f"TASK3 VarFileInfo {vc[2]!r} len11 prev@{hex(vp[0])} {vp[1]!r} prev==Version1020={'yes' if vp==(0xb9f34,'1.0.1020.0000') else 'no'} "
          f"next@{hex(vn[0])} {vn[1][:60]!r} gap={hex(gap_v)}({gap_v}B)")
    # Task4 Next-of-AMSSBus0 row (same row @0xb72e0, re-derived via AMSS_Child neighbours)
    ci, cp2, cc2, cn2 = neigh(U, 0xb72e0)
    assert cp2 == (0xb72c8,"AMSS Bus 0"), "NextOfAMSS prev==AMSSBus0@0xb72c8 plainly actual (same row as Task2 next)"
    assert (cc2[0],cc2[1],cc2[2]) == (0xb72e0,0xb72fc,"AMSS_Child%02u") and len(cc2[2]) == 14, "NextOfAMSS row @0xb72e0 text/len14 exact"
    assert cn2 == (0xb7300,"PDInfo"), "AMSS_Child next==PDInfo (basis)"
    assert len(cc2[2]) <= 60, "NextOfAMSS text <=60c"
    gap_c = 0xb72e0 - 0xb72c8
    assert gap_c == 0x18 == 24, "gap NextOfAMSS-AMSSBus0 0x18(24B) exact"
    print(f"TASK4 NextOfAMSS @{hex(cc2[0])} len14 {cc2[2]!r} prev@{hex(cp2[0])} {cp2[1]!r} prev==AMSSBus0={'yes' if cp2==(0xb72c8,'AMSS Bus 0') else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 AMSS Bus 0 census (containing CS)
    ab = [(s,t) for s,e,t in U if "AMSS Bus 0" in t]
    assert ab == [(0xb72c8,"AMSS Bus 0")] and len(ab) == 1, "AMSSBus0-containing x1 exact plainly actual"
    assert (0xb72c8,"AMSS Bus 0") in ab, "@0xb72c8 membership yes"
    print(f"TASK5 AMSSBus0-CS x{len(ab)} @b72c8-membership={'yes' if (0xb72c8,'AMSS Bus 0') in ab else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-120)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("amssbus121", d[0xb72b8:0xb72c8]), ("varfile121", d[0xb9f34:0xb9f56]), ("nextamss", d[0xb72c8:0xb72f8])]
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
    print(f"FUZZ-DONE seed=0xB5 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane121)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; &REV_ no drift; AMSSBus0 next=AMSSChild gap24; VarFileInfo next=Translation gap32; "
              f"NextOfAMSS@b72e0 AMSSChild gap24 prev=AMSSBus0 yes (same row); AMSSBus0x1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
