#!/usr/bin/env python3
"""WIFILANE44 harness: sensor-elf row + DebugMSS + qcdsp1v2 row + .MBN census (stdlib only).

Basis quoted: scripts/test-wifilane43.py imported (lane43) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x44), 12 cases cycling slices [0x369c0,0x36c20) and [0x37000,0x370c0)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane44/. Checks: readback, classifier
sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane44"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane43 = _load("test_wifilane43", "test-wifilane43.py")
lane10 = lane43.lane10
uruns, mut_region, classifier_sanity = lane43.uruns, lane43.mut_region, lane43.classifier_sanity
FILES, BS = lane43.FILES, lane43.BS
VERDICT = "WIFILANE44-SENSORELF-MBN2-FUZZ12-0VIOL"
MBN1 = "C:"+BS+"Windows"+BS+"System32"+BS+"qcdsp1v2.MBN"
MBN2 = "C:"+BS+"Windows"+BS+"System32"+BS+"qcdsp2.MBN"
SENS_NEIGH = ((0x37010,"pd_dump_charger_process.count"),(0x37088,"pd_dump_sensor_process.count"))
DEBUG_NEIGH = ((0x369b0,"AmssSwImagePath"),(0x369e8,"MaxRestartCount"))
QCDSP_NEIGH = ((0x36ba8,"Force9fBugcheck"),(0x36c10,MBN2))
MBN_OFFS = [0x36bc8,0x36c10]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x44, 12, 2.0, 45.0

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
    # Task1 charger-count recheck
    _p, cc, _n = neigh(U, 0x37010)
    assert (cc[0],cc[1],cc[2]) == (0x37010,0x3704a,"pd_dump_charger_process.count") and len(cc[2]) == 29, "charger-count == lane43 (drift headline)"
    print(f"TASK1 charger-count @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 sensor-elf row
    sp, sc, sn = neigh(U, 0x3705e)
    assert (sc[0],sc[1],sc[2]) == (0x3705e,0x37086,"Hpd_dump*sensor*.elf") and len(sc[2]) == 20, "sensor-elf row text/len20 exact (drift headline)"
    assert (sp, sn) == SENS_NEIGH, "sensor-elf prev/next exact (U-run order)"
    assert sp == (0x37010,"pd_dump_charger_process.count"), "sensor prev==charger-count@0x37010 yes exact"
    assert len(sn[1]) <= 60, "sensor next <=60c"
    gap_s = sn[0] - 0x3705e
    assert gap_s == 0x2a == 42, "gap sensor-next 0x2a(42B) exact"
    print(f"TASK2 sensor-elf {sc[2]!r} len20 prev@{hex(sp[0])} {sp[1]!r} prev==chargercount={'yes' if sp==(0x37010,'pd_dump_charger_process.count') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 DebugMSS row
    dp, dc, dn = neigh(U, 0x369d0)
    assert (dc[0],dc[1],dc[2]) == (0x369d0,0x369e0,"DebugMSS") and len(dc[2]) == 8, "DebugMSS row @0x369d0 text/len8 exact"
    assert (dp, dn) == DEBUG_NEIGH, "DebugMSS prev/next exact"
    assert dn == (0x369e8,"MaxRestartCount"), "DebugMSS next==MaxRestart@0x369e8 yes exact"
    assert len(dp[1]) <= 60, "DebugMSS prev <=60c"
    gap_d = 0x369e8 - 0x369d0
    assert gap_d == 0x18 == 24, "gap MaxRestart-DebugMSS 0x18(24B) exact"
    print(f"TASK3 DebugMSS @{hex(dc[0])} len8 {dc[2]!r} prev@{hex(dp[0])} {dp[1][:60]!r} "
          f"next@{hex(dn[0])} {dn[1]!r} next==MaxRestart={'yes' if dn==(0x369e8,'MaxRestartCount') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task4 qcdsp1v2 row
    qp, qc, qn = neigh(U, 0x36bc8)
    assert (qc[0],qc[1],qc[2]) == (0x36bc8,0x36c08,MBN1) and len(qc[2]) == 32, "qcdsp1v2 row text/len32 exact (drift headline, full path preserved)"
    assert (qp, qn) == QCDSP_NEIGH, "qcdsp1v2 prev/next exact"
    assert qp == (0x36ba8,"Force9fBugcheck"), "qcdsp prev==Force9f@0x36ba8 yes exact"
    assert len(qn[1]) <= 60, "qcdsp next <=60c"
    gap_q = qn[0] - 0x36bc8
    assert gap_q == 0x48 == 72, "gap qcdsp-next 0x48(72B) exact"
    print(f"TASK4 qcdsp1v2 {qc[2][:60]!r} len32 prev@{hex(qp[0])} {qp[1]!r} prev==Force9f={'yes' if qp==(0x36ba8,'Force9fBugcheck') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task5 .MBN census
    mbn = [(s,t) for s,e,t in U if ".MBN" in t]
    assert [s for s,_t in mbn] == MBN_OFFS and len(mbn) == 2, ".MBN x2 offsets exact plainly actual"
    assert (0x36bc8,MBN1) in mbn, "@0x36bc8 membership yes"
    print(f"TASK5 .MBN-CS x{len(mbn)} offsets={[hex(s) for s,_ in mbn]} @36bc8-membership={'yes' if (0x36bc8,MBN1) in mbn else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("debug", d[0x369c0:0x36c20]), ("sensor", d[0x37000:0x370c0])]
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
    print(f"FUZZ-DONE seed=0x44 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane44)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; chargercount no drift; sensor next=pd_sensor_count gap42; Debug@369d0 gap24 next=MaxRestart yes; "
              f"qcdsp next=qcdsp2 gap72; MBN2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
