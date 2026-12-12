#!/usr/bin/env python3
"""WIFILANE143 harness: SpssRestartEnabled row FULL + SubC-last + NextOfSpssRestart + census (stdlib only).

Basis quoted: scripts/test-wifilane142.py imported (lane142) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfSpssRestart@0xb7696 (n\Device\SUBSYS_CDSP) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xCB), 12 cases cycling slices [0xb7588,0xb75a0), [0xbdfe4,0xbee60),
[0xb75a0,0xb75d0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane143/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane143"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane142 = _load("test_wifilane142", "test-wifilane142.py")
lane10 = lane142.lane10
uruns, mut_region, classifier_sanity = lane142.uruns, lane142.mut_region, lane142.classifier_sanity
FILES, BS = lane142.FILES, lane142.BS
NCDSP_TEXT = "n"+BS+"Device"+BS+"SUBSYS_CDSP"
VERDICT = "WIFILANE143-SPSRST1-SUBCLAST143-FUZZ12-0VIOL"
SPS143_NEIGH = ((0xb7588,"SPSS"),(0xb7696,NCDSP_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xCB, 12, 2.0, 45.0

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
    # Task1 SPSS recheck
    _i, _p, sc, _n = neigh(U, 0xb7588)
    assert (sc[0],sc[1],sc[2]) == (0xb7588,0xb7590,"SPSS") and len(sc[2]) == 4, "SPSS == lane142 (drift headline)"
    print(f"TASK1 SPSS @{hex(sc[0])} len{len(sc[2])} MATCH")
    # Task2 SpssRestartEnabled row FULL
    ri, rp, rc, rn = neigh(U, 0xb75a0)
    assert (rc[0],rc[1],rc[2]) == (0xb75a0,0xb75c4,"SpssRestartEnabled") and len(rc[2]) == 18, "SpssRestartEnabled row text/len18 exact (drift headline)"
    assert (rp, rn) == SPS143_NEIGH, "SpssRestartEnabled prev/next exact (whole-file U-run order)"
    assert rp == (0xb7588,"SPSS"), "SpssRestartEnabled prev==SPSS@0xb7588 yes exact"
    assert len(rn[1]) <= 60, "SpssRestartEnabled next <=60c"
    gap_r = rn[0] - 0xb75a0
    assert gap_r == 0xf6 == 246, "gap SpssRestartEnabled-next 0xf6(246B) exact"
    print(f"TASK2 SpssRestartEnabled {rc[2]!r} len18 prev@{hex(rp[0])} {rp[1]!r} prev==SPSS={'yes' if rp==(0xb7588,'SPSS') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 SubC-last recheck (lane142 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-142 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane142 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-SpssRestartEnabled row (same row @0xb7696, re-derived via n\Device\SUBSYS_CDSP neighbours)
    ni, np2, nc2, nn2 = neigh(U, 0xb7696)
    assert np2 == (0xb75a0,"SpssRestartEnabled"), "NextOfSpssRestart prev==SpssRestartEnabled@0xb75a0 plainly actual (same row as Task2 next)"
    assert (nc2[0],nc2[1],nc2[2]) == (0xb7696,0xb76be,NCDSP_TEXT) and len(nc2[2]) == 20, "NextOfSpssRestart row @0xb7696 text/len20 exact"
    assert nn2 == (0xb76c0,"CDSP"), "n\\Device\\SUBSYS_CDSP next==CDSP (basis)"
    assert len(nc2[2]) <= 60, "NextOfSpssRestart text <=60c"
    gap_n = 0xb7696 - 0xb75a0
    assert gap_n == 0xf6 == 246, "gap NextOfSpssRestart-SpssRestartEnabled 0xf6(246B) exact"
    print(f"TASK4 NextOfSpssRestart @{hex(nc2[0])} len20 {nc2[2]!r} prev@{hex(np2[0])} {np2[1]!r} prev==SpssRestartEnabled={'yes' if np2==(0xb75a0,'SpssRestartEnabled') else 'no'} gap={hex(gap_n)}({gap_n}B)")
    # Task5 SpssRestartEnabled census (containing CS)
    ss = [(s,t) for s,e,t in U if "SpssRestartEnabled" in t]
    assert ss == [(0xb75a0,"SpssRestartEnabled")] and len(ss) == 1, "SpssRestartEnabled-containing x1 exact plainly actual"
    assert (0xb75a0,"SpssRestartEnabled") in ss, "@0xb75a0 membership yes"
    print(f"TASK5 SpssRestartEnabled-CS x{len(ss)} @b75a0-membership={'yes' if (0xb75a0,'SpssRestartEnabled') in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-142)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("spssrst143", d[0xb7588:0xb75a0]), ("subcl143", d[0xbdfe4:0xbee60]), ("nextspssrst", d[0xb75a0:0xb75d0])]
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
    print(f"FUZZ-DONE seed=0xCB cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane143)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; SPSS no drift; SpssRestartEnabled next=nDeviceSUBSYS_CDSP gap246; SubClast next=None gap=n/a; "
              f"NextOfSpssRestart@b7696 nDeviceSUBSYS_CDSP gap246 prev=SpssRestartEnabled yes (same row); SpssRestartEnabledx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
