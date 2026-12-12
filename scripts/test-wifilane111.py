#!/usr/bin/env python3
"""WIFILANE111 harness: DeviceType row FULL + InternalName row + NextOfDeviceType row + census (stdlib only).

Basis quoted: scripts/test-wifilane110.py imported (lane110) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfDeviceType@0xb7208 (_ADR) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xAB), 12 cases cycling slices [0xb71e0,0xb7220), [0xb9d70,0xb9db0),
[0xb71f0,0xb7240) of base, mut_region kinds i%7, scratch tmp/phase-wifilane111/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane111"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane110 = _load("test_wifilane110", "test-wifilane110.py")
lane10 = lane110.lane10
uruns, mut_region, classifier_sanity = lane110.uruns, lane110.mut_region, lane110.classifier_sanity
FILES, BS = lane110.FILES, lane110.BS
VERDICT = "WIFILANE111-DEVTYPE1-INTNAME111-FUZZ12-0VIOL"
DT111_NEIGH = ((0xb71e0,"_UID"),(0xb7208,"_ADR"))
IN111_NEIGH = ((0xb9d70,"1.0.1020.0000"),(0xb9dac,"qcsubsys7180.sys"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xAB, 12, 2.0, 45.0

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
    # Task1 _UID recheck
    _i, _p, uc, _n = neigh(U, 0xb71e0)
    assert (uc[0],uc[1],uc[2]) == (0xb71e0,0xb71e8,"_UID") and len(uc[2]) == 4, "_UID == lane110 (drift headline)"
    print(f"TASK1 _UID @{hex(uc[0])} len{len(uc[2])} MATCH")
    # Task2 DeviceType row FULL
    di, dp, dc, dn = neigh(U, 0xb71f0)
    assert (dc[0],dc[1],dc[2]) == (0xb71f0,0xb7204,"DeviceType") and len(dc[2]) == 10, "DeviceType row text/len10 exact (drift headline)"
    assert (dp, dn) == DT111_NEIGH, "DeviceType prev/next exact (whole-file U-run order)"
    assert dp == (0xb71e0,"_UID"), "DeviceType prev==_UID@0xb71e0 yes exact"
    assert len(dn[1]) <= 60, "DeviceType next <=60c"
    gap_d = dn[0] - 0xb71f0
    assert gap_d == 0x18 == 24, "gap DeviceType-next 0x18(24B) exact"
    print(f"TASK2 DeviceType {dc[2]!r} len10 prev@{hex(dp[0])} {dp[1]!r} prev==_UID={'yes' if dp==(0xb71e0,'_UID') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task3 InternalName row
    ii, ip, ic, in_ = neigh(U, 0xb9d92)
    assert (ic[0],ic[1],ic[2]) == (0xb9d92,0xb9daa,"InternalName") and len(ic[2]) == 12, "InternalName row text/len12 exact (drift headline)"
    assert (ip, in_) == IN111_NEIGH, "InternalName prev/next exact"
    assert ip == (0xb9d70,"1.0.1020.0000"), "InternalName prev==VersionNumber@0xb9d70 yes exact"
    assert len(in_[1]) <= 60, "InternalName next <=60c"
    gap_i = in_[0] - 0xb9d92
    assert gap_i == 0x1a == 26, "gap InternalName-next 0x1a(26B) exact"
    print(f"TASK3 InternalName {ic[2]!r} len12 prev@{hex(ip[0])} {ip[1]!r} prev==VersionNumber={'yes' if ip==(0xb9d70,'1.0.1020.0000') else 'no'} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task4 Next-of-DeviceType row (same row @0xb7208, re-derived via _ADR neighbours)
    ai, ap2, ac2, an2 = neigh(U, 0xb7208)
    assert ap2 == (0xb71f0,"DeviceType"), "NextOfDeviceType prev==DeviceType@0xb71f0 plainly actual (same row as Task2 next)"
    assert (ac2[0],ac2[1],ac2[2]) == (0xb7208,0xb7210,"_ADR") and len(ac2[2]) == 4, "NextOfDeviceType row @0xb7208 text/len4 exact"
    assert an2 == (0xb7218,"WaitForD0Entry"), "_ADR next==WaitForD0Entry (basis)"
    assert len(ac2[2]) <= 60, "NextOfDeviceType text <=60c"
    gap_a = 0xb7208 - 0xb71f0
    assert gap_a == 0x18 == 24, "gap NextOfDeviceType-DeviceType 0x18(24B) exact"
    print(f"TASK4 NextOfDeviceType @{hex(ac2[0])} len4 {ac2[2]!r} prev@{hex(ap2[0])} {ap2[1]!r} prev==DeviceType={'yes' if ap2==(0xb71f0,'DeviceType') else 'no'} gap={hex(gap_a)}({gap_a}B)")
    # Task5 DeviceType census (containing CS)
    dt = [(s,t) for s,e,t in U if "DeviceType" in t]
    assert dt == [(0xb71f0,"DeviceType")] and len(dt) == 1, "DeviceType-containing x1 exact plainly actual"
    assert (0xb71f0,"DeviceType") in dt, "@0xb71f0 membership yes"
    print(f"TASK5 DeviceType-CS x{len(dt)} @b71f0-membership={'yes' if (0xb71f0,'DeviceType') in dt else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-110)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("devtype111", d[0xb71e0:0xb7220]), ("intname111", d[0xb9d70:0xb9db0]), ("nextdevtype", d[0xb71f0:0xb7240])]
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
    print(f"FUZZ-DONE seed=0xAB cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane111)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; _UID no drift; DeviceType next=_ADR gap24; InternalName next=qcsubsys7180.sys gap26; "
              f"NextOfDeviceType@b7208 _ADR gap24 prev=DeviceType yes (same row); DeviceTypex1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
