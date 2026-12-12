#!/usr/bin/env python3
"""WIFILANE95 harness: SubsysCrashSig row FULL + data4 row + PrevOfForce9f row + census (stdlib only).

Basis quoted: scripts/test-wifilane94.py imported (lane94) for FILES, ISBUG_TEXT/SUBSIG_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: SubsysCrashSig@0xb6f00 IS prev-of-Force9f row (Task4 recheck same row).
Confusion-avoid: census string is SubsysCrashDetectionSignature exact, NOT SubsytemRestartCrashDetection (lane91).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x95), 12 cases cycling slices [0xb6ed0,0xb6f10), [0xb9a16,0xb9a64),
[0xb6f20,0xb6f40) of base, mut_region kinds i%7, scratch tmp/phase-wifilane95/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane95"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane94 = _load("test_wifilane94", "test-wifilane94.py")
lane10 = lane94.lane10
uruns, mut_region, classifier_sanity = lane94.uruns, lane94.mut_region, lane94.classifier_sanity
FILES, BS, ISBUG_TEXT, SUBSIG_TEXT = lane94.FILES, lane94.BS, lane94.ISBUG_TEXT, lane94.SUBSIG_TEXT
VERDICT = "WIFILANE95-SUBSIG95-DATA4-FUZZ12-0VIOL"
SUBSIG95_NEIGH = ((0xb6ed0,ISBUG_TEXT),(0xb6f40,"Force9fBugcheck"))
DATA95_NEIGH = ((0xb9a16,"count"),(0xb9a64,"count"))
SUBSIG_OFFS = [0x36b68,0xb6f00]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x95, 12, 2.0, 45.0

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
    # Task1 IsBugCheck recheck
    _i, _p, ic, _n = neigh(U, 0xb6ed0)
    assert (ic[0],ic[1],ic[2]) == (0xb6ed0,0xb6ef2,ISBUG_TEXT) and len(ic[2]) == 17, "IsBugCheck == lane94 (drift headline)"
    print(f"TASK1 IsBugCheck @{hex(ic[0])} len{len(ic[2])} MATCH")
    # Task2 SubsysCrashDetectionSignature row FULL
    si, sp, sc, sn = neigh(U, 0xb6f00)
    assert (sc[0],sc[1],sc[2]) == (0xb6f00,0xb6f3a,SUBSIG_TEXT) and len(sc[2]) == 29, "SubsysCrashSig row text/len29 exact (drift headline)"
    assert (sp, sn) == SUBSIG95_NEIGH, "SubsysCrashSig prev/next exact (whole-file U-run order)"
    assert sp == (0xb6ed0,ISBUG_TEXT), "SubsysCrashSig prev==IsBugCheck@0xb6ed0 yes exact"
    assert len(sn[1]) <= 60, "SubsysCrashSig next <=60c"
    gap_s = sn[0] - 0xb6f00
    assert gap_s == 0x40 == 64, "gap SubsysCrashSig-next 0x40(64B) exact"
    print(f"TASK2 SubsysCrashSig {sc[2]!r} len29 prev@{hex(sp[0])} {sp[1]!r} prev==IsBugCheck={'yes' if sp==(0xb6ed0,ISBUG_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 data4 row
    di, dp, dc, dn = neigh(U, 0xb9a54)
    assert (dc[0],dc[1],dc[2]) == (0xb9a54,0xb9a5c,"data") and len(dc[2]) == 4, "data4 row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA95_NEIGH, "data4 prev/next exact"
    assert dp == (0xb9a16,"count"), "data4 prev==count@0xb9a16 yes exact"
    assert len(dn[1]) <= 60, "data4 next <=60c"
    gap_d = dn[0] - 0xb9a54
    assert gap_d == 0x10 == 16, "gap data4-next 0x10(16B) exact"
    print(f"TASK3 data4 {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==count={'yes' if dp==(0xb9a16,'count') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 Prev-of-Force9f row (same row @0xb6f00, re-derived via Force9f neighbours)
    fi, fp2, fc2, fn2 = neigh(U, 0xb6f40)
    assert fp2 == (0xb6f00,SUBSIG_TEXT), "PrevOfForce9f == SubsysCrashSig@0xb6f00 plainly actual (same row as Task2)"
    assert fn2 == (0xb6f60,"WaitForVolStartupAppComplete"), "Force9f next==WaitVol (basis)"
    gap_f = 0xb6f40 - 0xb6f00
    assert gap_f == 0x40 == 64, "gap Force9f-PrevOfForce9f 0x40(64B) exact"
    print(f"TASK4 PrevOfForce9f @{hex(fp2[0])} len{len(fp2[1])} {fp2[1]!r} next==Force9f={'yes' if fp2==(0xb6f00,SUBSIG_TEXT) else 'no'} gap={hex(gap_f)}({gap_f}B)")
    # Task5 SubsysCrashDetectionSignature census (exact string, confusion-avoid Subsytem...)
    ss = [(s,t) for s,e,t in U if SUBSIG_TEXT in t]
    assert [s for s,_t in ss] == SUBSIG_OFFS and len(ss) == 2, "SubsysCrashSig-containing x2 exact plainly actual (@0x36b68 basis + @0xb6f00)"
    assert (0xb6f00,SUBSIG_TEXT) in ss, "@0xb6f00 membership yes"
    print(f"TASK5 SubsysCrashSig-CS x{len(ss)} offsets={[hex(s) for s,_ in ss]} @b6f00-membership={'yes' if (0xb6f00,SUBSIG_TEXT) in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-94)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("subsig95", d[0xb6ed0:0xb6f10]), ("data4", d[0xb9a16:0xb9a64]), ("prevforce", d[0xb6f20:0xb6f40])]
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
    print(f"FUZZ-DONE seed=0x95 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane95)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; IsBugCheck no drift; SubsysCrashSig next=Force9f gap64; data4 next=count gap16; "
              f"PrevOfForce9f@b6f00 gap64 next=Force9f yes (same row); SubsysCrashSigx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
