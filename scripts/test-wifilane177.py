#!/usr/bin/env python3
"""WIFILANE177 harness: Data3 row FULL + SubC-last recheck + NextOfData3 row + Data census recheck (stdlib only).

Basis quoted: scripts/test-wifilane176.py imported (lane176) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfData3@0xb9a08 (Name) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xED), 12 cases cycling slices [0xb99dc,0xb99f5), [0xbdfe4,0xbee60),
[0xb99f5,0xb9a25) of base, mut_region kinds i%7, scratch tmp/phase-wifilane177/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane177"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane176 = _load("test_wifilane176", "test-wifilane176.py")
lane10 = lane176.lane10
uruns, mut_region, classifier_sanity = lane176.uruns, lane176.mut_region, lane176.classifier_sanity
FILES, BS = lane176.FILES, lane176.BS
VERDICT = "WIFILANE177-DATA3R-SUBCLAST177-FUZZ12-0VIOL"
DATA177_NEIGH = ((0xb99dc,"data"),(0xb9a08,"Name"))
DATA177_CENSUS = [(0x36e50,BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"mpss"+BS+"ramdumps"+BS),(0x36f28,BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"adsp"+BS+"ramdumps"+BS),(0xb98ef,"EventData"),(0xb990f,"Data"),(0xb999b,"EventData"),(0xb99bb,"Data"),(0xb99f5,"Data")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xED, 12, 2.0, 45.0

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
    # Task1 data3 recheck
    _i, _p, dc, _n = neigh(U, 0xb99dc)
    assert (dc[0],dc[1],dc[2]) == (0xb99dc,0xb99e4,"data") and len(dc[2]) == 4, "data@b99dc == lane176 (drift headline)"
    print(f"TASK1 data@b99dc @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 Data3 row FULL
    di, dp, dc3, dn = neigh(U, 0xb99f5)
    assert (dc3[0],dc3[1],dc3[2]) == (0xb99f5,0xb99fd,"Data") and len(dc3[2]) == 4, "Data3 row@b99f5 text/len4 exact (drift headline)"
    assert (dp, dn) == DATA177_NEIGH, "Data3 prev/next exact (whole-file U-run order)"
    assert dp == (0xb99dc,"data"), "Data3 prev==data@0xb99dc yes exact"
    assert len(dn[1]) <= 60, "Data3 next <=60c"
    gap_d = dn[0] - 0xb99f5
    assert gap_d == 0x13 == 19, "gap Data3-next 0x13(19B) exact"
    print(f"TASK2 Data {dc3[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==data={'yes' if dp==(0xb99dc,'data') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 SubC-last recheck (lane176 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-176 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane176 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-Data3 row (same row @0xb9a08, re-derived via Name neighbours)
    ni, np2, nc2, nn2 = neigh(U, 0xb9a08)
    assert np2 == (0xb99f5,"Data"), "NextOfData3 prev==Data@0xb99f5 plainly actual (same row as Task2 next)"
    assert (nc2[0],nc2[1],nc2[2]) == (0xb9a08,0xb9a10,"Name") and len(nc2[2]) == 4, "NextOfData3 row @0xb9a08 text/len4 exact"
    assert nn2 == (0xb9a16,"count"), "Name next==count (basis)"
    assert len(nc2[2]) <= 60, "NextOfData3 text <=60c"
    gap_n = 0xb9a08 - 0xb99f5
    assert gap_n == 0x13 == 19, "gap NextOfData3-Data3 0x13(19B) exact"
    print(f"TASK4 NextOfData3 @{hex(nc2[0])} len4 {nc2[2]!r} prev@{hex(np2[0])} {np2[1]!r} prev==Data3={'yes' if np2==(0xb99f5,'Data') else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 Data census recheck (containing CS)
    dd = [(s,t) for s,e,t in U if "Data" in t]
    assert dd == DATA177_CENSUS and len(dd) == 7, "Data-containing x7 exact plainly actual (recheck lane174)"
    assert (0xb99f5,"Data") in dd, "@0xb99f5 membership yes"
    print(f"TASK5 Data-CS x{len(dd)} @b99f5-membership={'yes' if (0xb99f5,'Data') in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-176)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("data177", d[0xb99dc:0xb99f5]), ("subcl177", d[0xbdfe4:0xbee60]), ("nextdata3r", d[0xb99f5:0xb9a25])]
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
    print(f"FUZZ-DONE seed=0xED cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane177)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; data@b99dc no drift; Data3 next=Name gap19; SubClast next=None gap=n/a; "
              f"NextOfData3@b9a08 Name gap19 prev=Data3 yes (same row); Datax7; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
