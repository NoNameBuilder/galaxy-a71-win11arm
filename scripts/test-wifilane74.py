#!/usr/bin/env python3
"""WIFILANE74 harness: SubsysDepend row + DHMSS row + SurpriseRemovePD row + census (stdlib only).

Basis quoted: scripts/test-wifilane73.py imported (lane73) for FILES, SENS_TEXT/DEP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x74), 12 cases cycling slices [0x46e40,0x46e80), [0xb79e0,0xb7a10),
[0xb71c0,0xb71e0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane74/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane74"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane73 = _load("test_wifilane73", "test-wifilane73.py")
lane10 = lane73.lane10
uruns, mut_region, classifier_sanity = lane73.uruns, lane73.mut_region, lane73.classifier_sanity
FILES, BS, SENS_TEXT, DEP_TEXT = lane73.FILES, lane73.BS, lane73.SENS_TEXT, lane73.DEP_TEXT
VERDICT = "WIFILANE74-DEPDEV1-DHMSS-FUZZ12-0VIOL"
HEX692_TEXT = "Qualcomm(R) Hexagon(TM) 692 DSP"
DEP74_NEIGH = ((0x46e00,SENS_TEXT),(0x46ea0,HEX692_TEXT))
DHMSS_NEIGH = ((0xb79de,"nTestMode"),(0xb96ea,"WEVT_TEMPLATE"))
SURP_NEIGH = ((0xb7198,"SupriseRemoval"),(0xb71e0,"_UID"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x74, 12, 2.0, 45.0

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
    # Task1 Sensors recheck
    _i, _p, sc, _n = neigh(U, 0x46e00)
    assert (sc[0],sc[1],sc[2]) == (0x46e00,0x46e4a,SENS_TEXT) and len(sc[2]) == 37, "Sensors == lane73 (drift headline)"
    print(f"TASK1 Sensors @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 SubsysDepend row
    di, dp, dc, dn = neigh(U, 0x46e50)
    assert (dc[0],dc[1],dc[2]) == (0x46e50,0x46e9e,DEP_TEXT) and len(dc[2]) == 39, "SubsysDepend row text/len39 exact (drift headline)"
    assert (dp, dn) == DEP74_NEIGH, "SubsysDepend prev/next exact (U-run order)"
    assert dp == (0x46e00,SENS_TEXT), "SubsysDepend prev==Sensors@0x46e00 yes exact"
    assert len(dn[1]) <= 60, "SubsysDepend next <=60c"
    gap_d = dn[0] - 0x46e50
    assert gap_d == 0x50 == 80, "gap SubsysDepend-next 0x50(80B) exact"
    print(f"TASK2 SubsysDepend {dc[2]!r} len39 prev@{hex(dp[0])} {dp[1]!r} prev==Sensors={'yes' if dp==(0x46e00,SENS_TEXT) else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 DHMSS row
    hi, hp, hc, hn = neigh(U, 0xb79f8)
    assert (hc[0],hc[1],hc[2]) == (0xb79f8,0xb7a02,"DHMSS") and len(hc[2]) == 5, "DHMSS row text/len5 exact (drift headline)"
    assert (hp, hn) == DHMSS_NEIGH, "DHMSS prev/next exact"
    assert hp == (0xb79de,"nTestMode"), "DHMSS prev==nTestMode@0xb79de yes exact"
    assert len(hn[1]) <= 60, "DHMSS next <=60c"
    gap_h = hn[0] - 0xb79f8
    assert gap_h == 0x1cf2 == 7410, "gap DHMSS-next 0x1cf2(7410B) exact"
    print(f"TASK3 DHMSS {hc[2]!r} len5 prev@{hex(hp[0])} {hp[1]!r} prev==nTestMode={'yes' if hp==(0xb79de,'nTestMode') else 'no'} "
          f"next@{hex(hn[0])} {hn[1][:60]!r} gap={hex(gap_h)}({gap_h}B)")
    # Task4 SurpriseRemovePD row
    si, sp, sc2, sn = neigh(U, 0xb71b8)
    assert (sc2[0],sc2[1],sc2[2]) == (0xb71b8,0xb71d8,"SurpriseRemovePD") and len(sc2[2]) == 16, "SurpriseRemovePD row @0xb71b8 text/len16 exact"
    assert (sp, sn) == SURP_NEIGH, "SurpriseRemovePD prev/next exact"
    assert sn == (0xb71e0,"_UID"), "SurpriseRemovePD next==_UID@0xb71e0 yes exact"
    assert len(sp[1]) <= 60, "SurpriseRemovePD prev <=60c"
    gap_s = 0xb71e0 - 0xb71b8
    assert gap_s == 0x28 == 40, "gap UID-SurpriseRemovePD 0x28(40B) exact"
    print(f"TASK4 SurpriseRemovePD @{hex(sc2[0])} len16 {sc2[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==UID={'yes' if sn==(0xb71e0,'_UID') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 Subsystem Dependency census
    dep = [(s,t) for s,e,t in U if "Subsystem Dependency" in t]
    assert dep == [(0x46e50,DEP_TEXT)] and len(dep) == 1, "SubsystemDependency-containing x1 exact (candidate x1 confirmed)"
    assert (0x46e50,DEP_TEXT) in dep, "@0x46e50 membership yes"
    print(f"TASK5 SubsysDep-CS x{len(dep)} @46e50-membership={'yes' if (0x46e50,DEP_TEXT) in dep else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-73)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("depdev", d[0x46e40:0x46e80]), ("dhmss", d[0xb79e0:0xb7a10]), ("surprise", d[0xb71c0:0xb71e0])]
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
    print(f"FUZZ-DONE seed=0x74 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane74)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Sensors no drift; SubsysDepend next=Hexagon692 gap80; DHMSS next=WEVT gap7410; "
              f"Surprise@b71b8 gap40 next=UID yes; SubsysDepx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
