#!/usr/bin/env python3
"""WIFILANE82 harness: MANU row + System2 row + AMSSStats row + MANU census (stdlib only).

Basis quoted: scripts/test-wifilane81.py imported (lane81) for FILES, DOSAMSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x82), 12 cases cycling slices [0xb6c10,0xb6c40), [0xb9880,0xb98a0),
[0xb6ff0,0xb7018) of base, mut_region kinds i%7, scratch tmp/phase-wifilane82/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane82"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane81 = _load("test_wifilane81", "test-wifilane81.py")
lane10 = lane81.lane10
uruns, mut_region, classifier_sanity = lane81.uruns, lane81.mut_region, lane81.classifier_sanity
FILES, BS, DOSAMSS_TEXT = lane81.FILES, lane81.BS, lane81.DOSAMSS_TEXT
VERDICT = "WIFILANE82-MANU1-SYSTEM2-FUZZ12-0VIOL"
DEVADSP_TEXT = BS + "Device" + BS + "SUBSYS_ADSP"
DEVAMSS_TEXT = BS + "Device" + BS + "AMSSStats"
MANU_NEIGH = ((0xb6c20,"ADSP"),(0xb6cc0,DEVADSP_TEXT))
SYS2_NEIGH = ((0xb97f4,"System"),(0xb98ef,"EventData"))
AMSSSTATS_NEIGH = ((0xb6fc0,DEVAMSS_TEXT),(0xb7018,"AMSS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x82, 12, 2.0, 45.0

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
    # Task1 ADSP recheck
    _i, _p, ac, _n = neigh(U, 0xb6c20)
    assert (ac[0],ac[1],ac[2]) == (0xb6c20,0xb6c28,"ADSP") and len(ac[2]) == 4, "ADSP == lane81 (drift headline)"
    print(f"TASK1 ADSP @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 MANU row
    mi, mp, mc, mn = neigh(U, 0xb6c30)
    assert (mc[0],mc[1],mc[2]) == (0xb6c30,0xb6c38,"MANU") and len(mc[2]) == 4, "MANU row text/len4 exact (drift headline)"
    assert (mp, mn) == MANU_NEIGH, "MANU prev/next exact (whole-file U-run order)"
    assert mp == (0xb6c20,"ADSP"), "MANU prev==ADSP@0xb6c20 yes exact"
    assert len(mn[1]) <= 60, "MANU next <=60c"
    gap_m = mn[0] - 0xb6c30
    assert gap_m == 0x90 == 144, "gap MANU-next 0x90(144B) exact"
    print(f"TASK2 MANU {mc[2]!r} len4 prev@{hex(mp[0])} {mp[1]!r} prev==ADSP={'yes' if mp==(0xb6c20,'ADSP') else 'no'} "
          f"next@{hex(mn[0])} {mn[1][:60]!r} gap={hex(gap_m)}({gap_m}B)")
    # Task3 System2 row
    si, sp, sc, sn = neigh(U, 0xb989c)
    assert (sc[0],sc[1],sc[2]) == (0xb989c,0xb98a8,"System") and len(sc[2]) == 6, "System2 row text/len6 exact (drift headline)"
    assert (sp, sn) == SYS2_NEIGH, "System2 prev/next exact"
    assert sp == (0xb97f4,"System"), "System2 prev==System@0xb97f4 yes exact"
    assert len(sn[1]) <= 60, "System2 next <=60c"
    gap_s = sn[0] - 0xb989c
    assert gap_s == 0x53 == 83, "gap System2-next 0x53(83B) exact"
    print(f"TASK3 System2 {sc[2]!r} len6 prev@{hex(sp[0])} {sp[1]!r} prev==System={'yes' if sp==(0xb97f4,'System') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 AMSSStats row
    ai, ap, ac2, an = neigh(U, 0xb6fe8)
    assert (ac2[0],ac2[1],ac2[2]) == (0xb6fe8,0xb7012,DOSAMSS_TEXT) and len(ac2[2]) == 21, "AMSSStats row @0xb6fe8 text/len21 exact"
    assert (ap, an) == AMSSSTATS_NEIGH, "AMSSStats prev/next exact"
    assert an == (0xb7018,"AMSS"), "AMSSStats next==AMSS@0xb7018 yes exact"
    assert len(ap[1]) <= 60, "AMSSStats prev <=60c"
    gap_a = 0xb7018 - 0xb6fe8
    assert gap_a == 0x30 == 48, "gap AMSS-AMSSStats 0x30(48B) exact"
    print(f"TASK4 AMSSStats @{hex(ac2[0])} len21 {ac2[2]!r} prev@{hex(ap[0])} {ap[1][:60]!r} "
          f"next@{hex(an[0])} {an[1]!r} next==AMSS={'yes' if an==(0xb7018,'AMSS') else 'no'} gap={hex(gap_a)}({gap_a}B)")
    # Task5 MANU census
    mn_ = [(s,t) for s,e,t in U if "MANU" in t]
    assert mn_ == [(0xb6c30,"MANU")] and len(mn_) == 1, "MANU-containing x1 exact plainly actual"
    assert (0xb6c30,"MANU") in mn_, "@0xb6c30 membership yes"
    print(f"TASK5 MANU-CS x{len(mn_)} @b6c30-membership={'yes' if (0xb6c30,'MANU') in mn_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-81)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("manu", d[0xb6c10:0xb6c40]), ("system2", d[0xb9880:0xb98a0]), ("amssstats", d[0xb6ff0:0xb7018])]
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
    print(f"FUZZ-DONE seed=0x82 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane82)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ADSP no drift; MANU next=SUBSYS_ADSP gap144; System2 next=EventData gap83; "
              f"AMSSStats@b6fe8 gap48 next=AMSS yes; MANUx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
