#!/usr/bin/env python3
"""WIFILANE51 harness: Mappings row + SCSS row + DosDevicesQSM row + Mappings census (stdlib only).

Basis quoted: scripts/test-wifilane50.py imported (lane50) for FILES, DD_TEXT/QSM_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x51), 12 cases cycling slices [0x375c0,0x37640) and [0xb7440,0xb7510)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane51/. Checks: readback, classifier
sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane51"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane50 = _load("test_wifilane50", "test-wifilane50.py")
lane10 = lane50.lane10
uruns, mut_region, classifier_sanity = lane50.uruns, lane50.mut_region, lane50.classifier_sanity
FILES, BS, QSM_TEXT = lane50.FILES, lane50.BS, lane50.QSM_TEXT
VERDICT = "WIFILANE51-MAPPINGS1-SCSS-FUZZ12-0VIOL"
DDQSM_TEXT = BS+"DosDevices"+BS+"QSM"
MAP_NEIGH = ((0x375d8,"PathMappingKeyName"),(0x37618,"local"))
SCSS_NEIGH = ((0xb7428,BS+"Device"+BS+"SUBSYS_SCSS"),(0xb7468,"ScssImagePath"))
DDQSM_NEIGH = ((0xb74c8,QSM_TEXT),(0xb7500,"DHMS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x51, 12, 2.0, 45.0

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
    # Task1 PathMappingKeyName recheck
    _i, _p, pc, _n = neigh(U, 0x375d8)
    assert (pc[0],pc[1],pc[2]) == (0x375d8,0x375fc,"PathMappingKeyName") and len(pc[2]) == 18, "PMK == lane50 (drift headline)"
    print(f"TASK1 PMK @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 Mappings row
    mi, mp, mc, mn = neigh(U, 0x37600)
    assert (mc[0],mc[1],mc[2]) == (0x37600,0x37610,"Mappings") and len(mc[2]) == 8, "Mappings row text/len8 exact (drift headline)"
    assert (mp, mn) == MAP_NEIGH, "Mappings prev/next exact (U-run order)"
    assert mp == (0x375d8,"PathMappingKeyName"), "Mappings prev==PMK@0x375d8 yes exact"
    assert len(mn[1]) <= 60, "Mappings next <=60c"
    gap_m = mn[0] - 0x37600
    assert gap_m == 0x18 == 24, "gap Mappings-next 0x18(24B) exact"
    print(f"TASK2 Mappings {mc[2]!r} len8 prev@{hex(mp[0])} {mp[1]!r} prev==PMK={'yes' if mp==(0x375d8,'PathMappingKeyName') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 SCSS row
    si, sp, sc, sn = neigh(U, 0xb7450)
    assert (sc[0],sc[1],sc[2]) == (0xb7450,0xb7458,"SCSS") and len(sc[2]) == 4, "SCSS row @0xb7450 text/len4 exact"
    assert (sp, sn) == SCSS_NEIGH, "SCSS prev/next exact"
    assert sn == (0xb7468,"ScssImagePath"), "SCSS next==ScssImage@0xb7468 yes exact"
    assert len(sp[1]) <= 60, "SCSS prev <=60c"
    gap_s = 0xb7468 - 0xb7450
    assert gap_s == 0x18 == 24, "gap ScssImage-SCSS 0x18(24B) exact"
    print(f"TASK3 SCSS @{hex(sc[0])} len4 {sc[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==ScssImage={'yes' if sn==(0xb7468,'ScssImagePath') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task4 DosDevicesQSM row
    di, dp, dc, dn = neigh(U, 0xb74e0)
    assert (dc[0],dc[1],dc[2]) == (0xb74e0,0xb74fe,DDQSM_TEXT) and len(dc[2]) == 15, "DosDevicesQSM row text/len15 exact (drift headline)"
    assert (dp, dn) == DDQSM_NEIGH, "DosDevicesQSM prev/next exact"
    assert dp == (0xb74c8,QSM_TEXT), "DDQSM prev==QSM@0xb74c8 yes exact"
    assert len(dn[1]) <= 60, "DDQSM next <=60c"
    gap_d = dn[0] - 0xb74e0
    assert gap_d == 0x20 == 32, "gap DDQSM-next 0x20(32B) exact"
    print(f"TASK4 DosDevicesQSM {dc[2]!r} len15 prev@{hex(dp[0])} {dp[1]!r} prev==QSM={'yes' if dp==(0xb74c8,QSM_TEXT) else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task5 Mappings census
    maps = [(s,t) for s,e,t in U if "Mappings" in t]
    assert maps == [(0x37600,"Mappings")] and len(maps) == 1, "Mappings-containing x1 exact plainly actual"
    assert (0x37600,"Mappings") in maps, "@0x37600 membership yes"
    print(f"TASK5 Mappings-CS x{len(maps)} @37600-membership={'yes' if (0x37600,'Mappings') in maps else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-50)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("mappings", d[0x375c0:0x37640]), ("ddqsm", d[0xb7440:0xb7510])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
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
    print(f"FUZZ-DONE seed=0x51 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane51)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; PMK no drift; Mappings next=local gap24; SCSS@b7450 gap24 next=ScssImg yes; "
              f"DDQSM next=DHMS gap32; Mappings1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
