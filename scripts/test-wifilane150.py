#!/usr/bin/env python3
"""WIFILANE150 harness: WmiTraceMessage row FULL + SubC-last + NextOfWmiTrace row + census (stdlib only).

Basis quoted: scripts/test-wifilane149.py imported (lane149) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfWmiTrace@0xb77c8 (WmiQueryTraceInformation) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD2), 12 cases cycling slices [0xb7788,0xb77a8), [0xbdfe4,0xbee60),
[0xb77a8,0xb77d8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane150/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane150"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane149 = _load("test_wifilane149", "test-wifilane149.py")
lane10 = lane149.lane10
uruns, mut_region, classifier_sanity = lane149.uruns, lane149.mut_region, lane149.classifier_sanity
FILES, BS = lane149.FILES, lane149.BS
VERDICT = "WIFILANE150-WMITRC150-SUBCLAST150-FUZZ12-0VIOL"
WT150_NEIGH = ((0xb7788,"PsGetVersion"),(0xb77c8,"WmiQueryTraceInformation"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD2, 12, 2.0, 45.0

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
    # Task1 PsGetVersion recheck
    _i, _p, pc, _n = neigh(U, 0xb7788)
    assert (pc[0],pc[1],pc[2]) == (0xb7788,0xb77a0,"PsGetVersion") and len(pc[2]) == 12, "PsGetVersion == lane149 (drift headline)"
    print(f"TASK1 PsGetVersion @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 WmiTraceMessage row FULL
    wi, wp, wc, wn = neigh(U, 0xb77a8)
    assert (wc[0],wc[1],wc[2]) == (0xb77a8,0xb77c6,"WmiTraceMessage") and len(wc[2]) == 15, "WmiTraceMessage row text/len15 exact (drift headline)"
    assert (wp, wn) == WT150_NEIGH, "WmiTraceMessage prev/next exact (whole-file U-run order)"
    assert wp == (0xb7788,"PsGetVersion"), "WmiTraceMessage prev==PsGetVersion@0xb7788 yes exact"
    assert len(wn[1]) <= 60, "WmiTraceMessage next <=60c"
    gap_w = wn[0] - 0xb77a8
    assert gap_w == 0x20 == 32, "gap WmiTraceMessage-next 0x20(32B) exact"
    print(f"TASK2 WmiTraceMessage {wc[2]!r} len15 prev@{hex(wp[0])} {wp[1]!r} prev==PsGetVersion={'yes' if wp==(0xb7788,'PsGetVersion') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task3 SubC-last recheck (lane149 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-149 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane149 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-WmiTraceMessage row (same row @0xb77c8, re-derived via WmiQueryTraceInformation neighbours)
    qi, qp2, qc2, qn2 = neigh(U, 0xb77c8)
    assert qp2 == (0xb77a8,"WmiTraceMessage"), "NextOfWmiTrace prev==WmiTraceMessage@0xb77a8 plainly actual (same row as Task2 next)"
    assert (qc2[0],qc2[1],qc2[2]) == (0xb77c8,0xb77f8,"WmiQueryTraceInformation") and len(qc2[2]) == 24, "NextOfWmiTrace row @0xb77c8 text/len24 exact"
    assert qn2 == (0xb7800,"EtwRegisterClassicProvider"), "WmiQueryTraceInformation next==EtwRegisterClassicProvider (basis)"
    assert len(qc2[2]) <= 60, "NextOfWmiTrace text <=60c"
    gap_q = 0xb77c8 - 0xb77a8
    assert gap_q == 0x20 == 32, "gap NextOfWmiTrace-WmiTraceMessage 0x20(32B) exact"
    print(f"TASK4 NextOfWmiTrace @{hex(qc2[0])} len24 {qc2[2]!r} prev@{hex(qp2[0])} {qp2[1]!r} prev==WmiTraceMessage={'yes' if qp2==(0xb77a8,'WmiTraceMessage') else 'no'} gap={hex(gap_q)}({gap_q}B)")
    # Task5 WmiTraceMessage census (containing CS)
    ww = [(s,t) for s,e,t in U if "WmiTraceMessage" in t]
    assert ww == [(0xb77a8,"WmiTraceMessage")] and len(ww) == 1, "WmiTraceMessage-containing x1 exact plainly actual"
    assert (0xb77a8,"WmiTraceMessage") in ww, "@0xb77a8 membership yes"
    print(f"TASK5 WmiTraceMessage-CS x{len(ww)} @b77a8-membership={'yes' if (0xb77a8,'WmiTraceMessage') in ww else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-149)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("wmitrc150", d[0xb7788:0xb77a8]), ("subcl150", d[0xbdfe4:0xbee60]), ("nextwmitrc", d[0xb77a8:0xb77d8])]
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
    print(f"FUZZ-DONE seed=0xD2 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane150)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; PsGetVersion no drift; WmiTraceMessage next=WmiQueryTraceInformation gap32; SubClast next=None gap=n/a; "
              f"NextOfWmiTrace@b77c8 WmiQueryTraceInformation gap32 prev=WmiTraceMessage yes (same row); WmiTraceMessagex1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
