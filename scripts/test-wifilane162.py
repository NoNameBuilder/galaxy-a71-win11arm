#!/usr/bin/env python3
"""WIFILANE162 harness: Subsystem crashed row FULL + SubC-last + NextOfSubsysCrash + census (stdlib only).

Basis quoted: scripts/test-wifilane161.py imported (lane161) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSubsystemCrashed@0xb97ac (Info) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xDE), 12 cases cycling slices [0xb9754,0xb9780), [0xbdfe4,0xbee60),
[0xb9780,0xb97b0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane162/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane162"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane161 = _load("test_wifilane161", "test-wifilane161.py")
lane10 = lane161.lane10
uruns, mut_region, classifier_sanity = lane161.uruns, lane161.mut_region, lane161.classifier_sanity
FILES, BS = lane161.FILES, lane161.BS
VERDICT = "WIFILANE162-SUBCRASH162-SUBCLAST162-FUZZ12-0VIOL"
SC162_NEIGH = ((0xb9754,"Subsystem started"),(0xb97ac,"Info"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xDE, 12, 2.0, 45.0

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
    # Task1 Subsystem started recheck
    _i, _p, sc, _n = neigh(U, 0xb9754)
    assert (sc[0],sc[1],sc[2]) == (0xb9754,0xb9776,"Subsystem started") and len(sc[2]) == 17, "Subsystem started == lane161 (drift headline)"
    print(f"TASK1 Subsystem started @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 Subsystem crashed row FULL
    ci, cp, cc, cn = neigh(U, 0xb9780)
    assert (cc[0],cc[1],cc[2]) == (0xb9780,0xb97a2,"Subsystem crashed") and len(cc[2]) == 17, "Subsystem crashed row text/len17 exact (drift headline)"
    assert (cp, cn) == SC162_NEIGH, "Subsystem crashed prev/next exact (whole-file U-run order)"
    assert cp == (0xb9754,"Subsystem started"), "Subsystem crashed prev==Subsystem started@0xb9754 yes exact"
    assert len(cn[1]) <= 60, "Subsystem crashed next <=60c"
    gap_c = cn[0] - 0xb9780
    assert gap_c == 0x2c == 44, "gap Subsystem-crashed-next 0x2c(44B) exact"
    print(f"TASK2 Subsystem crashed {cc[2]!r} len17 prev@{hex(cp[0])} {cp[1]!r} prev==SubsystemStarted={'yes' if cp==(0xb9754,'Subsystem started') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 SubC-last recheck (lane161 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-161 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane161 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-Subsystem-crashed row (same row @0xb97ac, re-derived via Info neighbours)
    ii, ip2, ic2, in2 = neigh(U, 0xb97ac)
    assert ip2 == (0xb9780,"Subsystem crashed"), "NextOfSubsystemCrashed prev==Subsystem crashed@0xb9780 plainly actual (same row as Task2 next)"
    assert (ic2[0],ic2[1],ic2[2]) == (0xb97ac,0xb97b4,"Info") and len(ic2[2]) == 4, "NextOfSubsystemCrashed row @0xb97ac text/len4 exact"
    assert in2 == (0xb97c0,"Error"), "Info next==Error (basis)"
    assert len(ic2[2]) <= 60, "NextOfSubsystemCrashed text <=60c"
    gap_i = 0xb97ac - 0xb9780
    assert gap_i == 0x2c == 44, "gap NextOfSubsystemCrashed-Subsystem-crashed 0x2c(44B) exact"
    print(f"TASK4 NextOfSubsystemCrashed @{hex(ic2[0])} len4 {ic2[2]!r} prev@{hex(ip2[0])} {ip2[1]!r} prev==SubsystemCrashed={'yes' if ip2==(0xb9780,'Subsystem crashed') else 'no'} gap={hex(gap_i)}({gap_i}B)")
    # Task5 Subsystem crashed census (containing CS)
    ss = [(s,t) for s,e,t in U if "Subsystem crashed" in t]
    assert ss == [(0xb9780,"Subsystem crashed")] and len(ss) == 1, "Subsystem crashed-containing x1 exact plainly actual"
    assert (0xb9780,"Subsystem crashed") in ss, "@0xb9780 membership yes"
    print(f"TASK5 SubsystemCrashed-CS x{len(ss)} @b9780-membership={'yes' if (0xb9780,'Subsystem crashed') in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-161)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("subcrash162", d[0xb9754:0xb9780]), ("subcl162", d[0xbdfe4:0xbee60]), ("nextsubcrash", d[0xb9780:0xb97b0])]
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
    print(f"FUZZ-DONE seed=0xDE cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane162)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Subsystem started no drift; Subsystem crashed next=Info gap44; SubClast next=None gap=n/a; "
              f"NextOfSubsystemCrashed@b97ac Info gap44 prev=Subsystem crashed yes (same row); SubsystemCrashedx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
