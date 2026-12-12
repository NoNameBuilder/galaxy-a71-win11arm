#!/usr/bin/env python3
"""WIFILANE58 harness: KmdfLibrary row + SpssRestart row + GUID row + Kmdf census (stdlib only).

Basis quoted: scripts/test-wifilane57.py imported (lane57) for FILES, IPC_TEXT, uruns (maximal
UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors =
adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x58), 12 cases cycling slices [0x41af0,0x41b40), [0xb7580,0xb75d0),
[0xb7310,0xb7350) of base, mut_region kinds i%7, scratch tmp/phase-wifilane58/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane58"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane57 = _load("test_wifilane57", "test-wifilane57.py")
lane10 = lane57.lane10
uruns, mut_region, classifier_sanity = lane57.uruns, lane57.mut_region, lane57.classifier_sanity
FILES, BS, IPC_TEXT = lane57.FILES, lane57.BS, lane57.IPC_TEXT
VERDICT = "WIFILANE58-KMDF1-SPASSRESTART-FUZZ12-0VIOL"
CDSP_TEXT = "n"+BS+"Device"+BS+"SUBSYS_CDSP"
KMDF_NEIGH = ((0x38a10,IPC_TEXT),(0x42118,"/&(0("))
SPSSRE_NEIGH = ((0xb7588,"SPSS"),(0xb7696,CDSP_TEXT))
GUID_NEIGH = ((0xb7310,"NumPDs"),(0xb7330,"PDName"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x58, 12, 2.0, 45.0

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
    # Task1 IPC recheck
    _i, _p, ic, _n = neigh(U, 0x38a10)
    assert (ic[0],ic[1],ic[2]) == (0x38a10,0x38a26,IPC_TEXT) and len(ic[2]) == 11, "IPC == lane57 (drift headline)"
    print(f"TASK1 IPC @{hex(ic[0])} len{len(ic[2])} MATCH")
    # Task2 KmdfLibrary row
    ki, kp, kc, kn = neigh(U, 0x41b00)
    assert (kc[0],kc[1],kc[2]) == (0x41b00,0x41b16,"KmdfLibrary") and len(kc[2]) == 11, "KmdfLibrary row text/len11 exact (drift headline)"
    assert (kp, kn) == KMDF_NEIGH, "Kmdf prev/next exact (U-run order)"
    assert kp == (0x38a10,IPC_TEXT), "Kmdf prev==IPC@0x38a10 yes exact"
    assert len(kn[1]) <= 60, "Kmdf next <=60c"
    gap_k = kn[0] - 0x41b00
    assert gap_k == 0x618 == 1560, "gap Kmdf-next 0x618(1560B) exact"
    print(f"TASK2 KmdfLibrary {kc[2]!r} len11 prev@{hex(kp[0])} {kp[1]!r} prev==IPC={'yes' if kp==(0x38a10,IPC_TEXT) else 'no'} "
          f"next@{hex(kn[0])} {kn[1][:60]!r} gap={hex(gap_k)}({gap_k}B)")
    # Task3 SpssRestartEnabled row
    si, sp, sc, sn = neigh(U, 0xb75a0)
    assert (sc[0],sc[1],sc[2]) == (0xb75a0,0xb75c4,"SpssRestartEnabled") and len(sc[2]) == 18, "SpssRestart row text/len18 exact (drift headline)"
    assert (sp, sn) == SPSSRE_NEIGH, "SpssRestart prev/next exact"
    assert sp == (0xb7588,"SPSS"), "SpssRestart prev==SPSSshort@0xb7588 yes exact"
    assert len(sn[1]) <= 60, "SpssRestart next <=60c"
    gap_s = sn[0] - 0xb75a0
    assert gap_s == 0xf6 == 246, "gap SpssRestart-next 0xf6(246B) exact"
    print(f"TASK3 SpssRestart {sc[2]!r} len18 prev@{hex(sp[0])} {sp[1]!r} prev==SPSSshort={'yes' if sp==(0xb7588,'SPSS') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 GUID row
    gi, gp, gc, gn = neigh(U, 0xb7320)
    assert (gc[0],gc[1],gc[2]) == (0xb7320,0xb7328,"GUID") and len(gc[2]) == 4, "GUID row @0xb7320 text/len4 exact"
    assert (gp, gn) == GUID_NEIGH, "GUID prev/next exact"
    assert gn == (0xb7330,"PDName"), "GUID next==PDName@0xb7330 yes exact"
    assert len(gp[1]) <= 60, "GUID prev <=60c"
    gap_g = 0xb7330 - 0xb7320
    assert gap_g == 0x10 == 16, "gap PDName-GUID 0x10(16B) exact"
    print(f"TASK4 GUID @{hex(gc[0])} len4 {gc[2]!r} prev@{hex(gp[0])} {gp[1][:60]!r} "
          f"next@{hex(gn[0])} {gn[1]!r} next==PDName={'yes' if gn==(0xb7330,'PDName') else 'no'} gap={hex(gap_g)}({gap_g}B)")
    # Task5 Kmdf census
    km = [(s,t) for s,e,t in U if "KmdfLibrary" in t]
    assert km == [(0x41b00,"KmdfLibrary")] and len(km) == 1, "KmdfLibrary-containing x1 exact (candidate x1 confirmed)"
    assert (0x41b00,"KmdfLibrary") in km, "@0x41b00 membership yes"
    print(f"TASK5 Kmdf-CS x{len(km)} @41b00-membership={'yes' if (0x41b00,'KmdfLibrary') in km else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-57)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("kmdf", d[0x41af0:0x41b40]), ("spssre", d[0xb7580:0xb75d0]), ("guid", d[0xb7310:0xb7350])]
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
    print(f"FUZZ-DONE seed=0x58 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane58)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; IPC no drift; Kmdf next=weird gap1560; SpssRe next=CDSPdev gap246; "
              f"GUID@b7320 gap16 next=PDName yes; Kmdfx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
