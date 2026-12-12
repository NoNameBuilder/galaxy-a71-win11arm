#!/usr/bin/env python3
"""WIFILANE118 harness: &DEV_ row FULL + QualcommSnapdragon row + NextOfDEV row + DEV census (stdlib only).

Basis quoted: scripts/test-wifilane117.py imported (lane117) for FILES, VEN_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfDEV@0xb72a0 (&SUBSYS_) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB2), 12 cases cycling slices [0xb7280,0xb7290), [0xb9ece,0xb9ee8),
[0xb7290,0xb72c0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane118/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane118"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane117 = _load("test_wifilane117", "test-wifilane117.py")
lane10 = lane117.lane10
uruns, mut_region, classifier_sanity = lane117.uruns, lane117.mut_region, lane117.classifier_sanity
FILES, BS, VEN_TEXT = lane117.FILES, lane117.BS, lane117.VEN_TEXT
VERDICT = "WIFILANE118-DEV1-SNAPDRAGON118-FUZZ12-0VIOL"
DEV118_NEIGH = ((0xb7280,VEN_TEXT),(0xb72a0,"&SUBSYS_"))
SNAP118_NEIGH = ((0xb9ece,"ProductName"),(0xb9f16,"ProductVersion"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB2, 12, 2.0, 45.0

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
    # Task1 \\VEN_ recheck
    _i, _p, vc, _n = neigh(U, 0xb7280)
    assert (vc[0],vc[1],vc[2]) == (0xb7280,0xb728a,VEN_TEXT) and len(vc[2]) == 5, "VEN_ == lane117 (drift headline)"
    print(f"TASK1 VEN_ @{hex(vc[0])} len{len(vc[2])} MATCH")
    # Task2 &DEV_ row FULL
    di, dp, dc, dn = neigh(U, 0xb7290)
    assert (dc[0],dc[1],dc[2]) == (0xb7290,0xb729a,"&DEV_") and len(dc[2]) == 5, "&DEV_ row text/len5 exact (drift headline)"
    assert (dp, dn) == DEV118_NEIGH, "&DEV_ prev/next exact (whole-file U-run order)"
    assert dp == (0xb7280,VEN_TEXT), "&DEV_ prev==VEN_@0xb7280 yes exact"
    assert len(dn[1]) <= 60, "&DEV_ next <=60c"
    gap_d = dn[0] - 0xb7290
    assert gap_d == 0x10 == 16, "gap &DEV_-next 0x10(16B) exact"
    print(f"TASK2 &DEV_ {dc[2]!r} len5 prev@{hex(dp[0])} {dp[1]!r} prev==VEN_={'yes' if dp==(0xb7280,VEN_TEXT) else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 Qualcomm Snapdragon row
    si, sp, sc, sn = neigh(U, 0xb9ee8)
    assert (sc[0],sc[1],sc[2]) == (0xb9ee8,0xb9f0e,"Qualcomm Snapdragon") and len(sc[2]) == 19, "Snapdragon row text/len19 exact (drift headline)"
    assert (sp, sn) == SNAP118_NEIGH, "Snapdragon prev/next exact"
    assert sp == (0xb9ece,"ProductName"), "Snapdragon prev==ProductName@0xb9ece yes exact"
    assert len(sn[1]) <= 60, "Snapdragon next <=60c"
    gap_s = sn[0] - 0xb9ee8
    assert gap_s == 0x2e == 46, "gap Snapdragon-next 0x2e(46B) exact"
    print(f"TASK3 Snapdragon {sc[2]!r} len19 prev@{hex(sp[0])} {sp[1]!r} prev==ProductName={'yes' if sp==(0xb9ece,'ProductName') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 Next-of-&DEV_ row (same row @0xb72a0, re-derived via &SUBSYS_ neighbours)
    ui, up2, uc2, un2 = neigh(U, 0xb72a0)
    assert up2 == (0xb7290,"&DEV_"), "NextOfDEV prev==&DEV_@0xb7290 plainly actual (same row as Task2 next)"
    assert (uc2[0],uc2[1],uc2[2]) == (0xb72a0,0xb72b0,"&SUBSYS_") and len(uc2[2]) == 8, "NextOfDEV row @0xb72a0 text/len8 exact"
    assert un2 == (0xb72b8,"&REV_"), "&SUBSYS_ next==&REV_ (basis)"
    assert len(uc2[2]) <= 60, "NextOfDEV text <=60c"
    gap_u = 0xb72a0 - 0xb7290
    assert gap_u == 0x10 == 16, "gap NextOfDEV-&DEV_ 0x10(16B) exact"
    print(f"TASK4 NextOfDEV @{hex(uc2[0])} len8 {uc2[2]!r} prev@{hex(up2[0])} {up2[1]!r} prev==&DEV_={'yes' if up2==(0xb7290,'&DEV_') else 'no'} gap={hex(gap_u)}({gap_u}B)")
    # Task5 &DEV_ census (containing CS)
    dd = [(s,t) for s,e,t in U if "&DEV_" in t]
    assert dd == [(0xb7290,"&DEV_")] and len(dd) == 1, "&DEV_-containing x1 exact plainly actual"
    assert (0xb7290,"&DEV_") in dd, "@0xb7290 membership yes"
    print(f"TASK5 &DEV_-CS x{len(dd)} @b7290-membership={'yes' if (0xb7290,'&DEV_') in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-117)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("dev118", d[0xb7280:0xb7290]), ("snap118", d[0xb9ece:0xb9ee8]), ("nextdev", d[0xb7290:0xb72c0])]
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
    print(f"FUZZ-DONE seed=0xB2 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane118)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; VEN_ no drift; &DEV_ next=&SUBSYS_ gap16; Snapdragon next=ProductVersion gap46; "
              f"NextOfDEV@b72a0 &SUBSYS_ gap16 prev=&DEV_ yes (same row); &DEV_x1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
