#!/usr/bin/env python3
"""WIFILANE102 harness: Resources row FULL + StringFileInfo row + NextOfResources row + census (stdlib only).

Basis quoted: scripts/test-wifilane101.py imported (lane101) for FILES, DOSAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfResources@0xb7040 (BinaryPath) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA2), 12 cases cycling slices [0xb7018,0xb7038), [0xb9bf6,0xb9c62),
[0xb7028,0xb7050) of base, mut_region kinds i%7, scratch tmp/phase-wifilane102/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane102"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane101 = _load("test_wifilane101", "test-wifilane101.py")
lane10 = lane101.lane10
uruns, mut_region, classifier_sanity = lane101.uruns, lane101.mut_region, lane101.classifier_sanity
FILES, BS, DOSAMSS_TEXT = lane101.FILES, lane101.BS, lane101.DOSAMSS_TEXT
VERDICT = "WIFILANE102-RESOURCES1-STRFILE102-FUZZ12-0VIOL"
RES102_NEIGH = ((0xb7018,"AMSS"),(0xb7040,"BinaryPath"))
STR102_NEIGH = ((0xb9bf6,"VS_VERSION_INFO"),(0xb9c76,"040904b0"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA2, 12, 2.0, 45.0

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
    # Task1 AMSS recheck
    _i, _p, ac, _n = neigh(U, 0xb7018)
    assert (ac[0],ac[1],ac[2]) == (0xb7018,0xb7020,"AMSS") and len(ac[2]) == 4, "AMSS == lane101 (drift headline)"
    print(f"TASK1 AMSS @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 Resources row FULL
    ri, rp, rc, rn = neigh(U, 0xb7028)
    assert (rc[0],rc[1],rc[2]) == (0xb7028,0xb703a,"Resources") and len(rc[2]) == 9, "Resources row text/len9 exact (drift headline)"
    assert (rp, rn) == RES102_NEIGH, "Resources prev/next exact (whole-file U-run order)"
    assert rp == (0xb7018,"AMSS"), "Resources prev==AMSS@0xb7018 yes exact"
    assert len(rn[1]) <= 60, "Resources next <=60c"
    gap_r = rn[0] - 0xb7028
    assert gap_r == 0x18 == 24, "gap Resources-next 0x18(24B) exact"
    print(f"TASK2 Resources {rc[2]!r} len9 prev@{hex(rp[0])} {rp[1]!r} prev==AMSS={'yes' if rp==(0xb7018,'AMSS') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 StringFileInfo row
    si, sp, sc, sn = neigh(U, 0xb9c52)
    assert (sc[0],sc[1],sc[2]) == (0xb9c52,0xb9c6e,"StringFileInfo") and len(sc[2]) == 14, "StringFileInfo row text/len14 exact (drift headline)"
    assert (sp, sn) == STR102_NEIGH, "StringFileInfo prev/next exact"
    assert sp == (0xb9bf6,"VS_VERSION_INFO"), "StringFileInfo prev==VS_VERSION_INFO@0xb9bf6 yes exact"
    assert len(sn[1]) <= 60, "StringFileInfo next <=60c"
    gap_s = sn[0] - 0xb9c52
    assert gap_s == 0x24 == 36, "gap StringFileInfo-next 0x24(36B) exact"
    print(f"TASK3 StringFileInfo {sc[2]!r} len14 prev@{hex(sp[0])} {sp[1]!r} prev==VS_VERSION_INFO={'yes' if sp==(0xb9bf6,'VS_VERSION_INFO') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 Next-of-Resources row (same row @0xb7040, re-derived via BinaryPath neighbours)
    bi, bp2, bc2, bn2 = neigh(U, 0xb7040)
    assert bp2 == (0xb7028,"Resources"), "NextOfResources prev==Resources@0xb7028 plainly actual (same row as Task2 next)"
    assert (bc2[0],bc2[1],bc2[2]) == (0xb7040,0xb7054,"BinaryPath") and len(bc2[2]) == 10, "NextOfResources row @0xb7040 text/len10 exact"
    assert bn2 == (0xb70d0,"Buffers"), "BinaryPath next==Buffers (basis)"
    assert len(bc2[2]) <= 60, "NextOfResources text <=60c"
    gap_b = 0xb7040 - 0xb7028
    assert gap_b == 0x18 == 24, "gap NextOfResources-Resources 0x18(24B) exact"
    print(f"TASK4 NextOfResources @{hex(bc2[0])} len10 {bc2[2]!r} prev@{hex(bp2[0])} {bp2[1]!r} prev==Resources={'yes' if bp2==(0xb7028,'Resources') else 'no'} gap={hex(gap_b)}({gap_b}B)")
    # Task5 Resources exact-row census (exactly equal CS)
    rr = [(s,t) for s,e,t in U if t == "Resources"]
    assert rr == [(0xb7028,"Resources")] and len(rr) == 1, "Resources-exact x1 exact plainly actual"
    assert (0xb7028,"Resources") in rr, "@0xb7028 membership yes"
    print(f"TASK5 ResourcesExact-CS x{len(rr)} @b7028-membership={'yes' if (0xb7028,'Resources') in rr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-101)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("resources102", d[0xb7018:0xb7038]), ("strfile102", d[0xb9bf6:0xb9c62]), ("nextres", d[0xb7028:0xb7050])]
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
    print(f"FUZZ-DONE seed=0xA2 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane102)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AMSS no drift; Resources next=BinaryPath gap24; StringFileInfo next=040904b0 gap36; "
              f"NextOfResources@b7040 BinaryPath gap24 prev=Resources yes (same row); ResourcesExactx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
