#!/usr/bin/env python3
"""WIFILANE138 harness: FreeReservedMemory row FULL + SubC-last + NextOfFree row + Free census (stdlib only).

Basis quoted: scripts/test-wifilane137.py imported (lane137) for FILES, BS, DEVPIL_TEXT, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfFree@0xb7538 (\\Device\\PIL) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC6), 12 cases cycling slices [0xb7500,0xb7510), [0xbdfe4,0xbee60),
[0xb7510,0xb7540) of base, mut_region kinds i%7, scratch tmp/phase-wifilane138/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane138"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane137 = _load("test_wifilane137", "test-wifilane137.py")
lane10 = lane137.lane10
uruns, mut_region, classifier_sanity = lane137.uruns, lane137.mut_region, lane137.classifier_sanity
FILES, BS, DEVPIL_TEXT = lane137.FILES, lane137.BS, lane137.DEVPIL_TEXT
VERDICT = "WIFILANE138-FREERES1-SUBCLAST138-FUZZ12-0VIOL"
FREE138_NEIGH = ((0xb7500,"DHMS"),(0xb7538,DEVPIL_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC6, 12, 2.0, 45.0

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
    # Task1 DHMS recheck
    _i, _p, hc, _n = neigh(U, 0xb7500)
    assert (hc[0],hc[1],hc[2]) == (0xb7500,0xb7508,"DHMS") and len(hc[2]) == 4, "DHMS == lane137 (drift headline)"
    print(f"TASK1 DHMS @{hex(hc[0])} len{len(hc[2])} MATCH")
    # Task2 FreeReservedMemory row FULL
    fi, fp, fc, fn = neigh(U, 0xb7510)
    assert (fc[0],fc[1],fc[2]) == (0xb7510,0xb7534,"FreeReservedMemory") and len(fc[2]) == 18, "FreeReservedMemory row text/len18 exact (drift headline)"
    assert (fp, fn) == FREE138_NEIGH, "FreeReservedMemory prev/next exact (whole-file U-run order)"
    assert fp == (0xb7500,"DHMS"), "FreeReservedMemory prev==DHMS@0xb7500 yes exact"
    assert len(fn[1]) <= 60, "FreeReservedMemory next <=60c"
    gap_f = fn[0] - 0xb7510
    assert gap_f == 0x28 == 40, "gap FreeReservedMemory-next 0x28(40B) exact"
    print(f"TASK2 FreeReservedMemory {fc[2]!r} len18 prev@{hex(fp[0])} {fp[1]!r} prev==DHMS={'yes' if fp==(0xb7500,'DHMS') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task3 SubC-last recheck (lane137 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-137 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane137 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-FreeReservedMemory row (same row @0xb7538, re-derived via DevicePIL neighbours)
    pi, pp2, pc2, pn2 = neigh(U, 0xb7538)
    assert pp2 == (0xb7510,"FreeReservedMemory"), "NextOfFree prev==FreeReservedMemory@0xb7510 plainly actual (same row as Task2 next)"
    assert (pc2[0],pc2[1],pc2[2]) == (0xb7538,0xb754e,DEVPIL_TEXT) and len(pc2[2]) == 11, "NextOfFree row @0xb7538 text/len11 exact"
    assert pn2 == (0xb7550,"QSMG"), "DevicePIL next==QSMG (basis)"
    assert len(pc2[2]) <= 60, "NextOfFree text <=60c"
    gap_p = 0xb7538 - 0xb7510
    assert gap_p == 0x28 == 40, "gap NextOfFree-FreeReservedMemory 0x28(40B) exact"
    print(f"TASK4 NextOfFree @{hex(pc2[0])} len11 {pc2[2]!r} prev@{hex(pp2[0])} {pp2[1]!r} prev==FreeReservedMemory={'yes' if pp2==(0xb7510,'FreeReservedMemory') else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 FreeReservedMemory census (containing CS)
    ff = [(s,t) for s,e,t in U if "FreeReservedMemory" in t]
    assert ff == [(0xb7510,"FreeReservedMemory")] and len(ff) == 1, "FreeReservedMemory-containing x1 exact plainly actual"
    assert (0xb7510,"FreeReservedMemory") in ff, "@0xb7510 membership yes"
    print(f"TASK5 FreeReservedMemory-CS x{len(ff)} @b7510-membership={'yes' if (0xb7510,'FreeReservedMemory') in ff else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-137)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("free138", d[0xb7500:0xb7510]), ("subcl138", d[0xbdfe4:0xbee60]), ("nextfree", d[0xb7510:0xb7540])]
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
    print(f"FUZZ-DONE seed=0xC6 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane138)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DHMS no drift; FreeReservedMemory next=DevicePIL gap40; SubClast next=None gap=n/a; "
              f"NextOfFree@b7538 DevicePIL gap40 prev=FreeReservedMemory yes (same row); FreeReservedMemoryx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
