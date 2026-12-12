#!/usr/bin/env python3
"""WIFILANE116 harness: Desktop row FULL + qcsubsys7180.sys(2) row + NextOfDesktop row + census (stdlib only).

Basis quoted: scripts/test-wifilane115.py imported (lane115) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfDesktop@0xb7280 (\\VEN_) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB0), 12 cases cycling slices [0xb7258,0xb7268), [0xb9e82,0xb9ea4),
[0xb7268,0xb7298) of base, mut_region kinds i%7, scratch tmp/phase-wifilane116/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane116"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane115 = _load("test_wifilane115", "test-wifilane115.py")
lane10 = lane115.lane10
uruns, mut_region, classifier_sanity = lane115.uruns, lane115.mut_region, lane115.classifier_sanity
FILES, BS = lane115.FILES, lane115.BS
VERDICT = "WIFILANE116-DESKTOP1-SYS7180B-FUZZ12-0VIOL"
DESK116_NEIGH = ((0xb7258,"Mobile"),(0xb7280,BS+"VEN_"))
SYS116_NEIGH = ((0xb9e82,"OriginalFilename"),(0xb9ece,"ProductName"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB0, 12, 2.0, 45.0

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
    # Task1 Mobile recheck
    _i, _p, mc, _n = neigh(U, 0xb7258)
    assert (mc[0],mc[1],mc[2]) == (0xb7258,0xb7264,"Mobile") and len(mc[2]) == 6, "Mobile == lane115 (drift headline)"
    print(f"TASK1 Mobile @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 Desktop row FULL
    di, dp, dc, dn = neigh(U, 0xb7268)
    assert (dc[0],dc[1],dc[2]) == (0xb7268,0xb7276,"Desktop") and len(dc[2]) == 7, "Desktop row text/len7 exact (drift headline)"
    assert (dp, dn) == DESK116_NEIGH, "Desktop prev/next exact (whole-file U-run order)"
    assert dp == (0xb7258,"Mobile"), "Desktop prev==Mobile@0xb7258 yes exact"
    assert len(dn[1]) <= 60, "Desktop next <=60c"
    gap_d = dn[0] - 0xb7268
    assert gap_d == 0x18 == 24, "gap Desktop-next 0x18(24B) exact"
    print(f"TASK2 Desktop {dc[2]!r} len7 prev@{hex(dp[0])} {dp[1]!r} prev==Mobile={'yes' if dp==(0xb7258,'Mobile') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 qcsubsys7180.sys row (2nd occurrence)
    si, sp, sc, sn = neigh(U, 0xb9ea4)
    assert (sc[0],sc[1],sc[2]) == (0xb9ea4,0xb9ec4,"qcsubsys7180.sys") and len(sc[2]) == 16, "qcsubsys7180.sys row text/len16 exact (drift headline)"
    assert (sp, sn) == SYS116_NEIGH, "qcsubsys7180.sys prev/next exact"
    assert sp == (0xb9e82,"OriginalFilename"), "qcsubsys7180.sys prev==OriginalFilename@0xb9e82 yes exact"
    assert len(sn[1]) <= 60, "qcsubsys7180.sys next <=60c"
    gap_s = sn[0] - 0xb9ea4
    assert gap_s == 0x2a == 42, "gap qcsubsys7180.sys-next 0x2a(42B) exact"
    print(f"TASK3 qcsubsys7180.sys {sc[2]!r} len16 prev@{hex(sp[0])} {sp[1]!r} prev==OriginalFilename={'yes' if sp==(0xb9e82,'OriginalFilename') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 Next-of-Desktop row (same row @0xb7280, re-derived via \\VEN_ neighbours)
    vi, vp2, vc2, vn2 = neigh(U, 0xb7280)
    assert vp2 == (0xb7268,"Desktop"), "NextOfDesktop prev==Desktop@0xb7268 plainly actual (same row as Task2 next)"
    assert (vc2[0],vc2[1],vc2[2]) == (0xb7280,0xb728a,BS+"VEN_") and len(vc2[2]) == 5, "NextOfDesktop row @0xb7280 text/len5 exact"
    assert vn2 == (0xb7290,"&DEV_"), "\\VEN_ next==&DEV_ (basis)"
    assert len(vc2[2]) <= 60, "NextOfDesktop text <=60c"
    gap_v = 0xb7280 - 0xb7268
    assert gap_v == 0x18 == 24, "gap NextOfDesktop-Desktop 0x18(24B) exact"
    print(f"TASK4 NextOfDesktop @{hex(vc2[0])} len5 {vc2[2]!r} prev@{hex(vp2[0])} {vp2[1]!r} prev==Desktop={'yes' if vp2==(0xb7268,'Desktop') else 'no'} gap={hex(gap_v)}({gap_v}B)")
    # Task5 Desktop census (containing CS)
    dd = [(s,t) for s,e,t in U if "Desktop" in t]
    assert dd == [(0xb7268,"Desktop")] and len(dd) == 1, "Desktop-containing x1 exact (candidate x1 confirmed)"
    assert (0xb7268,"Desktop") in dd, "@0xb7268 membership yes"
    print(f"TASK5 Desktop-CS x{len(dd)} @b7268-membership={'yes' if (0xb7268,'Desktop') in dd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-115)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("desktop116", d[0xb7258:0xb7268]), ("sys7180b", d[0xb9e82:0xb9ea4]), ("nextdesktop", d[0xb7268:0xb7298])]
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
    print(f"FUZZ-DONE seed=0xB0 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane116)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Mobile no drift; Desktop next=VEN_ gap24; qcsubsys7180.sys next=ProductName gap42; "
              f"NextOfDesktop@b7280 VEN_ gap24 prev=Desktop yes (same row); Desktopx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
