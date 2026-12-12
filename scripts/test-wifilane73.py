#!/usr/bin/env python3
"""WIFILANE73 harness: Sensors row + nTestMode row + _UID row + Sensors census (stdlib only).

Basis quoted: scripts/test-wifilane72.py imported (lane72) for FILES, SVC_TEXT/SENS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x73), 12 cases cycling slices [0x46df0,0x46e20), [0xb79c0,0xb7a00),
[0xb71d0,0xb71f0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane73/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane73"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane72 = _load("test_wifilane72", "test-wifilane72.py")
lane10 = lane72.lane10
uruns, mut_region, classifier_sanity = lane72.uruns, lane72.mut_region, lane72.classifier_sanity
FILES, BS, SVC_TEXT, SENS_TEXT = lane72.FILES, lane72.BS, lane72.SVC_TEXT, lane72.SENS_TEXT
VERDICT = "WIFILANE73-SENSORS1-NTESTMODE-FUZZ12-0VIOL"
DEP_TEXT = "Qualcomm(R) Subsystem Dependency Device"
SENS_NEIGH = ((0x46db0,SVC_TEXT),(0x46e50,DEP_TEXT))
NTEST73_NEIGH = ((0xb7968,"TFTP"),(0xb79f8,"DHMSS"))
UID_NEIGH = ((0xb71b8,"SurpriseRemovePD"),(0xb71f0,"DeviceType"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x73, 12, 2.0, 45.0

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
    # Task1 ServiceMgr recheck
    _i, _p, sc, _n = neigh(U, 0x46db0)
    assert (sc[0],sc[1],sc[2]) == (0x46db0,0x46df4,SVC_TEXT) and len(sc[2]) == 34, "ServiceMgr == lane72 (drift headline)"
    print(f"TASK1 ServiceMgr @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 Sensors row
    si, sp, sc2, sn = neigh(U, 0x46e00)
    assert (sc2[0],sc2[1],sc2[2]) == (0x46e00,0x46e4a,SENS_TEXT) and len(sc2[2]) == 37, "Sensors row text/len37 exact (drift headline)"
    assert (sp, sn) == SENS_NEIGH, "Sensors prev/next exact (U-run order)"
    assert sp == (0x46db0,SVC_TEXT), "Sensors prev==ServiceMgr@0x46db0 yes exact"
    assert len(sn[1]) <= 60, "Sensors next <=60c"
    gap_s = sn[0] - 0x46e00
    assert gap_s == 0x50 == 80, "gap Sensors-next 0x50(80B) exact"
    print(f"TASK2 Sensors {sc2[2]!r} len37 prev@{hex(sp[0])} {sp[1]!r} prev==ServiceMgr={'yes' if sp==(0x46db0,SVC_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 nTestMode row
    ni, np_, nc, nn = neigh(U, 0xb79de)
    assert (nc[0],nc[1],nc[2]) == (0xb79de,0xb79f0,"nTestMode") and len(nc[2]) == 9, "nTestMode row text/len9 exact (drift headline)"
    assert (np_, nn) == NTEST73_NEIGH, "nTestMode prev/next exact"
    assert np_ == (0xb7968,"TFTP"), "nTestMode prev==TFTP@0xb7968 yes exact"
    assert len(nn[1]) <= 60, "nTestMode next <=60c"
    gap_n = nn[0] - 0xb79de
    assert gap_n == 0x1a == 26, "gap nTestMode-next 0x1a(26B) exact"
    print(f"TASK3 nTestMode {nc[2]!r} len9 prev@{hex(np_[0])} {np_[1]!r} prev==TFTP={'yes' if np_==(0xb7968,'TFTP') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task4 _UID row
    ui, up, uc, un = neigh(U, 0xb71e0)
    assert (uc[0],uc[1],uc[2]) == (0xb71e0,0xb71e8,"_UID") and len(uc[2]) == 4, "_UID row @0xb71e0 text/len4 exact"
    assert (up, un) == UID_NEIGH, "_UID prev/next exact"
    assert un == (0xb71f0,"DeviceType"), "_UID next==DeviceType@0xb71f0 yes exact"
    assert len(up[1]) <= 60, "_UID prev <=60c"
    gap_u = 0xb71f0 - 0xb71e0
    assert gap_u == 0x10 == 16, "gap DeviceType-UID 0x10(16B) exact"
    print(f"TASK4 UIDprev @{hex(uc[0])} len4 {uc[2]!r} prev@{hex(up[0])} {up[1][:60]!r} "
          f"next@{hex(un[0])} {un[1]!r} next==DeviceType={'yes' if un==(0xb71f0,'DeviceType') else 'no'} gap={hex(gap_u)}({gap_u}B)")
    # Task5 Sensors Subsystem census
    se = [(s,t) for s,e,t in U if "Sensors Subsystem" in t]
    assert se == [(0x46e00,SENS_TEXT)] and len(se) == 1, "Sensors-containing x1 exact (candidate x1 confirmed)"
    assert (0x46e00,SENS_TEXT) in se, "@0x46e00 membership yes"
    print(f"TASK5 Sensors-CS x{len(se)} @46e00-membership={'yes' if (0x46e00,SENS_TEXT) in se else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-72)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("sensors", d[0x46df0:0x46e20]), ("ntest", d[0xb79c0:0xb7a00]), ("uid", d[0xb71d0:0xb71f0])]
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
    print(f"FUZZ-DONE seed=0x73 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane73)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ServiceMgr no drift; Sensors next=Dependency gap80; nTestMode next=DHMSS gap26; "
              f"UIDprev@b71e0 gap16 next=DeviceType yes; Sensorsx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
