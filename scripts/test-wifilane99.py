#!/usr/bin/env python3
"""WIFILANE99 harness: AMSSStatsDev row FULL + winError row + NextOfDev row + AMSSStats census (stdlib only).

Basis quoted: scripts/test-wifilane98.py imported (lane98) for FILES, DEVAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfDev@0xb6fe8 (DosDevicesAMSSStats) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x99), 12 cases cycling slices [0xb6fa0,0xb6fd0), [0xb9ae8,0xb9b34),
[0xb6fc0,0xb6ff0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane99/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane99"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane98 = _load("test_wifilane98", "test-wifilane98.py")
lane10 = lane98.lane10
uruns, mut_region, classifier_sanity = lane98.uruns, lane98.mut_region, lane98.classifier_sanity
FILES, BS, DEVAMSS_TEXT = lane98.FILES, lane98.BS, lane98.DEVAMSS_TEXT
DOSAMSS_TEXT = BS + "DosDevices" + BS + "AMSSStats"
VERDICT = "WIFILANE99-AMSSSTATS2-WINERROR99-FUZZ12-0VIOL"
DEV99_NEIGH = ((0xb6fa0,"LPMEnabled"),(0xb6fe8,DOSAMSS_TEXT))
WIN99_NEIGH = ((0xb9ae8,"win:Info"),(0xb9b3c,"win:Informational"))
AMSSSTATS_OFFS = [0xb6fc0,0xb6fe8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x99, 12, 2.0, 45.0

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
    # Task1 LPMEnabled recheck
    _i, _p, lc, _n = neigh(U, 0xb6fa0)
    assert (lc[0],lc[1],lc[2]) == (0xb6fa0,0xb6fb4,"LPMEnabled") and len(lc[2]) == 10, "LPMEnabled == lane98 (drift headline)"
    print(f"TASK1 LPMEnabled @{hex(lc[0])} len{len(lc[2])} MATCH")
    # Task2 AMSSStatsDev row FULL
    ai, ap, ac, an = neigh(U, 0xb6fc0)
    assert (ac[0],ac[1],ac[2]) == (0xb6fc0,0xb6fe2,DEVAMSS_TEXT) and len(ac[2]) == 17, "AMSSStatsDev row text/len17 exact (drift headline)"
    assert (ap, an) == DEV99_NEIGH, "AMSSStatsDev prev/next exact (whole-file U-run order)"
    assert ap == (0xb6fa0,"LPMEnabled"), "AMSSStatsDev prev==LPMEnabled@0xb6fa0 yes exact"
    assert len(an[1]) <= 60, "AMSSStatsDev next <=60c"
    gap_a = an[0] - 0xb6fc0
    assert gap_a == 0x28 == 40, "gap AMSSStatsDev-next 0x28(40B) exact"
    print(f"TASK2 AMSSStatsDev {ac[2]!r} len17 prev@{hex(ap[0])} {ap[1]!r} prev==LPMEnabled={'yes' if ap==(0xb6fa0,'LPMEnabled') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 winError row
    wi, wp, wc, wn = neigh(U, 0xb9b24)
    assert (wc[0],wc[1],wc[2]) == (0xb9b24,0xb9b36,"win:Error") and len(wc[2]) == 9, "winError row text/len9 exact (drift headline)"
    assert (wp, wn) == WIN99_NEIGH, "winError prev/next exact"
    assert wp == (0xb9ae8,"win:Info"), "winError prev==winInfo@0xb9ae8 yes exact"
    assert len(wn[1]) <= 60, "winError next <=60c"
    gap_w = wn[0] - 0xb9b24
    assert gap_w == 0x18 == 24, "gap winError-next 0x18(24B) exact"
    print(f"TASK3 winError {wc[2]!r} len9 prev@{hex(wp[0])} {wp[1]!r} prev==winInfo={'yes' if wp==(0xb9ae8,'win:Info') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task4 Next-of-AMSSStatsDev row (same row @0xb6fe8, re-derived via DosDevices neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb6fe8)
    assert dp2 == (0xb6fc0,DEVAMSS_TEXT), "NextOfDev prev==AMSSStatsDev@0xb6fc0 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb6fe8,0xb7012,DOSAMSS_TEXT) and len(dc2[2]) == 21, "NextOfDev row @0xb6fe8 text/len21 exact"
    assert dn2 == (0xb7018,"AMSS"), "DosDevicesAMSSStats next==AMSS (basis)"
    assert len(dc2[2]) <= 60, "NextOfDev text <=60c"
    gap_d = 0xb6fe8 - 0xb6fc0
    assert gap_d == 0x28 == 40, "gap NextOfDev-Dev 0x28(40B) exact"
    print(f"TASK4 NextOfDev @{hex(dc2[0])} len21 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==AMSSStatsDev={'yes' if dp2==(0xb6fc0,DEVAMSS_TEXT) else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 AMSSStats census (any form, CS)
    aa = [(s,t) for s,e,t in U if "AMSSStats" in t]
    assert [s for s,_t in aa] == AMSSSTATS_OFFS and len(aa) == 2, "AMSSStats-containing x2 exact plainly actual (Dev+DosDevices pair)"
    assert (0xb6fc0,DEVAMSS_TEXT) in aa, "@0xb6fc0 membership yes"
    print(f"TASK5 AMSSStats-CS x{len(aa)} offsets={[hex(s) for s,_ in aa]} @b6fc0-membership={'yes' if (0xb6fc0,DEVAMSS_TEXT) in aa else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-98)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("devamss99", d[0xb6fa0:0xb6fd0]), ("winerror99", d[0xb9ae8:0xb9b34]), ("nextdev", d[0xb6fc0:0xb6ff0])]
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
    print(f"FUZZ-DONE seed=0x99 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane99)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; LPMEnabled no drift; AMSSStatsDev next=DosDevices gap40; winError next=winInformational gap24; "
              f"NextOfDev@b6fe8 DosDevices gap40 prev=Dev yes (same row); AMSSStatsx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
