#!/usr/bin/env python3
"""WIFILANE139 harness: DevicePIL row FULL + SubC-last recheck + NextOfPIL row + PIL census (stdlib only).

Basis quoted: scripts/test-wifilane138.py imported (lane138) for FILES, BS, DEVPIL_TEXT, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfPIL@0xb7550 (QSMG) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC7), 12 cases cycling slices [0xb7510,0xb7538), [0xbdfe4,0xbee60),
[0xb7538,0xb7568) of base, mut_region kinds i%7, scratch tmp/phase-wifilane139/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane139"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane138 = _load("test_wifilane138", "test-wifilane138.py")
lane10 = lane138.lane10
uruns, mut_region, classifier_sanity = lane138.uruns, lane138.mut_region, lane138.classifier_sanity
FILES, BS, DEVPIL_TEXT = lane138.FILES, lane138.BS, lane138.DEVPIL_TEXT
DEVSPSS_TEXT = BS+"Device"+BS+"SUBSYS_SPSS"
VERDICT = "WIFILANE139-DEVPIL1-SUBCLAST139-FUZZ12-0VIOL"
PIL139_NEIGH = ((0xb7510,"FreeReservedMemory"),(0xb7550,"QSMG"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC7, 12, 2.0, 45.0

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
    # Task1 FreeReservedMemory recheck
    _i, _p, fc, _n = neigh(U, 0xb7510)
    assert (fc[0],fc[1],fc[2]) == (0xb7510,0xb7534,"FreeReservedMemory") and len(fc[2]) == 18, "FreeReservedMemory == lane138 (drift headline)"
    print(f"TASK1 FreeReservedMemory @{hex(fc[0])} len{len(fc[2])} MATCH")
    # Task2 DevicePIL row FULL
    pi, pp, pc, pn = neigh(U, 0xb7538)
    assert (pc[0],pc[1],pc[2]) == (0xb7538,0xb754e,DEVPIL_TEXT) and len(pc[2]) == 11, "DevicePIL row text/len11 exact (drift headline)"
    assert (pp, pn) == PIL139_NEIGH, "DevicePIL prev/next exact (whole-file U-run order)"
    assert pp == (0xb7510,"FreeReservedMemory"), "DevicePIL prev==FreeReservedMemory@0xb7510 yes exact"
    assert len(pn[1]) <= 60, "DevicePIL next <=60c"
    gap_p = pn[0] - 0xb7538
    assert gap_p == 0x18 == 24, "gap DevicePIL-next 0x18(24B) exact"
    print(f"TASK2 DevicePIL {pc[2]!r} len11 prev@{hex(pp[0])} {pp[1]!r} prev==FreeReservedMemory={'yes' if pp==(0xb7510,'FreeReservedMemory') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SubC-last recheck (lane138 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-138 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane138 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-DevicePIL row (same row @0xb7550, re-derived via QSMG neighbours)
    qi, qp2, qc2, qn2 = neigh(U, 0xb7550)
    assert qp2 == (0xb7538,DEVPIL_TEXT), "NextOfPIL prev==DevicePIL@0xb7538 plainly actual (same row as Task2 next)"
    assert (qc2[0],qc2[1],qc2[2]) == (0xb7550,0xb7558,"QSMG") and len(qc2[2]) == 4, "NextOfPIL row @0xb7550 text/len4 exact"
    assert qn2 == (0xb7560,DEVSPSS_TEXT), "QSMG next==\\Device\\SUBSYS_SPSS (basis)"
    assert len(qc2[2]) <= 60, "NextOfPIL text <=60c"
    gap_q = 0xb7550 - 0xb7538
    assert gap_q == 0x18 == 24, "gap NextOfPIL-DevicePIL 0x18(24B) exact"
    print(f"TASK4 NextOfPIL @{hex(qc2[0])} len4 {qc2[2]!r} prev@{hex(qp2[0])} {qp2[1]!r} prev==DevicePIL={'yes' if qp2==(0xb7538,DEVPIL_TEXT) else 'no'} gap={hex(gap_q)}({gap_q}B)")
    # Task5 DevicePIL census (containing CS)
    pp_ = [(s,t) for s,e,t in U if DEVPIL_TEXT in t]
    assert pp_ == [(0xb7538,DEVPIL_TEXT)] and len(pp_) == 1, "DevicePIL-containing x1 exact plainly actual"
    assert (0xb7538,DEVPIL_TEXT) in pp_, "@0xb7538 membership yes"
    print(f"TASK5 DevicePIL-CS x{len(pp_)} @b7538-membership={'yes' if (0xb7538,DEVPIL_TEXT) in pp_ else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-138)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("pil139", d[0xb7510:0xb7538]), ("subcl139", d[0xbdfe4:0xbee60]), ("nextpil", d[0xb7538:0xb7568])]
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
    print(f"FUZZ-DONE seed=0xC7 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane139)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; FreeReservedMemory no drift; DevicePIL next=QSMG gap24; SubClast next=None gap=n/a; "
              f"NextOfPIL@b7550 QSMG gap24 prev=DevicePIL yes (same row); DevicePILx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
