#!/usr/bin/env python3
"""WIFILANE68 harness: Snapdragon row + EtwUnregister row + Mobile row + Snapdragon census (stdlib only).

Basis quoted: scripts/test-wifilane67.py imported (lane67) for FILES, QCOM_TEXT/SNAP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x68), 12 cases cycling slices [0x46c50,0x46c90), [0xb7820,0xb7860),
[0xb7250,0xb7268) of base, mut_region kinds i%7, scratch tmp/phase-wifilane68/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane68"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane67 = _load("test_wifilane67", "test-wifilane67.py")
lane10 = lane67.lane10
uruns, mut_region, classifier_sanity = lane67.uruns, lane67.mut_region, lane67.classifier_sanity
FILES, BS, QCOM_TEXT, SNAP_TEXT = lane67.FILES, lane67.BS, lane67.QCOM_TEXT, lane67.SNAP_TEXT
VERDICT = "WIFILANE68-SNAPDRAGON2-ETWUNREG-FUZZ12-0VIOL"
QSMDEV_TEXT = "Qualcomm(R) System Manager Device"
SNAP_NEIGH = ((0x46c30,QCOM_TEXT),(0x46ca0,QSMDEV_TEXT))
ETWUN_NEIGH = ((0xb7800,"EtwRegisterClassicProvider"),(0xb7858,"DebugSS"))
MOB_NEIGH = ((0xb7238,"_HID"),(0xb7268,"Desktop"))
SNAP_OFFS = [0x46c60,0xb9ee8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x68, 12, 2.0, 45.0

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
    # Task1 Aqstic recheck
    _i, _p, ac, _n = neigh(U, 0x46c30)
    assert (ac[0],ac[1],ac[2]) == (0x46c30,0x46c5c,QCOM_TEXT) and len(ac[2]) == 22, "Aqstic == lane67 (drift headline)"
    print(f"TASK1 Aqstic @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 Snapdragon row
    si, sp, sc, sn = neigh(U, 0x46c60)
    assert (sc[0],sc[1],sc[2]) == (0x46c60,0x46c9a,SNAP_TEXT) and len(sc[2]) == 29, "Snapdragon row text/len29 exact (drift headline)"
    assert (sp, sn) == SNAP_NEIGH, "Snapdragon prev/next exact (U-run order)"
    assert sp == (0x46c30,QCOM_TEXT), "Snapdragon prev==Aqstic@0x46c30 yes exact"
    assert len(sn[1]) <= 60, "Snapdragon next <=60c"
    gap_s = sn[0] - 0x46c60
    assert gap_s == 0x40 == 64, "gap Snapdragon-next 0x40(64B) exact"
    print(f"TASK2 Snapdragon {sc[2]!r} len29 prev@{hex(sp[0])} {sp[1]!r} prev==Aqstic={'yes' if sp==(0x46c30,QCOM_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 EtwUnregister row
    ei, ep, ec, en = neigh(U, 0xb7838)
    assert (ec[0],ec[1],ec[2]) == (0xb7838,0xb7852,"EtwUnregister") and len(ec[2]) == 13, "EtwUnregister row text/len13 exact (drift headline)"
    assert (ep, en) == ETWUN_NEIGH, "EtwUnregister prev/next exact"
    assert ep == (0xb7800,"EtwRegisterClassicProvider"), "EtwUnreg prev==EtwRegister@0xb7800 yes exact"
    assert len(en[1]) <= 60, "EtwUnregister next <=60c"
    gap_e = en[0] - 0xb7838
    assert gap_e == 0x20 == 32, "gap EtwUnreg-next 0x20(32B) exact"
    print(f"TASK3 EtwUnreg {ec[2]!r} len13 prev@{hex(ep[0])} {ep[1]!r} prev==EtwReg={'yes' if ep==(0xb7800,'EtwRegisterClassicProvider') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task4 Mobile row
    mi, mp, mc, mn = neigh(U, 0xb7258)
    assert (mc[0],mc[1],mc[2]) == (0xb7258,0xb7264,"Mobile") and len(mc[2]) == 6, "Mobile row @0xb7258 text/len6 exact"
    assert (mp, mn) == MOB_NEIGH, "Mobile prev/next exact"
    assert mn == (0xb7268,"Desktop"), "Mobile next==Desktop@0xb7268 yes exact"
    assert len(mp[1]) <= 60, "Mobile prev <=60c"
    gap_m = 0xb7268 - 0xb7258
    assert gap_m == 0x10 == 16, "gap Desktop-Mobile 0x10(16B) exact"
    print(f"TASK4 Mobile @{hex(mc[0])} len6 {mc[2]!r} prev@{hex(mp[0])} {mp[1][:60]!r} "
          f"next@{hex(mn[0])} {mn[1]!r} next==Desktop={'yes' if mn==(0xb7268,'Desktop') else 'no'} gap={hex(gap_m)}({gap_m}B)")
    # Task5 Snapdragon census (expect1 candidate refuted, actual x2)
    sd = [(s,t) for s,e,t in U if "Snapdragon" in t]
    assert [s for s,_t in sd] == SNAP_OFFS and len(sd) == 2, "Snapdragon-containing x2 exact plainly actual (candidate x1 refuted)"
    assert (0x46c60,SNAP_TEXT) in sd, "@0x46c60 membership yes"
    print(f"TASK5 Snapdragon-CS x{len(sd)} offsets={[hex(s) for s,_ in sd]} @46c60-membership={'yes' if (0x46c60,SNAP_TEXT) in sd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-67)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("snapdragon", d[0x46c50:0x46c90]), ("etwunreg", d[0xb7820:0xb7860]), ("mobile", d[0xb7250:0xb7268])]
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
    print(f"FUZZ-DONE seed=0x68 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane68)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Aqstic no drift; Snapdragon next=QSMDev gap64; EtwUnreg next=DebugSS gap32; "
              f"Mobile@b7258 gap16 next=Desktop yes; Snapdragonx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
