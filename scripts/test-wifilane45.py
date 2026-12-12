#!/usr/bin/env python3
"""WIFILANE45 harness: sensor-count row + AmssSwImagePath + qcdsp2 row + System32 census (stdlib only).

Basis quoted: scripts/test-wifilane44.py imported (lane44) for FILES, MBN1/MBN2 tokens, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x45), 12 cases cycling slices [0x369a0,0x36a00), [0x36bc0,0x36c60),
[0x37040,0x370c0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane45/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane45"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane44 = _load("test_wifilane44", "test-wifilane44.py")
lane10 = lane44.lane10
uruns, mut_region, classifier_sanity = lane44.uruns, lane44.mut_region, lane44.classifier_sanity
FILES, BS, MBN1, MBN2 = lane44.FILES, lane44.BS, lane44.MBN1, lane44.MBN2
VERDICT = "WIFILANE45-SENSORCOUNT-SYS32X2-FUZZ12-0VIOL"
SENSCOUNT_NEIGH = ((0x3705e,"Hpd_dump*sensor*.elf"),(0x370c8,"QCPD"))
AMSSSW_NEIGH = ((0x36918,"NULL"),(0x369d0,"DebugMSS"))
QCDSP2_NEIGH = ((0x36bc8,MBN1),(0x36c50,"Parameters"))
SYS32_OFFS = [0x36bc8,0x36c10]
SYS32_TOK = "C:"+BS+"Windows"+BS+"System32"+BS
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x45, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_count=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 sensor-elf recheck
    _p, sc, _n = neigh(U, 0x3705e)
    assert (sc[0],sc[1],sc[2]) == (0x3705e,0x37086,"Hpd_dump*sensor*.elf") and len(sc[2]) == 20, "sensor-elf == lane44 (drift headline)"
    print(f"TASK1 sensor-elf @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 sensor-count row
    sp, sc2, sn = neigh(U, 0x37088)
    assert (sc2[0],sc2[1],sc2[2]) == (0x37088,0x370c0,"pd_dump_sensor_process.count") and len(sc2[2]) == 28, "sensor-count row text/len28 exact (drift headline)"
    assert (sp, sn) == SENSCOUNT_NEIGH, "sensor-count prev/next exact (U-run order)"
    assert sp == (0x3705e,"Hpd_dump*sensor*.elf"), "sensor-count prev==Hpd@0x3705e yes exact"
    assert len(sn[1]) <= 60, "sensor-count next <=60c"
    gap_s = sn[0] - 0x37088
    assert gap_s == 0x40 == 64, "gap sensorcount-next 0x40(64B) exact"
    print(f"TASK2 sensor-count {sc2[2]!r} len28 prev@{hex(sp[0])} {sp[1]!r} prev==Hpd={'yes' if sp==(0x3705e,'Hpd_dump*sensor*.elf') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 AmssSwImagePath row
    ap, ac, an = neigh(U, 0x369b0)
    assert (ac[0],ac[1],ac[2]) == (0x369b0,0x369ce,"AmssSwImagePath") and len(ac[2]) == 15, "AmssSwImagePath row @0x369b0 text/len15 exact"
    assert (ap, an) == AMSSSW_NEIGH, "AmssSwImagePath prev/next exact"
    assert an == (0x369d0,"DebugMSS"), "AmssSw next==DebugMSS@0x369d0 yes exact"
    assert len(ap[1]) <= 60, "AmssSw prev <=60c"
    gap_a = 0x369d0 - 0x369b0
    assert gap_a == 0x20 == 32, "gap DebugMSS-AmssSw 0x20(32B) exact"
    print(f"TASK3 AmssSwImagePath @{hex(ac[0])} len15 {ac[2]!r} prev@{hex(ap[0])} {ap[1][:60]!r} "
          f"next@{hex(an[0])} {an[1]!r} next==DebugMSS={'yes' if an==(0x369d0,'DebugMSS') else 'no'} gap={hex(gap_a)}({gap_a}B)")
    # Task4 qcdsp2 row
    qp, qc, qn = neigh(U, 0x36c10)
    assert (qc[0],qc[1],qc[2]) == (0x36c10,0x36c4c,MBN2) and len(qc[2]) == 30, "qcdsp2 row text/len30 exact (drift headline, full path preserved)"
    assert (qp, qn) == QCDSP2_NEIGH, "qcdsp2 prev/next exact"
    assert qp == (0x36bc8,MBN1), "qcdsp2 prev==qcdsp1v2@0x36bc8 yes exact"
    assert len(qn[1]) <= 60, "qcdsp2 next <=60c"
    gap_q = qn[0] - 0x36c10
    assert gap_q == 0x40 == 64, "gap qcdsp2-next 0x40(64B) exact"
    print(f"TASK4 qcdsp2 {qc[2][:60]!r} len30 prev@{hex(qp[0])} prev==qcdsp1={'yes' if qp==(0x36bc8,MBN1) else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task5 System32-path census
    sys32 = [(s,t) for s,e,t in U if SYS32_TOK in t]
    assert [s for s,_t in sys32] == SYS32_OFFS and len(sys32) == 2, "System32-path x2 offsets exact plainly actual (candidate x2 confirmed)"
    assert (0x36bc8,MBN1) in sys32, "@0x36bc8 membership yes"
    print(f"TASK5 System32path-CS x{len(sys32)} offsets={[hex(s) for s,_ in sys32]} @36bc8-membership={'yes' if (0x36bc8,MBN1) in sys32 else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43/44)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("amsssw", d[0x369a0:0x36a00]), ("qcdsp2", d[0x36bc0:0x36c60]), ("sensor", d[0x37040:0x370c0])]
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
    print(f"FUZZ-DONE seed=0x45 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane45)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; sensorelf no drift; sensorcount next=QCPD gap64; AmssSw@369b0 gap32 next=Debug yes; "
              f"qcdsp2 next=Parameters gap64; sys32x2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
