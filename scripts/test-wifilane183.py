#!/usr/bin/env python3
"""WIFILANE183 harness: winInfo row FULL + SubC-last recheck + NextOfwinInfo row + census (stdlib only).

Basis quoted: scripts/test-wifilane182.py imported (lane182) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfwinInfo@0xb9b24 (win:Error) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xF3), 12 cases cycling slices [0xb9a84,0xb9ae8), [0xbdfe4,0xbee60),
[0xb9ae8,0xb9b18) of base, mut_region kinds i%7, scratch tmp/phase-wifilane183/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane183"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane182 = _load("test_wifilane182", "test-wifilane182.py")
lane10 = lane182.lane10
uruns, mut_region, classifier_sanity = lane182.uruns, lane182.mut_region, lane182.classifier_sanity
FILES, BS = lane182.FILES, lane182.BS
VERDICT = "WIFILANE183-WININFO2-SUBCLAST183-FUZZ12-0VIOL"
QCOMB = "Qualcomm Combined Subsystem Driver"
W183_NEIGH = ((0xb9a84,QCOMB),(0xb9b24,"win:Error"))
W183_CENSUS = [(0xb9ae8,"win:Info"),(0xb9b3c,"win:Informational")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xF3, 12, 2.0, 45.0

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
    # Task1 QComb recheck
    _i, _p, qc, _n = neigh(U, 0xb9a84)
    assert (qc[0],qc[1],qc[2]) == (0xb9a84,0xb9ac8,QCOMB) and len(qc[2]) == 34, "QCommCombined@b9a84 == lane182 (drift headline)"
    print(f"TASK1 QCommCombined@b9a84 @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 winInfo row FULL
    wi, wp, wc, wn = neigh(U, 0xb9ae8)
    assert (wc[0],wc[1],wc[2]) == (0xb9ae8,0xb9af8,"win:Info") and len(wc[2]) == 8, "winInfo row@b9ae8 text/len8 exact (drift headline)"
    assert (wp, wn) == W183_NEIGH, "winInfo prev/next exact (whole-file U-run order)"
    assert wp == (0xb9a84,QCOMB), "winInfo prev==QCommCombined@0xb9a84 yes exact"
    assert len(wn[1]) <= 60, "winInfo next <=60c"
    gap_w = wn[0] - 0xb9ae8
    assert gap_w == 0x3c == 60, "gap winInfo-next 0x3c(60B) exact"
    print(f"TASK2 winInfo {wc[2]!r} len8 prev@{hex(wp[0])} {wp[1][:60]!r} prev==QComb={'yes' if wp==(0xb9a84,QCOMB) else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task3 SubC-last recheck (lane182 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-182 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane182 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-winInfo row (same row @0xb9b24, re-derived via win:Error neighbours)
    ei, ep2, ec2, en2 = neigh(U, 0xb9b24)
    assert ep2 == (0xb9ae8,"win:Info"), "NextOfwinInfo prev==winInfo@0xb9ae8 plainly actual (same row as Task2 next)"
    assert (ec2[0],ec2[1],ec2[2]) == (0xb9b24,0xb9b36,"win:Error") and len(ec2[2]) == 9, "NextOfwinInfo row @0xb9b24 text/len9 exact"
    assert en2 == (0xb9b3c,"win:Informational"), "win:Error next==win:Informational (basis)"
    assert len(ec2[2]) <= 60, "NextOfwinInfo text <=60c"
    gap_e = 0xb9b24 - 0xb9ae8
    assert gap_e == 0x3c == 60, "gap NextOfwinInfo-winInfo 0x3c(60B) exact"
    print(f"TASK4 NextOfwinInfo @{hex(ec2[0])} len9 {ec2[2]!r} prev@{hex(ep2[0])} {ep2[1]!r} prev==winInfo={'yes' if ep2==(0xb9ae8,'win:Info') else 'no'} gap={hex(gap_e)}({gap_e}B)")
    # Task5 win:Info census (containing CS)
    ww = [(s,t) for s,e,t in U if "win:Info" in t]
    assert ww == W183_CENSUS and len(ww) == 2, "win:Info-containing x2 exact plainly actual"
    assert (0xb9ae8,"win:Info") in ww, "@0xb9ae8 membership yes"
    print(f"TASK5 winInfo-CS x{len(ww)} @b9ae8-membership={'yes' if (0xb9ae8,'win:Info') in ww else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-182)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("wininfo183", d[0xb9a84:0xb9ae8]), ("subcl183", d[0xbdfe4:0xbee60]), ("nextwininfo", d[0xb9ae8:0xb9b18])]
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
    print(f"FUZZ-DONE seed=0xF3 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane183)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; QComb no drift; winInfo next=win:Error gap60; SubClast next=None gap=n/a; "
              f"NextOfwinInfo@b9b24 win:Error gap60 prev=winInfo yes (same row); winInfox2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
