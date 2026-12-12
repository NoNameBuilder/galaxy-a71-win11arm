#!/usr/bin/env python3
"""WIFILANE184 harness: winError row FULL + SubC-last + NextOfwinError row + winError census (stdlib only).

Basis quoted: scripts/test-wifilane183.py imported (lane183) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfwinError@0xb9b3c (win:Informational) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xF4), 12 cases cycling slices [0xb9ae8,0xb9b24), [0xbdfe4,0xbee60),
[0xb9b24,0xb9b54) of base, mut_region kinds i%7, scratch tmp/phase-wifilane184/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane184"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane183 = _load("test_wifilane183", "test-wifilane183.py")
lane10 = lane183.lane10
uruns, mut_region, classifier_sanity = lane183.uruns, lane183.mut_region, lane183.classifier_sanity
FILES, BS = lane183.FILES, lane183.BS
VERDICT = "WIFILANE184-WINERROR1-SUBCLAST184-FUZZ12-0VIOL"
W184_NEIGH = ((0xb9ae8,"win:Info"),(0xb9b3c,"win:Informational"))
W184_CENSUS = [(0xb9b24,"win:Error")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xF4, 12, 2.0, 45.0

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
    # Task1 winInfo recheck
    _i, _p, wc, _n = neigh(U, 0xb9ae8)
    assert (wc[0],wc[1],wc[2]) == (0xb9ae8,0xb9af8,"win:Info") and len(wc[2]) == 8, "winInfo@b9ae8 == lane183 (drift headline)"
    print(f"TASK1 winInfo@b9ae8 @{hex(wc[0])} len{len(wc[2])} MATCH")
    # Task2 winError row FULL
    ei, ep, ec, en = neigh(U, 0xb9b24)
    assert (ec[0],ec[1],ec[2]) == (0xb9b24,0xb9b36,"win:Error") and len(ec[2]) == 9, "winError row@b9b24 text/len9 exact (drift headline)"
    assert (ep, en) == W184_NEIGH, "winError prev/next exact (whole-file U-run order)"
    assert ep == (0xb9ae8,"win:Info"), "winError prev==winInfo@0xb9ae8 yes exact"
    assert len(en[1]) <= 60, "winError next <=60c"
    gap_e = en[0] - 0xb9b24
    assert gap_e == 0x18 == 24, "gap winError-next 0x18(24B) exact"
    print(f"TASK2 winError {ec[2]!r} len9 prev@{hex(ep[0])} {ep[1]!r} prev==winInfo={'yes' if ep==(0xb9ae8,'win:Info') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task3 SubC-last recheck (lane183 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-183 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane183 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-winError row (same row @0xb9b3c, re-derived via win:Informational neighbours)
    ii, ip2, ic2, in2 = neigh(U, 0xb9b3c)
    assert ip2 == (0xb9b24,"win:Error"), "NextOfwinError prev==winError@0xb9b24 plainly actual (same row as Task2 next)"
    assert (ic2[0],ic2[1],ic2[2]) == (0xb9b3c,0xb9b5e,"win:Informational") and len(ic2[2]) == 17, "NextOfwinError row @0xb9b3c text/len17 exact"
    assert in2 == (0xb9bf6,"VS_VERSION_INFO"), "win:Informational next==VS_VERSION_INFO (basis)"
    assert len(ic2[2]) <= 60, "NextOfwinError text <=60c"
    gap_i = 0xb9b3c - 0xb9b24
    assert gap_i == 0x18 == 24, "gap NextOfwinError-winError 0x18(24B) exact"
    print(f"TASK4 NextOfwinError @{hex(ic2[0])} len17 {ic2[2]!r} prev@{hex(ip2[0])} {ip2[1]!r} prev==winError={'yes' if ip2==(0xb9b24,'win:Error') else 'no'} gap={hex(gap_i)}({gap_i}B)")
    # Task5 win:Error census (containing CS)
    ww = [(s,t) for s,e,t in U if "win:Error" in t]
    assert ww == W184_CENSUS and len(ww) == 1, "win:Error-containing x1 exact plainly actual"
    assert (0xb9b24,"win:Error") in ww, "@0xb9b24 membership yes"
    print(f"TASK5 winError-CS x{len(ww)} @b9b24-membership={'yes' if (0xb9b24,'win:Error') in ww else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-183)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("winerror184", d[0xb9ae8:0xb9b24]), ("subcl184", d[0xbdfe4:0xbee60]), ("nextwinerror", d[0xb9b24:0xb9b54])]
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
    print(f"FUZZ-DONE seed=0xF4 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane184)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; winInfo no drift; winError next=win:Informational gap24; SubClast next=None gap=n/a; "
              f"NextOfwinError@b9b3c win:Informational gap24 prev=winError yes (same row); winErrorx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
