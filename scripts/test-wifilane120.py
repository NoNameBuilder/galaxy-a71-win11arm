#!/usr/bin/env python3
"""WIFILANE120 harness: &REV_ row FULL + version1020 row + NextOfREV row + REV census (stdlib only).

Basis quoted: scripts/test-wifilane119.py imported (lane119) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfREV@0xb72c8 (AMSS Bus 0) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB4), 12 cases cycling slices [0xb72a0,0xb72b8), [0xb9f16,0xb9f34),
[0xb72b8,0xb72e8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane120/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane120"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane119 = _load("test_wifilane119", "test-wifilane119.py")
lane10 = lane119.lane10
uruns, mut_region, classifier_sanity = lane119.uruns, lane119.mut_region, lane119.classifier_sanity
FILES, BS = lane119.FILES, lane119.BS
VERDICT = "WIFILANE120-REV1-VER1020B-FUZZ12-0VIOL"
REV120_NEIGH = ((0xb72a0,"&SUBSYS_"),(0xb72c8,"AMSS Bus 0"))
VER120_NEIGH = ((0xb9f16,"ProductVersion"),(0xb9f56,"VarFileInfo"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB4, 12, 2.0, 45.0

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
    # Task1 &SUBSYS_ recheck
    _i, _p, sc, _n = neigh(U, 0xb72a0)
    assert (sc[0],sc[1],sc[2]) == (0xb72a0,0xb72b0,"&SUBSYS_") and len(sc[2]) == 8, "&SUBSYS_ == lane119 (drift headline)"
    print(f"TASK1 &SUBSYS_ @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 &REV_ row FULL
    ri, rp, rc, rn = neigh(U, 0xb72b8)
    assert (rc[0],rc[1],rc[2]) == (0xb72b8,0xb72c2,"&REV_") and len(rc[2]) == 5, "&REV_ row text/len5 exact (drift headline)"
    assert (rp, rn) == REV120_NEIGH, "&REV_ prev/next exact (whole-file U-run order)"
    assert rp == (0xb72a0,"&SUBSYS_"), "&REV_ prev==&SUBSYS_@0xb72a0 yes exact"
    assert len(rn[1]) <= 60, "&REV_ next <=60c"
    gap_r = rn[0] - 0xb72b8
    assert gap_r == 0x10 == 16, "gap &REV_-next 0x10(16B) exact"
    print(f"TASK2 &REV_ {rc[2]!r} len5 prev@{hex(rp[0])} {rp[1]!r} prev==&SUBSYS_={'yes' if rp==(0xb72a0,'&SUBSYS_') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 version-number row
    vi, vp, vc, vn = neigh(U, 0xb9f34)
    assert (vc[0],vc[1],vc[2]) == (0xb9f34,0xb9f4e,"1.0.1020.0000") and len(vc[2]) == 13, "Version1020 row text/len13 exact (drift headline)"
    assert (vp, vn) == VER120_NEIGH, "Version1020 prev/next exact"
    assert vp == (0xb9f16,"ProductVersion"), "Version1020 prev==ProductVersion@0xb9f16 yes exact"
    assert len(vn[1]) <= 60, "Version1020 next <=60c"
    gap_v = vn[0] - 0xb9f34
    assert gap_v == 0x22 == 34, "gap Version1020-next 0x22(34B) exact"
    print(f"TASK3 Version1020 {vc[2]!r} len13 prev@{hex(vp[0])} {vp[1]!r} prev==ProductVersion={'yes' if vp==(0xb9f16,'ProductVersion') else 'no'} "
          f"next@{hex(vn[0])} {vn[1][:60]!r} gap={hex(gap_v)}({gap_v}B)")
    # Task4 Next-of-&REV_ row (same row @0xb72c8, re-derived via AMSS Bus 0 neighbours)
    bi, bp2, bc2, bn2 = neigh(U, 0xb72c8)
    assert bp2 == (0xb72b8,"&REV_"), "NextOfREV prev==&REV_@0xb72b8 plainly actual (same row as Task2 next)"
    assert (bc2[0],bc2[1],bc2[2]) == (0xb72c8,0xb72dc,"AMSS Bus 0") and len(bc2[2]) == 10, "NextOfREV row @0xb72c8 text/len10 exact"
    assert bn2 == (0xb72e0,"AMSS_Child%02u"), "AMSS Bus 0 next==AMSS_Child%02u (basis)"
    assert len(bc2[2]) <= 60, "NextOfREV text <=60c"
    gap_b = 0xb72c8 - 0xb72b8
    assert gap_b == 0x10 == 16, "gap NextOfREV-&REV_ 0x10(16B) exact"
    print(f"TASK4 NextOfREV @{hex(bc2[0])} len10 {bc2[2]!r} prev@{hex(bp2[0])} {bp2[1]!r} prev==&REV_={'yes' if bp2==(0xb72b8,'&REV_') else 'no'} gap={hex(gap_b)}({gap_b}B)")
    # Task5 &REV_ census (containing CS)
    rr = [(s,t) for s,e,t in U if "&REV_" in t]
    assert rr == [(0xb72b8,"&REV_")] and len(rr) == 1, "&REV_-containing x1 exact plainly actual"
    assert (0xb72b8,"&REV_") in rr, "@0xb72b8 membership yes"
    print(f"TASK5 &REV_-CS x{len(rr)} @b72b8-membership={'yes' if (0xb72b8,'&REV_') in rr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-119)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("rev120", d[0xb72a0:0xb72b8]), ("ver1020b", d[0xb9f16:0xb9f34]), ("nextrev", d[0xb72b8:0xb72e8])]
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
    print(f"FUZZ-DONE seed=0xB4 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane120)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; &SUBSYS_ no drift; &REV_ next=AMSSBus0 gap16; Version1020 next=VarFileInfo gap34; "
              f"NextOfREV@b72c8 AMSSBus0 gap16 prev=&REV_ yes (same row); &REV_x1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
