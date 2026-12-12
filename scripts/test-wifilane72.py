#!/usr/bin/env python3
"""WIFILANE72 harness: ServiceMgr row + TFTP row + DeviceType row + Combined recount (stdlib only).

Basis quoted: scripts/test-wifilane71.py imported (lane71) for FILES, TESTDEV_TEXT/SVC_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x72), 12 cases cycling slices [0x46da0,0x46dd0), [0xb7950,0xb7990),
[0xb71e0,0xb7208) of base, mut_region kinds i%7, scratch tmp/phase-wifilane72/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane72"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane71 = _load("test_wifilane71", "test-wifilane71.py")
lane10 = lane71.lane10
uruns, mut_region, classifier_sanity = lane71.uruns, lane71.mut_region, lane71.classifier_sanity
FILES, BS, TESTDEV_TEXT, SVC_TEXT = lane71.FILES, lane71.BS, lane71.TESTDEV_TEXT, lane71.SVC_TEXT
VERDICT = "WIFILANE72-SVCMGR-TFTP-COMB2-FUZZ12-0VIOL"
SENS_TEXT = "Qualcomm Sensors Subsystem Bus Device"
SVC72_NEIGH = ((0x46d50,TESTDEV_TEXT),(0x46e00,SENS_TEXT))
TFTP_NEIGH = ((0xb7958,"FASTRPC"),(0xb79de,"nTestMode"))
DEVTYPE_NEIGH = ((0xb71e0,"_UID"),(0xb7208,"_ADR"))
COMB_OFFS = [0x46d50,0xb9a84]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x72, 12, 2.0, 45.0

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
    # Task1 CombinedTest recheck
    _i, _p, cc, _n = neigh(U, 0x46d50)
    assert (cc[0],cc[1],cc[2]) == (0x46d50,0x46dac,TESTDEV_TEXT) and len(cc[2]) == 46, "CombinedTest == lane71 (drift headline)"
    print(f"TASK1 CombinedTest @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 ServiceMgr row
    si, sp, sc, sn = neigh(U, 0x46db0)
    assert (sc[0],sc[1],sc[2]) == (0x46db0,0x46df4,SVC_TEXT) and len(sc[2]) == 34, "ServiceMgr row text/len34 exact (drift headline)"
    assert (sp, sn) == SVC72_NEIGH, "ServiceMgr prev/next exact (U-run order)"
    assert sp == (0x46d50,TESTDEV_TEXT), "ServiceMgr prev==CombinedTest@0x46d50 yes exact"
    assert len(sn[1]) <= 60, "ServiceMgr next <=60c"
    gap_s = sn[0] - 0x46db0
    assert gap_s == 0x50 == 80, "gap ServiceMgr-next 0x50(80B) exact"
    print(f"TASK2 ServiceMgr {sc[2]!r} len34 prev@{hex(sp[0])} {sp[1]!r} prev==CombinedTest={'yes' if sp==(0x46d50,TESTDEV_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 TFTP row
    ti, tp, tc, tn = neigh(U, 0xb7968)
    assert (tc[0],tc[1],tc[2]) == (0xb7968,0xb7970,"TFTP") and len(tc[2]) == 4, "TFTP row text/len4 exact (drift headline)"
    assert (tp, tn) == TFTP_NEIGH, "TFTP prev/next exact"
    assert tp == (0xb7958,"FASTRPC"), "TFTP prev==FASTRPC@0xb7958 yes exact"
    assert len(tn[1]) <= 60, "TFTP next <=60c"
    gap_t = tn[0] - 0xb7968
    assert gap_t == 0x76 == 118, "gap TFTP-next 0x76(118B) exact"
    print(f"TASK3 TFTP {tc[2]!r} len4 prev@{hex(tp[0])} {tp[1]!r} prev==FASTRPC={'yes' if tp==(0xb7958,'FASTRPC') else 'no'} "
          f"next@{hex(tn[0])} {tn[1][:60]!r} gap={hex(gap_t)}({gap_t}B)")
    # Task4 DeviceType row
    di, dp, dc, dn = neigh(U, 0xb71f0)
    assert (dc[0],dc[1],dc[2]) == (0xb71f0,0xb7204,"DeviceType") and len(dc[2]) == 10, "DeviceType row @0xb71f0 text/len10 exact"
    assert (dp, dn) == DEVTYPE_NEIGH, "DeviceType prev/next exact"
    assert dn == (0xb7208,"_ADR"), "DeviceType next==_ADR@0xb7208 yes exact"
    assert len(dp[1]) <= 60, "DeviceType prev <=60c"
    gap_d = 0xb7208 - 0xb71f0
    assert gap_d == 0x18 == 24, "gap ADR-DeviceType 0x18(24B) exact"
    print(f"TASK4 DeviceType @{hex(dc[0])} len10 {dc[2]!r} prev@{hex(dp[0])} {dp[1][:60]!r} "
          f"next@{hex(dn[0])} {dn[1]!r} next==ADR={'yes' if dn==(0xb7208,'_ADR') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 Combined recount (lane71 method)
    cb = [(s,t) for s,e,t in U if "Combined Subsystem" in t]
    assert [s for s,_t in cb] == COMB_OFFS and len(cb) == 2, "Combined-containing x2 exact (candidate x2 confirmed)"
    print(f"TASK5 Combined-CS x{len(cb)} offsets={[hex(s) for s,_ in cb]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-71)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("servicemgr", d[0x46da0:0x46dd0]), ("tftp", d[0xb7950:0xb7990]), ("devtype", d[0xb71e0:0xb7208])]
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
    print(f"FUZZ-DONE seed=0x72 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane72)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; CombinedTest no drift; ServiceMgr next=Sensors gap80; TFTP next=nTestMode gap118; "
              f"DeviceType@b71f0 gap24 next=ADR yes; Combinedx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
