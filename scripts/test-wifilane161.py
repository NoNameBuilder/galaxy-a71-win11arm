#!/usr/bin/env python3
"""WIFILANE161 harness: Subsystem started row FULL + SubC-last + NextOfSubsysStart + census (stdlib only).

Basis quoted: scripts/test-wifilane160.py imported (lane160) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSubsystemStarted@0xb9780 (Subsystem crashed) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xDD), 12 cases cycling slices [0xb96ea,0xb9754), [0xbdfe4,0xbee60),
[0xb9754,0xb9784) of base, mut_region kinds i%7, scratch tmp/phase-wifilane161/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane161"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane160 = _load("test_wifilane160", "test-wifilane160.py")
lane10 = lane160.lane10
uruns, mut_region, classifier_sanity = lane160.uruns, lane160.mut_region, lane160.classifier_sanity
FILES, BS = lane160.FILES, lane160.BS
VERDICT = "WIFILANE161-SUBSTART161-SUBCLAST161-FUZZ12-0VIOL"
SS161_NEIGH = ((0xb96ea,"WEVT_TEMPLATE"),(0xb9780,"Subsystem crashed"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xDD, 12, 2.0, 45.0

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
    # Task1 WEVT_TEMPLATE recheck
    _i, _p, wc, _n = neigh(U, 0xb96ea)
    assert (wc[0],wc[1],wc[2]) == (0xb96ea,0xb9704,"WEVT_TEMPLATE") and len(wc[2]) == 13, "WEVT_TEMPLATE == lane160 (drift headline)"
    print(f"TASK1 WEVT_TEMPLATE @{hex(wc[0])} len{len(wc[2])} MATCH")
    # Task2 Subsystem started row FULL
    si, sp, sc, sn = neigh(U, 0xb9754)
    assert (sc[0],sc[1],sc[2]) == (0xb9754,0xb9776,"Subsystem started") and len(sc[2]) == 17, "Subsystem started row text/len17 exact (drift headline)"
    assert (sp, sn) == SS161_NEIGH, "Subsystem started prev/next exact (whole-file U-run order)"
    assert sp == (0xb96ea,"WEVT_TEMPLATE"), "Subsystem started prev==WEVT_TEMPLATE@0xb96ea yes exact"
    assert len(sn[1]) <= 60, "Subsystem started next <=60c"
    gap_s = sn[0] - 0xb9754
    assert gap_s == 0x2c == 44, "gap Subsystem-started-next 0x2c(44B) exact"
    print(f"TASK2 Subsystem started {sc[2]!r} len17 prev@{hex(sp[0])} {sp[1]!r} prev==WEVT_TEMPLATE={'yes' if sp==(0xb96ea,'WEVT_TEMPLATE') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 SubC-last recheck (lane160 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-160 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane160 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-Subsystem-started row (same row @0xb9780, re-derived via Subsystem crashed neighbours)
    ci, cp2, cc2, cn2 = neigh(U, 0xb9780)
    assert cp2 == (0xb9754,"Subsystem started"), "NextOfSubsystemStarted prev==Subsystem started@0xb9754 plainly actual (same row as Task2 next)"
    assert (cc2[0],cc2[1],cc2[2]) == (0xb9780,0xb97a2,"Subsystem crashed") and len(cc2[2]) == 17, "NextOfSubsystemStarted row @0xb9780 text/len17 exact"
    assert cn2 == (0xb97ac,"Info"), "Subsystem crashed next==Info (basis)"
    assert len(cc2[2]) <= 60, "NextOfSubsystemStarted text <=60c"
    gap_c = 0xb9780 - 0xb9754
    assert gap_c == 0x2c == 44, "gap NextOfSubsystemStarted-Subsystem-started 0x2c(44B) exact"
    print(f"TASK4 NextOfSubsystemStarted @{hex(cc2[0])} len17 {cc2[2]!r} prev@{hex(cp2[0])} {cp2[1]!r} prev==SubsystemStarted={'yes' if cp2==(0xb9754,'Subsystem started') else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 Subsystem started census (containing CS)
    ss = [(s,t) for s,e,t in U if "Subsystem started" in t]
    assert ss == [(0xb9754,"Subsystem started")] and len(ss) == 1, "Subsystem started-containing x1 exact plainly actual"
    assert (0xb9754,"Subsystem started") in ss, "@0xb9754 membership yes"
    print(f"TASK5 SubsystemStarted-CS x{len(ss)} @b9754-membership={'yes' if (0xb9754,'Subsystem started') in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-160)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("substart161", d[0xb96ea:0xb9754]), ("subcl161", d[0xbdfe4:0xbee60]), ("nextsubstart", d[0xb9754:0xb9784])]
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
    print(f"FUZZ-DONE seed=0xDD cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane161)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; WEVT_TEMPLATE no drift; Subsystem started next=Subsystem crashed gap44; SubClast next=None gap=n/a; "
              f"NextOfSubsystemStarted@b9780 Subsystem crashed gap44 prev=Subsystem started yes (same row); SubsystemStartedx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
