#!/usr/bin/env python3
"""WIFILANE180 harness: data4 row FULL + SubC-last recheck + NextOfdata4 row + data census recheck (stdlib only).

Basis quoted: scripts/test-wifilane179.py imported (lane179) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfdata4@0xb9a64 (count) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xF0), 12 cases cycling slices [0xb9a16,0xb9a54), [0xbdfe4,0xbee60),
[0xb9a54,0xb9a84) of base, mut_region kinds i%7, scratch tmp/phase-wifilane180/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane180"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane179 = _load("test_wifilane179", "test-wifilane179.py")
lane10 = lane179.lane10
uruns, mut_region, classifier_sanity = lane179.uruns, lane179.mut_region, lane179.classifier_sanity
FILES, BS = lane179.FILES, lane179.BS
VERDICT = "WIFILANE180-DATA4-SUBCLAST180-FUZZ12-0VIOL"
DATA180_NEIGH = ((0xb9a16,"count"),(0xb9a64,"count"))
DATA180_CENSUS = [(0xb9930,"data"),(0xb9958,"data"),(0xb99dc,"data"),(0xb9a54,"data")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xF0, 12, 2.0, 45.0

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
    # Task1 count recheck
    _i, _p, cc, _n = neigh(U, 0xb9a16)
    assert (cc[0],cc[1],cc[2]) == (0xb9a16,0xb9a20,"count") and len(cc[2]) == 5, "count@b9a16 == lane179 (drift headline)"
    print(f"TASK1 count@b9a16 @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 data4 row FULL (case exact lowercase)
    di, dp, dc, dn = neigh(U, 0xb9a54)
    assert (dc[0],dc[1],dc[2]) == (0xb9a54,0xb9a5c,"data") and len(dc[2]) == 4, "data4 row text/len4 exact case-lower (drift headline)"
    assert (dp, dn) == DATA180_NEIGH, "data4 prev/next exact (whole-file U-run order)"
    assert dp == (0xb9a16,"count"), "data4 prev==count@0xb9a16 yes exact"
    assert len(dn[1]) <= 60, "data4 next <=60c"
    gap_d = dn[0] - 0xb9a54
    assert gap_d == 0x10 == 16, "gap data4-next 0x10(16B) exact"
    print(f"TASK2 data {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==count={'yes' if dp==(0xb9a16,'count') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 SubC-last recheck (lane179 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-179 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane179 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-data4 row (same row @0xb9a64, re-derived via count neighbours)
    ci, cp2, cc2, cn2 = neigh(U, 0xb9a64)
    assert cp2 == (0xb9a54,"data"), "NextOfdata4 prev==data@0xb9a54 plainly actual (same row as Task2 next)"
    assert (cc2[0],cc2[1],cc2[2]) == (0xb9a64,0xb9a6e,"count") and len(cc2[2]) == 5, "NextOfdata4 row @0xb9a64 text/len5 exact"
    assert cn2 == (0xb9a84,"Qualcomm Combined Subsystem Driver"), "count next==QualcommCombined (basis)"
    assert len(cc2[2]) <= 60, "NextOfdata4 text <=60c"
    gap_c = 0xb9a64 - 0xb9a54
    assert gap_c == 0x10 == 16, "gap NextOfdata4-data4 0x10(16B) exact"
    print(f"TASK4 NextOfdata4 @{hex(cc2[0])} len5 {cc2[2]!r} prev@{hex(cp2[0])} {cp2[1]!r} prev==data4={'yes' if cp2==(0xb9a54,'data') else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 data lowercase census recheck (containing CS)
    dd = [(s,t) for s,e,t in U if "data" in t]
    assert dd == DATA180_CENSUS and len(dd) == 4, "data-containing-lowerCS x4 exact plainly actual (recheck lane176)"
    assert (0xb9a54,"data") in dd, "@0xb9a54 membership yes"
    print(f"TASK5 data-CS-lower x{len(dd)} @b9a54-membership={'yes' if (0xb9a54,'data') in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-179)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("data180", d[0xb9a16:0xb9a54]), ("subcl180", d[0xbdfe4:0xbee60]), ("nextdata4", d[0xb9a54:0xb9a84])]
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
    print(f"FUZZ-DONE seed=0xF0 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane180)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; count@b9a16 no drift; data4 next=count gap16; SubClast next=None gap=n/a; "
              f"NextOfdata4@b9a64 count gap16 prev=data4 yes (same row); datax4-lowerCS; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
