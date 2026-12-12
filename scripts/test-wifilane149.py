#!/usr/bin/env python3
"""WIFILANE149 harness: PsGetVersion row FULL + SubC-last recheck + NextOfPsGetVersion row + census (stdlib only).

Basis quoted: scripts/test-wifilane148.py imported (lane148) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfPsGetVersion@0xb77a8 (WmiTraceMessage) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xD1), 12 cases cycling slices [0xb7738,0xb7788), [0xbdfe4,0xbee60),
[0xb7788,0xb77b8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane149/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane149"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane148 = _load("test_wifilane148", "test-wifilane148.py")
lane10 = lane148.lane10
uruns, mut_region, classifier_sanity = lane148.uruns, lane148.mut_region, lane148.classifier_sanity
FILES, BS = lane148.FILES, lane148.BS
VERDICT = "WIFILANE149-PSGETVER1-SUBCLAST149-FUZZ12-0VIOL"
PS149_NEIGH = ((0xb7738,"CdspRestartEnabled"),(0xb77a8,"WmiTraceMessage"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xD1, 12, 2.0, 45.0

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
    # Task1 CdspRestartEnabled recheck
    _i, _p, rc, _n = neigh(U, 0xb7738)
    assert (rc[0],rc[1],rc[2]) == (0xb7738,0xb775c,"CdspRestartEnabled") and len(rc[2]) == 18, "CdspRestartEnabled == lane148 (drift headline)"
    print(f"TASK1 CdspRestartEnabled @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 PsGetVersion row FULL
    pi, pp, pc, pn = neigh(U, 0xb7788)
    assert (pc[0],pc[1],pc[2]) == (0xb7788,0xb77a0,"PsGetVersion") and len(pc[2]) == 12, "PsGetVersion row text/len12 exact (drift headline)"
    assert (pp, pn) == PS149_NEIGH, "PsGetVersion prev/next exact (whole-file U-run order)"
    assert pp == (0xb7738,"CdspRestartEnabled"), "PsGetVersion prev==CdspRestartEnabled@0xb7738 yes exact"
    assert len(pn[1]) <= 60, "PsGetVersion next <=60c"
    gap_p = pn[0] - 0xb7788
    assert gap_p == 0x20 == 32, "gap PsGetVersion-next 0x20(32B) exact"
    print(f"TASK2 PsGetVersion {pc[2]!r} len12 prev@{hex(pp[0])} {pp[1]!r} prev==CdspRestartEnabled={'yes' if pp==(0xb7738,'CdspRestartEnabled') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SubC-last recheck (lane148 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-148 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane148 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-PsGetVersion row (same row @0xb77a8, re-derived via WmiTraceMessage neighbours)
    wi, wp2, wc2, wn2 = neigh(U, 0xb77a8)
    assert wp2 == (0xb7788,"PsGetVersion"), "NextOfPsGetVersion prev==PsGetVersion@0xb7788 plainly actual (same row as Task2 next)"
    assert (wc2[0],wc2[1],wc2[2]) == (0xb77a8,0xb77c6,"WmiTraceMessage") and len(wc2[2]) == 15, "NextOfPsGetVersion row @0xb77a8 text/len15 exact"
    assert wn2 == (0xb77c8,"WmiQueryTraceInformation"), "WmiTraceMessage next==WmiQueryTraceInformation (basis)"
    assert len(wc2[2]) <= 60, "NextOfPsGetVersion text <=60c"
    gap_w = 0xb77a8 - 0xb7788
    assert gap_w == 0x20 == 32, "gap NextOfPsGetVersion-PsGetVersion 0x20(32B) exact"
    print(f"TASK4 NextOfPsGetVersion @{hex(wc2[0])} len15 {wc2[2]!r} prev@{hex(wp2[0])} {wp2[1]!r} prev==PsGetVersion={'yes' if wp2==(0xb7788,'PsGetVersion') else 'no'} gap={hex(gap_w)}({gap_w}B)")
    # Task5 PsGetVersion census (containing CS)
    pp_ = [(s,t) for s,e,t in U if "PsGetVersion" in t]
    assert pp_ == [(0xb7788,"PsGetVersion")] and len(pp_) == 1, "PsGetVersion-containing x1 exact plainly actual"
    assert (0xb7788,"PsGetVersion") in pp_, "@0xb7788 membership yes"
    print(f"TASK5 PsGetVersion-CS x{len(pp_)} @b7788-membership={'yes' if (0xb7788,'PsGetVersion') in pp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-148)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("psget149", d[0xb7738:0xb7788]), ("subcl149", d[0xbdfe4:0xbee60]), ("nextpsget", d[0xb7788:0xb77b8])]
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
    print(f"FUZZ-DONE seed=0xD1 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane149)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; CdspRestartEnabled no drift; PsGetVersion next=WmiTraceMessage gap32; SubClast next=None gap=n/a; "
              f"NextOfPsGetVersion@b77a8 WmiTraceMessage gap32 prev=PsGetVersion yes (same row); PsGetVersionx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
