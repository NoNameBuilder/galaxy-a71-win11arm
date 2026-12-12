#!/usr/bin/env python3
"""WIFILANE165 harness: Information row FULL + SubC-last + NextOfInformation row + census (stdlib only).

Basis quoted: scripts/test-wifilane164.py imported (lane164) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfInformation@0xb97f4 (System) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xE1), 12 cases cycling slices [0xb97c0,0xb97d4), [0xbdfe4,0xbee60),
[0xb97d4,0xb9804) of base, mut_region kinds i%7, scratch tmp/phase-wifilane165/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane165"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane164 = _load("test_wifilane164", "test-wifilane164.py")
lane10 = lane164.lane10
uruns, mut_region, classifier_sanity = lane164.uruns, lane164.mut_region, lane164.classifier_sanity
FILES, BS = lane164.FILES, lane164.BS
VERDICT = "WIFILANE165-INFORMATION3-SUBCLAST165-FUZZ12-0VIOL"
INF165_NEIGH = ((0xb97c0,"Error"),(0xb97f4,"System"))
INF165_CENSUS = [(0xb77c8,"WmiQueryTraceInformation"),(0xb97d4,"Information"),(0xb9b3c,"win:Informational")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xE1, 12, 2.0, 45.0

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
    # Task1 Error recheck
    _i, _p, ec, _n = neigh(U, 0xb97c0)
    assert (ec[0],ec[1],ec[2]) == (0xb97c0,0xb97ca,"Error") and len(ec[2]) == 5, "Error == lane164 (drift headline)"
    print(f"TASK1 Error @{hex(ec[0])} len{len(ec[2])} MATCH")
    # Task2 Information row FULL
    ii, ip, ic, in_ = neigh(U, 0xb97d4)
    assert (ic[0],ic[1],ic[2]) == (0xb97d4,0xb97ea,"Information") and len(ic[2]) == 11, "Information row text/len11 exact (drift headline)"
    assert (ip, in_) == INF165_NEIGH, "Information prev/next exact (whole-file U-run order)"
    assert ip == (0xb97c0,"Error"), "Information prev==Error@0xb97c0 yes exact"
    assert len(in_[1]) <= 60, "Information next <=60c"
    gap_i = in_[0] - 0xb97d4
    assert gap_i == 0x20 == 32, "gap Information-next 0x20(32B) exact"
    print(f"TASK2 Information {ic[2]!r} len11 prev@{hex(ip[0])} {ip[1]!r} prev==Error={'yes' if ip==(0xb97c0,'Error') else 'no'} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task3 SubC-last recheck (lane164 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-164 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane164 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-Information row (same row @0xb97f4, re-derived via System neighbours; next System@0xb989c)
    si, sp2, sc2, sn2 = neigh(U, 0xb97f4)
    assert sp2 == (0xb97d4,"Information"), "NextOfInformation prev==Information@0xb97d4 plainly actual (same row as Task2 next)"
    assert (sc2[0],sc2[1],sc2[2]) == (0xb97f4,0xb9800,"System") and len(sc2[2]) == 6, "NextOfInformation row @0xb97f4 text/len6 exact"
    assert sn2 == (0xb989c,"System"), "System next==System@0xb989c (basis)"
    assert len(sc2[2]) <= 60, "NextOfInformation text <=60c"
    gap_s = 0xb97f4 - 0xb97d4
    assert gap_s == 0x20 == 32, "gap NextOfInformation-Information 0x20(32B) exact"
    print(f"TASK4 NextOfInformation @{hex(sc2[0])} len6 {sc2[2]!r} prev@{hex(sp2[0])} {sp2[1]!r} prev==Information={'yes' if sp2==(0xb97d4,'Information') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 Information census (containing CS)
    ff = [(s,t) for s,e,t in U if "Information" in t]
    assert ff == INF165_CENSUS and len(ff) == 3, "Information-containing x3 exact plainly actual"
    assert (0xb97d4,"Information") in ff, "@0xb97d4 membership yes"
    print(f"TASK5 Information-CS x{len(ff)} @b97d4-membership={'yes' if (0xb97d4,'Information') in ff else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-164)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("information165", d[0xb97c0:0xb97d4]), ("subcl165", d[0xbdfe4:0xbee60]), ("nextinf165", d[0xb97d4:0xb9804])]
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
    print(f"FUZZ-DONE seed=0xE1 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane165)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Error no drift; Information next=System gap32; SubClast next=None gap=n/a; "
              f"NextOfInformation@b97f4 System gap32 prev=Information yes (same row); Informationx3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
