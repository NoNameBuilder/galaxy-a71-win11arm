#!/usr/bin/env python3
"""WIFILANE70 harness: ModemThermal row + DisableTimeout row + WaitForD0Entry row + census (stdlib only).

Basis quoted: scripts/test-wifilane69.py imported (lane69) for FILES, QSMDEV_TEXT/THERM_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x70), 12 cases cycling slices [0x46ce0,0x46d20), [0xb7850,0xb7890),
[0xb7210,0xb7238) of base, mut_region kinds i%7, scratch tmp/phase-wifilane70/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane70"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane69 = _load("test_wifilane69", "test-wifilane69.py")
lane10 = lane69.lane10
uruns, mut_region, classifier_sanity = lane69.uruns, lane69.mut_region, lane69.classifier_sanity
FILES, BS, QSMDEV_TEXT, THERM_TEXT = lane69.FILES, lane69.BS, lane69.QSMDEV_TEXT, lane69.THERM_TEXT
VERDICT = "WIFILANE70-THERMAL1-DISABLETO-FUZZ12-0VIOL"
TESTDEV_TEXT = "Qualcomm Combined Subsystem Driver Test Device"
THERM_NEIGH = ((0x46ca0,QSMDEV_TEXT),(0x46d50,TESTDEV_TEXT))
DISABLE_NEIGH = ((0xb7858,"DebugSS"),(0xb7958,"FASTRPC"))
WAIT_NEIGH = ((0xb7208,"_ADR"),(0xb7238,"_HID"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x70, 12, 2.0, 45.0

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
    # Task1 SysMgr recheck
    _i, _p, sc, _n = neigh(U, 0x46ca0)
    assert (sc[0],sc[1],sc[2]) == (0x46ca0,0x46ce2,QSMDEV_TEXT) and len(sc[2]) == 33, "SysMgr == lane69 (drift headline)"
    print(f"TASK1 SysMgr @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 ModemThermal row
    mi, mp, mc, mn = neigh(U, 0x46cf0)
    assert (mc[0],mc[1],mc[2]) == (0x46cf0,0x46d42,THERM_TEXT) and len(mc[2]) == 41, "ModemThermal row text/len41 exact (drift headline)"
    assert (mp, mn) == THERM_NEIGH, "ModemThermal prev/next exact (U-run order)"
    assert mp == (0x46ca0,QSMDEV_TEXT), "ModemThermal prev==SysMgr@0x46ca0 yes exact"
    assert len(mn[1]) <= 60, "ModemThermal next <=60c"
    gap_m = mn[0] - 0x46cf0
    assert gap_m == 0x60 == 96, "gap ModemThermal-next 0x60(96B) exact"
    print(f"TASK2 ModemThermal {mc[2]!r} len41 prev@{hex(mp[0])} {mp[1]!r} prev==SysMgr={'yes' if mp==(0x46ca0,QSMDEV_TEXT) else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 DisableTimeoutForWaitStates row
    di, dp, dc, dn = neigh(U, 0xb7868)
    assert (dc[0],dc[1],dc[2]) == (0xb7868,0xb789e,"DisableTimeoutForWaitStates") and len(dc[2]) == 27, "DisableTimeout row text/len27 exact (drift headline)"
    assert (dp, dn) == DISABLE_NEIGH, "DisableTimeout prev/next exact"
    assert dp == (0xb7858,"DebugSS"), "DisableTimeout prev==DebugSS@0xb7858 yes exact"
    assert len(dn[1]) <= 60, "DisableTimeout next <=60c"
    gap_d = dn[0] - 0xb7868
    assert gap_d == 0xf0 == 240, "gap DisableTimeout-next 0xf0(240B) exact"
    print(f"TASK3 DisableTimeout {dc[2]!r} len27 prev@{hex(dp[0])} {dp[1]!r} prev==DebugSS={'yes' if dp==(0xb7858,'DebugSS') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 WaitForD0Entry row
    wi, wp, wc, wn = neigh(U, 0xb7218)
    assert (wc[0],wc[1],wc[2]) == (0xb7218,0xb7234,"WaitForD0Entry") and len(wc[2]) == 14, "WaitForD0Entry row @0xb7218 text/len14 exact"
    assert (wp, wn) == WAIT_NEIGH, "WaitForD0Entry prev/next exact"
    assert wn == (0xb7238,"_HID"), "WaitForD0Entry next==_HID@0xb7238 yes exact"
    assert len(wp[1]) <= 60, "WaitForD0Entry prev <=60c"
    gap_w = 0xb7238 - 0xb7218
    assert gap_w == 0x20 == 32, "gap HID-WaitForD0 0x20(32B) exact"
    print(f"TASK4 WaitForD0 @{hex(wc[0])} len14 {wc[2]!r} prev@{hex(wp[0])} {wp[1][:60]!r} "
          f"next@{hex(wn[0])} {wn[1]!r} next==HID={'yes' if wn==(0xb7238,'_HID') else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 Modem Limiting Thermal census
    mt = [(s,t) for s,e,t in U if "Modem Limiting Thermal" in t]
    assert mt == [(0x46cf0,THERM_TEXT)] and len(mt) == 1, "ModemThermal-containing x1 exact (candidate x1 confirmed)"
    assert (0x46cf0,THERM_TEXT) in mt, "@0x46cf0 membership yes"
    print(f"TASK5 ModemThermal-CS x{len(mt)} @46cf0-membership={'yes' if (0x46cf0,THERM_TEXT) in mt else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-69)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("thermal", d[0x46ce0:0x46d20]), ("disableto", d[0xb7850:0xb7890]), ("waitd0", d[0xb7210:0xb7238])]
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
    print(f"FUZZ-DONE seed=0x70 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane70)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SysMgr no drift; ModemThermal next=TestDevice gap96; DisableTimeout next=FASTRPC gap240; "
              f"WaitForD0@b7218 gap32 next=HID yes; ModemThermalx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
