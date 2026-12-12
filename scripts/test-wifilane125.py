#!/usr/bin/env python3
"""WIFILANE125 harness: GUID row FULL + SubC(2) row + NextOfGUID row + GUID census (stdlib only).

Basis quoted: scripts/test-wifilane124.py imported (lane124) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfGUID@0xb7330 (PDName) is next row of Task2 (recheck same row). SubC@0xbee60 is LAST U-run
(idx200/201): next=None plainly, gap n/a. No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB9), 12 cases cycling slices [0xb7310,0xb7320), [0xbdfe4,0xbee60),
[0xb7320,0xb7350) of base, mut_region kinds i%7, scratch tmp/phase-wifilane125/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane125"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane124 = _load("test_wifilane124", "test-wifilane124.py")
lane10 = lane124.lane10
uruns, mut_region, classifier_sanity = lane124.uruns, lane124.mut_region, lane124.classifier_sanity
FILES, BS = lane124.FILES, lane124.BS
VERDICT = "WIFILANE125-GUID1-SUBC2-FUZZ12-0VIOL"
GUID125_NEIGH = ((0xb7310,"NumPDs"),(0xb7330,"PDName"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB9, 12, 2.0, 45.0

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
    # Task1 NumPDs recheck
    _i, _p, nc, _n = neigh(U, 0xb7310)
    assert (nc[0],nc[1],nc[2]) == (0xb7310,0xb731c,"NumPDs") and len(nc[2]) == 6, "NumPDs == lane124 (drift headline)"
    print(f"TASK1 NumPDs @{hex(nc[0])} len{len(nc[2])} MATCH")
    # Task2 GUID row FULL
    gi, gp, gc, gn = neigh(U, 0xb7320)
    assert (gc[0],gc[1],gc[2]) == (0xb7320,0xb7328,"GUID") and len(gc[2]) == 4, "GUID row text/len4 exact (drift headline)"
    assert (gp, gn) == GUID125_NEIGH, "GUID prev/next exact (whole-file U-run order)"
    assert gp == (0xb7310,"NumPDs"), "GUID prev==NumPDs@0xb7310 yes exact"
    assert len(gn[1]) <= 60, "GUID next <=60c"
    gap_g = gn[0] - 0xb7320
    assert gap_g == 0x10 == 16, "gap GUID-next 0x10(16B) exact"
    print(f"TASK2 GUID {gc[2]!r} len4 prev@{hex(gp[0])} {gp[1]!r} prev==NumPDs={'yes' if gp==(0xb7310,'NumPDs') else 'no'} "
          f"next@{hex(gn[0])} {gn[1][:60]!r} gap={hex(gap_g)}({gap_g}B)")
    # Task3 SubC(2) row — LAST U-run: next=None plainly, gap n/a
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC2 is last U-run idx200/201 plainly actual"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC2 row text/len4 exact (drift headline)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC2 prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC2 next=None plainly actual (last U-run, no next); gap n/a"
    print(f"TASK3 SubC2 {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last U-run idx{si}) gap=n/a")
    # Task4 Next-of-GUID row (same row @0xb7330, re-derived via PDName neighbours)
    pi, pp2, pc2, pn2 = neigh(U, 0xb7330)
    assert pp2 == (0xb7320,"GUID"), "NextOfGUID prev==GUID@0xb7320 plainly actual (same row as Task2 next)"
    assert (pc2[0],pc2[1],pc2[2]) == (0xb7330,0xb733c,"PDName") and len(pc2[2]) == 6, "NextOfGUID row @0xb7330 text/len6 exact"
    assert pn2[0] == 0xb7378 and len(pn2[1]) == 64 and pn2[1].startswith("ca742bc3f7d8f262"), "PDName next==longhex64@0xb7378 (basis)"
    assert len(pc2[2]) <= 60, "NextOfGUID text <=60c"
    gap_p = 0xb7330 - 0xb7320
    assert gap_p == 0x10 == 16, "gap NextOfGUID-GUID 0x10(16B) exact"
    print(f"TASK4 NextOfGUID @{hex(pc2[0])} len6 {pc2[2]!r} prev@{hex(pp2[0])} {pp2[1]!r} prev==GUID={'yes' if pp2==(0xb7320,'GUID') else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 GUID census (containing CS)
    gg = [(s,t) for s,e,t in U if "GUID" in t]
    assert gg == [(0xb7320,"GUID")] and len(gg) == 1, "GUID-containing x1 exact plainly actual"
    assert (0xb7320,"GUID") in gg, "@0xb7320 membership yes"
    print(f"TASK5 GUID-CS x{len(gg)} @b7320-membership={'yes' if (0xb7320,'GUID') in gg else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-124)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("guid125", d[0xb7310:0xb7320]), ("subc2-125", d[0xbdfe4:0xbee60]), ("nextguid", d[0xb7320:0xb7350])]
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
    print(f"FUZZ-DONE seed=0xB9 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane125)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; NumPDs no drift; GUID next=PDName gap16; SubC2 next=None(last) gap=n/a; "
              f"NextOfGUID@b7330 PDName gap16 prev=GUID yes (same row); GUIDx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
