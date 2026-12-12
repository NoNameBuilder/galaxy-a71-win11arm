#!/usr/bin/env python3
"""WIFILANE86 harness: MaxRestart row + data row + Force9f row + MaxRestart census (stdlib only).

Basis quoted: scripts/test-wifilane85.py imported (lane85) for FILES, WAITVOL_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x86), 12 cases cycling slices [0xb6d50,0xb6d90), [0xb9910,0xb9940),
[0xb6f30,0xb6f60) of base, mut_region kinds i%7, scratch tmp/phase-wifilane86/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane86"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane85 = _load("test_wifilane85", "test-wifilane85.py")
lane10 = lane85.lane10
uruns, mut_region, classifier_sanity = lane85.uruns, lane85.mut_region, lane85.classifier_sanity
FILES, BS, WAITVOL_TEXT = lane85.FILES, lane85.BS, lane85.WAITVOL_TEXT
VERDICT = "WIFILANE86-MAXRST2-DATA86-FUZZ12-0VIOL"
MAXRST_NEIGH = ((0xb6d50,"AdspRestartEnabled"),(0xb6d98,"RestartTimer"))
DATA86_NEIGH = ((0xb9922,"Name"),(0xb9958,"data"))
FORCE86_NEIGH = ((0xb6f00,"SubsysCrashDetectionSignature"),(0xb6f60,WAITVOL_TEXT))
MAXRST_OFFS = [0x369e8,0xb6d78]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x86, 12, 2.0, 45.0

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
    # Task1 AdspRestart recheck
    _i, _p, ac, _n = neigh(U, 0xb6d50)
    assert (ac[0],ac[1],ac[2]) == (0xb6d50,0xb6d74,"AdspRestartEnabled") and len(ac[2]) == 18, "AdspRestart == lane85 (drift headline)"
    print(f"TASK1 AdspRestart @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 MaxRestartCount row
    mi, mp, mc, mn = neigh(U, 0xb6d78)
    assert (mc[0],mc[1],mc[2]) == (0xb6d78,0xb6d96,"MaxRestartCount") and len(mc[2]) == 15, "MaxRestart row text/len15 exact (drift headline)"
    assert (mp, mn) == MAXRST_NEIGH, "MaxRestart prev/next exact (whole-file U-run order)"
    assert mp == (0xb6d50,"AdspRestartEnabled"), "MaxRestart prev==AdspRestart@0xb6d50 yes exact"
    assert len(mn[1]) <= 60, "MaxRestart next <=60c"
    gap_m = mn[0] - 0xb6d78
    assert gap_m == 0x20 == 32, "gap MaxRestart-next 0x20(32B) exact"
    print(f"TASK2 MaxRestart {mc[2]!r} len15 prev@{hex(mp[0])} {mp[1]!r} prev==AdspRestart={'yes' if mp==(0xb6d50,'AdspRestartEnabled') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 data row
    di, dp, dc, dn = neigh(U, 0xb9930)
    assert (dc[0],dc[1],dc[2]) == (0xb9930,0xb9938,"data") and len(dc[2]) == 4, "data row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA86_NEIGH, "data prev/next exact"
    assert dp == (0xb9922,"Name"), "data prev==Name@0xb9922 yes exact"
    assert len(dn[1]) <= 60, "data next <=60c"
    gap_d = dn[0] - 0xb9930
    assert gap_d == 0x28 == 40, "gap data-next 0x28(40B) exact"
    print(f"TASK3 data {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==Name={'yes' if dp==(0xb9922,'Name') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 Force9f row (prev-of-WaitVol)
    fi, fp, fc, fn = neigh(U, 0xb6f40)
    assert (fc[0],fc[1],fc[2]) == (0xb6f40,0xb6f5e,"Force9fBugcheck") and len(fc[2]) == 15, "Force9f row @0xb6f40 text/len15 exact"
    assert (fp, fn) == FORCE86_NEIGH, "Force9f prev/next exact"
    assert fn == (0xb6f60,WAITVOL_TEXT), "Force9f next==WaitVol@0xb6f60 yes exact"
    assert len(fp[1]) <= 60, "Force9f prev <=60c"
    gap_f = 0xb6f60 - 0xb6f40
    assert gap_f == 0x20 == 32, "gap WaitVol-Force9f 0x20(32B) exact"
    print(f"TASK4 Force9f @{hex(fc[0])} len15 {fc[2]!r} prev@{hex(fp[0])} {fp[1][:60]!r} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} next==WaitVol={'yes' if fn==(0xb6f60,WAITVOL_TEXT) else 'no'} gap={hex(gap_f)}({gap_f}B)")
    # Task5 MaxRestartCount census
    mr = [(s,t) for s,e,t in U if "MaxRestartCount" in t]
    assert [s for s,_t in mr] == MAXRST_OFFS and len(mr) == 2, "MaxRestart-containing x2 exact plainly actual (@0x369e8 basis + @0xb6d78)"
    assert (0xb6d78,"MaxRestartCount") in mr, "@0xb6d78 membership yes"
    print(f"TASK5 MaxRestart-CS x{len(mr)} offsets={[hex(s) for s,_ in mr]} @b6d78-membership={'yes' if (0xb6d78,'MaxRestartCount') in mr else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-85)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("maxrestart", d[0xb6d50:0xb6d90]), ("data86", d[0xb9910:0xb9940]), ("force9f", d[0xb6f30:0xb6f60])]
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
    print(f"FUZZ-DONE seed=0x86 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane86)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AdspRestart no drift; MaxRestart next=RestartTimer gap32; data next=data2 gap40; "
              f"Force9f@b6f40 gap32 next=WaitVol yes; MaxRestartx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
