#!/usr/bin/env python3
"""WIFILANE40 harness: pd-audio row + LoadTimer + AmssRestart + adsp-next (stdlib only).

Basis quoted: scripts/test-wifilane39.py imported (lane39) for FILES, ADSP_TEXT/DD_TEXT,
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x40), 12 cases on base slice [0x36a00,0x36f80), mut_region kinds i%7,
scratch tmp/phase-wifilane40/. Checks: readback, classifier sanity, uruns bound n*8<=len,
ramdumps-count bounded, elapsed<=2s, wall<=45s. Baseline ramdumps-containing count 2 asserted
(seed flips 2->3 FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane40"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane39 = _load("test_wifilane39", "test-wifilane39.py")
lane10 = lane39.lane10
uruns, mut_region, classifier_sanity = lane39.uruns, lane39.mut_region, lane39.classifier_sanity
FILES, BS, ADSP_TEXT = lane39.FILES, lane39.BS, lane39.ADSP_TEXT
VERDICT = "WIFILANE40-PDAUDIO-LOADTIMER-FUZZ12-0VIOL"
PDA_NEIGH = ((0x36eb8,"pd_dump_wlan_process.count"),(0x36f28,ADSP_TEXT))
LOAD_NEIGH = ((0x36a28,"SubsytemRestartCrashDetection"),(0x36a80,"ChildRemovalTimeout"))
AMSSRE_NEIGH = ((0x36ae8,"AMSSIgnoreWdogEnabled"),(0x36b40,"IsBugCheckEnabled"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x40, 12, 2.0, 45.0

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
    # Task1 pd-count recheck
    _p, pc, _n = neigh(U, 0x36eb8)
    assert (pc[0],pc[1],pc[2]) == (0x36eb8,0x36eec,"pd_dump_wlan_process.count") and len(pc[2]) == 26, "pd-count == lane39 (drift headline)"
    print(f"TASK1 pd-count @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 pd-audio row
    pp, pc2, pn = neigh(U, 0x36f00)
    assert (pc2[0],pc2[1],pc2[2]) == (0x36f00,0x36f24,"pd_dump*audio*.elf") and len(pc2[2]) == 18, "pd-audio row text/len18 exact (drift headline)"
    assert (pp, pn) == PDA_NEIGH, "pd-audio prev/next exact"
    assert pp == (0x36eb8,"pd_dump_wlan_process.count"), "pd-audio prev==pd-count@0x36eb8 yes exact"
    assert len(pn[1]) <= 60, "pd-audio next <=60c (display head)"
    gap_p = pn[0] - 0x36f00
    assert gap_p == 0x28 == 40, "gap pdaudio-next 0x28(40B) exact"
    print(f"TASK2 pd-audio {pc2[2]!r} len18 prev@{hex(pp[0])} {pp[1]!r} prev==pdcount={'yes' if pp==(0x36eb8,'pd_dump_wlan_process.count') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 LoadTimer row
    lp, lc, ln = neigh(U, 0x36a68)
    assert (lc[0],lc[1],lc[2]) == (0x36a68,0x36a7a,"LoadTimer") and len(lc[2]) == 9, "LoadTimer row text/len9 exact (drift headline)"
    assert (lp, ln) == LOAD_NEIGH, "LoadTimer prev/next exact"
    assert ln == (0x36a80,"ChildRemovalTimeout"), "LoadTimer next==ChildRemoval@0x36a80 yes exact"
    assert len(lp[1]) <= 60, "LoadTimer prev <=60c"
    gap_l = 0x36a80 - 0x36a68
    assert gap_l == 0x18 == 24, "gap ChildRemoval-LoadTimer 0x18(24B) exact"
    print(f"TASK3 LoadTimer @{hex(lc[0])} len9 {lc[2]!r} prev@{hex(lp[0])} {lp[1][:60]!r} next@{hex(ln[0])} {ln[1]!r} "
          f"next==ChildRemoval={'yes' if ln==(0x36a80,'ChildRemovalTimeout') else 'no'} gap={hex(gap_l)}({gap_l}B)")
    # Task4 AmssRestartEnabled row
    ap, ac, an = neigh(U, 0x36b18)
    assert (ac[0],ac[1],ac[2]) == (0x36b18,0x36b3c,"AmssRestartEnabled") and len(ac[2]) == 18, "AmssRestart row text/len18 exact (drift headline)"
    assert (ap, an) == AMSSRE_NEIGH, "AmssRestart prev/next exact"
    assert ap == (0x36ae8,"AMSSIgnoreWdogEnabled"), "AmssRestart prev==AMSSIgnore@0x36ae8 yes exact"
    assert len(an[1]) <= 60, "AmssRestart next <=60c"
    gap_a = an[0] - 0x36b18
    assert gap_a == 0x28 == 40, "gap AmssRestart-next 0x28(40B) exact"
    print(f"TASK4 AmssRestart {ac[2]!r} len18 prev@{hex(ap[0])} {ap[1]!r} prev==AMSSIgn={'yes' if ap==(0x36ae8,'AMSSIgnoreWdogEnabled') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task5 adsp-next
    _ap2, _ac2, an2 = neigh(U, 0x36f28)
    assert an2 == (0x36f90,"pd_dump_audio_process.count"), "adsp-next exact (U-run order)"
    assert len(an2[1]) <= 60, "adsp-next <=60c"
    gap_ad = an2[0] - 0x36f28
    assert gap_ad == 0x68 == 104, "gap adsp-next 0x68(104B) exact"
    print(f"TASK5 adsp-next @{hex(an2[0])} {an2[1][:60]!r} gap={hex(gap_ad)}({gap_ad}B) from 0x36f28")
    # baseline ramdumps count
    ram = [(s,t) for s,e,t in U if "ramdumps" in t]
    assert len(ram) == expect_rams, f"ramdumps count x{expect_rams} (seed mutates this)"
    assert len(ram) == 2, "ramdumps-containing x2 exact (lane38/39)"
    print(f"  RAMDUMPS-BASELINE x{len(ram)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    orig = datas["base"][0x36a00:0x36f80]
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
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
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} ramdumps={nr} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x40 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane40)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pdcount no drift; pdaudio next=adsp gap40; LoadTimer gap24 prev=SubsytemCrash; "
              f"AmssRestart next=IsBugCheck gap40; adsp-next=pd_audio_count gap104; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
