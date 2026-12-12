#!/usr/bin/env python3
"""WIFILANE89 harness: FakeCrash row + Data2 row + LoadTimer row + FakeCrash census (stdlib only).

Basis quoted: scripts/test-wifilane88.py imported (lane88) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis). No audit doc.
Binaries read-only.

Task6 fuzz: Random(0x89), 12 cases cycling slices [0xb6db8,0xb6de8), [0xb999b,0xb99cb),
[0xb6ea0,0xb6ed0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane89/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane89"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane88 = _load("test_wifilane88", "test-wifilane88.py")
lane10 = lane88.lane10
uruns, mut_region, classifier_sanity = lane88.uruns, lane88.mut_region, lane88.classifier_sanity
FILES, BS = lane88.FILES, lane88.BS
VERDICT = "WIFILANE89-FAKECRASH1-DATA2B-FUZZ12-0VIOL"
QCADSP_TEXT = BS + "SystemRoot" + BS + "system32" + BS + "qcadsp.mbn"
FAKE_NEIGH = ((0xb6db8,"AdspLicensePath"),(0xb6df8,"ChildRemovalTimeout"))
DATA89_NEIGH = ((0xb999b,"EventData"),(0xb99ce,"Name"))
LOAD89_NEIGH = ((0xb6e78,QCADSP_TEXT),(0xb6ed0,"IsBugCheckEnabled"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x89, 12, 2.0, 45.0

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
    # Task1 AdspLicense recheck
    _i, _p, ac, _n = neigh(U, 0xb6db8)
    assert (ac[0],ac[1],ac[2]) == (0xb6db8,0xb6dd6,"AdspLicensePath") and len(ac[2]) == 15, "AdspLicense == lane88 (drift headline)"
    print(f"TASK1 AdspLicense @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 FakeCrashTimer row
    fi, fp, fc, fn = neigh(U, 0xb6dd8)
    assert (fc[0],fc[1],fc[2]) == (0xb6dd8,0xb6df4,"FakeCrashTimer") and len(fc[2]) == 14, "FakeCrash row text/len14 exact (drift headline)"
    assert (fp, fn) == FAKE_NEIGH, "FakeCrash prev/next exact (whole-file U-run order)"
    assert fp == (0xb6db8,"AdspLicensePath"), "FakeCrash prev==AdspLicense@0xb6db8 yes exact"
    assert len(fn[1]) <= 60, "FakeCrash next <=60c"
    gap_f = fn[0] - 0xb6dd8
    assert gap_f == 0x20 == 32, "gap FakeCrash-next 0x20(32B) exact"
    print(f"TASK2 FakeCrash {fc[2]!r} len14 prev@{hex(fp[0])} {fp[1]!r} prev==AdspLic={'yes' if fp==(0xb6db8,'AdspLicensePath') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task3 Data2 row
    di, dp, dc, dn = neigh(U, 0xb99bb)
    assert (dc[0],dc[1],dc[2]) == (0xb99bb,0xb99c3,"Data") and len(dc[2]) == 4, "Data2 row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA89_NEIGH, "Data2 prev/next exact"
    assert dp == (0xb999b,"EventData"), "Data2 prev==EventData2@0xb999b yes exact"
    assert len(dn[1]) <= 60, "Data2 next <=60c"
    gap_d = dn[0] - 0xb99bb
    assert gap_d == 0x13 == 19, "gap Data2-next 0x13(19B) exact"
    print(f"TASK3 Data2 {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==EventData2={'yes' if dp==(0xb999b,'EventData') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 LoadTimer row
    li, lp, lc, ln = neigh(U, 0xb6eb8)
    assert (lc[0],lc[1],lc[2]) == (0xb6eb8,0xb6eca,"LoadTimer") and len(lc[2]) == 9, "LoadTimer row @0xb6eb8 text/len9 exact"
    assert (lp, ln) == LOAD89_NEIGH, "LoadTimer prev/next exact"
    assert ln == (0xb6ed0,"IsBugCheckEnabled"), "LoadTimer next==IsBugCheckEnabled@0xb6ed0 yes exact"
    assert len(lp[1]) <= 60, "LoadTimer prev <=60c"
    gap_l = 0xb6ed0 - 0xb6eb8
    assert gap_l == 0x18 == 24, "gap IsBug-LT 0x18(24B) exact"
    print(f"TASK4 LoadTimer @{hex(lc[0])} len9 {lc[2]!r} prev@{hex(lp[0])} {lp[1][:60]!r} "
          f"next@{hex(ln[0])} {ln[1]!r} next==IsBug={'yes' if ln==(0xb6ed0,'IsBugCheckEnabled') else 'no'} gap={hex(gap_l)}({gap_l}B)")
    # Task5 FakeCrashTimer census
    fk = [(s,t) for s,e,t in U if "FakeCrashTimer" in t]
    assert fk == [(0xb6dd8,"FakeCrashTimer")] and len(fk) == 1, "FakeCrash-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6dd8,"FakeCrashTimer") in fk, "@0xb6dd8 membership yes"
    print(f"TASK5 FakeCrash-CS x{len(fk)} @b6dd8-membership={'yes' if (0xb6dd8,'FakeCrashTimer') in fk else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-88)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("fakecrash", d[0xb6db8:0xb6de8]), ("data2b", d[0xb999b:0xb99cb]), ("loadtimer", d[0xb6ea0:0xb6ed0])]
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
    print(f"FUZZ-DONE seed=0x89 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane89)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; AdspLicense no drift; FakeCrash next=ChildRemovalTimeout gap32; Data2 next=Name gap19; "
              f"LoadTimer@b6eb8 gap24 next=IsBug yes; FakeCrashx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
