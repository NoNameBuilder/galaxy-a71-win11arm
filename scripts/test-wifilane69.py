#!/usr/bin/env python3
"""WIFILANE69 harness: SysMgr row + DebugSS row + _HID row + Snapdragon recount (stdlib only).

Basis quoted: scripts/test-wifilane68.py imported (lane68) for FILES, SNAP_TEXT/QSMDEV_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x69), 12 cases cycling slices [0x46c90,0x46cc0), [0xb7840,0xb7880),
[0xb7240,0xb7258) of base, mut_region kinds i%7, scratch tmp/phase-wifilane69/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane69"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane68 = _load("test_wifilane68", "test-wifilane68.py")
lane10 = lane68.lane10
uruns, mut_region, classifier_sanity = lane68.uruns, lane68.mut_region, lane68.classifier_sanity
FILES, BS, SNAP_TEXT, QSMDEV_TEXT = lane68.FILES, lane68.BS, lane68.SNAP_TEXT, lane68.QSMDEV_TEXT
VERDICT = "WIFILANE69-SYSMGR-DEBUGSS-SNAP2-FUZZ12-0VIOL"
THERM_TEXT = "Qualcomm(R) Modem Limiting Thermal Device"
SYSMGR_NEIGH = ((0x46c60,SNAP_TEXT),(0x46cf0,THERM_TEXT))
DEBUGSS_NEIGH = ((0xb7838,"EtwUnregister"),(0xb7868,"DisableTimeoutForWaitStates"))
HID_NEIGH = ((0xb7218,"WaitForD0Entry"),(0xb7258,"Mobile"))
SNAP_OFFS = [0x46c60,0xb9ee8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x69, 12, 2.0, 45.0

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
    # Task1 Snapdragon recheck
    _i, _p, sc, _n = neigh(U, 0x46c60)
    assert (sc[0],sc[1],sc[2]) == (0x46c60,0x46c9a,SNAP_TEXT) and len(sc[2]) == 29, "Snapdragon == lane68 (drift headline)"
    print(f"TASK1 Snapdragon @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 SysMgr row
    si, sp, sc2, sn = neigh(U, 0x46ca0)
    assert (sc2[0],sc2[1],sc2[2]) == (0x46ca0,0x46ce2,QSMDEV_TEXT) and len(sc2[2]) == 33, "SysMgr row text/len33 exact (drift headline)"
    assert (sp, sn) == SYSMGR_NEIGH, "SysMgr prev/next exact (U-run order)"
    assert sp == (0x46c60,SNAP_TEXT), "SysMgr prev==Snapdragon@0x46c60 yes exact"
    assert len(sn[1]) <= 60, "SysMgr next <=60c"
    gap_s = sn[0] - 0x46ca0
    assert gap_s == 0x50 == 80, "gap SysMgr-next 0x50(80B) exact"
    print(f"TASK2 SysMgr {sc2[2]!r} len33 prev@{hex(sp[0])} {sp[1]!r} prev==Snapdragon={'yes' if sp==(0x46c60,SNAP_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 DebugSS row
    di, dp, dc, dn = neigh(U, 0xb7858)
    assert (dc[0],dc[1],dc[2]) == (0xb7858,0xb7866,"DebugSS") and len(dc[2]) == 7, "DebugSS row text/len7 exact (drift headline)"
    assert (dp, dn) == DEBUGSS_NEIGH, "DebugSS prev/next exact"
    assert dp == (0xb7838,"EtwUnregister"), "DebugSS prev==EtwUnregister@0xb7838 yes exact"
    assert len(dn[1]) <= 60, "DebugSS next <=60c"
    gap_d = dn[0] - 0xb7858
    assert gap_d == 0x10 == 16, "gap DebugSS-next 0x10(16B) exact"
    print(f"TASK3 DebugSS {dc[2]!r} len7 prev@{hex(dp[0])} {dp[1]!r} prev==EtwUnreg={'yes' if dp==(0xb7838,'EtwUnregister') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 _HID row
    hi, hp, hc, hn = neigh(U, 0xb7238)
    assert (hc[0],hc[1],hc[2]) == (0xb7238,0xb7240,"_HID") and len(hc[2]) == 4, "_HID row @0xb7238 text/len4 exact"
    assert (hp, hn) == HID_NEIGH, "_HID prev/next exact"
    assert hn == (0xb7258,"Mobile"), "_HID next==Mobile@0xb7258 yes exact"
    assert len(hp[1]) <= 60, "_HID prev <=60c"
    gap_h = 0xb7258 - 0xb7238
    assert gap_h == 0x20 == 32, "gap Mobile-HID 0x20(32B) exact"
    print(f"TASK4 HIDprev @{hex(hc[0])} len4 {hc[2]!r} prev@{hex(hp[0])} {hp[1][:60]!r} "
          f"next@{hex(hn[0])} {hn[1]!r} next==Mobile={'yes' if hn==(0xb7258,'Mobile') else 'no'} gap={hex(gap_h)}({gap_h}B)")
    # Task5 Snapdragon recount (lane68 method)
    sd = [(s,t) for s,e,t in U if "Snapdragon" in t]
    assert [s for s,_t in sd] == SNAP_OFFS and len(sd) == 2, "Snapdragon-containing x2 exact (candidate x2 confirmed)"
    print(f"TASK5 Snapdragon-CS x{len(sd)} offsets={[hex(s) for s,_ in sd]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-68)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("sysmgr", d[0x46c90:0x46cc0]), ("debugss", d[0xb7840:0xb7880]), ("hid", d[0xb7240:0xb7258])]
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
    print(f"FUZZ-DONE seed=0x69 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane69)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Snapdragon no drift; SysMgr next=Thermal gap80; DebugSS next=DisableTimeout gap16; "
              f"HIDprev@b7238 gap32 next=Mobile yes; Snapdragonx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
