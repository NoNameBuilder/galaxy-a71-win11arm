#!/usr/bin/env python3
"""WIFILANE153 harness: EtwUnregister row FULL + SubC-last recheck + NextOfEtwUnregister row + census (stdlib only).

Basis quoted: scripts/test-wifilane152.py imported (lane152) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfEtwUnregister@0xb7858 (DebugSS) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD5), 12 cases cycling slices [0xb7800,0xb7838), [0xbdfe4,0xbee60),
[0xb7838,0xb7868) of base, mut_region kinds i%7, scratch tmp/phase-wifilane153/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane153"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane152 = _load("test_wifilane152", "test-wifilane152.py")
lane10 = lane152.lane10
uruns, mut_region, classifier_sanity = lane152.uruns, lane152.mut_region, lane152.classifier_sanity
FILES, BS = lane152.FILES, lane152.BS
VERDICT = "WIFILANE153-ETWUNREG153-SUBCLAST153-FUZZ12-0VIOL"
EU153_NEIGH = ((0xb7800,"EtwRegisterClassicProvider"),(0xb7858,"DebugSS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD5, 12, 2.0, 45.0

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
    # Task1 EtwRegisterClassicProvider recheck
    _i, _p, ec, _n = neigh(U, 0xb7800)
    assert (ec[0],ec[1],ec[2]) == (0xb7800,0xb7834,"EtwRegisterClassicProvider") and len(ec[2]) == 26, "EtwRegisterClassicProvider == lane152 (drift headline)"
    print(f"TASK1 EtwRegisterClassicProvider @{hex(ec[0])} len{len(ec[2])} MATCH")
    # Task2 EtwUnregister row FULL
    ui, up, uc, un = neigh(U, 0xb7838)
    assert (uc[0],uc[1],uc[2]) == (0xb7838,0xb7852,"EtwUnregister") and len(uc[2]) == 13, "EtwUnregister row text/len13 exact (drift headline)"
    assert (up, un) == EU153_NEIGH, "EtwUnregister prev/next exact (whole-file U-run order)"
    assert up == (0xb7800,"EtwRegisterClassicProvider"), "EtwUnregister prev==EtwRegisterClassicProvider@0xb7800 yes exact"
    assert len(un[1]) <= 60, "EtwUnregister next <=60c"
    gap_u = un[0] - 0xb7838
    assert gap_u == 0x20 == 32, "gap EtwUnregister-next 0x20(32B) exact"
    print(f"TASK2 EtwUnregister {uc[2]!r} len13 prev@{hex(up[0])} {up[1]!r} prev==EtwRegisterClassicProvider={'yes' if up==(0xb7800,'EtwRegisterClassicProvider') else 'no'} "
          f"next@{hex(un[0])} {un[1][:60]!r} gap={hex(gap_u)}({gap_u}B)")
    # Task3 SubC-last recheck (lane152 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-152 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane152 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-EtwUnregister row (same row @0xb7858, re-derived via DebugSS neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb7858)
    assert dp2 == (0xb7838,"EtwUnregister"), "NextOfEtwUnregister prev==EtwUnregister@0xb7838 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb7858,0xb7866,"DebugSS") and len(dc2[2]) == 7, "NextOfEtwUnregister row @0xb7858 text/len7 exact"
    assert dn2 == (0xb7868,"DisableTimeoutForWaitStates"), "DebugSS next==DisableTimeoutForWaitStates (basis)"
    assert len(dc2[2]) <= 60, "NextOfEtwUnregister text <=60c"
    gap_d = 0xb7858 - 0xb7838
    assert gap_d == 0x20 == 32, "gap NextOfEtwUnregister-EtwUnregister 0x20(32B) exact"
    print(f"TASK4 NextOfEtwUnregister @{hex(dc2[0])} len7 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==EtwUnregister={'yes' if dp2==(0xb7838,'EtwUnregister') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 EtwUnregister census (containing CS)
    ee = [(s,t) for s,e,t in U if "EtwUnregister" in t]
    assert ee == [(0xb7838,"EtwUnregister")] and len(ee) == 1, "EtwUnregister-containing x1 exact plainly actual"
    assert (0xb7838,"EtwUnregister") in ee, "@0xb7838 membership yes"
    print(f"TASK5 EtwUnregister-CS x{len(ee)} @b7838-membership={'yes' if (0xb7838,'EtwUnregister') in ee else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-152)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("etwunreg153", d[0xb7800:0xb7838]), ("subcl153", d[0xbdfe4:0xbee60]), ("nextetwunreg", d[0xb7838:0xb7868])]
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
    print(f"FUZZ-DONE seed=0xD5 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane153)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; EtwRegisterClassicProvider no drift; EtwUnregister next=DebugSS gap32; SubClast next=None gap=n/a; "
              f"NextOfEtwUnregister@b7858 DebugSS gap32 prev=EtwUnregister yes (same row); EtwUnregisterx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
