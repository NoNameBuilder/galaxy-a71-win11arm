#!/usr/bin/env python3
"""WIFILANE37 harness: pd_dump_wlan row + DIAG row + AMSS@0x36ac8 + AMSS-cont x9 (stdlib only).

Basis quoted: scripts/test-wifilane36.py imported (lane36) for FILES, AMSS_CONT (x9 tokens),
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x37), 12 cases cycling slices [0x36a00,0x36f00) and [0x46900,0x46b00)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane37/. Checks: readback, classifier
sanity, uruns bound n*8<=len, Children-count bounded, elapsed<=2s, wall<=45s. Baseline
Children-containing count 1 asserted (seed flips 1->2 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane37"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane36 = _load("test_wifilane36", "test-wifilane36.py")
lane10 = lane36.lane10
uruns, mut_region, classifier_sanity = lane36.uruns, lane36.mut_region, lane36.classifier_sanity
FILES, BS, AMSS_CONT = lane36.FILES, lane36.BS, lane36.AMSS_CONT
VERDICT = "WIFILANE37-PDWLAN-DIAG-AMSS9-FUZZ12-0VIOL"
PD_NEIGH = ((0x36d40,"NumChildren"),(0x36e50,BS+"DriverData"+BS+"QUALCOMM"+BS+"TFTP"+BS+"rfs"+BS+"msm"+BS+"mpss"+BS+"ramdumps"+BS))
DIAG_NEIGH = ((0x46988,"AMSS_MPTM"),(0x46c30,"Qualcomm(R) Aqstic(TM)"))
AMSS36_NEIGH = ((0x36aa8,"ModemLoadDelay"),(0x36ad8,"SHUT"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x37, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_children=1):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 NumChildren recheck
    _p, nc, _n = neigh(U, 0x36d40)
    assert (nc[0],nc[1],nc[2]) == (0x36d40,0x36d56,"NumChildren") and len(nc[2]) == 11, "NumChildren == lane36 (drift headline)"
    print(f"TASK1 NumChildren @{hex(nc[0])} len{len(nc[2])} MATCH")
    # Task2 pd_dump_wlan row
    pp, pc, pn = neigh(U, 0x36e18)
    assert (pc[0],pc[1],pc[2]) == (0x36e18,0x36e4c,"pd_dump_wlan_process.*.elf") and len(pc[2]) == 26, "pd_dump_wlan row text/len26 exact (drift headline)"
    assert (pp, pn) == PD_NEIGH, "pd_dump_wlan prev/next exact"
    assert pp == (0x36d40,"NumChildren"), "pd prev==NumChildren@0x36d40 yes exact"
    assert len(pn[1]) <= 60, "pd next <=60c"
    gap_p = pn[0] - 0x36e18
    assert gap_p == 0x38 == 56, "gap pd-next 0x38(56B) exact"
    print(f"TASK2 pd_dump_wlan {pc[2]!r} len26 prev@{hex(pp[0])} {pp[1]!r} prev==NumChildren={'yes' if pp==(0x36d40,'NumChildren') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 DIAG row
    dp, dc, dn = neigh(U, 0x46aa0)
    assert (dc[0],dc[1],dc[2]) == (0x46aa0,0x46aa8,"DIAG") and len(dc[2]) == 4, "DIAG row text/len4 exact (drift headline)"
    assert (dp, dn) == DIAG_NEIGH, "DIAG prev/next exact (U-run order)"
    assert dp == (0x46988,"AMSS_MPTM"), "DIAG prev==AMSS_MPTM@0x46988 yes exact"
    assert len(dn[1]) <= 60, "DIAG next <=60c"
    gap_d = dn[0] - 0x46aa0
    assert gap_d == 0x190 == 400, "gap DIAG-next 0x190(400B) exact"
    print(f"TASK3 DIAG {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==MPTM={'yes' if dp==(0x46988,'AMSS_MPTM') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 AMSS@0x36ac8 neighbors
    ap, ac, an = neigh(U, 0x36ac8)
    assert (ac[0],ac[1],ac[2]) == (0x36ac8,0x36ad0,"AMSS") and len(ac[2]) == 4, "AMSS@36ac8 row text/len4 exact (drift headline)"
    assert (ap, an) == AMSS36_NEIGH, "AMSS@36ac8 prev/next exact"
    assert len(ap[1]) <= 60 and len(an[1]) <= 60, "AMSS36 neighbors <=60c"
    gap_a = an[0] - 0x36ac8
    assert gap_a == 0x10 == 16, "gap AMSS36-next 0x10(16B) exact"
    print(f"TASK4 AMSS36 {ac[2]!r} len4 prev@{hex(ap[0])} {ap[1][:60]!r} next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task5 AMSS-containing x9 offsets
    ac9 = [(s,t) for s,e,t in U if "AMSS" in t]
    assert ac9 == AMSS_CONT and len(ac9) == 9, "AMSS-containing x9 == lane36 tokens exact"
    offs = [s for s,t in ac9]
    assert offs == sorted(offs), "offsets ascending exact"
    fourth = ac9[3]
    assert fourth == (0x46988,"AMSS_MPTM"), "4th offset in file-order = 0x46988 AMSS_MPTM exact"
    exact_pos = [i+1 for i,(s,t) in enumerate(ac9) if t == "AMSS"]
    assert exact_pos == [1,3,7], "exact-AMSS positions in x9 list = 1,3,7 exact"
    print(f"TASK5 AMSS-cont x9 offsets={[hex(s) for s in offs]} 4th@{hex(fourth[0])} {fourth[1]!r} exact-pos={exact_pos}")
    # baseline Children count
    ch = [(s,t) for s,e,t in U if "Children" in t]
    assert len(ch) == expect_children, f"Children-containing x{expect_children} (seed mutates this)"
    assert ch == [(0x36d40,"NumChildren")], "Children-containing x1 exact (lane36)"
    print(f"  CHILDREN-BASELINE x{len(ch)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("main", d[0x36a00:0x36f00]), ("diag", d[0x46900:0x46b00])]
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
            nch = sum(1 for _s,_e,_enc,t in U if "Children" in t)
            assert 0 <= nch <= len(U), "Children slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} children={nch} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x37 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated Children count 1->2\n")
            check_census(expect_children=2)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane37)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; NumChild no drift; pd next=rfs-ramdumps gap56; DIAG next=QualcommAqstic gap400; "
              f"AMSS36 next=SHUT gap16; AMSS9 4th@46988 exactpos137; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
