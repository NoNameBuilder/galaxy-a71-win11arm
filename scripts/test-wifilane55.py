#!/usr/bin/env python3
"""WIFILANE55 harness: INVALID PATH row + QSMG row + RPEC-prev recheck + INVALID census (stdlib only).

Basis quoted: scripts/test-wifilane54.py imported (lane54) for FILES, HD0_TEXT/PIL_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x55), 12 cases cycling slices [0x38260,0x382e0), [0xb7530,0xb7580),
[0xb73e0,0xb7420) of base, mut_region kinds i%7, scratch tmp/phase-wifilane55/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane55"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane54 = _load("test_wifilane54", "test-wifilane54.py")
lane10 = lane54.lane10
uruns, mut_region, classifier_sanity = lane54.uruns, lane54.mut_region, lane54.classifier_sanity
FILES, BS, HD0_TEXT, PIL_TEXT = lane54.FILES, lane54.BS, lane54.HD0_TEXT, lane54.PIL_TEXT
VERDICT = "WIFILANE55-INVALID1-QSMG-FUZZ12-0VIOL"
HD1_TEXT = BS+"Device"+BS+"Harddisk%u"+BS+"Partition%u"+BS
SPSS_TEXT = BS+"Device"+BS+"SUBSYS_SPSS"
INV_NEIGH = ((0x38270,HD0_TEXT),(0x382d0,HD1_TEXT))
QSMG_NEIGH = ((0xb7538,PIL_TEXT),(0xb7560,SPSS_TEXT))
RPEC_PREV_OFF = 0xb7378
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x55, 12, 2.0, 45.0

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
    # Task1 Harddisk recheck
    _i, _p, hc, _n = neigh(U, 0x38270)
    assert (hc[0],hc[1],hc[2]) == (0x38270,0x382aa,HD0_TEXT) and len(hc[2]) == 29, "Harddisk == lane54 (drift headline)"
    print(f"TASK1 Harddisk @{hex(hc[0])} len{len(hc[2])} MATCH")
    # Task2 INVALID PATH row
    ii, ip, ic, inn = neigh(U, 0x382b0)
    assert (ic[0],ic[1],ic[2]) == (0x382b0,0x382c8,"INVALID PATH") and len(ic[2]) == 12, "INVALID PATH row text/len12 exact (drift headline)"
    assert (ip, inn) == INV_NEIGH, "INVALID prev/next exact (U-run order)"
    assert ip == (0x38270,HD0_TEXT), "INVALID prev==Harddisk@0x38270 yes exact"
    assert len(inn[1]) <= 60, "INVALID next <=60c"
    gap_i = inn[0] - 0x382b0
    assert gap_i == 0x20 == 32, "gap INVALID-next 0x20(32B) exact"
    print(f"TASK2 INVALID {ic[2]!r} len12 prev@{hex(ip[0])} {ip[1]!r} prev==Harddisk={'yes' if ip==(0x38270,HD0_TEXT) else 'no'} "
          f"next@{hex(inn[0])} {inn[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task3 QSMG row
    qi, qp, qc, qn = neigh(U, 0xb7550)
    assert (qc[0],qc[1],qc[2]) == (0xb7550,0xb7558,"QSMG") and len(qc[2]) == 4, "QSMG row text/len4 exact (drift headline)"
    assert (qp, qn) == QSMG_NEIGH, "QSMG prev/next exact"
    assert qp == (0xb7538,PIL_TEXT), "QSMG prev==PIL@0xb7538 yes exact"
    assert len(qn[1]) <= 60, "QSMG next <=60c"
    gap_q = qn[0] - 0xb7550
    assert gap_q == 0x10 == 16, "gap QSMG-next 0x10(16B) exact"
    print(f"TASK3 QSMG {qc[2]!r} len4 prev@{hex(qp[0])} {qp[1]!r} prev==PIL={'yes' if qp==(0xb7538,PIL_TEXT) else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task4 RPEC prev recheck (numbers only in brief)
    ri, rp, rc, rn = neigh(U, 0xb7400)
    assert (rc[0],rc[1]) == (0xb7400,0xb7408) and rp[0] == RPEC_PREV_OFF, "RPEC prev offset ==0xb7378 exact plainly"
    assert rn == (0xb7410,"Interfaces"), "RPEC next==Interfaces exact"
    print(f"TASK4 RPEC-prev-offset={hex(rp[0])} prev-len={len(rp[1])} next@{hex(rn[0])} next-text={rn[1]!r} (numbers+next stated)")
    # Task5 INVALID census
    inv = [(s,t) for s,e,t in U if "INVALID PATH" in t]
    assert inv == [(0x382b0,"INVALID PATH")] and len(inv) == 1, "INVALID-containing x1 exact (candidate x1 confirmed)"
    assert (0x382b0,"INVALID PATH") in inv, "@0x382b0 membership yes"
    print(f"TASK5 INVALID-CS x{len(inv)} @382b0-membership={'yes' if (0x382b0,'INVALID PATH') in inv else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-54)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("invalid", d[0x38260:0x382e0]), ("qsmg", d[0xb7530:0xb7580]), ("rpec", d[0xb73e0:0xb7420])]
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
    print(f"FUZZ-DONE seed=0x55 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane55)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Harddisk no drift; INVALID next=Harddisk1 gap32; QSMG next=SUBSYS_SPSS gap16; "
              f"RPECprev@b7378; INVALIDx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
