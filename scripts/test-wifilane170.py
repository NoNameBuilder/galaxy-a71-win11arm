#!/usr/bin/env python3
"""WIFILANE170 harness: Name row FULL + SubC-last recheck + NextOfName row + Name census (stdlib only).

Basis quoted: scripts/test-wifilane169.py imported (lane169) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfName@0xb9930 (data) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xE6), 12 cases cycling slices [0xb990f,0xb9922), [0xbdfe4,0xbee60),
[0xb9922,0xb9952) of base, mut_region kinds i%7, scratch tmp/phase-wifilane170/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane170"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane169 = _load("test_wifilane169", "test-wifilane169.py")
lane10 = lane169.lane10
uruns, mut_region, classifier_sanity = lane169.uruns, lane169.mut_region, lane169.classifier_sanity
FILES, BS = lane169.FILES, lane169.BS
VERDICT = "WIFILANE170-NAME9-SUBCLAST170-FUZZ12-0VIOL"
NAME170_NEIGH = ((0xb990f,"Data"),(0xb9930,"data"))
NAME170_CENSUS = [(0x36d18,"QMIDeviceName"),(0x375d8,"PathMappingKeyName"),(0xb7330,"PDName"),(0xb9922,"Name"),(0xb99ce,"Name"),(0xb9a08,"Name"),(0xb9c8e,"CompanyName"),(0xb9d92,"InternalName"),(0xb9ece,"ProductName")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xE6, 12, 2.0, 45.0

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
    # Task1 Data recheck
    _i, _p, dc, _n = neigh(U, 0xb990f)
    assert (dc[0],dc[1],dc[2]) == (0xb990f,0xb9917,"Data") and len(dc[2]) == 4, "Data == lane169 (drift headline)"
    print(f"TASK1 Data @{hex(dc[0])} len{len(dc[2])} MATCH")
    # Task2 Name row FULL
    ni, np_, nc, nn = neigh(U, 0xb9922)
    assert (nc[0],nc[1],nc[2]) == (0xb9922,0xb992a,"Name") and len(nc[2]) == 4, "Name row text/len4 exact (drift headline)"
    assert (np_, nn) == NAME170_NEIGH, "Name prev/next exact (whole-file U-run order)"
    assert np_ == (0xb990f,"Data"), "Name prev==Data@0xb990f yes exact"
    assert len(nn[1]) <= 60, "Name next <=60c"
    gap_n = nn[0] - 0xb9922
    assert gap_n == 0xe == 14, "gap Name-next 0xe(14B) exact"
    print(f"TASK2 Name {nc[2]!r} len4 prev@{hex(np_[0])} {np_[1]!r} prev==Data={'yes' if np_==(0xb990f,'Data') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task3 SubC-last recheck (lane169 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-169 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane169 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-Name row (same row @0xb9930, re-derived via data neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb9930)
    assert dp2 == (0xb9922,"Name"), "NextOfName prev==Name@0xb9922 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb9930,0xb9938,"data") and len(dc2[2]) == 4, "NextOfName row @0xb9930 text/len4 exact"
    assert dn2 == (0xb9958,"data"), "data next==data@0xb9958 (basis)"
    assert len(dc2[2]) <= 60, "NextOfName text <=60c"
    gap_d = 0xb9930 - 0xb9922
    assert gap_d == 0xe == 14, "gap NextOfName-Name 0xe(14B) exact"
    print(f"TASK4 NextOfName @{hex(dc2[0])} len4 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==Name={'yes' if dp2==(0xb9922,'Name') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 Name census (containing CS)
    nn_ = [(s,t) for s,e,t in U if "Name" in t]
    assert nn_ == NAME170_CENSUS and len(nn_) == 9, "Name-containing x9 exact plainly actual"
    assert (0xb9922,"Name") in nn_, "@0xb9922 membership yes"
    print(f"TASK5 Name-CS x{len(nn_)} @b9922-membership={'yes' if (0xb9922,'Name') in nn_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-169)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("name170", d[0xb990f:0xb9922]), ("subcl170", d[0xbdfe4:0xbee60]), ("nextname", d[0xb9922:0xb9952])]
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
    print(f"FUZZ-DONE seed=0xE6 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane170)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Data no drift; Name next=data gap14; SubClast next=None gap=n/a; "
              f"NextOfName@b9930 data gap14 prev=Name yes (same row); Namex9; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
