#!/usr/bin/env python3
"""WIFILANE117 harness: \\VEN_ row FULL + ProductName row + NextOfVEN row + VEN census (stdlib only).

Basis quoted: scripts/test-wifilane116.py imported (lane116) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfVEN@0xb7290 (&DEV_) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB1), 12 cases cycling slices [0xb7268,0xb7280), [0xb9ea4,0xb9ece),
[0xb7280,0xb72b0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane117/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane117"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane116 = _load("test_wifilane116", "test-wifilane116.py")
lane10 = lane116.lane10
uruns, mut_region, classifier_sanity = lane116.uruns, lane116.mut_region, lane116.classifier_sanity
FILES, BS = lane116.FILES, lane116.BS
VEN_TEXT = BS+"VEN_"
VERDICT = "WIFILANE117-VEN1-PRODNAME117-FUZZ12-0VIOL"
VEN117_NEIGH = ((0xb7268,"Desktop"),(0xb7290,"&DEV_"))
PN117_NEIGH = ((0xb9ea4,"qcsubsys7180.sys"),(0xb9ee8,"Qualcomm Snapdragon"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB1, 12, 2.0, 45.0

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
    # Task1 Desktop recheck
    _i, _p, dc, _n = neigh(U, 0xb7268)
    assert (dc[0],dc[1],dc[2]) == (0xb7268,0xb7276,"Desktop") and len(dc[2]) == 7, "Desktop == lane116 (drift headline)"
    print(f"TASK1 Desktop @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 \\VEN_ row FULL
    vi, vp, vc, vn = neigh(U, 0xb7280)
    assert (vc[0],vc[1],vc[2]) == (0xb7280,0xb728a,VEN_TEXT) and len(vc[2]) == 5, "VEN_ row text/len5 exact (drift headline)"
    assert (vp, vn) == VEN117_NEIGH, "VEN_ prev/next exact (whole-file U-run order)"
    assert vp == (0xb7268,"Desktop"), "VEN_ prev==Desktop@0xb7268 yes exact"
    assert len(vn[1]) <= 60, "VEN_ next <=60c"
    gap_v = vn[0] - 0xb7280
    assert gap_v == 0x10 == 16, "gap VEN_-next 0x10(16B) exact"
    print(f"TASK2 VEN_ {vc[2]!r} len5 prev@{hex(vp[0])} {vp[1]!r} prev==Desktop={'yes' if vp==(0xb7268,'Desktop') else 'no'} "
          f"next@{hex(vn[0])} {vn[1][:60]!r} gap={hex(gap_v)}({gap_v}B)")
    # Task3 ProductName row
    pi, pp, pc, pn = neigh(U, 0xb9ece)
    assert (pc[0],pc[1],pc[2]) == (0xb9ece,0xb9ee4,"ProductName") and len(pc[2]) == 11, "ProductName row text/len11 exact (drift headline)"
    assert (pp, pn) == PN117_NEIGH, "ProductName prev/next exact"
    assert pp == (0xb9ea4,"qcsubsys7180.sys"), "ProductName prev==qcsubsys7180.sys@0xb9ea4 yes exact"
    assert len(pn[1]) <= 60, "ProductName next <=60c"
    gap_p = pn[0] - 0xb9ece
    assert gap_p == 0x1a == 26, "gap ProductName-next 0x1a(26B) exact"
    print(f"TASK3 ProductName {pc[2]!r} len11 prev@{hex(pp[0])} {pp[1]!r} prev==qcsubsys7180.sys={'yes' if pp==(0xb9ea4,'qcsubsys7180.sys') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task4 Next-of-\\VEN_ row (same row @0xb7290, re-derived via &DEV_ neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb7290)
    assert dp2 == (0xb7280,VEN_TEXT), "NextOfVEN prev==VEN_@0xb7280 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb7290,0xb729a,"&DEV_") and len(dc2[2]) == 5, "NextOfVEN row @0xb7290 text/len5 exact"
    assert dn2 == (0xb72a0,"&SUBSYS_"), "&DEV_ next==&SUBSYS_ (basis)"
    assert len(dc2[2]) <= 60, "NextOfVEN text <=60c"
    gap_d = 0xb7290 - 0xb7280
    assert gap_d == 0x10 == 16, "gap NextOfVEN-VEN_ 0x10(16B) exact"
    print(f"TASK4 NextOfVEN @{hex(dc2[0])} len5 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==VEN_={'yes' if dp2==(0xb7280,VEN_TEXT) else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 \\VEN_ census (containing CS)
    vv = [(s,t) for s,e,t in U if VEN_TEXT in t]
    assert vv == [(0xb7280,VEN_TEXT)] and len(vv) == 1, "VEN_-containing x1 exact plainly actual"
    assert (0xb7280,VEN_TEXT) in vv, "@0xb7280 membership yes"
    print(f"TASK5 VEN_-CS x{len(vv)} @b7280-membership={'yes' if (0xb7280,VEN_TEXT) in vv else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-116)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("ven117", d[0xb7268:0xb7280]), ("prodname117", d[0xb9ea4:0xb9ece]), ("nextven", d[0xb7280:0xb72b0])]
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
    print(f"FUZZ-DONE seed=0xB1 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane117)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Desktop no drift; VEN_ next=&DEV_ gap16; ProductName next=QualcommSnapdragon gap26; "
              f"NextOfVEN@b7290 &DEV_ gap16 prev=VEN_ yes (same row); VEN_x1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
