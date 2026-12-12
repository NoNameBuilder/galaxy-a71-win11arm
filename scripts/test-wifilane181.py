#!/usr/bin/env python3
"""WIFILANE181 harness: count2 row FULL + SubC-last + NextOfcount2 row + count census recheck (stdlib only).

Basis quoted: scripts/test-wifilane180.py imported (lane180) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfcount2@0xb9a84 (Qualcomm Combined...) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xF1), 12 cases cycling slices [0xb9a54,0xb9a64), [0xbdfe4,0xbee60),
[0xb9a64,0xb9a94) of base, mut_region kinds i%7, scratch tmp/phase-wifilane181/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane181"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane180 = _load("test_wifilane180", "test-wifilane180.py")
lane10 = lane180.lane10
uruns, mut_region, classifier_sanity = lane180.uruns, lane180.mut_region, lane180.classifier_sanity
FILES, BS = lane180.FILES, lane180.BS
VERDICT = "WIFILANE181-COUNT2R-SUBCLAST181-FUZZ12-0VIOL"
COUNT181_NEIGH = ((0xb9a54,"data"),(0xb9a84,"Qualcomm Combined Subsystem Driver"))
COUNT181_CENSUS = [(0x36eb8,"pd_dump_wlan_process.count"),(0x36f90,"pd_dump_audio_process.count"),(0x37010,"pd_dump_charger_process.count"),(0x37088,"pd_dump_sensor_process.count"),(0x370e8,"pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"),(0xb9a16,"count"),(0xb9a64,"count")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xF1, 12, 2.0, 45.0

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
    # Task1 data4 recheck
    _i, _p, dc, _n = neigh(U, 0xb9a54)
    assert (dc[0],dc[1],dc[2]) == (0xb9a54,0xb9a5c,"data") and len(dc[2]) == 4, "data@b9a54 == lane180 (drift headline)"
    print(f"TASK1 data@b9a54 @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 count2 row FULL
    ci, cp, cc, cn = neigh(U, 0xb9a64)
    assert (cc[0],cc[1],cc[2]) == (0xb9a64,0xb9a6e,"count") and len(cc[2]) == 5, "count2 row@b9a64 text/len5 exact (drift headline)"
    assert (cp, cn) == COUNT181_NEIGH, "count2 prev/next exact (whole-file U-run order)"
    assert cp == (0xb9a54,"data"), "count2 prev==data@0xb9a54 yes exact"
    assert len(cn[1]) <= 60, "count2 next <=60c"
    gap_c = cn[0] - 0xb9a64
    assert gap_c == 0x20 == 32, "gap count2-next 0x20(32B) exact"
    print(f"TASK2 count {cc[2]!r} len5 prev@{hex(cp[0])} {cp[1]!r} prev==data={'yes' if cp==(0xb9a54,'data') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 SubC-last recheck (lane180 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-180 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane180 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-count2 row (same row @0xb9a84, re-derived via Qualcomm neighbours)
    qi, qp2, qc2, qn2 = neigh(U, 0xb9a84)
    assert qp2 == (0xb9a64,"count"), "NextOfcount2 prev==count@0xb9a64 plainly actual (same row as Task2 next)"
    assert (qc2[0],qc2[1],qc2[2]) == (0xb9a84,0xb9ac8,"Qualcomm Combined Subsystem Driver") and len(qc2[2]) == 34, "NextOfcount2 row @0xb9a84 text/len34 exact"
    assert qn2 == (0xb9ae8,"win:Info"), "Qualcomm next==win:Info (basis)"
    assert len(qc2[2]) <= 60, "NextOfcount2 text <=60c"
    gap_q = 0xb9a84 - 0xb9a64
    assert gap_q == 0x20 == 32, "gap NextOfcount2-count2 0x20(32B) exact"
    print(f"TASK4 NextOfcount2 @{hex(qc2[0])} len34 {qc2[2]!r} prev@{hex(qp2[0])} {qp2[1]!r} prev==count2={'yes' if qp2==(0xb9a64,'count') else 'no'} gap={hex(gap_q)}({gap_q}B)")
    # Task5 count census recheck (containing CS)
    cc_ = [(s,t) for s,e,t in U if "count" in t]
    assert cc_ == COUNT181_CENSUS and len(cc_) == 7, "count-containing x7 exact plainly actual (recheck lane179)"
    assert (0xb9a64,"count") in cc_, "@0xb9a64 membership yes"
    print(f"TASK5 count-CS x{len(cc_)} @b9a64-membership={'yes' if (0xb9a64,'count') in cc_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-180)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("count181", d[0xb9a54:0xb9a64]), ("subcl181", d[0xbdfe4:0xbee60]), ("nextcount2", d[0xb9a64:0xb9a94])]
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
    print(f"FUZZ-DONE seed=0xF1 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane181)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; data@b9a54 no drift; count2 next=QualcommCombined gap32; SubClast next=None gap=n/a; "
              f"NextOfcount2@b9a84 QualcommCombined gap32 prev=count2 yes (same row); countx7; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
