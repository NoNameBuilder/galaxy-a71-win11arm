#!/usr/bin/env python3
"""WIFILANE167 harness: System2 row FULL + SubC-last + NextOfSystem2 row + System census (stdlib only).

Basis quoted: scripts/test-wifilane166.py imported (lane166) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSystem2@0xb98ef (EventData) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xE3), 12 cases cycling slices [0xb97f4,0xb989c), [0xbdfe4,0xbee60),
[0xb989c,0xb98cc) of base, mut_region kinds i%7, scratch tmp/phase-wifilane167/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane167"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane166 = _load("test_wifilane166", "test-wifilane166.py")
lane10 = lane166.lane10
uruns, mut_region, classifier_sanity = lane166.uruns, lane166.mut_region, lane166.classifier_sanity
FILES, BS = lane166.FILES, lane166.BS
VERDICT = "WIFILANE167-SYSTEM2-SUBCLAST167-FUZZ12-0VIOL"
SYS167_NEIGH = ((0xb97f4,"System"),(0xb98ef,"EventData"))
SYS167_CENSUS = lane166.SYS166_CENSUS
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xE3, 12, 2.0, 45.0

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
    # Task1 System@b97f4 recheck
    _i, _p, sc, _n = neigh(U, 0xb97f4)
    assert (sc[0],sc[1],sc[2]) == (0xb97f4,0xb9800,"System") and len(sc[2]) == 6, "System@b97f4 == lane166 (drift headline)"
    print(f"TASK1 System@b97f4 @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 System2 row FULL @0xb989c
    si, sp, sc2_, sn = neigh(U, 0xb989c)
    assert (sc2_[0],sc2_[1],sc2_[2]) == (0xb989c,0xb98a8,"System") and len(sc2_[2]) == 6, "System2 row@b989c text/len6 exact (drift headline)"
    assert (sp, sn) == SYS167_NEIGH, "System2 prev/next exact (whole-file U-run order)"
    assert sp == (0xb97f4,"System"), "System2 prev==System@b97f4 yes exact"
    assert len(sn[1]) <= 60, "System2 next <=60c"
    gap_s = sn[0] - 0xb989c
    assert gap_s == 0x53 == 83, "gap System2-next 0x53(83B) exact"
    print(f"TASK2 System2 {sc2_[2]!r} len6 prev@{hex(sp[0])} {sp[1]!r} prev==System={'yes' if sp==(0xb97f4,'System') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 SubC-last recheck (lane166 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-166 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane166 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-System2 row (same row @0xb98ef, re-derived via EventData neighbours)
    ei, ep2, ec2, en2 = neigh(U, 0xb98ef)
    assert ep2 == (0xb989c,"System"), "NextOfSystem2 prev==System@0xb989c plainly actual (same row as Task2 next)"
    assert (ec2[0],ec2[1],ec2[2]) == (0xb98ef,0xb9901,"EventData") and len(ec2[2]) == 9, "NextOfSystem2 row @0xb98ef text/len9 exact"
    assert en2 == (0xb990f,"Data"), "EventData next==Data (basis)"
    assert len(ec2[2]) <= 60, "NextOfSystem2 text <=60c"
    gap_e = 0xb98ef - 0xb989c
    assert gap_e == 0x53 == 83, "gap NextOfSystem2-System2 0x53(83B) exact"
    print(f"TASK4 NextOfSystem2 @{hex(ec2[0])} len9 {ec2[2]!r} prev@{hex(ep2[0])} {ep2[1]!r} prev==System2={'yes' if ep2==(0xb989c,'System') else 'no'} gap={hex(gap_e)}({gap_e}B)")
    # Task5 System census recheck (containing CS)
    ss = [(s,t) for s,e,t in U if "System" in t]
    assert ss == SYS167_CENSUS and len(ss) == 8, "System-containing x8 exact plainly actual (recheck lane166)"
    assert (0xb989c,"System") in ss, "@0xb989c membership yes"
    print(f"TASK5 System-CS x{len(ss)} @b989c-membership={'yes' if (0xb989c,'System') in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-166)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("system167", d[0xb97f4:0xb989c]), ("subcl167", d[0xbdfe4:0xbee60]), ("nextsys2", d[0xb989c:0xb98cc])]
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
    print(f"FUZZ-DONE seed=0xE3 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane167)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; System@b97f4 no drift; System2 next=EventData gap83; SubClast next=None gap=n/a; "
              f"NextOfSystem2@b98ef EventData gap83 prev=System2 yes (same row); Systemx8; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
