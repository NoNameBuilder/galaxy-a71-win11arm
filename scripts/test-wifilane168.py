#!/usr/bin/env python3
"""WIFILANE168 harness: EventData row FULL + SubC-last + NextOfEventData row + census (stdlib only).

Basis quoted: scripts/test-wifilane167.py imported (lane167) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfEventData@0xb990f (Data) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xE4), 12 cases cycling slices [0xb989c,0xb98ef), [0xbdfe4,0xbee60),
[0xb98ef,0xb991f) of base, mut_region kinds i%7, scratch tmp/phase-wifilane168/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane168"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane167 = _load("test_wifilane167", "test-wifilane167.py")
lane10 = lane167.lane10
uruns, mut_region, classifier_sanity = lane167.uruns, lane167.mut_region, lane167.classifier_sanity
FILES, BS = lane167.FILES, lane167.BS
VERDICT = "WIFILANE168-EVENTDATA2-SUBCLAST168-FUZZ12-0VIOL"
ED168_NEIGH = ((0xb989c,"System"),(0xb990f,"Data"))
ED168_CENSUS = [(0xb98ef,"EventData"),(0xb999b,"EventData")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xE4, 12, 2.0, 45.0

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
    # Task1 System2 recheck
    _i, _p, sc, _n = neigh(U, 0xb989c)
    assert (sc[0],sc[1],sc[2]) == (0xb989c,0xb98a8,"System") and len(sc[2]) == 6, "System@b989c == lane167 (drift headline)"
    print(f"TASK1 System@b989c @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 EventData row FULL
    ei, ep, ec, en = neigh(U, 0xb98ef)
    assert (ec[0],ec[1],ec[2]) == (0xb98ef,0xb9901,"EventData") and len(ec[2]) == 9, "EventData row text/len9 exact (drift headline)"
    assert (ep, en) == ED168_NEIGH, "EventData prev/next exact (whole-file U-run order)"
    assert ep == (0xb989c,"System"), "EventData prev==System@0xb989c yes exact"
    assert len(en[1]) <= 60, "EventData next <=60c"
    gap_e = en[0] - 0xb98ef
    assert gap_e == 0x20 == 32, "gap EventData-next 0x20(32B) exact"
    print(f"TASK2 EventData {ec[2]!r} len9 prev@{hex(ep[0])} {ep[1]!r} prev==System={'yes' if ep==(0xb989c,'System') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task3 SubC-last recheck (lane167 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-167 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane167 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-EventData row (same row @0xb990f, re-derived via Data neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb990f)
    assert dp2 == (0xb98ef,"EventData"), "NextOfEventData prev==EventData@0xb98ef plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb990f,0xb9917,"Data") and len(dc2[2]) == 4, "NextOfEventData row @0xb990f text/len4 exact"
    assert dn2 == (0xb9922,"Name"), "Data next==Name (basis)"
    assert len(dc2[2]) <= 60, "NextOfEventData text <=60c"
    gap_d = 0xb990f - 0xb98ef
    assert gap_d == 0x20 == 32, "gap NextOfEventData-EventData 0x20(32B) exact"
    print(f"TASK4 NextOfEventData @{hex(dc2[0])} len4 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==EventData={'yes' if dp2==(0xb98ef,'EventData') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 EventData census (containing CS)
    ee = [(s,t) for s,e,t in U if "EventData" in t]
    assert ee == ED168_CENSUS and len(ee) == 2, "EventData-containing x2 exact plainly actual"
    assert (0xb98ef,"EventData") in ee, "@0xb98ef membership yes"
    print(f"TASK5 EventData-CS x{len(ee)} @b98ef-membership={'yes' if (0xb98ef,'EventData') in ee else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-167)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("eventdata168", d[0xb989c:0xb98ef]), ("subcl168", d[0xbdfe4:0xbee60]), ("nexteventdata", d[0xb98ef:0xb991f])]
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
    print(f"FUZZ-DONE seed=0xE4 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane168)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; System@b989c no drift; EventData next=Data gap32; SubClast next=None gap=n/a; "
              f"NextOfEventData@b990f Data gap32 prev=EventData yes (same row); EventDatax2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
