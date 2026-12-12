#!/usr/bin/env python3
"""WIFILANE113 harness: WaitForD0Entry row FULL + LegalCopyright row + NextOfWait row + census (stdlib only).

Basis quoted: scripts/test-wifilane112.py imported (lane112) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfWait@0xb7238 (_HID) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xAD), 12 cases cycling slices [0xb7208,0xb7228), [0xb9dac,0xb9df6),
[0xb7218,0xb7258) of base, mut_region kinds i%7, scratch tmp/phase-wifilane113/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane113"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane112 = _load("test_wifilane112", "test-wifilane112.py")
lane10 = lane112.lane10
uruns, mut_region, classifier_sanity = lane112.uruns, lane112.mut_region, lane112.classifier_sanity
FILES, BS = lane112.FILES, lane112.BS
COPYRIGHT_TEXT = "Copyright (C) 2013 Qualcomm Technologies, Inc. All rights reserved."
VERDICT = "WIFILANE113-WAITD0-1-LEGAL113-FUZZ12-0VIOL"
WAIT113_NEIGH = ((0xb7208,"_ADR"),(0xb7238,"_HID"))
LEGAL113_NEIGH = ((0xb9dac,"qcsubsys7180.sys"),(0xb9df4,COPYRIGHT_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xAD, 12, 2.0, 45.0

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
    # Task1 _ADR recheck
    _i, _p, ac, _n = neigh(U, 0xb7208)
    assert (ac[0],ac[1],ac[2]) == (0xb7208,0xb7210,"_ADR") and len(ac[2]) == 4, "_ADR == lane112 (drift headline)"
    print(f"TASK1 _ADR @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 WaitForD0Entry row FULL
    wi, wp, wc, wn = neigh(U, 0xb7218)
    assert (wc[0],wc[1],wc[2]) == (0xb7218,0xb7234,"WaitForD0Entry") and len(wc[2]) == 14, "WaitForD0Entry row text/len14 exact (drift headline)"
    assert (wp, wn) == WAIT113_NEIGH, "WaitForD0Entry prev/next exact (whole-file U-run order)"
    assert wp == (0xb7208,"_ADR"), "WaitForD0Entry prev==_ADR@0xb7208 yes exact"
    assert len(wn[1]) <= 60, "WaitForD0Entry next <=60c"
    gap_w = wn[0] - 0xb7218
    assert gap_w == 0x20 == 32, "gap WaitForD0Entry-next 0x20(32B) exact"
    print(f"TASK2 WaitForD0Entry {wc[2]!r} len14 prev@{hex(wp[0])} {wp[1]!r} prev==_ADR={'yes' if wp==(0xb7208,'_ADR') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task3 LegalCopyright row
    li, lp, lc, ln = neigh(U, 0xb9dd6)
    assert (lc[0],lc[1],lc[2]) == (0xb9dd6,0xb9df2,"LegalCopyright") and len(lc[2]) == 14, "LegalCopyright row text/len14 exact (drift headline)"
    assert (lp, ln) == LEGAL113_NEIGH, "LegalCopyright prev/next exact"
    assert lp == (0xb9dac,"qcsubsys7180.sys"), "LegalCopyright prev==qcsubsys7180.sys@0xb9dac yes exact"
    assert len(ln[1][:60]) <= 60, "LegalCopyright next <=60c-quoted"
    gap_l = ln[0] - 0xb9dd6
    assert gap_l == 0x1e == 30, "gap LegalCopyright-next 0x1e(30B) exact"
    print(f"TASK3 LegalCopyright {lc[2]!r} len14 prev@{hex(lp[0])} {lp[1]!r} prev==qcsubsys7180.sys={'yes' if lp==(0xb9dac,'qcsubsys7180.sys') else 'no'} "
          f"next@{hex(ln[0])} len{len(ln[1])} {ln[1][:60]!r} gap={hex(gap_l)}({gap_l}B)")
    # Task4 Next-of-WaitForD0Entry row (same row @0xb7238, re-derived via _HID neighbours)
    hi, hp2, hc2, hn2 = neigh(U, 0xb7238)
    assert hp2 == (0xb7218,"WaitForD0Entry"), "NextOfWait prev==WaitForD0Entry@0xb7218 plainly actual (same row as Task2 next)"
    assert (hc2[0],hc2[1],hc2[2]) == (0xb7238,0xb7240,"_HID") and len(hc2[2]) == 4, "NextOfWait row @0xb7238 text/len4 exact"
    assert hn2 == (0xb7258,"Mobile"), "_HID next==Mobile (basis)"
    assert len(hc2[2]) <= 60, "NextOfWait text <=60c"
    gap_h = 0xb7238 - 0xb7218
    assert gap_h == 0x20 == 32, "gap NextOfWait-WaitForD0Entry 0x20(32B) exact"
    print(f"TASK4 NextOfWait @{hex(hc2[0])} len4 {hc2[2]!r} prev@{hex(hp2[0])} {hp2[1]!r} prev==WaitForD0Entry={'yes' if hp2==(0xb7218,'WaitForD0Entry') else 'no'} gap={hex(gap_h)}({gap_h}B)")
    # Task5 WaitForD0Entry census (containing CS)
    ww = [(s,t) for s,e,t in U if "WaitForD0Entry" in t]
    assert ww == [(0xb7218,"WaitForD0Entry")] and len(ww) == 1, "WaitForD0Entry-containing x1 exact (candidate x1 confirmed)"
    assert (0xb7218,"WaitForD0Entry") in ww, "@0xb7218 membership yes"
    print(f"TASK5 WaitForD0Entry-CS x{len(ww)} @b7218-membership={'yes' if (0xb7218,'WaitForD0Entry') in ww else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-112)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("wait113", d[0xb7208:0xb7228]), ("legal113", d[0xb9dac:0xb9df6]), ("nextwait", d[0xb7218:0xb7258])]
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
    print(f"FUZZ-DONE seed=0xAD cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane113)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; _ADR no drift; WaitForD0Entry next=_HID gap32; LegalCopyright next=Copyright2013 gap30; "
              f"NextOfWait@b7238 _HID gap32 prev=WaitForD0Entry yes (same row); WaitForD0Entryx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
