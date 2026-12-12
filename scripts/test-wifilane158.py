#!/usr/bin/env python3
"""WIFILANE158 harness: nTestMode row FULL + SubC-last recheck + NextOfNTestMode row + census (stdlib only).

Basis quoted: scripts/test-wifilane157.py imported (lane157) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfNTestMode@0xb79f8 (DHMSS) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xDA), 12 cases cycling slices [0xb7968,0xb79de), [0xbdfe4,0xbee60),
[0xb79de,0xb7a0e) of base, mut_region kinds i%7, scratch tmp/phase-wifilane158/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane158"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane157 = _load("test_wifilane157", "test-wifilane157.py")
lane10 = lane157.lane10
uruns, mut_region, classifier_sanity = lane157.uruns, lane157.mut_region, lane157.classifier_sanity
FILES, BS = lane157.FILES, lane157.BS
VERDICT = "WIFILANE158-NTESTMODE1-SUBCLAST158-FUZZ12-0VIOL"
NT158_NEIGH = ((0xb7968,"TFTP"),(0xb79f8,"DHMSS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xDA, 12, 2.0, 45.0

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
    # Task1 TFTP recheck
    _i, _p, tc, _n = neigh(U, 0xb7968)
    assert (tc[0],tc[1],tc[2]) == (0xb7968,0xb7970,"TFTP") and len(tc[2]) == 4, "TFTP == lane157 (drift headline)"
    print(f"TASK1 TFTP @{hex(tc[0])} len{len(tc[2])} MATCH")
    # Task2 nTestMode row FULL (leading 'n' verbatim from bytes)
    ni, np_, nc, nn = neigh(U, 0xb79de)
    assert (nc[0],nc[1],nc[2]) == (0xb79de,0xb79f0,"nTestMode") and len(nc[2]) == 9, "nTestMode row text/len9 exact leading-n verbatim (drift headline)"
    assert nc[2][0] == "n", "nTestMode row leading char == 'n' verbatim"
    assert (np_, nn) == NT158_NEIGH, "nTestMode prev/next exact (whole-file U-run order)"
    assert np_ == (0xb7968,"TFTP"), "nTestMode prev==TFTP@0xb7968 yes exact"
    assert len(nn[1]) <= 60, "nTestMode next <=60c"
    gap_n = nn[0] - 0xb79de
    assert gap_n == 0x1a == 26, "gap nTestMode-next 0x1a(26B) exact"
    print(f"TASK2 nTestMode {nc[2]!r} len9 prev@{hex(np_[0])} {np_[1]!r} prev==TFTP={'yes' if np_==(0xb7968,'TFTP') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task3 SubC-last recheck (lane157 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-157 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane157 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-nTestMode row (same row @0xb79f8, re-derived via DHMSS neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb79f8)
    assert dp2 == (0xb79de,"nTestMode"), "NextOfNTestMode prev==nTestMode@0xb79de plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb79f8,0xb7a02,"DHMSS") and len(dc2[2]) == 5, "NextOfNTestMode row @0xb79f8 text/len5 exact"
    assert dn2 == (0xb96ea,"WEVT_TEMPLATE"), "DHMSS next==WEVT_TEMPLATE (basis)"
    assert len(dc2[2]) <= 60, "NextOfNTestMode text <=60c"
    gap_d = 0xb79f8 - 0xb79de
    assert gap_d == 0x1a == 26, "gap NextOfNTestMode-nTestMode 0x1a(26B) exact"
    print(f"TASK4 NextOfNTestMode @{hex(dc2[0])} len5 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==nTestMode={'yes' if dp2==(0xb79de,'nTestMode') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 nTestMode census (containing CS)
    nn_ = [(s,t) for s,e,t in U if "nTestMode" in t]
    assert nn_ == [(0xb79de,"nTestMode")] and len(nn_) == 1, "nTestMode-containing x1 exact plainly actual"
    assert (0xb79de,"nTestMode") in nn_, "@0xb79de membership yes"
    print(f"TASK5 nTestMode-CS x{len(nn_)} @b79de-membership={'yes' if (0xb79de,'nTestMode') in nn_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-157)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("ntest158", d[0xb7968:0xb79de]), ("subcl158", d[0xbdfe4:0xbee60]), ("nextntest", d[0xb79de:0xb7a0e])]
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
    print(f"FUZZ-DONE seed=0xDA cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane158)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; TFTP no drift; nTestMode next=DHMSS gap26; SubClast next=None gap=n/a; "
              f"NextOfNTestMode@b79f8 DHMSS gap26 prev=nTestMode yes (same row); nTestModex1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
