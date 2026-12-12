#!/usr/bin/env python3
"""WIFILANE87 harness: RestartTimer row + data2 row + SubsysCrashSig row + census (stdlib only).

Basis quoted: scripts/test-wifilane86.py imported (lane86) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis). No audit doc.
Binaries read-only.

Task6 fuzz: Random(0x87), 12 cases cycling slices [0xb6d78,0xb6da8), [0xb9930,0xb9968),
[0xb6f10,0xb6f40) of base, mut_region kinds i%7, scratch tmp/phase-wifilane87/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane87"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane86 = _load("test_wifilane86", "test-wifilane86.py")
lane10 = lane86.lane10
uruns, mut_region, classifier_sanity = lane86.uruns, lane86.mut_region, lane86.classifier_sanity
FILES, BS = lane86.FILES, lane86.BS
VERDICT = "WIFILANE87-RSTTIMER2-DATA2-FUZZ12-0VIOL"
RST_NEIGH = ((0xb6d78,"MaxRestartCount"),(0xb6db8,"AdspLicensePath"))
DATA2_NEIGH = ((0xb9930,"data"),(0xb999b,"EventData"))
SUBSIG_NEIGH = ((0xb6ed0,"IsBugCheckEnabled"),(0xb6f40,"Force9fBugcheck"))
RST_OFFS = [0x36a08,0xb6d98]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x87, 12, 2.0, 45.0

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
    # Task1 MaxRestart recheck
    _i, _p, mc, _n = neigh(U, 0xb6d78)
    assert (mc[0],mc[1],mc[2]) == (0xb6d78,0xb6d96,"MaxRestartCount") and len(mc[2]) == 15, "MaxRestart == lane86 (drift headline)"
    print(f"TASK1 MaxRestart @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 RestartTimer row
    ri, rp, rc, rn = neigh(U, 0xb6d98)
    assert (rc[0],rc[1],rc[2]) == (0xb6d98,0xb6db0,"RestartTimer") and len(rc[2]) == 12, "RestartTimer row text/len12 exact (drift headline)"
    assert (rp, rn) == RST_NEIGH, "RestartTimer prev/next exact (whole-file U-run order)"
    assert rp == (0xb6d78,"MaxRestartCount"), "RestartTimer prev==MaxRestart@0xb6d78 yes exact"
    assert len(rn[1]) <= 60, "RestartTimer next <=60c"
    gap_r = rn[0] - 0xb6d98
    assert gap_r == 0x20 == 32, "gap RestartTimer-next 0x20(32B) exact"
    print(f"TASK2 RestartTimer {rc[2]!r} len12 prev@{hex(rp[0])} {rp[1]!r} prev==MaxRestart={'yes' if rp==(0xb6d78,'MaxRestartCount') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 data2 row
    di, dp, dc, dn = neigh(U, 0xb9958)
    assert (dc[0],dc[1],dc[2]) == (0xb9958,0xb9960,"data") and len(dc[2]) == 4, "data2 row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA2_NEIGH, "data2 prev/next exact"
    assert dp == (0xb9930,"data"), "data2 prev==data@0xb9930 yes exact"
    assert len(dn[1]) <= 60, "data2 next <=60c"
    gap_d = dn[0] - 0xb9958
    assert gap_d == 0x43 == 67, "gap data2-next 0x43(67B) exact"
    print(f"TASK3 data2 {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==data={'yes' if dp==(0xb9930,'data') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 SubsysCrashSig row (prev-of-Force9f)
    si, sp, sc, sn = neigh(U, 0xb6f00)
    assert (sc[0],sc[1],sc[2]) == (0xb6f00,0xb6f3a,"SubsysCrashDetectionSignature") and len(sc[2]) == 29, "SubsysCrashSig row @0xb6f00 text/len29 exact"
    assert (sp, sn) == SUBSIG_NEIGH, "SubsysCrashSig prev/next exact"
    assert sn == (0xb6f40,"Force9fBugcheck"), "SubsysCrashSig next==Force9f@0xb6f40 yes exact"
    assert len(sp[1]) <= 60, "SubsysCrashSig prev <=60c"
    gap_s = 0xb6f40 - 0xb6f00
    assert gap_s == 0x40 == 64, "gap Force9f-SubsysCrashSig 0x40(64B) exact"
    print(f"TASK4 SubsysCrashSig @{hex(sc[0])} len29 {sc[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==Force9f={'yes' if sn==(0xb6f40,'Force9fBugcheck') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 RestartTimer census
    rt = [(s,t) for s,e,t in U if "RestartTimer" in t]
    assert [s for s,_t in rt] == RST_OFFS and len(rt) == 2, "RestartTimer-containing x2 exact plainly actual (@0x36a08 basis + @0xb6d98)"
    assert (0xb6d98,"RestartTimer") in rt, "@0xb6d98 membership yes"
    print(f"TASK5 RestartTimer-CS x{len(rt)} offsets={[hex(s) for s,_ in rt]} @b6d98-membership={'yes' if (0xb6d98,'RestartTimer') in rt else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-86)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("restarttimer", d[0xb6d78:0xb6da8]), ("data2", d[0xb9930:0xb9968]), ("subsig", d[0xb6f10:0xb6f40])]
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
    print(f"FUZZ-DONE seed=0x87 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane87)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; MaxRestart no drift; RestartTimer next=AdspLicensePath gap32; data2 next=EventData gap67; "
              f"SubsysCrashSig@b6f00 gap64 next=Force9f yes; RestartTimerx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
