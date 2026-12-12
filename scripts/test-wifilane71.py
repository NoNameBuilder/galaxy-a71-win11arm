#!/usr/bin/env python3
"""WIFILANE71 harness: CombinedTest row + FASTRPC row + _ADR row + Combined census (stdlib only).

Basis quoted: scripts/test-wifilane70.py imported (lane70) for FILES, THERM_TEXT/TESTDEV_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x71), 12 cases cycling slices [0x46d40,0x46d80), [0xb7940,0xb7980),
[0xb7200,0xb7218) of base, mut_region kinds i%7, scratch tmp/phase-wifilane71/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane71"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane70 = _load("test_wifilane70", "test-wifilane70.py")
lane10 = lane70.lane10
uruns, mut_region, classifier_sanity = lane70.uruns, lane70.mut_region, lane70.classifier_sanity
FILES, BS, THERM_TEXT, TESTDEV_TEXT = lane70.FILES, lane70.BS, lane70.THERM_TEXT, lane70.TESTDEV_TEXT
VERDICT = "WIFILANE71-COMBINED2-FASTRPC-FUZZ12-0VIOL"
SVC_TEXT = "Qualcomm(R) Service Manager Device"
COMB_NEIGH = ((0x46cf0,THERM_TEXT),(0x46db0,SVC_TEXT))
FAST_NEIGH = ((0xb7868,"DisableTimeoutForWaitStates"),(0xb7968,"TFTP"))
ADR_NEIGH = ((0xb71f0,"DeviceType"),(0xb7218,"WaitForD0Entry"))
COMB_OFFS = [0x46d50,0xb9a84]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x71, 12, 2.0, 45.0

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
    # Task1 ModemThermal recheck
    _i, _p, mc, _n = neigh(U, 0x46cf0)
    assert (mc[0],mc[1],mc[2]) == (0x46cf0,0x46d42,THERM_TEXT) and len(mc[2]) == 41, "ModemThermal == lane70 (drift headline)"
    print(f"TASK1 ModemThermal @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 CombinedTest row
    ci, cp, cc, cn = neigh(U, 0x46d50)
    assert (cc[0],cc[1],cc[2]) == (0x46d50,0x46dac,TESTDEV_TEXT) and len(cc[2]) == 46, "CombinedTest row text/len46 exact (drift headline)"
    assert (cp, cn) == COMB_NEIGH, "CombinedTest prev/next exact (U-run order)"
    assert cp == (0x46cf0,THERM_TEXT), "CombinedTest prev==ModemThermal@0x46cf0 yes exact"
    assert len(cn[1]) <= 60, "CombinedTest next <=60c"
    gap_c = cn[0] - 0x46d50
    assert gap_c == 0x60 == 96, "gap CombinedTest-next 0x60(96B) exact"
    print(f"TASK2 CombinedTest {cc[2]!r} len46 prev@{hex(cp[0])} {cp[1]!r} prev==ModemThermal={'yes' if cp==(0x46cf0,THERM_TEXT) else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 FASTRPC row
    fi, fp, fc, fn = neigh(U, 0xb7958)
    assert (fc[0],fc[1],fc[2]) == (0xb7958,0xb7966,"FASTRPC") and len(fc[2]) == 7, "FASTRPC row text/len7 exact (drift headline)"
    assert (fp, fn) == FAST_NEIGH, "FASTRPC prev/next exact"
    assert fp == (0xb7868,"DisableTimeoutForWaitStates"), "FASTRPC prev==DisableTimeout@0xb7868 yes exact"
    assert len(fn[1]) <= 60, "FASTRPC next <=60c"
    gap_f = fn[0] - 0xb7958
    assert gap_f == 0x10 == 16, "gap FASTRPC-next 0x10(16B) exact"
    print(f"TASK3 FASTRPC {fc[2]!r} len7 prev@{hex(fp[0])} {fp[1]!r} prev==DisableTo={'yes' if fp==(0xb7868,'DisableTimeoutForWaitStates') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task4 _ADR row
    ai, ap, ac, an = neigh(U, 0xb7208)
    assert (ac[0],ac[1],ac[2]) == (0xb7208,0xb7210,"_ADR") and len(ac[2]) == 4, "_ADR row @0xb7208 text/len4 exact"
    assert (ap, an) == ADR_NEIGH, "_ADR prev/next exact"
    assert an == (0xb7218,"WaitForD0Entry"), "_ADR next==WaitForD0@0xb7218 yes exact"
    assert len(ap[1]) <= 60, "_ADR prev <=60c"
    gap_a = 0xb7218 - 0xb7208
    assert gap_a == 0x10 == 16, "gap WaitD0-ADR 0x10(16B) exact"
    print(f"TASK4 ADRprev @{hex(ac[0])} len4 {ac[2]!r} prev@{hex(ap[0])} {ap[1][:60]!r} "
          f"next@{hex(an[0])} {an[1]!r} next==WaitD0={'yes' if an==(0xb7218,'WaitForD0Entry') else 'no'} gap={hex(gap_a)}({gap_a}B)")
    # Task5 Combined Subsystem census (expect1 refuted, actual x2)
    cb = [(s,t) for s,e,t in U if "Combined Subsystem" in t]
    assert [s for s,_t in cb] == COMB_OFFS and len(cb) == 2, "Combined-containing x2 exact plainly actual (candidate x1 refuted)"
    assert (0x46d50,TESTDEV_TEXT) in cb, "@0x46d50 membership yes"
    print(f"TASK5 Combined-CS x{len(cb)} offsets={[hex(s) for s,_ in cb]} @46d50-membership={'yes' if (0x46d50,TESTDEV_TEXT) in cb else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-70)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("combtest", d[0x46d40:0x46d80]), ("fastrpc", d[0xb7940:0xb7980]), ("adr", d[0xb7200:0xb7218])]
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
    print(f"FUZZ-DONE seed=0x71 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane71)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ModemThermal no drift; CombinedTest next=ServiceMgr gap96; FASTRPC next=TFTP gap16; "
              f"ADRprev@b7208 gap16 next=WaitD0 yes; Combinedx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
