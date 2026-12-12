#!/usr/bin/env python3
"""WIFILANE59 harness: run@0x42118 + CDSP row + NumPDs row + CDSP census (stdlib only).

Basis quoted: scripts/test-wifilane58.py imported (lane58) for FILES, CDSP_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x59), 12 cases cycling slices [0x42100,0x42140), [0xb7680,0xb76c0),
[0xb7300,0xb7340) of base, mut_region kinds i%7, scratch tmp/phase-wifilane59/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane59"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane58 = _load("test_wifilane58", "test-wifilane58.py")
lane10 = lane58.lane10
uruns, mut_region, classifier_sanity = lane58.uruns, lane58.mut_region, lane58.classifier_sanity
FILES, BS, CDSP_TEXT = lane58.FILES, lane58.BS, lane58.CDSP_TEXT
VERDICT = "WIFILANE59-RUN42118-CDSP1-FUZZ12-0VIOL"
RUN_NEIGH = ((0x41b00,"KmdfLibrary"),(0x4217e,"CH*DJ"))
CDSP_NEIGH = ((0xb75a0,"SpssRestartEnabled"),(0xb76c0,"CDSP"))
NUMPDS_NEIGH = ((0xb7300,"PDInfo"),(0xb7320,"GUID"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x59, 12, 2.0, 45.0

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
    # Task1 KmdfLibrary recheck
    _i, _p, kc, _n = neigh(U, 0x41b00)
    assert (kc[0],kc[1],kc[2]) == (0x41b00,0x41b16,"KmdfLibrary") and len(kc[2]) == 11, "KmdfLibrary == lane58 (drift headline)"
    print(f"TASK1 KmdfLibrary @{hex(kc[0])} len{len(kc[2])} MATCH")
    # Task2 run@0x42118
    ri, rp, rc, rn = neigh(U, 0x42118)
    assert (rc[0],rc[1],rc[2]) == (0x42118,0x42122,"/&(0(") and len(rc[2]) == 5, "run /&(0( text/len5 exact (lane58 next-token, drift headline)"
    assert (rp, rn) == RUN_NEIGH, "run prev/next exact (U-run order)"
    assert rp == (0x41b00,"KmdfLibrary"), "run prev==KmdfLibrary@0x41b00 yes exact"
    assert len(rn[1]) <= 60, "run next <=60c"
    gap_r = rn[0] - 0x42118
    assert gap_r == 0x66 == 102, "gap run-next 0x66(102B) exact"
    print(f"TASK2 run {rc[2]!r} len5 prev@{hex(rp[0])} {rp[1]!r} prev==Kmdf={'yes' if rp==(0x41b00,'KmdfLibrary') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 CDSP row
    ci, cp, cc, cn = neigh(U, 0xb7696)
    assert (cc[0],cc[1],cc[2]) == (0xb7696,0xb76be,CDSP_TEXT) and len(cc[2]) == 20, "CDSP row text/len20 exact (drift headline, decoded verbatim)"
    assert (cp, cn) == CDSP_NEIGH, "CDSP prev/next exact"
    assert cp == (0xb75a0,"SpssRestartEnabled"), "CDSP prev==SpssRestart@0xb75a0 yes exact"
    assert len(cn[1]) <= 60, "CDSP next <=60c"
    gap_c = cn[0] - 0xb7696
    assert gap_c == 0x2a == 42, "gap CDSP-next 0x2a(42B) exact"
    print(f"TASK3 CDSP {cc[2]!r} len20 prev@{hex(cp[0])} {cp[1]!r} prev==SpssRestart={'yes' if cp==(0xb75a0,'SpssRestartEnabled') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 NumPDs row
    ni, np_, nc_, nn = neigh(U, 0xb7310)
    assert (nc_[0],nc_[1],nc_[2]) == (0xb7310,0xb731c,"NumPDs") and len(nc_[2]) == 6, "NumPDs row @0xb7310 text/len6 exact"
    assert (np_, nn) == NUMPDS_NEIGH, "NumPDs prev/next exact"
    assert nn == (0xb7320,"GUID"), "NumPDs next==GUID@0xb7320 yes exact"
    assert len(np_[1]) <= 60, "NumPDs prev <=60c"
    gap_n = 0xb7320 - 0xb7310
    assert gap_n == 0x10 == 16, "gap GUID-NumPDs 0x10(16B) exact"
    print(f"TASK4 NumPDs @{hex(nc_[0])} len6 {nc_[2]!r} prev@{hex(np_[0])} {np_[1][:60]!r} "
          f"next@{hex(nn[0])} {nn[1]!r} next==GUID={'yes' if nn==(0xb7320,'GUID') else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 SUBSYS_CDSP census
    cd = [(s,t) for s,e,t in U if "SUBSYS_CDSP" in t]
    assert cd == [(0xb7696,CDSP_TEXT)] and len(cd) == 1, "SUBSYS_CDSP-containing x1 exact plainly actual"
    print(f"TASK5 SUBSYS_CDSP-CS x{len(cd)} offsets={[hex(s) for s,_ in cd]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-58)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("run42118", d[0x42100:0x42140]), ("cdsp", d[0xb7680:0xb76c0]), ("numpds", d[0xb7300:0xb7340])]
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
    print(f"FUZZ-DONE seed=0x59 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane59)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Kmdf no drift; run42118 next=CHDJ gap102; CDSP next=CDSP gap42; "
              f"NumPDs@b7310 gap16 next=GUID yes; CDSPx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
