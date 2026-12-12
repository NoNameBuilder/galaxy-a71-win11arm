#!/usr/bin/env python3
"""WIFILANE29 harness: KmdfLibrary row + local row + pre-RPEN census (stdlib only).

Basis quoted: scripts/test-wifilane28.py imported (lane28) for FILES, REGION (start-in
[0x37fb0,0x38a10] x5 tokens), uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds),
classifier_sanity, BS. Method stated: censuses = uruns CS substring / exact-text; pre-RPEN
= uruns runs with start in [0x37000,0x37fb0). Neighbors = adjacent uruns file-order.

Task6 fuzz: Random(0x29), 12 cases cycling slices [0x37500,0x38b00) and [0x41900,0x41c00)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane29/. Checks: readback, classifier
sanity, uruns bound n*8<=len, region-start count bounded, elapsed<=2s, wall<=45s. Baseline
lane28 region count 5 asserted (seed flips 5->6 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane29"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane28 = _load("test_wifilane28", "test-wifilane28.py")
lane10 = lane28.lane10
uruns, mut_region, classifier_sanity = lane28.uruns, lane28.mut_region, lane28.classifier_sanity
FILES, BS, REGION = lane28.FILES, lane28.BS, lane28.REGION
VERDICT = "WIFILANE29-KMDF1-LOCAL1-PRERPEN10-FUZZ12-0VIOL"
KMDF_NEIGH = ((0x38a10, BS+"Device"+BS+"IPC"), (0x42118, "/&(0("))
LOCAL_NEIGH = ((0x37600, "Mappings"), (0x37fb0, BS+"Device"+BS+"RPEN"))
PRE_RPEN = [(0x37010,"pd_dump_charger_process.count"),(0x3705e,"Hpd_dump*sensor*.elf"),
 (0x37088,"pd_dump_sensor_process.count"),(0x370c8,"QCPD"),(0x370d8,"8998"),
 (0x370e8,"pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"),(0x37140,BS+"DosDevices"+BS),
 (0x375d8,"PathMappingKeyName"),(0x37600,"Mappings"),(0x37618,"local")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x29, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_region=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 region recheck
    reg = [(s,e,t) for s,e,t in U if 0x37fb0 <= s <= 0x38a10]
    assert len(reg) == expect_region, f"region count x{expect_region} (seed mutates this)"
    assert reg == REGION, "region x5 == lane28 tokens (drift headline)"
    print(f"TASK1 region x{len(reg)} offsets={[hex(s) for s,_,_ in reg]} MATCH")
    # Task2 KmdfLibrary row
    kp, kc, kn = neigh(U, 0x41b00)
    assert (kc[0],kc[1],kc[2]) == (0x41b00,0x41b16,"KmdfLibrary") and len(kc[2]) == 11, "KmdfLibrary row text/len11 exact (drift headline)"
    assert (kp, kn) == KMDF_NEIGH, "KmdfLibrary prev/next exact"
    assert len(kp[1]) <= 60 and len(kn[1]) <= 60, "Kmdf neighbors <=60c"
    gap = 0x41b00 - 0x38a10
    assert gap == 0x90f0 == 37104, "gap Kmdf-IPC 0x90f0(37104B) exact"
    print(f"TASK2 KmdfLibrary {kc[2]!r} len11 prev@{hex(kp[0])} {kp[1][:60]!r} next@{hex(kn[0])} {kn[1][:60]!r} gapKmdf-IPC={hex(gap)}({gap}B)")
    # Task3 Kmdf census
    kl = [(s,t) for s,e,t in U if "KmdfLibrary" in t]
    k = [(s,t) for s,e,t in U if "Kmdf" in t]
    assert kl == [(0x41b00,"KmdfLibrary")] and len(kl) == 1, "KmdfLibrary-containing x1 exact"
    assert k == [(0x41b00,"KmdfLibrary")] and len(k) == 1, "Kmdf-containing x1 exact"
    assert (0x41b00,"KmdfLibrary") in k, "own-row Kmdf membership yes"
    print(f"TASK3 KmdfLibrary-containing x{len(kl)} Kmdf-containing x{len(k)} own-row={'yes' if (0x41b00,'KmdfLibrary') in k else 'no'}:")
    for s,t in kl[:5]: print(f"  KMDFLIB {hex(s)} {t!r}")
    # Task4 local row
    lp, lc, ln = neigh(U, 0x37618)
    assert (lc[0],lc[1],lc[2]) == (0x37618,0x37622,"local") and len(lc[2]) == 5, "local row text/len5 exact (drift headline)"
    assert (lp, ln) == LOCAL_NEIGH, "local prev/next exact"
    assert len(lp[1]) <= 60 and len(ln[1]) <= 60, "local neighbors <=60c"
    lexact = [(s,t) for s,e,t in U if t == "local"]
    lcont = [(s,t) for s,e,t in U if "local" in t]
    assert lexact == [(0x37618,"local")] and len(lexact) == 1, "local-exact x1 exact (candidate confirmed)"
    assert lcont == [(0x37618,"local")] and len(lcont) == 1, "local-containing x1 exact"
    print(f"TASK4 local {lc[2]!r} len5 prev@{hex(lp[0])} {lp[1][:60]!r} next@{hex(ln[0])} {ln[1][:60]!r} "
          f"exact-x{len(lexact)} containing-x{len(lcont)}")
    # Task5 pre-RPEN region
    pre = [(s,t) for s,e,t in U if 0x37000 <= s < 0x37fb0]
    assert pre == PRE_RPEN and len(pre) == 10, "pre-RPEN start-in [0x37000,0x37fb0) x10 exact (offsets <=10)"
    print(f"TASK5 pre-RPEN x{len(pre)} offsets={[hex(s) for s,_ in pre]}:")
    for s,t in pre: print(f"  PRERPEN {hex(s)} {t!r}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("main", d[0x37500:0x38b00]), ("kmdf", d[0x41900:0x41c00])]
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
            nr = sum(1 for _s,_e,_enc,_t in U if "KmdfLibrary" in _t or "local" in _t)
            assert 0 <= nr <= len(U), "Kmdf/local slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x29 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated region count 5->6\n")
            check_census(expect_region=6)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane29)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; region5 no drift; Kmdf next='/&(0(' gap37104; Kmdf1/KmdfLib1; "
              f"local next=RPEN exact1/cont1; preRPEN10; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
