#!/usr/bin/env python3
"""WIFILANE43 harness: charger-count row + MaxRestartCount + Force9f + .count census (stdlib only).

Basis quoted: scripts/test-wifilane42.py imported (lane42) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x43), 12 cases cycling slices [0x369c0,0x36c00) and [0x36fc0,0x37080)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane43/. Checks: readback, classifier
sanity, uruns bound n*8<=len, pd_dump-count bounded, elapsed<=2s, wall<=45s. Baseline
pd_dump-containing count 9 asserted (seed flips 9->8 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane43"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane42 = _load("test_wifilane42", "test-wifilane42.py")
lane10 = lane42.lane10
uruns, mut_region, classifier_sanity = lane42.uruns, lane42.mut_region, lane42.classifier_sanity
FILES, BS = lane42.FILES, lane42.BS
VERDICT = "WIFILANE43-CHARGERCOUNT-COUNT5-FUZZ12-0VIOL"
CHCOUNT_NEIGH = ((0x36fe0,"pd_dump*charger*.elf"),(0x3705e,"Hpd_dump*sensor*.elf"))
MAXR_NEIGH = ((0x369d0,"DebugMSS"),(0x36a08,"RestartTimer"))
FORCE_NEIGH = ((0x36b68,"SubsysCrashDetectionSignature"),(0x36bc8,"C:"+BS+"Windows"+BS+"System32"+BS+"qcdsp1v2.MBN"))
COUNT_OFFS = [0x36eb8,0x36f90,0x37010,0x37088,0x370e8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x43, 12, 2.0, 45.0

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
    # Task1 pd-charger recheck
    _p, pc, _n = neigh(U, 0x36fe0)
    assert (pc[0],pc[1],pc[2]) == (0x36fe0,0x37008,"pd_dump*charger*.elf") and len(pc[2]) == 20, "pd-charger == lane42 (drift headline)"
    print(f"TASK1 pd-charger @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 charger-count row
    pp, cc, pn = neigh(U, 0x37010)
    assert (cc[0],cc[1],cc[2]) == (0x37010,0x3704a,"pd_dump_charger_process.count") and len(cc[2]) == 29, "charger-count row text/len29 exact (drift headline)"
    assert (pp, pn) == CHCOUNT_NEIGH, "charger-count prev/next exact (U-run order)"
    assert pp == (0x36fe0,"pd_dump*charger*.elf"), "charger-count prev==pd-charger@0x36fe0 yes exact"
    assert len(pn[1]) <= 60, "charger-count next <=60c"
    gap_c = pn[0] - 0x37010
    assert gap_c == 0x4e == 78, "gap chargercount-next 0x4e(78B) exact"
    print(f"TASK2 charger-count {cc[2]!r} len29 prev@{hex(pp[0])} {pp[1]!r} prev==pdcharger={'yes' if pp==(0x36fe0,'pd_dump*charger*.elf') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 MaxRestartCount row
    mp, mc, mn = neigh(U, 0x369e8)
    assert (mc[0],mc[1],mc[2]) == (0x369e8,0x36a06,"MaxRestartCount") and len(mc[2]) == 15, "MaxRestartCount row @0x369e8 text/len15 exact"
    assert (mp, mn) == MAXR_NEIGH, "MaxRestartCount prev/next exact"
    assert mn == (0x36a08,"RestartTimer"), "MaxRestartCount next==RestartTimer@0x36a08 yes exact"
    assert len(mp[1]) <= 60, "MaxRestartCount prev <=60c"
    gap_m = 0x36a08 - 0x369e8
    assert gap_m == 0x20 == 32, "gap RestartTimer-MaxRestart 0x20(32B) exact"
    print(f"TASK3 MaxRestartCount @{hex(mc[0])} len15 {mc[2]!r} prev@{hex(mp[0])} {mp[1][:60]!r} "
          f"next@{hex(mn[0])} {mn[1]!r} next==RestartTimer={'yes' if mn==(0x36a08,'RestartTimer') else 'no'} gap={hex(gap_m)}({gap_m}B)")
    # Task4 Force9fBugcheck row
    fp, fc, fn = neigh(U, 0x36ba8)
    assert (fc[0],fc[1],fc[2]) == (0x36ba8,0x36bc6,"Force9fBugcheck") and len(fc[2]) == 15, "Force9f row text/len15 exact (drift headline)"
    assert (fp, fn) == FORCE_NEIGH, "Force9f prev/next exact"
    assert fp == (0x36b68,"SubsysCrashDetectionSignature"), "Force9f prev==SubsysSig@0x36b68 yes exact"
    assert len(fn[1]) <= 60, "Force9f next <=60c"
    gap_f = fn[0] - 0x36ba8
    assert gap_f == 0x20 == 32, "gap Force9f-next 0x20(32B) exact"
    print(f"TASK4 Force9f {fc[2]!r} len15 prev@{hex(fp[0])} {fp[1]!r} prev==SubsysSig={'yes' if fp==(0x36b68,'SubsysCrashDetectionSignature') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task5 .count census
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert [s for s,_t in cnt] == COUNT_OFFS and len(cnt) == 5, ".count x5 offsets exact plainly actual (>=2 candidates derived)"
    assert (0x37010,"pd_dump_charger_process.count") in cnt, "@0x37010 membership yes"
    print(f"TASK5 .count-CS x{len(cnt)} offsets={[hex(s) for s,_ in cnt]} @37010-membership={'yes' if (0x37010,'pd_dump_charger_process.count') in cnt else 'no'}")
    # baseline pd_dump count
    pd = [(s,t) for s,e,t in U if "pd_dump" in t]
    assert len(pd) == expect_pd, f"pd_dump count x{expect_pd} (seed mutates this)"
    assert len(pd) == 9, "pd_dump-containing x9 exact (lane41/42)"
    print(f"  PD-BASELINE x{len(pd)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("timer", d[0x369c0:0x36c00]), ("chcount", d[0x36fc0:0x37080])]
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
    print(f"FUZZ-DONE seed=0x43 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane43)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pdcharger no drift; chcount next=Hpd_sensor gap78; MaxRestart@369e8 gap32 next=Restart yes; "
              f"Force9f next=qcdsp1v2 gap32; count5; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
