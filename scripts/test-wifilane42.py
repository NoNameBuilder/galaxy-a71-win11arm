#!/usr/bin/env python3
"""WIFILANE42 harness: pd-charger row + RestartTimer + SubsysCrashSig + .elf census (stdlib only).

Basis quoted: scripts/test-wifilane41.py imported (lane41) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x42), 12 cases cycling slices [0x36a00,0x36c00) and [0x36f80,0x37080)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane42/. Checks: readback, classifier
sanity, uruns bound n*8<=len, pd_dump-count bounded, elapsed<=2s, wall<=45s. Baseline
pd_dump-containing count 9 asserted (seed flips 9->8 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane42"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane41 = _load("test_wifilane41", "test-wifilane41.py")
lane10 = lane41.lane10
uruns, mut_region, classifier_sanity = lane41.uruns, lane41.mut_region, lane41.classifier_sanity
FILES, BS = lane41.FILES, lane41.BS
VERDICT = "WIFILANE42-PDCHARGER-ELF4-FUZZ12-0VIOL"
PDCH_NEIGH = ((0x36f90,"pd_dump_audio_process.count"),(0x37010,"pd_dump_charger_process.count"))
RESTART_NEIGH = ((0x369e8,"MaxRestartCount"),(0x36a28,"SubsytemRestartCrashDetection"))
SUBSIG_NEIGH = ((0x36b40,"IsBugCheckEnabled"),(0x36ba8,"Force9fBugcheck"))
ELF_OFFS = [0x36e18,0x36f00,0x36fe0,0x3705e]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x42, 12, 2.0, 45.0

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
    # Task1 pd-audio-count recheck
    _p, pc, _n = neigh(U, 0x36f90)
    assert (pc[0],pc[1],pc[2]) == (0x36f90,0x36fc6,"pd_dump_audio_process.count") and len(pc[2]) == 27, "pd-audio-count == lane41 (drift headline)"
    print(f"TASK1 pd-audio-count @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 pd-charger row
    pp, pc2, pn = neigh(U, 0x36fe0)
    assert (pc2[0],pc2[1],pc2[2]) == (0x36fe0,0x37008,"pd_dump*charger*.elf") and len(pc2[2]) == 20, "pd-charger row text/len20 exact (drift headline)"
    assert (pp, pn) == PDCH_NEIGH, "pd-charger prev/next exact (U-run order)"
    assert pp == (0x36f90,"pd_dump_audio_process.count"), "pd-charger prev==pdac@0x36f90 yes exact"
    assert len(pn[1]) <= 60, "pd-charger next <=60c"
    gap_p = pn[0] - 0x36fe0
    assert gap_p == 0x30 == 48, "gap pdcharger-next 0x30(48B) exact"
    print(f"TASK2 pd-charger {pc2[2]!r} len20 prev@{hex(pp[0])} {pp[1]!r} prev==pdac={'yes' if pp==(0x36f90,'pd_dump_audio_process.count') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 RestartTimer row (before Subsytem)
    rp, rc, rn = neigh(U, 0x36a08)
    assert (rc[0],rc[1],rc[2]) == (0x36a08,0x36a20,"RestartTimer") and len(rc[2]) == 12, "RestartTimer row @0x36a08 text/len12 exact"
    assert (rp, rn) == RESTART_NEIGH, "RestartTimer prev/next exact"
    assert rn == (0x36a28,"SubsytemRestartCrashDetection"), "RestartTimer next==Subsytem@0x36a28 yes exact"
    assert len(rp[1]) <= 60, "RestartTimer prev <=60c"
    print(f"TASK3 RestartTimer @{hex(rc[0])} len12 {rc[2]!r} prev@{hex(rp[0])} {rp[1][:60]!r} "
          f"next@{hex(rn[0])} {rn[1]!r} next==Subsytem={'yes' if rn==(0x36a28,'SubsytemRestartCrashDetection') else 'no'}")
    # Task4 SubsysCrashDetectionSignature row
    sp, sc, sn = neigh(U, 0x36b68)
    assert (sc[0],sc[1],sc[2]) == (0x36b68,0x36ba2,"SubsysCrashDetectionSignature") and len(sc[2]) == 29, "SubsysCrashSig row text/len29 exact (drift headline)"
    assert (sp, sn) == SUBSIG_NEIGH, "SubsysCrashSig prev/next exact"
    assert sp == (0x36b40,"IsBugCheckEnabled"), "SubsysCrashSig prev==IsBugCheck@0x36b40 yes exact"
    assert len(sn[1]) <= 60, "SubsysCrashSig next <=60c"
    gap_s = sn[0] - 0x36b68
    assert gap_s == 0x40 == 64, "gap SubsysCrashSig-next 0x40(64B) exact"
    print(f"TASK4 SubsysCrashSig {sc[2]!r} len29 prev@{hex(sp[0])} {sp[1]!r} prev==IsBugCheck={'yes' if sp==(0x36b40,'IsBugCheckEnabled') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task5 .elf census
    elf = [(s,t) for s,e,t in U if ".elf" in t]
    assert [s for s,_t in elf] == ELF_OFFS and len(elf) == 4, ".elf x4 offsets exact plainly actual"
    assert (0x36fe0,"pd_dump*charger*.elf") in elf, "pd-charger@0x36fe0 membership yes"
    print(f"TASK5 .elf-CS x{len(elf)} offsets={[hex(s) for s,_ in elf]} pdcharger-membership={'yes' if (0x36fe0,'pd_dump*charger*.elf') in elf else 'no'}")
    # baseline pd_dump count
    pd = [(s,t) for s,e,t in U if "pd_dump" in t]
    assert len(pd) == expect_pd, f"pd_dump count x{expect_pd} (seed mutates this)"
    assert len(pd) == 9, "pd_dump-containing x9 exact (lane41)"
    print(f"  PD-BASELINE x{len(pd)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("timer", d[0x36a00:0x36c00]), ("pdch", d[0x36f80:0x37080])]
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
    print(f"FUZZ-DONE seed=0x42 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane42)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pdac no drift; pdcharger next=pd_charger_count gap48; Restart@36a08 next=Subsytem yes; "
              f"SubsysSig next=Force9f gap64; elf4; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
