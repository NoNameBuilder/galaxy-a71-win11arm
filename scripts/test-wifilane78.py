#!/usr/bin/env python3
"""WIFILANE78 harness: RegistryMachine row + Info row + Buffers row + LKMDTel census (stdlib only).

Basis quoted: scripts/test-wifilane77.py imported (lane77) for FILES, LKMDTEL_TEXT/REG_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order, whole-file); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x78), 12 cases cycling slices [0xb6890,0xb68d0), [0xb9790,0xb97c0),
[0xb70d0,0xb70f8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane78/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane78"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane77 = _load("test_wifilane77", "test-wifilane77.py")
lane10 = lane77.lane10
uruns, mut_region, classifier_sanity = lane77.uruns, lane77.mut_region, lane77.classifier_sanity
FILES, BS, LKMDTEL_TEXT, REG_TEXT = lane77.FILES, lane77.BS, lane77.LKMDTEL_TEXT, lane77.REG_TEXT
VERDICT = "WIFILANE78-LKMDTEL1-INFO-FUZZ12-0VIOL"
REGM_NEIGH = ((0xb6888,"MaxReportSizeInMB"),(0xb6b9e,"tAUDIO.PROVISION"))
INFO_NEIGH = ((0xb9780,"Subsystem crashed"),(0xb97c0,"Error"))
BUFF_NEIGH = ((0xb7040,"BinaryPath"),(0xb70f8,REG_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x78, 12, 2.0, 45.0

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
    # Task1 MaxReport recheck
    _i, _p, mc, _n = neigh(U, 0xb6888)
    assert (mc[0],mc[1],mc[2]) == (0xb6888,0xb68aa,"MaxReportSizeInMB") and len(mc[2]) == 17, "MaxReport == lane77 (drift headline)"
    print(f"TASK1 MaxReport @{hex(mc[0])} len{len(mc[2])} MATCH")
    # Task2 RegistryMachine row
    ri, rp, rc, rn = neigh(U, 0xb68b0)
    assert (rc[0],rc[1],rc[2]) == (0xb68b0,0xb6924,LKMDTEL_TEXT) and len(rc[2]) == 58, "RegistryMachine row text/len58 exact (drift headline)"
    assert (rp, rn) == REGM_NEIGH, "RegistryMachine prev/next exact (whole-file U-run order)"
    assert rp == (0xb6888,"MaxReportSizeInMB"), "RegistryMachine prev==MaxReport@0xb6888 yes exact"
    assert len(rn[1]) <= 60, "RegistryMachine next <=60c"
    gap_r = rn[0] - 0xb68b0
    assert gap_r == 0x2ee == 750, "gap RegistryMachine-next 0x2ee(750B) exact"
    print(f"TASK2 RegistryMachine {rc[2]!r} len58 prev@{hex(rp[0])} {rp[1]!r} prev==MaxReport={'yes' if rp==(0xb6888,'MaxReportSizeInMB') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 Info row
    ii, ip, ic, in_ = neigh(U, 0xb97ac)
    assert (ic[0],ic[1],ic[2]) == (0xb97ac,0xb97b4,"Info") and len(ic[2]) == 4, "Info row text/len4 exact (drift headline)"
    assert (ip, in_) == INFO_NEIGH, "Info prev/next exact"
    assert ip == (0xb9780,"Subsystem crashed"), "Info prev==SubsystemCrashed@0xb9780 yes exact"
    assert len(in_[1]) <= 60, "Info next <=60c"
    gap_i = in_[0] - 0xb97ac
    assert gap_i == 0x14 == 20, "gap Info-next 0x14(20B) exact"
    print(f"TASK3 Info {ic[2]!r} len4 prev@{hex(ip[0])} {ip[1]!r} prev==Crashed={'yes' if ip==(0xb9780,'Subsystem crashed') else 'no'} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task4 Buffers row
    bi, bp, bc, bn = neigh(U, 0xb70d0)
    assert (bc[0],bc[1],bc[2]) == (0xb70d0,0xb70de,"Buffers") and len(bc[2]) == 7, "Buffers row @0xb70d0 text/len7 exact"
    assert (bp, bn) == BUFF_NEIGH, "Buffers prev/next exact"
    assert bn == (0xb70f8,REG_TEXT), "Buffers next==RegistryPath@0xb70f8 yes exact"
    assert len(bp[1]) <= 60, "Buffers prev <=60c"
    gap_b = 0xb70f8 - 0xb70d0
    assert gap_b == 0x28 == 40, "gap Registry-Buffers 0x28(40B) exact"
    print(f"TASK4 Buffers @{hex(bc[0])} len7 {bc[2]!r} prev@{hex(bp[0])} {bp[1][:60]!r} "
          f"next@{hex(bn[0])} {bn[1][:60]!r} next==Registry={'yes' if bn==(0xb70f8,REG_TEXT) else 'no'} gap={hex(gap_b)}({gap_b}B)")
    # Task5 LKMDTel census
    lk = [(s,t) for s,e,t in U if "LKMDTel" in t]
    assert lk == [(0xb68b0,LKMDTEL_TEXT)] and len(lk) == 1, "LKMDTel-containing x1 exact (candidate x1 confirmed)"
    assert (0xb68b0,LKMDTEL_TEXT) in lk, "@0xb68b0 membership yes"
    print(f"TASK5 LKMDTel-CS x{len(lk)} @b68b0-membership={'yes' if (0xb68b0,LKMDTEL_TEXT) in lk else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-77)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("regmachine", d[0xb6890:0xb68d0]), ("info", d[0xb9790:0xb97c0]), ("buffers", d[0xb70d0:0xb70f8])]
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
    print(f"FUZZ-DONE seed=0x78 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane78)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; MaxReport no drift; RegistryMachine next=tAUDIO gap750; Info next=Error gap20; "
              f"Buffers@b70d0 gap40 next=Registry yes; LKMDTelx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
