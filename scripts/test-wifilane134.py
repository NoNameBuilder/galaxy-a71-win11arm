#!/usr/bin/env python3
"""WIFILANE134 harness: Parameters(b74b0) row FULL + SubC-last + NextOfParams row + Params census (stdlib only).

Basis quoted: scripts/test-wifilane133.py imported (lane133) for FILES, BS, DEVQSM_TEXT, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfParams@0xb74c8 (\\Device\\QSM) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC2), 12 cases cycling slices [0xb7488,0xb74b0), [0xbdfe4,0xbee60),
[0xb74b0,0xb74e0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane134/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane134"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane133 = _load("test_wifilane133", "test-wifilane133.py")
lane10 = lane133.lane10
uruns, mut_region, classifier_sanity = lane133.uruns, lane133.mut_region, lane133.classifier_sanity
FILES, BS, DEVQSM_TEXT = lane133.FILES, lane133.BS, lane133.DEVQSM_TEXT
DOSQSM_TEXT = BS+"DosDevices"+BS+"QSM"
VERDICT = "WIFILANE134-PARAMS2-SUBCLAST134-FUZZ12-0VIOL"
PARAMS134_NEIGH = ((0xb7488,"ScssRestartEnabled"),(0xb74c8,DEVQSM_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC2, 12, 2.0, 45.0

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
    # Task1 ScssRestartEnabled recheck
    _i, _p, rc, _n = neigh(U, 0xb7488)
    assert (rc[0],rc[1],rc[2]) == (0xb7488,0xb74ac,"ScssRestartEnabled") and len(rc[2]) == 18, "ScssRestartEnabled == lane133 (drift headline)"
    print(f"TASK1 ScssRestartEnabled @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 Parameters row FULL (@0xb74b0 specific)
    pi, pp, pc, pn = neigh(U, 0xb74b0)
    assert (pc[0],pc[1],pc[2]) == (0xb74b0,0xb74c4,"Parameters") and len(pc[2]) == 10, "Parameters row text/len10 exact (drift headline)"
    assert (pp, pn) == PARAMS134_NEIGH, "Parameters prev/next exact (whole-file U-run order)"
    assert pp == (0xb7488,"ScssRestartEnabled"), "Parameters prev==ScssRestartEnabled@0xb7488 yes exact"
    assert len(pn[1]) <= 60, "Parameters next <=60c"
    gap_p = pn[0] - 0xb74b0
    assert gap_p == 0x18 == 24, "gap Parameters-next 0x18(24B) exact"
    print(f"TASK2 Parameters {pc[2]!r} len10 prev@{hex(pp[0])} {pp[1]!r} prev==ScssRestartEnabled={'yes' if pp==(0xb7488,'ScssRestartEnabled') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SubC-last recheck (lane133 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-133 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane133 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-Parameters row (same row @0xb74c8, re-derived via DeviceQSM neighbours)
    qi, qp2, qc2, qn2 = neigh(U, 0xb74c8)
    assert qp2 == (0xb74b0,"Parameters"), "NextOfParams prev==Parameters@0xb74b0 plainly actual (same row as Task2 next)"
    assert (qc2[0],qc2[1],qc2[2]) == (0xb74c8,0xb74de,DEVQSM_TEXT) and len(qc2[2]) == 11, "NextOfParams row @0xb74c8 text/len11 exact"
    assert qn2 == (0xb74e0,DOSQSM_TEXT), "DeviceQSM next==\\DosDevices\\QSM (basis)"
    assert len(qc2[2]) <= 60, "NextOfParams text <=60c"
    gap_q = 0xb74c8 - 0xb74b0
    assert gap_q == 0x18 == 24, "gap NextOfParams-Parameters 0x18(24B) exact"
    print(f"TASK4 NextOfParams @{hex(qc2[0])} len11 {qc2[2]!r} prev@{hex(qp2[0])} {qp2[1]!r} prev==Parameters={'yes' if qp2==(0xb74b0,'Parameters') else 'no'} gap={hex(gap_q)}({gap_q}B)")
    # Task5 Parameters census (containing CS)
    pp_ = [(s,t) for s,e,t in U if "Parameters" in t]
    assert pp_ == [(0x36c50,"Parameters"),(0xb74b0,"Parameters")] and len(pp_) == 2, "Parameters-containing x2 exact plainly actual"
    assert (0xb74b0,"Parameters") in pp_, "@0xb74b0 membership yes"
    print(f"TASK5 Parameters-CS x{len(pp_)} @b74b0-membership={'yes' if (0xb74b0,'Parameters') in pp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-133)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("params134", d[0xb7488:0xb74b0]), ("subcl134", d[0xbdfe4:0xbee60]), ("nextparams", d[0xb74b0:0xb74e0])]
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
    print(f"FUZZ-DONE seed=0xC2 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane134)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ScssRestartEnabled no drift; Parameters next=DeviceQSM gap24; SubClast next=None gap=n/a; "
              f"NextOfParams@b74c8 DeviceQSM gap24 prev=Parameters yes (same row); Parametersx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
