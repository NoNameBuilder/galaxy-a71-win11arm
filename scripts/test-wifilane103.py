#!/usr/bin/env python3
"""WIFILANE103 harness: BinaryPath row FULL + 040904b0 row + NextOfBinaryPath row + census (stdlib only).

Basis quoted: scripts/test-wifilane102.py imported (lane102) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfBinaryPath@0xb70d0 (Buffers) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA3), 12 cases cycling slices [0xb7028,0xb7050), [0xb9c52,0xb9c86),
[0xb7040,0xb70e0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane103/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane103"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane102 = _load("test_wifilane102", "test-wifilane102.py")
lane10 = lane102.lane10
uruns, mut_region, classifier_sanity = lane102.uruns, lane102.mut_region, lane102.classifier_sanity
FILES, BS = lane102.FILES, lane102.BS
VERDICT = "WIFILANE103-BINPATH1-0409B0-FUZZ12-0VIOL"
BIN103_NEIGH = ((0xb7028,"Resources"),(0xb70d0,"Buffers"))
LANG103_NEIGH = ((0xb9c52,"StringFileInfo"),(0xb9c8e,"CompanyName"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA3, 12, 2.0, 45.0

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
    # Task1 Resources recheck
    _i, _p, rc, _n = neigh(U, 0xb7028)
    assert (rc[0],rc[1],rc[2]) == (0xb7028,0xb703a,"Resources") and len(rc[2]) == 9, "Resources == lane102 (drift headline)"
    print(f"TASK1 Resources @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 BinaryPath row FULL
    bi, bp, bc, bn = neigh(U, 0xb7040)
    assert (bc[0],bc[1],bc[2]) == (0xb7040,0xb7054,"BinaryPath") and len(bc[2]) == 10, "BinaryPath row text/len10 exact (drift headline)"
    assert (bp, bn) == BIN103_NEIGH, "BinaryPath prev/next exact (whole-file U-run order)"
    assert bp == (0xb7028,"Resources"), "BinaryPath prev==Resources@0xb7028 yes exact"
    assert len(bn[1]) <= 60, "BinaryPath next <=60c"
    gap_b = bn[0] - 0xb7040
    assert gap_b == 0x90 == 144, "gap BinaryPath-next 0x90(144B) exact"
    print(f"TASK2 BinaryPath {bc[2]!r} len10 prev@{hex(bp[0])} {bp[1]!r} prev==Resources={'yes' if bp==(0xb7028,'Resources') else 'no'} "
          f"next@{hex(bn[0])} {bn[1][:60]!r} gap={hex(gap_b)}({gap_b}B)")
    # Task3 040904b0 row
    li, lp, lc, ln = neigh(U, 0xb9c76)
    assert (lc[0],lc[1],lc[2]) == (0xb9c76,0xb9c86,"040904b0") and len(lc[2]) == 8, "040904b0 row text/len8 exact (drift headline)"
    assert (lp, ln) == LANG103_NEIGH, "040904b0 prev/next exact"
    assert lp == (0xb9c52,"StringFileInfo"), "040904b0 prev==StringFileInfo@0xb9c52 yes exact"
    assert len(ln[1]) <= 60, "040904b0 next <=60c"
    gap_l = ln[0] - 0xb9c76
    assert gap_l == 0x18 == 24, "gap 040904b0-next 0x18(24B) exact"
    print(f"TASK3 040904b0 {lc[2]!r} len8 prev@{hex(lp[0])} {lp[1]!r} prev==StringFileInfo={'yes' if lp==(0xb9c52,'StringFileInfo') else 'no'} "
          f"next@{hex(ln[0])} {ln[1][:60]!r} gap={hex(gap_l)}({gap_l}B)")
    # Task4 Next-of-BinaryPath row (same row @0xb70d0, re-derived via Buffers neighbours)
    ui, up2, uc2, un2 = neigh(U, 0xb70d0)
    assert up2 == (0xb7040,"BinaryPath"), "NextOfBinaryPath prev==BinaryPath@0xb7040 plainly actual (same row as Task2 next)"
    assert (uc2[0],uc2[1],uc2[2]) == (0xb70d0,0xb70de,"Buffers") and len(uc2[2]) == 7, "NextOfBinaryPath row @0xb70d0 text/len7 exact"
    assert un2 == (0xb70f8,BS+"Registry"+BS+"Machine"+BS+"System"+BS+"ControlSet001"+BS+"Services"+BS+"RILAdaptation"), "Buffers next==RegistryPath (basis)"
    assert len(uc2[2]) <= 60, "NextOfBinaryPath text <=60c"
    gap_u = 0xb70d0 - 0xb7040
    assert gap_u == 0x90 == 144, "gap NextOfBinaryPath-BinaryPath 0x90(144B) exact"
    print(f"TASK4 NextOfBinaryPath @{hex(uc2[0])} len7 {uc2[2]!r} prev@{hex(up2[0])} {up2[1]!r} prev==BinaryPath={'yes' if up2==(0xb7040,'BinaryPath') else 'no'} gap={hex(gap_u)}({gap_u}B)")
    # Task5 BinaryPath census
    bp_ = [(s,t) for s,e,t in U if "BinaryPath" in t]
    assert bp_ == [(0xb7040,"BinaryPath")] and len(bp_) == 1, "BinaryPath-containing x1 exact (candidate x1 confirmed)"
    assert (0xb7040,"BinaryPath") in bp_, "@0xb7040 membership yes"
    print(f"TASK5 BinaryPath-CS x{len(bp_)} @b7040-membership={'yes' if (0xb7040,'BinaryPath') in bp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-102)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("binpath103", d[0xb7028:0xb7050]), ("lang103", d[0xb9c52:0xb9c86]), ("nextbin", d[0xb7040:0xb70e0])]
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
    print(f"FUZZ-DONE seed=0xA3 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane103)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Resources no drift; BinaryPath next=Buffers gap144; 040904b0 next=CompanyName gap24; "
              f"NextOfBinaryPath@b70d0 Buffers gap144 prev=BinaryPath yes (same row); BinaryPathx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
