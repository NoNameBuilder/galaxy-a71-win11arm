#!/usr/bin/env python3
"""WIFILANE129 harness: Interfaces row FULL + SubC-last recheck + NextOfInterfaces row + census (stdlib only).

Basis quoted: scripts/test-wifilane128.py imported (lane128) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfInterfaces@0xb7428 (\\Device\\SUBSYS_SCSS) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xBD), 12 cases cycling slices [0xb7400,0xb7410), [0xbdfe4,0xbee60),
[0xb7410,0xb7440) of base, mut_region kinds i%7, scratch tmp/phase-wifilane129/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane129"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane128 = _load("test_wifilane128", "test-wifilane128.py")
lane10 = lane128.lane10
uruns, mut_region, classifier_sanity = lane128.uruns, lane128.mut_region, lane128.classifier_sanity
FILES, BS = lane128.FILES, lane128.BS
DEVSCSS_TEXT = BS+"Device"+BS+"SUBSYS_SCSS"
VERDICT = "WIFILANE129-INTERF1-SUBCLAST129-FUZZ12-0VIOL"
INT129_NEIGH = ((0xb7400,"RPEC"),(0xb7428,DEVSCSS_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xBD, 12, 2.0, 45.0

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
    # Task1 RPEC recheck
    _i, _p, rc, _n = neigh(U, 0xb7400)
    assert (rc[0],rc[1],rc[2]) == (0xb7400,0xb7408,"RPEC") and len(rc[2]) == 4, "RPEC == lane128 (drift headline)"
    print(f"TASK1 RPEC @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 Interfaces row FULL
    ii, ip, ic, inn = neigh(U, 0xb7410)
    assert (ic[0],ic[1],ic[2]) == (0xb7410,0xb7424,"Interfaces") and len(ic[2]) == 10, "Interfaces row text/len10 exact (drift headline)"
    assert (ip, inn) == INT129_NEIGH, "Interfaces prev/next exact (whole-file U-run order)"
    assert ip == (0xb7400,"RPEC"), "Interfaces prev==RPEC@0xb7400 yes exact"
    assert len(inn[1]) <= 60, "Interfaces next <=60c"
    gap_i = inn[0] - 0xb7410
    assert gap_i == 0x18 == 24, "gap Interfaces-next 0x18(24B) exact"
    print(f"TASK2 Interfaces {ic[2]!r} len10 prev@{hex(ip[0])} {ip[1]!r} prev==RPEC={'yes' if ip==(0xb7400,'RPEC') else 'no'} "
          f"next@{hex(inn[0])} {inn[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task3 SubC-last recheck (lane128 token actuals)
    si, sp, sc, sn = neigh(U, 0xbee60)
    assert si == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-128 basis)"
    assert (sc[0],sc[1],sc[2]) == (0xbee60,0xbee68,"SubC") and len(sc[2]) == 4, "SubC-last row text/len4 exact (lane128 token)"
    assert sp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert sn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==QualcommIn={'yes' if sp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{si}/201) gap=n/a MATCH")
    # Task4 Next-of-Interfaces row (same row @0xb7428, re-derived via DeviceSCSS neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb7428)
    assert dp2 == (0xb7410,"Interfaces"), "NextOfInterfaces prev==Interfaces@0xb7410 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb7428,0xb744e,DEVSCSS_TEXT) and len(dc2[2]) == 19, "NextOfInterfaces row @0xb7428 text/len19 exact"
    assert dn2 == (0xb7450,"SCSS"), "DeviceSCSS next==SCSS (basis)"
    assert len(dc2[2]) <= 60, "NextOfInterfaces text <=60c"
    gap_d = 0xb7428 - 0xb7410
    assert gap_d == 0x18 == 24, "gap NextOfInterfaces-Interfaces 0x18(24B) exact"
    print(f"TASK4 NextOfInterfaces @{hex(dc2[0])} len19 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==Interfaces={'yes' if dp2==(0xb7410,'Interfaces') else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 Interfaces census (containing CS)
    ff = [(s,t) for s,e,t in U if "Interfaces" in t]
    assert ff == [(0xb7410,"Interfaces")] and len(ff) == 1, "Interfaces-containing x1 exact plainly actual"
    assert (0xb7410,"Interfaces") in ff, "@0xb7410 membership yes"
    print(f"TASK5 Interfaces-CS x{len(ff)} @b7410-membership={'yes' if (0xb7410,'Interfaces') in ff else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-128)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("interfaces129", d[0xb7400:0xb7410]), ("subcl129", d[0xbdfe4:0xbee60]), ("nextinterfaces", d[0xb7410:0xb7440])]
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
    print(f"FUZZ-DONE seed=0xBD cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane129)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; RPEC no drift; Interfaces next=DeviceSCSS gap24; SubClast next=None gap=n/a; "
              f"NextOfInterfaces@b7428 DeviceSCSS gap24 prev=Interfaces yes (same row); Interfacesx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
