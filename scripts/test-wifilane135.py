#!/usr/bin/env python3
"""WIFILANE135 harness: DeviceQSM row FULL + SubC-last recheck + NextOfQSM row + QSM census (stdlib only).

Basis quoted: scripts/test-wifilane134.py imported (lane134) for FILES, BS, DEVQSM_TEXT, DOSQSM_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns
file-order (whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfQSM@0xb74e0 (\\DosDevices\\QSM) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC3), 12 cases cycling slices [0xb74b0,0xb74c8), [0xbdfe4,0xbee60),
[0xb74c8,0xb74f8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane135/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane135"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane134 = _load("test_wifilane134", "test-wifilane134.py")
lane10 = lane134.lane10
uruns, mut_region, classifier_sanity = lane134.uruns, lane134.mut_region, lane134.classifier_sanity
FILES, BS, DEVQSM_TEXT, DOSQSM_TEXT = lane134.FILES, lane134.BS, lane134.DEVQSM_TEXT, lane134.DOSQSM_TEXT
VERDICT = "WIFILANE135-DEVQSM1-SUBCLAST135-FUZZ12-0VIOL"
QSM135_NEIGH = ((0xb74b0,"Parameters"),(0xb74e0,DOSQSM_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC3, 12, 2.0, 45.0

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
    # Task1 Parameters recheck (@0xb74b0 specific)
    _i, _p, pc, _n = neigh(U, 0xb74b0)
    assert (pc[0],pc[1],pc[2]) == (0xb74b0,0xb74c4,"Parameters") and len(pc[2]) == 10, "Parameters == lane134 (drift headline)"
    print(f"TASK1 Parameters @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 DeviceQSM row FULL
    qi, qp, qc, qn = neigh(U, 0xb74c8)
    assert (qc[0],qc[1],qc[2]) == (0xb74c8,0xb74de,DEVQSM_TEXT) and len(qc[2]) == 11, "DeviceQSM row text/len11 exact (drift headline)"
    assert (qp, qn) == QSM135_NEIGH, "DeviceQSM prev/next exact (whole-file U-run order)"
    assert qp == (0xb74b0,"Parameters"), "DeviceQSM prev==Parameters@0xb74b0 yes exact"
    assert len(qn[1]) <= 60, "DeviceQSM next <=60c"
    gap_q = qn[0] - 0xb74c8
    assert gap_q == 0x18 == 24, "gap DeviceQSM-next 0x18(24B) exact"
    print(f"TASK2 DeviceQSM {qc[2]!r} len11 prev@{hex(qp[0])} {qp[1]!r} prev==Parameters={'yes' if qp==(0xb74b0,'Parameters') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 SubC-last recheck (lane134 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-134 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane134 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-DeviceQSM row (same row @0xb74e0, re-derived via DosDevicesQSM neighbours)
    di, dp2, dc2, dn2 = neigh(U, 0xb74e0)
    assert dp2 == (0xb74c8,DEVQSM_TEXT), "NextOfQSM prev==DeviceQSM@0xb74c8 plainly actual (same row as Task2 next)"
    assert (dc2[0],dc2[1],dc2[2]) == (0xb74e0,0xb74fe,DOSQSM_TEXT) and len(dc2[2]) == 15, "NextOfQSM row @0xb74e0 text/len15 exact"
    assert dn2 == (0xb7500,"DHMS"), "DosDevicesQSM next==DHMS (basis)"
    assert len(dc2[2]) <= 60, "NextOfQSM text <=60c"
    gap_d = 0xb74e0 - 0xb74c8
    assert gap_d == 0x18 == 24, "gap NextOfQSM-DeviceQSM 0x18(24B) exact"
    print(f"TASK4 NextOfQSM @{hex(dc2[0])} len15 {dc2[2]!r} prev@{hex(dp2[0])} {dp2[1]!r} prev==DeviceQSM={'yes' if dp2==(0xb74c8,DEVQSM_TEXT) else 'no'} gap={hex(gap_d)}({gap_d}B)")
    # Task5 DeviceQSM census (containing CS)
    qq = [(s,t) for s,e,t in U if DEVQSM_TEXT in t]
    assert qq == [(0xb74c8,DEVQSM_TEXT)] and len(qq) == 1, "DeviceQSM-containing x1 exact plainly actual"
    assert (0xb74c8,DEVQSM_TEXT) in qq, "@0xb74c8 membership yes"
    print(f"TASK5 DeviceQSM-CS x{len(qq)} @b74c8-membership={'yes' if (0xb74c8,DEVQSM_TEXT) in qq else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-134)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qsm135", d[0xb74b0:0xb74c8]), ("subcl135", d[0xbdfe4:0xbee60]), ("nextqsm", d[0xb74c8:0xb74f8])]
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
    print(f"FUZZ-DONE seed=0xC3 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane135)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Parameters no drift; DeviceQSM next=DosDevicesQSM gap24; SubClast next=None gap=n/a; "
              f"NextOfQSM@b74e0 DosDevicesQSM gap24 prev=DeviceQSM yes (same row); DeviceQSMx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
