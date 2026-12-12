#!/usr/bin/env python3
"""WIFILANE75 harness: Hexagon row + WEVT_TEMPLATE row + SupriseRemoval row + 692DSP census (stdlib only).

Basis quoted: scripts/test-wifilane74.py imported (lane74) for FILES, DEP_TEXT/HEX692_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. Gaps = start-offset arithmetic
(startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x75), 12 cases cycling slices [0x46e90,0x46ec0), [0xb96d0,0xb9700),
[0xb7190,0xb71b8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane75/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane75"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane74 = _load("test_wifilane74", "test-wifilane74.py")
lane10 = lane74.lane10
uruns, mut_region, classifier_sanity = lane74.uruns, lane74.mut_region, lane74.classifier_sanity
FILES, BS, DEP_TEXT, HEX692_TEXT = lane74.FILES, lane74.BS, lane74.DEP_TEXT, lane74.HEX692_TEXT
VERDICT = "WIFILANE75-HEX692DSP1-WEVT-FUZZ12-0VIOL"
QSP_TEXT = "Qualcomm Secure Processor Subsystem Device"
HEX75_NEIGH = ((0x46e50,DEP_TEXT),(0x46ee0,QSP_TEXT))
WEVT_NEIGH = ((0xb79f8,"DHMSS"),(0xb9754,"Subsystem started"))
SUPR_NEIGH = ((0xb7178,"ChildRemoval"),(0xb71b8,"SurpriseRemovePD"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x75, 12, 2.0, 45.0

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
    # Task1 SubsysDepend recheck
    _i, _p, dc, _n = neigh(U, 0x46e50)
    assert (dc[0],dc[1],dc[2]) == (0x46e50,0x46e9e,DEP_TEXT) and len(dc[2]) == 39, "SubsysDepend == lane74 (drift headline)"
    print(f"TASK1 SubsysDepend @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 Hexagon row
    hi, hp, hc, hn = neigh(U, 0x46ea0)
    assert (hc[0],hc[1],hc[2]) == (0x46ea0,0x46ede,HEX692_TEXT) and len(hc[2]) == 31, "Hexagon row text/len31 exact (drift headline)"
    assert (hp, hn) == HEX75_NEIGH, "Hexagon prev/next exact (U-run order)"
    assert hp == (0x46e50,DEP_TEXT), "Hexagon prev==SubsysDepend@0x46e50 yes exact"
    assert len(hn[1]) <= 60, "Hexagon next <=60c"
    gap_h = hn[0] - 0x46ea0
    assert gap_h == 0x40 == 64, "gap Hexagon-next 0x40(64B) exact"
    print(f"TASK2 Hexagon {hc[2]!r} len31 prev@{hex(hp[0])} {hp[1]!r} prev==SubsysDep={'yes' if hp==(0x46e50,DEP_TEXT) else 'no'} "
          f"next@{hex(hn[0])} {hn[1][:60]!r} gap={hex(gap_h)}({gap_h}B)")
    # Task3 WEVT_TEMPLATE row
    wi, wp, wc, wn = neigh(U, 0xb96ea)
    assert (wc[0],wc[1],wc[2]) == (0xb96ea,0xb9704,"WEVT_TEMPLATE") and len(wc[2]) == 13, "WEVT row text/len13 exact (drift headline)"
    assert (wp, wn) == WEVT_NEIGH, "WEVT prev/next exact"
    assert wp == (0xb79f8,"DHMSS"), "WEVT prev==DHMSS@0xb79f8 yes exact"
    assert len(wn[1]) <= 60, "WEVT next <=60c"
    gap_w = wn[0] - 0xb96ea
    assert gap_w == 0x6a == 106, "gap WEVT-next 0x6a(106B) exact"
    print(f"TASK3 WEVT {wc[2]!r} len13 prev@{hex(wp[0])} {wp[1]!r} prev==DHMSS={'yes' if wp==(0xb79f8,'DHMSS') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task4 SupriseRemoval row
    si, sp, sc, sn = neigh(U, 0xb7198)
    assert (sc[0],sc[1],sc[2]) == (0xb7198,0xb71b4,"SupriseRemoval") and len(sc[2]) == 14, "SupriseRemoval row @0xb7198 text/len14 exact"
    assert (sp, sn) == SUPR_NEIGH, "SupriseRemoval prev/next exact"
    assert sn == (0xb71b8,"SurpriseRemovePD"), "SupriseRemoval next==SurpriseRemovePD@0xb71b8 yes exact"
    assert len(sp[1]) <= 60, "SupriseRemoval prev <=60c"
    gap_s = 0xb71b8 - 0xb7198
    assert gap_s == 0x20 == 32, "gap Surprise-Suprise 0x20(32B) exact"
    print(f"TASK4 SupriseRemoval @{hex(sc[0])} len14 {sc[2]!r} prev@{hex(sp[0])} {sp[1][:60]!r} "
          f"next@{hex(sn[0])} {sn[1]!r} next==Surprise={'yes' if sn==(0xb71b8,'SurpriseRemovePD') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 692 DSP census
    hd = [(s,t) for s,e,t in U if "692 DSP" in t]
    assert hd == [(0x46ea0,HEX692_TEXT)] and len(hd) == 1, "692DSP-containing x1 exact (candidate x1 confirmed)"
    assert (0x46ea0,HEX692_TEXT) in hd, "@0x46ea0 membership yes"
    print(f"TASK5 692DSP-CS x{len(hd)} @46ea0-membership={'yes' if (0x46ea0,HEX692_TEXT) in hd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-74)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("hexagon", d[0x46e90:0x46ec0]), ("wevt", d[0xb96d0:0xb9700]), ("suprise", d[0xb7190:0xb71b8])]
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
    print(f"FUZZ-DONE seed=0x75 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane75)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SubsysDepend no drift; Hexagon next=QSecureProc gap64; WEVT next=SubsystemStarted gap106; "
              f"Suprise@b7198 gap32 next=Surprise yes; 692DSPx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
