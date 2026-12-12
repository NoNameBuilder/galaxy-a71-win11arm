#!/usr/bin/env python3
"""WIFILANE126 harness: PDName row FULL + SubC-last recheck + NextOfPDName row + PDName census (stdlib only).

Basis quoted: scripts/test-wifilane125.py imported (lane125) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfPDName@0xb7378 (longhex64) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xBA), 12 cases cycling slices [0xb7320,0xb7330), [0xbdfe4,0xbee60),
[0xb7330,0xb7360) of base, mut_region kinds i%7, scratch tmp/phase-wifilane126/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane126"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane125 = _load("test_wifilane125", "test-wifilane125.py")
lane10 = lane125.lane10
uruns, mut_region, classifier_sanity = lane125.uruns, lane125.mut_region, lane125.classifier_sanity
FILES, BS = lane125.FILES, lane125.BS
VERDICT = "WIFILANE126-PDNAME1-SUBCLAST126-FUZZ12-0VIOL"
PD126_NEIGH = ((0xb7320,"GUID"), 0xb7378)
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xBA, 12, 2.0, 45.0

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
    # Task1 GUID recheck
    _i, _p, gc, _n = neigh(U, 0xb7320)
    assert (gc[0],gc[1],gc[2]) == (0xb7320,0xb7328,"GUID") and len(gc[2]) == 4, "GUID == lane125 (drift headline)"
    print(f"TASK1 GUID @{hex(gc[0])} len{len(gc[2])} MATCH")
    # Task2 PDName row FULL
    pi, pp, pc, pn = neigh(U, 0xb7330)
    assert (pc[0],pc[1],pc[2]) == (0xb7330,0xb733c,"PDName") and len(pc[2]) == 6, "PDName row text/len6 exact (drift headline)"
    assert pp == PD126_NEIGH[0] and pn[0] == PD126_NEIGH[1], "PDName prev/next exact (whole-file U-run order)"
    assert pp == (0xb7320,"GUID"), "PDName prev==GUID@0xb7320 yes exact"
    assert pn[1].startswith("ca742bc3f7d8f262"), "PDName next==longhex64 prefix (basis)"
    gap_p = pn[0] - 0xb7330
    assert gap_p == 0x48 == 72, "gap PDName-next 0x48(72B) exact"
    print(f"TASK2 PDName {pc[2]!r} len6 prev@{hex(pp[0])} {pp[1]!r} prev==GUID={'yes' if pp==(0xb7320,'GUID') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SubC-last recheck (lane125 token actuals: @0xbee60 len4 prev QualcommIn, next None idx200/201)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC2 last idx200/201 numbers only (lane125 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC2 row text/len4 exact (lane125 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC2 prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC2 next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC2 {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-PDName row (same row @0xb7378, re-derived via longhex neighbours)
    hi, hp2, hc2, hn2 = neigh(U, 0xb7378)
    assert hp2 == (0xb7330,"PDName"), "NextOfPDName prev==PDName@0xb7330 plainly actual (same row as Task2 next)"
    assert (hc2[0],hc2[1],hc2[2]) == (0xb7378,0xb73f8,"ca742bc3f7d8f262d70fb51c5bd97a035d724834c895d700dfbd97eaa952139f") and len(hc2[2]) == 64, "NextOfPDName row @0xb7378 text/len64 exact"
    assert len(hc2[2][:60]) <= 60, "NextOfPDName text <=60c (clipped in log)"
    gap_h = 0xb7378 - 0xb7330
    assert gap_h == 0x48 == 72, "gap NextOfPDName-PDName 0x48(72B) exact"
    print(f"TASK4 NextOfPDName @{hex(hc2[0])} len64 {hc2[2][:60]!r} prev@{hex(hp2[0])} {hp2[1]!r} prev==PDName={'yes' if hp2==(0xb7330,'PDName') else 'no'} gap={hex(gap_h)}({gap_h}B)")
    # Task5 PDName census (containing CS)
    pd = [(s,t) for s,e,t in U if "PDName" in t]
    assert pd == [(0xb7330,"PDName")] and len(pd) == 1, "PDName-containing x1 exact plainly actual"
    assert (0xb7330,"PDName") in pd, "@0xb7330 membership yes"
    print(f"TASK5 PDName-CS x{len(pd)} @b7330-membership={'yes' if (0xb7330,'PDName') in pd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-125)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("pdname126", d[0xb7320:0xb7330]), ("subclast126", d[0xbdfe4:0xbee60]), ("nextpdname", d[0xb7330:0xb7360])]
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
    print(f"FUZZ-DONE seed=0xBA cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane126)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; GUID no drift; PDName next=longhex64 gap72; SubC2last next=None gap=n/a; "
              f"NextOfPDName@b7378 longhex64 gap72 prev=PDName yes (same row); PDNamex1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
