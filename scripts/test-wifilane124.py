#!/usr/bin/env python3
"""WIFILANE124 harness: NumPDs row FULL + QualcommIn row + NextOfNumPDs row + NumPDs census (stdlib only).

Basis quoted: scripts/test-wifilane123.py imported (lane123) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfNumPDs@0xb7320 (GUID) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xB8), 12 cases cycling slices [0xb7300,0xb7310), [0xbdb7a,0xbdfe4),
[0xb7310,0xb7340) of base, mut_region kinds i%7, scratch tmp/phase-wifilane124/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane124"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane123 = _load("test_wifilane123", "test-wifilane123.py")
lane10 = lane123.lane10
uruns, mut_region, classifier_sanity = lane123.uruns, lane123.mut_region, lane123.classifier_sanity
FILES, BS = lane123.FILES, lane123.BS
VERDICT = "WIFILANE124-NUMPD1-QIN124-FUZZ12-0VIOL"
NUM124_NEIGH = ((0xb7300,"PDInfo"),(0xb7320,"GUID"))
QIN124_NEIGH = ((0xbdb7a,"SubC"),(0xbee60,"SubC"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xB8, 12, 2.0, 45.0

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
    # Task1 PDInfo recheck
    _i, _p, pc, _n = neigh(U, 0xb7300)
    assert (pc[0],pc[1],pc[2]) == (0xb7300,0xb730c,"PDInfo") and len(pc[2]) == 6, "PDInfo == lane123 (drift headline)"
    print(f"TASK1 PDInfo @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 NumPDs row FULL
    ni, np_, nc, nn = neigh(U, 0xb7310)
    assert (nc[0],nc[1],nc[2]) == (0xb7310,0xb731c,"NumPDs") and len(nc[2]) == 6, "NumPDs row text/len6 exact (drift headline)"
    assert (np_, nn) == NUM124_NEIGH, "NumPDs prev/next exact (whole-file U-run order)"
    assert np_ == (0xb7300,"PDInfo"), "NumPDs prev==PDInfo@0xb7300 yes exact"
    assert len(nn[1]) <= 60, "NumPDs next <=60c"
    gap_n = nn[0] - 0xb7310
    assert gap_n == 0x10 == 16, "gap NumPDs-next 0x10(16B) exact"
    print(f"TASK2 NumPDs {nc[2]!r} len6 prev@{hex(np_[0])} {np_[1]!r} prev==PDInfo={'yes' if np_==(0xb7300,'PDInfo') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task3 Qualcomm In row
    qi, qp, qc, qn = neigh(U, 0xbdfe4)
    assert (qc[0],qc[1],qc[2]) == (0xbdfe4,0xbdffa,"Qualcomm In") and len(qc[2]) == 11, "QualcommIn row text/len11 exact (drift headline)"
    assert (qp, qn) == QIN124_NEIGH, "QualcommIn prev/next exact"
    assert qp == (0xbdb7a,"SubC"), "QualcommIn prev==SubC@0xbdb7a yes exact"
    assert len(qn[1]) <= 60, "QualcommIn next <=60c"
    gap_q = qn[0] - 0xbdfe4
    assert gap_q == 0xe7c == 3708, "gap QualcommIn-next 0xe7c(3708B) exact"
    print(f"TASK3 QualcommIn {qc[2]!r} len11 prev@{hex(qp[0])} {qp[1]!r} prev==SubC={'yes' if qp==(0xbdb7a,'SubC') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task4 Next-of-NumPDs row (same row @0xb7320, re-derived via GUID neighbours)
    gi, gp2, gc2, gn2 = neigh(U, 0xb7320)
    assert gp2 == (0xb7310,"NumPDs"), "NextOfNumPDs prev==NumPDs@0xb7310 plainly actual (same row as Task2 next)"
    assert (gc2[0],gc2[1],gc2[2]) == (0xb7320,0xb7328,"GUID") and len(gc2[2]) == 4, "NextOfNumPDs row @0xb7320 text/len4 exact"
    assert gn2 == (0xb7330,"PDName"), "GUID next==PDName (basis)"
    assert len(gc2[2]) <= 60, "NextOfNumPDs text <=60c"
    gap_g = 0xb7320 - 0xb7310
    assert gap_g == 0x10 == 16, "gap NextOfNumPDs-NumPDs 0x10(16B) exact"
    print(f"TASK4 NextOfNumPDs @{hex(gc2[0])} len4 {gc2[2]!r} prev@{hex(gp2[0])} {gp2[1]!r} prev==NumPDs={'yes' if gp2==(0xb7310,'NumPDs') else 'no'} gap={hex(gap_g)}({gap_g}B)")
    # Task5 NumPDs census (containing CS)
    nd = [(s,t) for s,e,t in U if "NumPDs" in t]
    assert nd == [(0xb7310,"NumPDs")] and len(nd) == 1, "NumPDs-containing x1 exact plainly actual"
    assert (0xb7310,"NumPDs") in nd, "@0xb7310 membership yes"
    print(f"TASK5 NumPDs-CS x{len(nd)} @b7310-membership={'yes' if (0xb7310,'NumPDs') in nd else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-123)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("numpd124", d[0xb7300:0xb7310]), ("qin124", d[0xbdb7a:0xbdfe4]), ("nextnumpd", d[0xb7310:0xb7340])]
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
    print(f"FUZZ-DONE seed=0xB8 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane124)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; PDInfo no drift; NumPDs next=GUID gap16; QualcommIn next=SubC gap3708; "
              f"NextOfNumPDs@b7320 GUID gap16 prev=NumPDs yes (same row); NumPDsx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
