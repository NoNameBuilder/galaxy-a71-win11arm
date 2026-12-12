#!/usr/bin/env python3
"""WIFILANE100 harness: DosDevicesAMSSStats row FULL + winInformational row + NextOfDos row + census (stdlib only).

Basis quoted: scripts/test-wifilane99.py imported (lane99) for FILES, DEVAMSS_TEXT/DOSAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfDos@0xb7018 (AMSS) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA0), 12 cases cycling slices [0xb6fc0,0xb6ff8), [0xb9b24,0xb9b4c),
[0xb6fe8,0xb7028) of base, mut_region kinds i%7, scratch tmp/phase-wifilane100/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane100"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane99 = _load("test_wifilane99", "test-wifilane99.py")
lane10 = lane99.lane10
uruns, mut_region, classifier_sanity = lane99.uruns, lane99.mut_region, lane99.classifier_sanity
FILES, BS, DEVAMSS_TEXT, DOSAMSS_TEXT = lane99.FILES, lane99.BS, lane99.DEVAMSS_TEXT, lane99.DOSAMSS_TEXT
VERDICT = "WIFILANE100-DOSAMSS1-WININFO100-FUZZ12-0VIOL"
DOS100_NEIGH = ((0xb6fc0,DEVAMSS_TEXT),(0xb7018,"AMSS"))
WIN100_NEIGH = ((0xb9b24,"win:Error"),(0xb9bf6,"VS_VERSION_INFO"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA0, 12, 2.0, 45.0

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
    # Task1 DeviceAMSSStats recheck
    _i, _p, ac, _n = neigh(U, 0xb6fc0)
    assert (ac[0],ac[1],ac[2]) == (0xb6fc0,0xb6fe2,DEVAMSS_TEXT) and len(ac[2]) == 17, "DeviceAMSSStats == lane99 (drift headline)"
    print(f"TASK1 DeviceAMSSStats @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 DosDevicesAMSSStats row FULL
    di, dp, dc, dn = neigh(U, 0xb6fe8)
    assert (dc[0],dc[1],dc[2]) == (0xb6fe8,0xb7012,DOSAMSS_TEXT) and len(dc[2]) == 21, "DosDevicesAMSSStats row text/len21 exact (drift headline)"
    assert (dp, dn) == DOS100_NEIGH, "DosDevicesAMSSStats prev/next exact (whole-file U-run order)"
    assert dp == (0xb6fc0,DEVAMSS_TEXT), "DosDevicesAMSSStats prev==DeviceAMSSStats@0xb6fc0 yes exact"
    assert len(dn[1]) <= 60, "DosDevicesAMSSStats next <=60c"
    gap_d = dn[0] - 0xb6fe8
    assert gap_d == 0x30 == 48, "gap DosDevicesAMSSStats-next 0x30(48B) exact"
    print(f"TASK2 DosDevicesAMSSStats {dc[2]!r} len21 prev@{hex(dp[0])} {dp[1]!r} prev==DeviceAMSSStats={'yes' if dp==(0xb6fc0,DEVAMSS_TEXT) else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 winInformational row
    wi, wp, wc, wn = neigh(U, 0xb9b3c)
    assert (wc[0],wc[1],wc[2]) == (0xb9b3c,0xb9b5e,"win:Informational") and len(wc[2]) == 17, "winInformational row text/len17 exact (drift headline)"
    assert (wp, wn) == WIN100_NEIGH, "winInformational prev/next exact"
    assert wp == (0xb9b24,"win:Error"), "winInformational prev==winError@0xb9b24 yes exact"
    assert len(wn[1]) <= 60, "winInformational next <=60c"
    gap_w = wn[0] - 0xb9b3c
    assert gap_w == 0xba == 186, "gap winInformational-next 0xba(186B) exact"
    print(f"TASK3 winInformational {wc[2]!r} len17 prev@{hex(wp[0])} {wp[1]!r} prev==winError={'yes' if wp==(0xb9b24,'win:Error') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task4 Next-of-DosDevicesAMSSStats row (same row @0xb7018, re-derived via AMSS neighbours)
    ai, ap2, ac2, an2 = neigh(U, 0xb7018)
    assert ap2 == (0xb6fe8,DOSAMSS_TEXT), "NextOfDos prev==DosDevicesAMSSStats@0xb6fe8 plainly actual (same row as Task2 next)"
    assert (ac2[0],ac2[1],ac2[2]) == (0xb7018,0xb7020,"AMSS") and len(ac2[2]) == 4, "NextOfDos row @0xb7018 text/len4 exact"
    assert an2 == (0xb7028,"Resources"), "AMSS next==Resources (basis)"
    assert len(ac2[2]) <= 60, "NextOfDos text <=60c"
    gap_a = 0xb7018 - 0xb6fe8
    assert gap_a == 0x30 == 48, "gap NextOfDos-DosDevicesAMSSStats 0x30(48B) exact"
    print(f"TASK4 NextOfDos @{hex(ac2[0])} len4 {ac2[2]!r} prev@{hex(ap2[0])} {ap2[1]!r} prev==DosDevicesAMSSStats={'yes' if ap2==(0xb6fe8,DOSAMSS_TEXT) else 'no'} gap={hex(gap_a)}({gap_a}B)")
    # Task5 DosDevicesAMSSStats census (exact string)
    dd = [(s,t) for s,e,t in U if DOSAMSS_TEXT in t]
    assert dd == [(0xb6fe8,DOSAMSS_TEXT)] and len(dd) == 1, "DosDevicesAMSSStats-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6fe8,DOSAMSS_TEXT) in dd, "@0xb6fe8 membership yes"
    print(f"TASK5 DosDevicesAMSSStats-CS x{len(dd)} @b6fe8-membership={'yes' if (0xb6fe8,DOSAMSS_TEXT) in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-99)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("dosamss100", d[0xb6fc0:0xb6ff8]), ("wininfo100", d[0xb9b24:0xb9b4c]), ("nextdos", d[0xb6fe8:0xb7028])]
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
    print(f"FUZZ-DONE seed=0xA0 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane100)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DeviceAMSSStats no drift; DosDevicesAMSSStats next=AMSS gap48; winInformational next=VS_VERSION_INFO gap186; "
              f"NextOfDos@b7018 AMSS gap48 prev=DosDevicesAMSSStats yes (same row); DosDevicesAMSSStatsx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
