#!/usr/bin/env python3
"""WIFILANE65 harness: AMSS_MPTM row + WmiTraceMessage row + &DEV_ row + census (stdlib only).

Basis quoted: scripts/test-wifilane64.py imported (lane64) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x65), 12 cases cycling slices [0x46970,0x469b0), [0xb7790,0xb77d0),
[0xb7280,0xb72a0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane65/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane65"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane64 = _load("test_wifilane64", "test-wifilane64.py")
lane10 = lane64.lane10
uruns, mut_region, classifier_sanity = lane64.uruns, lane64.mut_region, lane64.classifier_sanity
FILES, BS = lane64.FILES, lane64.BS
VERDICT = "WIFILANE65-AMSSMPTM1-WMITRACE-FUZZ12-0VIOL"
MPTM_NEIGH = ((0x46978,"AMSS"),(0x46aa0,"DIAG"))
WMI_NEIGH = ((0xb7788,"PsGetVersion"),(0xb77c8,"WmiQueryTraceInformation"))
DEV_NEIGH = ((0xb7280,BS+"VEN_"),(0xb72a0,"&SUBSYS_"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x65, 12, 2.0, 45.0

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
    # Task1 AMSS recheck
    _i, _p, ac, _n = neigh(U, 0x46978)
    assert (ac[0],ac[1],ac[2]) == (0x46978,0x46980,"AMSS") and len(ac[2]) == 4, "AMSS == lane64 (drift headline)"
    print(f"TASK1 AMSS @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 AMSS_MPTM row
    mi, mp, mc, mn = neigh(U, 0x46988)
    assert (mc[0],mc[1],mc[2]) == (0x46988,0x4699a,"AMSS_MPTM") and len(mc[2]) == 9, "AMSS_MPTM row text/len9 exact (drift headline)"
    assert (mp, mn) == MPTM_NEIGH, "AMSS_MPTM prev/next exact (U-run order)"
    assert mp == (0x46978,"AMSS"), "AMSS_MPTM prev==AMSS@0x46978 yes exact"
    assert len(mn[1]) <= 60, "AMSS_MPTM next <=60c"
    gap_m = mn[0] - 0x46988
    assert gap_m == 0x118 == 280, "gap AMSSMPTM-next 0x118(280B) exact"
    print(f"TASK2 AMSS_MPTM {mc[2]!r} len9 prev@{hex(mp[0])} {mp[1]!r} prev==AMSS={'yes' if mp==(0x46978,'AMSS') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 WmiTraceMessage row
    wi, wp, wc, wn = neigh(U, 0xb77a8)
    assert (wc[0],wc[1],wc[2]) == (0xb77a8,0xb77c6,"WmiTraceMessage") and len(wc[2]) == 15, "WmiTraceMessage row text/len15 exact (drift headline)"
    assert (wp, wn) == WMI_NEIGH, "WmiTraceMessage prev/next exact"
    assert wp == (0xb7788,"PsGetVersion"), "WmiTraceMessage prev==PsGetVersion@0xb7788 yes exact"
    assert len(wn[1]) <= 60, "WmiTraceMessage next <=60c"
    gap_w = wn[0] - 0xb77a8
    assert gap_w == 0x20 == 32, "gap WmiTrace-next 0x20(32B) exact"
    print(f"TASK3 WmiTrace {wc[2]!r} len15 prev@{hex(wp[0])} {wp[1]!r} prev==PsGet={'yes' if wp==(0xb7788,'PsGetVersion') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task4 &DEV_ row
    di, dp, dc, dn = neigh(U, 0xb7290)
    assert (dc[0],dc[1],dc[2]) == (0xb7290,0xb729a,"&DEV_") and len(dc[2]) == 5, "&DEV_ row @0xb7290 text/len5 exact"
    assert (dp, dn) == DEV_NEIGH, "&DEV_ prev/next exact"
    assert dn == (0xb72a0,"&SUBSYS_"), "&DEV_ next==&SUBSYS_@0xb72a0 yes exact"
    assert len(dp[1]) <= 60, "&DEV_ prev <=60c"
    gap_d = 0xb72a0 - 0xb7290
    assert gap_d == 0x10 == 16, "gap SUBSYS-DEV 0x10(16B) exact"
    print(f"TASK4 DEVprev @{hex(dc[0])} len5 {dc[2]!r} prev@{hex(dp[0])} {dp[1][:60]!r} "
          f"next@{hex(dn[0])} {dn[1]!r} next==SUBSYS={'yes' if dn==(0xb72a0,'&SUBSYS_') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 AMSS_MPTM census
    mp_ = [(s,t) for s,e,t in U if "AMSS_MPTM" in t]
    assert mp_ == [(0x46988,"AMSS_MPTM")] and len(mp_) == 1, "AMSS_MPTM-containing x1 exact (candidate x1 confirmed)"
    assert (0x46988,"AMSS_MPTM") in mp_, "@0x46988 membership yes"
    print(f"TASK5 AMSSMPTM-CS x{len(mp_)} @46988-membership={'yes' if (0x46988,'AMSS_MPTM') in mp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-64)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("mptm", d[0x46970:0x469b0]), ("wmitrace", d[0xb7790:0xb77d0]), ("dev", d[0xb7280:0xb72a0])]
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
    print(f"FUZZ-DONE seed=0x65 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane65)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AMSS no drift; AMSSMPTM next=DIAG gap280; WmiTrace next=WmiQuery gap32; "
              f"DEVprev@b7290 gap16 next=SUBSYS yes; AMSSMPTMx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
