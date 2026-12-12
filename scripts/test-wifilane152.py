#!/usr/bin/env python3
"""WIFILANE152 harness: EtwRegisterClassicProvider row FULL + SubC-last + NextOfEtwReg + census (stdlib only).

Basis quoted: scripts/test-wifilane151.py imported (lane151) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfEtwRegister@0xb7838 (EtwUnregister) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD4), 12 cases cycling slices [0xb77c8,0xb7800), [0xbdfe4,0xbee60),
[0xb7800,0xb7830) of base, mut_region kinds i%7, scratch tmp/phase-wifilane152/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane152"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane151 = _load("test_wifilane151", "test-wifilane151.py")
lane10 = lane151.lane10
uruns, mut_region, classifier_sanity = lane151.uruns, lane151.mut_region, lane151.classifier_sanity
FILES, BS = lane151.FILES, lane151.BS
VERDICT = "WIFILANE152-ETWREG152-SUBCLAST152-FUZZ12-0VIOL"
ER152_NEIGH = ((0xb77c8,"WmiQueryTraceInformation"),(0xb7838,"EtwUnregister"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD4, 12, 2.0, 45.0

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
    # Task1 WmiQueryTraceInformation recheck
    _i, _p, qc, _n = neigh(U, 0xb77c8)
    assert (qc[0],qc[1],qc[2]) == (0xb77c8,0xb77f8,"WmiQueryTraceInformation") and len(qc[2]) == 24, "WmiQueryTraceInformation == lane151 (drift headline)"
    print(f"TASK1 WmiQueryTraceInformation @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 EtwRegisterClassicProvider row FULL
    ei, ep, ec, en = neigh(U, 0xb7800)
    assert (ec[0],ec[1],ec[2]) == (0xb7800,0xb7834,"EtwRegisterClassicProvider") and len(ec[2]) == 26, "EtwRegisterClassicProvider row text/len26 exact (drift headline)"
    assert (ep, en) == ER152_NEIGH, "EtwRegisterClassicProvider prev/next exact (whole-file U-run order)"
    assert ep == (0xb77c8,"WmiQueryTraceInformation"), "EtwRegisterClassicProvider prev==WmiQuery@0xb77c8 yes exact"
    assert len(en[1]) <= 60, "EtwRegisterClassicProvider next <=60c"
    gap_e = en[0] - 0xb7800
    assert gap_e == 0x38 == 56, "gap EtwRegisterClassicProvider-next 0x38(56B) exact"
    print(f"TASK2 EtwRegisterClassicProvider {ec[2]!r} len26 prev@{hex(ep[0])} {ep[1]!r} prev==WmiQuery={'yes' if ep==(0xb77c8,'WmiQueryTraceInformation') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task3 SubC-last recheck (lane151 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-151 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane151 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-EtwRegisterClassicProvider row (same row @0xb7838, re-derived via EtwUnregister neighbours)
    ui, up2, uc2, un2 = neigh(U, 0xb7838)
    assert up2 == (0xb7800,"EtwRegisterClassicProvider"), "NextOfEtwRegister prev==EtwRegisterClassicProvider@0xb7800 plainly actual (same row as Task2 next)"
    assert (uc2[0],uc2[1],uc2[2]) == (0xb7838,0xb7852,"EtwUnregister") and len(uc2[2]) == 13, "NextOfEtwRegister row @0xb7838 text/len13 exact"
    assert un2 == (0xb7858,"DebugSS"), "EtwUnregister next==DebugSS (basis)"
    assert len(uc2[2]) <= 60, "NextOfEtwRegister text <=60c"
    gap_u = 0xb7838 - 0xb7800
    assert gap_u == 0x38 == 56, "gap NextOfEtwRegister-EtwRegisterClassicProvider 0x38(56B) exact"
    print(f"TASK4 NextOfEtwRegister @{hex(uc2[0])} len13 {uc2[2]!r} prev@{hex(up2[0])} {up2[1]!r} prev==EtwRegister={'yes' if up2==(0xb7800,'EtwRegisterClassicProvider') else 'no'} gap={hex(gap_u)}({gap_u}B)")
    # Task5 EtwRegisterClassicProvider census (containing CS)
    ee = [(s,t) for s,e,t in U if "EtwRegisterClassicProvider" in t]
    assert ee == [(0xb7800,"EtwRegisterClassicProvider")] and len(ee) == 1, "EtwRegisterClassicProvider-containing x1 exact plainly actual"
    assert (0xb7800,"EtwRegisterClassicProvider") in ee, "@0xb7800 membership yes"
    print(f"TASK5 EtwRegisterClassicProvider-CS x{len(ee)} @b7800-membership={'yes' if (0xb7800,'EtwRegisterClassicProvider') in ee else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-151)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("etwreg152", d[0xb77c8:0xb7800]), ("subcl152", d[0xbdfe4:0xbee60]), ("nextetwreg", d[0xb7800:0xb7830])]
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
    print(f"FUZZ-DONE seed=0xD4 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane152)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; WmiQuery no drift; EtwRegisterClassicProvider next=EtwUnregister gap56; SubClast next=None gap=n/a; "
              f"NextOfEtwRegister@b7838 EtwUnregister gap56 prev=EtwRegister yes (same row); EtwRegisterClassicProviderx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
