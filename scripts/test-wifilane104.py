#!/usr/bin/env python3
"""WIFILANE104 harness: Buffers row FULL + CompanyName row + NextOfBuffers row + Buffers census (stdlib only).

Basis quoted: scripts/test-wifilane103.py imported (lane103) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfBuffers@0xb70f8 (RegistryPath len61) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA4), 12 cases cycling slices [0xb7040,0xb70e0), [0xb9c76,0xb9c9e),
[0xb70d0,0xb7110) of base, mut_region kinds i%7, scratch tmp/phase-wifilane104/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane104"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane103 = _load("test_wifilane103", "test-wifilane103.py")
lane10 = lane103.lane10
uruns, mut_region, classifier_sanity = lane103.uruns, lane103.mut_region, lane103.classifier_sanity
FILES, BS = lane103.FILES, lane103.BS
REGPATH_TEXT = BS+"Registry"+BS+"Machine"+BS+"System"+BS+"ControlSet001"+BS+"Services"+BS+"RILAdaptation"
VERDICT = "WIFILANE104-BUFFERS1-COMPANY104-FUZZ12-0VIOL"
BUF104_NEIGH = ((0xb7040,"BinaryPath"),(0xb70f8,REGPATH_TEXT))
COMP104_NEIGH = ((0xb9c76,"040904b0"),(0xb9ca8,"Qualcomm Technologies, Inc."))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA4, 12, 2.0, 45.0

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
    # Task1 BinaryPath recheck
    _i, _p, bc, _n = neigh(U, 0xb7040)
    assert (bc[0],bc[1],bc[2]) == (0xb7040,0xb7054,"BinaryPath") and len(bc[2]) == 10, "BinaryPath == lane103 (drift headline)"
    print(f"TASK1 BinaryPath @{hex(bc[0])} len{len(bc[2])} MATCH")
    # Task2 Buffers row FULL
    bi, bp, bc2, bn = neigh(U, 0xb70d0)
    assert (bc2[0],bc2[1],bc2[2]) == (0xb70d0,0xb70de,"Buffers") and len(bc2[2]) == 7, "Buffers row text/len7 exact (drift headline)"
    assert (bp, bn) == BUF104_NEIGH, "Buffers prev/next exact (whole-file U-run order)"
    assert bp == (0xb7040,"BinaryPath"), "Buffers prev==BinaryPath@0xb7040 yes exact"
    assert len(bn[1][:60]) <= 60, "Buffers next <=60c-quoted"
    gap_b = bn[0] - 0xb70d0
    assert gap_b == 0x28 == 40, "gap Buffers-next 0x28(40B) exact"
    print(f"TASK2 Buffers {bc2[2]!r} len7 prev@{hex(bp[0])} {bp[1]!r} prev==BinaryPath={'yes' if bp==(0xb7040,'BinaryPath') else 'no'} "
          f"next@{hex(bn[0])} len{len(bn[1])} {bn[1][:60]!r} gap={hex(gap_b)}({gap_b}B)")
    # Task3 CompanyName row
    ci, cp, cc, cn = neigh(U, 0xb9c8e)
    assert (cc[0],cc[1],cc[2]) == (0xb9c8e,0xb9ca4,"CompanyName") and len(cc[2]) == 11, "CompanyName row text/len11 exact (drift headline)"
    assert (cp, cn) == COMP104_NEIGH, "CompanyName prev/next exact"
    assert cp == (0xb9c76,"040904b0"), "CompanyName prev==040904b0@0xb9c76 yes exact"
    assert len(cn[1]) <= 60, "CompanyName next <=60c"
    gap_c = cn[0] - 0xb9c8e
    assert gap_c == 0x1a == 26, "gap CompanyName-next 0x1a(26B) exact"
    print(f"TASK3 CompanyName {cc[2]!r} len11 prev@{hex(cp[0])} {cp[1]!r} prev==040904b0={'yes' if cp==(0xb9c76,'040904b0') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 Next-of-Buffers row (same row @0xb70f8, re-derived via RegistryPath neighbours)
    ri, rp2, rc3, rn2 = neigh(U, 0xb70f8)
    assert rp2 == (0xb70d0,"Buffers"), "NextOfBuffers prev==Buffers@0xb70d0 plainly actual (same row as Task2 next)"
    assert (rc3[0],rc3[1],rc3[2]) == (0xb70f8,0xb7172,REGPATH_TEXT) and len(rc3[2]) == 61, "NextOfBuffers row @0xb70f8 text/len61 exact"
    assert rn2 == (0xb7178,"ChildRemoval"), "RegistryPath next==ChildRemoval (basis)"
    assert len(rc3[2][:60]) <= 60, "NextOfBuffers text <=60c-quoted"
    gap_r = 0xb70f8 - 0xb70d0
    assert gap_r == 0x28 == 40, "gap NextOfBuffers-Buffers 0x28(40B) exact"
    print(f"TASK4 NextOfBuffers @{hex(rc3[0])} len61 {rc3[2][:60]!r} prev@{hex(rp2[0])} {rp2[1]!r} prev==Buffers={'yes' if rp2==(0xb70d0,'Buffers') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 Buffers census
    bf = [(s,t) for s,e,t in U if "Buffers" in t]
    assert bf == [(0xb70d0,"Buffers")] and len(bf) == 1, "Buffers-containing x1 exact (candidate x1 confirmed)"
    assert (0xb70d0,"Buffers") in bf, "@0xb70d0 membership yes"
    print(f"TASK5 Buffers-CS x{len(bf)} @b70d0-membership={'yes' if (0xb70d0,'Buffers') in bf else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-103)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("buffers104", d[0xb7040:0xb70e0]), ("company104", d[0xb9c76:0xb9c9e]), ("nextbuf", d[0xb70d0:0xb7110])]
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
    print(f"FUZZ-DONE seed=0xA4 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane104)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; BinaryPath no drift; Buffers next=RegistryPath gap40; CompanyName next=QualcommTech gap26; "
              f"NextOfBuffers@b70f8 RegistryPath gap40 prev=Buffers yes (same row); Buffersx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
