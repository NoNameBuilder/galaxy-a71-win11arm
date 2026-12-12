#!/usr/bin/env python3
"""WIFILANE39 harness: pd-count row + adsp ramdumps row + ChildRemoval/AMSSIgnore (stdlib only).

Basis quoted: scripts/test-wifilane38.py imported (lane38) for FILES, DD_TEXT/ADSP_TEXT tokens,
ramdumps x2 census, uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity,
BS. Method stated: neighbors = adjacent uruns file-order. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x39), 12 cases cycling slices [0x36a00,0x36f00) and adsp slice
[0x36f28-64,0x36f28+128) of base, mut_region kinds i%7, scratch tmp/phase-wifilane39/. Checks:
readback, classifier sanity, uruns bound n*8<=len, ramdumps-count bounded, elapsed<=2s,
wall<=45s. Baseline ramdumps-containing count 2 asserted (seed flips 2->3 FAIL rc1).
Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane39"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane38 = _load("test_wifilane38", "test-wifilane38.py")
lane10 = lane38.lane10
uruns, mut_region, classifier_sanity = lane38.uruns, lane38.mut_region, lane38.classifier_sanity
FILES, BS, DD_TEXT, ADSP_TEXT = lane38.FILES, lane38.BS, lane38.DD_TEXT, lane38.ADSP_TEXT
VERDICT = "WIFILANE39-PDCOUNT-ADSPRAM-FUZZ12-0VIOL"
PDCOUNT_NEIGH = ((0x36e50,DD_TEXT),(0x36f00,"pd_dump*audio*.elf"))
ADSP_NEIGH = ((0x36f00,"pd_dump*audio*.elf"),(0x36f90,"pd_dump_audio_process.count"))
CHILD_NEIGH = ((0x36a68,"LoadTimer"),(0x36aa8,"ModemLoadDelay"))
AMSSIGN_NEIGH = ((0x36ad8,"SHUT"),(0x36b18,"AmssRestartEnabled"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x39, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_rams=2):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 DriverData recheck
    _p, dc, _n = neigh(U, 0x36e50)
    assert (dc[0],dc[1],dc[2]) == (0x36e50,0x36eb0,DD_TEXT) and len(dc[2]) == 48, "DriverData == lane38 (drift headline)"
    print(f"TASK1 DriverData @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 pd-count row
    pp, pc, pn = neigh(U, 0x36eb8)
    assert (pc[0],pc[1],pc[2]) == (0x36eb8,0x36eec,"pd_dump_wlan_process.count") and len(pc[2]) == 26, "pd-count row text/len26 exact (drift headline)"
    assert (pp, pn) == PDCOUNT_NEIGH, "pd-count prev/next exact"
    assert pp == (0x36e50,DD_TEXT), "pd-count prev==DriverData@0x36e50 yes exact"
    assert len(pn[1]) <= 60, "pd-count next <=60c"
    gap_p = pn[0] - 0x36eb8
    assert gap_p == 0x48 == 72, "gap pdcount-next 0x48(72B) exact"
    print(f"TASK2 pd-count {pc[2]!r} len26 prev@{hex(pp[0])} prev==DD={'yes' if pp==(0x36e50,DD_TEXT) else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 adsp ramdumps row (2nd ramdumps)
    ram = [(s,t) for s,e,t in U if "ramdumps" in t]
    assert len(ram) == expect_rams, f"ramdumps count x{expect_rams} (seed mutates this)"
    assert ram == [(0x36e50,DD_TEXT),(0x36f28,ADSP_TEXT)], "ramdumps x2 == lane38 exact"
    ap, ac, an = neigh(U, 0x36f28)
    assert (ac[0],ac[1],ac[2]) == (0x36f28,0x36f88,ADSP_TEXT) and len(ac[2]) == 48, "adsp row @0x36f28 text/len48 exact"
    assert ac[2].count("adsp") == 1, "'adsp' substring count in text x1 exact plainly"
    assert (ap, an) == ADSP_NEIGH, "adsp prev/next exact"
    assert len(ap[1]) <= 60 and len(an[1]) <= 60, "adsp neighbors <=60c"
    print(f"TASK3 adsp-ramdumps @{hex(ac[0])} len48 {ac[2][:80]!r} adsp-count={ac[2].count('adsp')} "
          f"prev@{hex(ap[0])} {ap[1][:60]!r} next@{hex(an[0])} {an[1][:60]!r}")
    # Task4 ChildRemovalTimeout
    cp, cc, cn = neigh(U, 0x36a80)
    assert (cc[0],cc[1],cc[2]) == (0x36a80,0x36aa6,"ChildRemovalTimeout") and len(cc[2]) == 19, "ChildRemovalTimeout row text/len19 exact (drift headline)"
    assert (cp, cn) == CHILD_NEIGH, "ChildRemoval prev/next exact"
    assert cn == (0x36aa8,"ModemLoadDelay"), "ChildRemoval next==ModemLoadDelay@0x36aa8 yes exact"
    assert len(cp[1]) <= 60, "ChildRemoval prev <=60c"
    print(f"TASK4 ChildRemovalTimeout @{hex(cc[0])} len{len(cc[2])} {cc[2]!r} prev@{hex(cp[0])} {cp[1][:60]!r} "
          f"next@{hex(cn[0])} {cn[1]!r} next==Modem={'yes' if cn==(0x36aa8,'ModemLoadDelay') else 'no'}")
    # Task5 AMSSIgnoreWdogEnabled
    wp, wc, wn = neigh(U, 0x36ae8)
    assert (wc[0],wc[1],wc[2]) == (0x36ae8,0x36b12,"AMSSIgnoreWdogEnabled") and len(wc[2]) == 21, "AMSSIgnore row text/len21 exact (drift headline)"
    assert (wp, wn) == AMSSIGN_NEIGH, "AMSSIgnore prev/next exact"
    assert wp == (0x36ad8,"SHUT"), "AMSSIgnore prev==SHUT@0x36ad8 yes exact"
    assert len(wn[1]) <= 60, "AMSSIgnore next <=60c"
    gap_w = wn[0] - 0x36ae8
    assert gap_w == 0x30 == 48, "gap AMSSIgnore-next 0x30(48B) exact"
    print(f"TASK5 AMSSIgnore {wc[2]!r} len21 prev@{hex(wp[0])} {wp[1]!r} prev==SHUT={'yes' if wp==(0x36ad8,'SHUT') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("main", d[0x36a00:0x36f00]), ("adsp", d[0x36f28-64:0x36f28+128])]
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
            nr = sum(1 for _s,_e,_enc,t in U if "ramdumps" in t)
            assert 0 <= nr <= len(U), "ramdumps slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} ramdumps={nr} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x39 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated ramdumps count 2->3\n")
            check_census(expect_rams=3)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane39)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DD no drift; pdcount next=pd_audio_elf gap72; adsp@36f28 adspx1; "
              f"Child next=Modem yes; AMSSIgn next=AmssRestart gap48; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
