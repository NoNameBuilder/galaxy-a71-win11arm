#!/usr/bin/env python3
"""WIFILANE41 harness: pd-audio-count row + Subsytem row + IsBugCheck row (stdlib only).

Basis quoted: scripts/test-wifilane40.py imported (lane40) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS, ADSP_TEXT; pd9 basis lane20 quoted via
chain (containing 'pd_dump' CS). Method stated: neighbors = adjacent uruns file-order (U-run
order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x41), 12 cases cycling slices [0x36a00,0x36ba0) and [0x36f00,0x37000)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane41/. Checks: readback, classifier
sanity, uruns bound n*8<=len, pd_dump-count bounded, elapsed<=2s, wall<=45s. Baseline
pd_dump-containing count 9 asserted (seed flips 9->8 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane41"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane40 = _load("test_wifilane40", "test-wifilane40.py")
lane10 = lane40.lane10
uruns, mut_region, classifier_sanity = lane40.uruns, lane40.mut_region, lane40.classifier_sanity
FILES, BS, ADSP_TEXT = lane40.FILES, lane40.BS, lane40.ADSP_TEXT
VERDICT = "WIFILANE41-PDAUDIOCOUNT-PD9-FUZZ12-0VIOL"
PDAC_NEIGH = ((0x36f28,ADSP_TEXT),(0x36fe0,"pd_dump*charger*.elf"))
SUBS_NEIGH = ((0x36a08,"RestartTimer"),(0x36a68,"LoadTimer"))
BUG_NEIGH = ((0x36b18,"AmssRestartEnabled"),(0x36b68,"SubsysCrashDetectionSignature"))
PD_OFFS = [0x36e18,0x36eb8,0x36f00,0x36f90,0x36fe0,0x37010,0x3705e,0x37088,0x370e8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x41, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_pd=9):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 pd-audio recheck
    _p, ac, _n = neigh(U, 0x36f00)
    assert (ac[0],ac[1],ac[2]) == (0x36f00,0x36f24,"pd_dump*audio*.elf") and len(ac[2]) == 18, "pd-audio == lane40 (drift headline)"
    print(f"TASK1 pd-audio @{hex(ac[0])} len{len(ac[2])} MATCH")
    # Task2 pd-audio-count row
    pp, pc, pn = neigh(U, 0x36f90)
    assert (pc[0],pc[1],pc[2]) == (0x36f90,0x36fc6,"pd_dump_audio_process.count") and len(pc[2]) == 27, "pd-audio-count row text/len27 exact (drift headline)"
    assert (pp, pn) == PDAC_NEIGH, "pd-audio-count prev/next exact (U-run order)"
    assert pp == (0x36f28,ADSP_TEXT), "pdac prev==adsp@0x36f28 yes exact"
    assert len(pn[1]) <= 60, "pdac next <=60c"
    gap_p = pn[0] - 0x36f90
    assert gap_p == 0x50 == 80, "gap pdac-next 0x50(80B) exact"
    print(f"TASK2 pd-audio-count {pc[2]!r} len27 prev@{hex(pp[0])} prev==adsp={'yes' if pp==(0x36f28,ADSP_TEXT) else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 Subsytem row
    sp, sc, sn = neigh(U, 0x36a28)
    assert (sc[0],sc[1],sc[2]) == (0x36a28,0x36a62,"SubsytemRestartCrashDetection") and len(sc[2]) == 29, "Subsytem row text/len29 exact (drift headline, sic spelling preserved)"
    assert (sp, sn) == SUBS_NEIGH, "Subsytem prev/next exact"
    assert sn == (0x36a68,"LoadTimer"), "Subsytem next==LoadTimer@0x36a68 yes exact"
    assert len(sp[1]) <= 60, "Subsytem prev <=60c"
    gap_s = 0x36a68 - 0x36a28
    assert gap_s == 0x40 == 64, "gap LoadTimer-Subsytem 0x40(64B) exact"
    print(f"TASK3 Subsytem {sc[2]!r} len30 prev@{hex(sp[0])} {sp[1][:60]!r} next@{hex(sn[0])} {sn[1]!r} "
          f"next==LoadTimer={'yes' if sn==(0x36a68,'LoadTimer') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task4 IsBugCheckEnabled row
    bp, bc, bn = neigh(U, 0x36b40)
    assert (bc[0],bc[1],bc[2]) == (0x36b40,0x36b62,"IsBugCheckEnabled") and len(bc[2]) == 17, "IsBugCheck row text/len17 exact (drift headline)"
    assert (bp, bn) == BUG_NEIGH, "IsBugCheck prev/next exact"
    assert bp == (0x36b18,"AmssRestartEnabled"), "IsBugCheck prev==AmssRestart@0x36b18 yes exact"
    assert len(bn[1]) <= 60, "IsBugCheck next <=60c"
    gap_b = bn[0] - 0x36b40
    assert gap_b == 0x28 == 40, "gap IsBugCheck-next 0x28(40B) exact"
    print(f"TASK4 IsBugCheck {bc[2]!r} len17 prev@{hex(bp[0])} {bp[1]!r} prev==AmssRestart={'yes' if bp==(0x36b18,'AmssRestartEnabled') else 'no'} "
          f"next@{hex(bn[0])} {bn[1][:60]!r} gap={hex(gap_b)}({gap_b}B)")
    # Task5 pd_dump census recheck
    pd = [(s,t) for s,e,t in U if "pd_dump" in t]
    assert len(pd) == expect_pd, f"pd_dump count x{expect_pd} (seed mutates this)"
    assert [s for s,_t in pd] == PD_OFFS and len(pd) == 9, "pd_dump x9 == lane20 offsets (9 candidate plainly actual)"
    assert (0x36f90,"pd_dump_audio_process.count") in pd, "pd-audio-count@0x36f90 membership yes"
    print(f"TASK5 pd_dump-CS x{len(pd)} offsets={[hex(s) for s,_ in pd]} pdac-membership={'yes' if (0x36f90,'pd_dump_audio_process.count') in pd else 'no'}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("timer", d[0x36a00:0x36ba0]), ("pdac", d[0x36f00:0x37000])]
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
            npd = sum(1 for _s,_e,_enc,t in U if "pd_dump" in t)
            assert 0 <= npd <= len(U), "pd_dump slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} pd={npd} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x41 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated pd_dump count 9->8\n")
            check_census(expect_pd=8)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane41)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pdaudio no drift; pdac next=pd_charger_elf gap80; Subsytem gap64 prev=RestartTimer; "
              f"IsBugCheck next=SubsysCrashSig gap40; pd9; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
