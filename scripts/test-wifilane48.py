#!/usr/bin/env python3
"""WIFILANE48 harness: M8998 row + FirmwareID row + (null) idx0 + Parameters-2nd neighbors (stdlib only).

Basis quoted: scripts/test-wifilane47.py imported (lane47) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order); idx0 has no prev (no wrap). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x48), 12 cases cycling slices [0x36c60,0x36cd0), [0x370d0,0x37120),
[0xb7480,0xb74e0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane48/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane48"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane47 = _load("test_wifilane47", "test-wifilane47.py")
lane10 = lane47.lane10
uruns, mut_region, classifier_sanity = lane47.uruns, lane47.mut_region, lane47.classifier_sanity
FILES, BS = lane47.FILES, lane47.BS
VERDICT = "WIFILANE48-M8998-NULLIDX0-FUZZ12-0VIOL"
M8998_TEXT = "pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"
M8998_NEIGH = ((0x370d8,"8998"),(0x37140,BS+"DosDevices"+BS))
FW_NEIGH = ((0x36c68,"WaitForVolStartupAppComplete"),(0x36cc0,"Local"))
PARAM2_NEIGH = ((0xb7488,"ScssRestartEnabled"),(0xb74c8,BS+"Device"+BS+"QSM"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x48, 12, 2.0, 45.0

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
    # Task1 8998 recheck
    _i, _p, nc, _n = neigh(U, 0x370d8)
    assert (nc[0],nc[1],nc[2]) == (0x370d8,0x370e0,"8998") and len(nc[2]) == 4, "8998 == lane47 (drift headline)"
    print(f"TASK1 8998 @{hex(nc[0])} len{len(nc[2])} MATCH")
    # Task2 M8998 row
    mi, mp, mc, mn = neigh(U, 0x370e8)
    assert (mc[0],mc[1],mc[2]) == (0x370e8,0x3713c,M8998_TEXT) and len(mc[2]) == 42, "M8998 row additive text/len42 exact (drift headline)"
    assert (mp, mn) == M8998_NEIGH, "M8998 prev/next exact (U-run order)"
    assert mp == (0x370d8,"8998"), "M8998 prev==8998@0x370d8 yes exact"
    assert len(mn[1]) <= 60, "M8998 next <=60c"
    gap_m = mn[0] - 0x370e8
    assert gap_m == 0x58 == 88, "gap M8998-next 0x58(88B) exact"
    print(f"TASK2 M8998 {mc[2]!r} len42 prev@{hex(mp[0])} {mp[1]!r} prev==8998={'yes' if mp==(0x370d8,'8998') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 FirmwareID row
    fi, fp, fc, fn = neigh(U, 0x36ca8)
    assert (fc[0],fc[1],fc[2]) == (0x36ca8,0x36cbc,"FirmwareID") and len(fc[2]) == 10, "FirmwareID row text/len10 exact (drift headline)"
    assert (fp, fn) == FW_NEIGH, "FirmwareID prev/next exact"
    assert fp == (0x36c68,"WaitForVolStartupAppComplete"), "FirmwareID prev==WaitForVol@0x36c68 yes exact"
    assert len(fn[1]) <= 60, "FirmwareID next <=60c"
    gap_f = fn[0] - 0x36ca8
    assert gap_f == 0x18 == 24, "gap FirmwareID-next 0x18(24B) exact"
    print(f"TASK3 FirmwareID {fc[2]!r} len10 prev@{hex(fp[0])} {fp[1]!r} prev==WaitForVol={'yes' if fp==(0x36c68,'WaitForVolStartupAppComplete') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task4 (null) idx0 recheck
    nui, nup, nuc, nun = neigh(U, 0x36778)
    assert (nuc[0],nuc[1],nuc[2]) == (0x36778,0x36784,"(null)") and len(nuc[2]) == 6, "(null) row @0x36778 len6 exact"
    assert nui == 0 and nup is None, "(null) idx0 exact, no prev (first qualifying U-run)"
    assert U[0][0] == 0x36778 and nun == (0x36918,"NULL"), "(null) first + next==NULL@0x36918 exact numbers"
    print(f"TASK4 (null) idx={nui} @{hex(nuc[0])} no-prev next@{hex(nun[0])} {nun[1]!r} next==NULL={'yes' if nun==(0x36918,'NULL') else 'no'}")
    # Task5 Parameters-2nd neighbors
    pi, pp, pc, pn = neigh(U, 0xb74b0)
    assert (pc[0],pc[1],pc[2]) == (0xb74b0,0xb74c4,"Parameters") and len(pc[2]) == 10, "Parameters-2nd @0xb74b0 len10 exact"
    assert (pp, pn) == PARAM2_NEIGH, "Parameters-2nd prev/next exact"
    assert len(pp[1]) <= 60 and len(pn[1]) <= 60, "Parameters-2nd neighbors <=60c"
    print(f"TASK5 Param2 @{hex(pc[0])} prev@{hex(pp[0])} {pp[1][:60]!r} next@{hex(pn[0])} {pn[1][:60]!r}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-47)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("fw", d[0x36c60:0x36cd0]), ("m8998", d[0x370d0:0x37120]), ("param2", d[0xb7480:0xb74e0])]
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
    print(f"FUZZ-DONE seed=0x48 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane48)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; 8998 no drift; M8998 next=DosDevices gap88; FW next=Local gap24; "
              f"(null) idx0 next=NULL; Param2prev@b7488; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
