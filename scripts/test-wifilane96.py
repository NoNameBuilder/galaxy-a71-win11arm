#!/usr/bin/env python3
"""WIFILANE96 harness: Force9f row FULL + count2 row + NextOfForce9f row + Force9f census (stdlib only).

Basis quoted: scripts/test-wifilane95.py imported (lane95) for FILES, SUBSIG_TEXT/WAITVOL_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfForce9f@0xb6f60 (WaitVol) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x96), 12 cases cycling slices [0xb6f00,0xb6f50), [0xb9a54,0xb9a74),
[0xb6f40,0xb6f70) of base, mut_region kinds i%7, scratch tmp/phase-wifilane96/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane96"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane95 = _load("test_wifilane95", "test-wifilane95.py")
lane10 = lane95.lane10
uruns, mut_region, classifier_sanity = lane95.uruns, lane95.mut_region, lane95.classifier_sanity
FILES, BS, SUBSIG_TEXT = lane95.FILES, lane95.BS, lane95.SUBSIG_TEXT
WAITVOL_TEXT = "WaitForVolStartupAppComplete"
VERDICT = "WIFILANE96-FORCE9F2-COUNT2-FUZZ12-0VIOL"
FORCE96_NEIGH = ((0xb6f00,SUBSIG_TEXT),(0xb6f60,WAITVOL_TEXT))
COUNT96_NEIGH = ((0xb9a54,"data"),(0xb9a84,"Qualcomm Combined Subsystem Driver"))
FORCE_OFFS = [0x36ba8,0xb6f40]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x96, 12, 2.0, 45.0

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
    # Task1 SubsysCrashSig recheck
    _i, _p, sc, _n = neigh(U, 0xb6f00)
    assert (sc[0],sc[1],sc[2]) == (0xb6f00,0xb6f3a,SUBSIG_TEXT) and len(sc[2]) == 29, "SubsysCrashSig == lane95 (drift headline)"
    print(f"TASK1 SubsysCrashSig @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 Force9fBugcheck row FULL
    fi, fp, fc, fn = neigh(U, 0xb6f40)
    assert (fc[0],fc[1],fc[2]) == (0xb6f40,0xb6f5e,"Force9fBugcheck") and len(fc[2]) == 15, "Force9f row text/len15 exact (drift headline)"
    assert (fp, fn) == FORCE96_NEIGH, "Force9f prev/next exact (whole-file U-run order)"
    assert fp == (0xb6f00,SUBSIG_TEXT), "Force9f prev==SubsysCrashSig@0xb6f00 yes exact"
    assert len(fn[1]) <= 60, "Force9f next <=60c"
    gap_f = fn[0] - 0xb6f40
    assert gap_f == 0x20 == 32, "gap Force9f-next 0x20(32B) exact"
    print(f"TASK2 Force9f {fc[2]!r} len15 prev@{hex(fp[0])} {fp[1]!r} prev==SubsysCrashSig={'yes' if fp==(0xb6f00,SUBSIG_TEXT) else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task3 count2 row
    ci, cp, cc, cn = neigh(U, 0xb9a64)
    assert (cc[0],cc[1],cc[2]) == (0xb9a64,0xb9a6e,"count") and len(cc[2]) == 5, "count2 row text/len5 exact (drift headline)"
    assert (cp, cn) == COUNT96_NEIGH, "count2 prev/next exact"
    assert cp == (0xb9a54,"data"), "count2 prev==data4@0xb9a54 yes exact"
    assert len(cn[1]) <= 60, "count2 next <=60c"
    gap_c = cn[0] - 0xb9a64
    assert gap_c == 0x20 == 32, "gap count2-next 0x20(32B) exact"
    print(f"TASK3 count2 {cc[2]!r} len5 prev@{hex(cp[0])} {cp[1]!r} prev==data4={'yes' if cp==(0xb9a54,'data') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 Next-of-Force9f row (same row @0xb6f60, re-derived via WaitVol neighbours)
    wi, wp2, wc2, wn2 = neigh(U, 0xb6f60)
    assert wp2 == (0xb6f40,"Force9fBugcheck"), "NextOfForce9f prev==Force9f@0xb6f40 plainly actual (same row as Task2 next)"
    assert (wc2[0],wc2[1],wc2[2]) == (0xb6f60,0xb6f98,WAITVOL_TEXT) and len(wc2[2]) == 28, "NextOfForce9f row @0xb6f60 text/len28 exact"
    assert wn2 == (0xb6fa0,"LPMEnabled"), "WaitVol next==LPMEnabled (basis)"
    assert len(wc2[2]) <= 60, "NextOfForce9f text <=60c"
    gap_w = 0xb6f60 - 0xb6f40
    assert gap_w == 0x20 == 32, "gap NextOfForce9f-Force9f 0x20(32B) exact"
    print(f"TASK4 NextOfForce9f @{hex(wc2[0])} len28 {wc2[2]!r} prev@{hex(wp2[0])} {wp2[1]!r} prev==Force9f={'yes' if wp2==(0xb6f40,'Force9fBugcheck') else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 Force9fBugcheck census
    ff = [(s,t) for s,e,t in U if "Force9fBugcheck" in t]
    assert [s for s,_t in ff] == FORCE_OFFS and len(ff) == 2, "Force9f-containing x2 exact plainly actual (@0x36ba8 basis + @0xb6f40)"
    assert (0xb6f40,"Force9fBugcheck") in ff, "@0xb6f40 membership yes"
    print(f"TASK5 Force9f-CS x{len(ff)} offsets={[hex(s) for s,_ in ff]} @b6f40-membership={'yes' if (0xb6f40,'Force9fBugcheck') in ff else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-95)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("force9f96", d[0xb6f00:0xb6f50]), ("count2b", d[0xb9a54:0xb9a74]), ("nextforce", d[0xb6f40:0xb6f70])]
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
    print(f"FUZZ-DONE seed=0x96 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane96)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SubsysCrashSig no drift; Force9f next=WaitVol gap32; count2 next=QualcommCombined gap32; "
              f"NextOfForce9f@b6f60 gap32 prev=Force9f yes (same row); Force9fx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
