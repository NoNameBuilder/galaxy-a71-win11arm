#!/usr/bin/env python3
"""WIFILANE140 harness: QSMG row FULL + SubC-last recheck + NextOfQSMG row + QSMG census (stdlib only).

Basis quoted: scripts/test-wifilane139.py imported (lane139) for FILES, BS, DEVPIL_TEXT, DEVSPSS_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns
file-order (whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfQSMG@0xb7560 (\\Device\\SUBSYS_SPSS) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xC8), 12 cases cycling slices [0xb7538,0xb7550), [0xbdfe4,0xbee60),
[0xb7550,0xb7580) of base, mut_region kinds i%7, scratch tmp/phase-wifilane140/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane140"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane139 = _load("test_wifilane139", "test-wifilane139.py")
lane10 = lane139.lane10
uruns, mut_region, classifier_sanity = lane139.uruns, lane139.mut_region, lane139.classifier_sanity
FILES, BS, DEVPIL_TEXT, DEVSPSS_TEXT = lane139.FILES, lane139.BS, lane139.DEVPIL_TEXT, lane139.DEVSPSS_TEXT
VERDICT = "WIFILANE140-QSMG1-SUBCLAST140-FUZZ12-0VIOL"
QSMG140_NEIGH = ((0xb7538,DEVPIL_TEXT),(0xb7560,DEVSPSS_TEXT))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC8, 12, 2.0, 45.0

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
    # Task1 DevicePIL recheck
    _i, _p, pc, _n = neigh(U, 0xb7538)
    assert (pc[0],pc[1],pc[2]) == (0xb7538,0xb754e,DEVPIL_TEXT) and len(pc[2]) == 11, "DevicePIL == lane139 (drift headline)"
    print(f"TASK1 DevicePIL @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 QSMG row FULL
    qi, qp, qc, qn = neigh(U, 0xb7550)
    assert (qc[0],qc[1],qc[2]) == (0xb7550,0xb7558,"QSMG") and len(qc[2]) == 4, "QSMG row text/len4 exact (drift headline)"
    assert (qp, qn) == QSMG140_NEIGH, "QSMG prev/next exact (whole-file U-run order)"
    assert qp == (0xb7538,DEVPIL_TEXT), "QSMG prev==DevicePIL@0xb7538 yes exact"
    assert len(qn[1]) <= 60, "QSMG next <=60c"
    gap_q = qn[0] - 0xb7550
    assert gap_q == 0x10 == 16, "gap QSMG-next 0x10(16B) exact"
    print(f"TASK2 QSMG {qc[2]!r} len4 prev@{hex(qp[0])} {qp[1]!r} prev==DevicePIL={'yes' if qp==(0xb7538,DEVPIL_TEXT) else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task3 SubC-last recheck (lane139 token actuals)
    ci, cp, cc, cn = neigh(U, 0xbee60)
    assert ci == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-139 basis)"
    assert (cc[0],cc[1],cc[2]) == (0xbee60,0xbee68,"SubC") and len(cc[2]) == 4, "SubC-last row text/len4 exact (lane139 token)"
    assert cp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert cn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {cc[2]!r} len4 prev@{hex(cp[0])} {cp[1]!r} prev==QualcommIn={'yes' if cp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{ci}/201) gap=n/a MATCH")
    # Task4 Next-of-QSMG row (same row @0xb7560, re-derived via DeviceSPSS neighbours)
    si, sp2, sc2, sn2 = neigh(U, 0xb7560)
    assert sp2 == (0xb7550,"QSMG"), "NextOfQSMG prev==QSMG@0xb7550 plainly actual (same row as Task2 next)"
    assert (sc2[0],sc2[1],sc2[2]) == (0xb7560,0xb7586,DEVSPSS_TEXT) and len(sc2[2]) == 19, "NextOfQSMG row @0xb7560 text/len19 exact"
    assert sn2 == (0xb7588,"SPSS"), "DeviceSPSS next==SPSS (basis)"
    assert len(sc2[2]) <= 60, "NextOfQSMG text <=60c"
    gap_s = 0xb7560 - 0xb7550
    assert gap_s == 0x10 == 16, "gap NextOfQSMG-QSMG 0x10(16B) exact"
    print(f"TASK4 NextOfQSMG @{hex(sc2[0])} len19 {sc2[2]!r} prev@{hex(sp2[0])} {sp2[1]!r} prev==QSMG={'yes' if sp2==(0xb7550,'QSMG') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 QSMG census (containing CS)
    qq = [(s,t) for s,e,t in U if "QSMG" in t]
    assert qq == [(0xb7550,"QSMG")] and len(qq) == 1, "QSMG-containing x1 exact plainly actual"
    assert (0xb7550,"QSMG") in qq, "@0xb7550 membership yes"
    print(f"TASK5 QSMG-CS x{len(qq)} @b7550-membership={'yes' if (0xb7550,'QSMG') in qq else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-139)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("qsmg140", d[0xb7538:0xb7550]), ("subcl140", d[0xbdfe4:0xbee60]), ("nextqsmg", d[0xb7550:0xb7580])]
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
    print(f"FUZZ-DONE seed=0xC8 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane140)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; DevicePIL no drift; QSMG next=DeviceSPSS gap16; SubClast next=None gap=n/a; "
              f"NextOfQSMG@b7560 DeviceSPSS gap16 prev=QSMG yes (same row); QSMGx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
