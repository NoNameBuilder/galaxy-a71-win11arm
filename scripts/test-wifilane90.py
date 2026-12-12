#!/usr/bin/env python3
"""WIFILANE90 harness: ChildRemovalTimeout row + Name2 row + qcadsp row + census (stdlib only).

Basis quoted: scripts/test-wifilane89.py imported (lane89) for FILES, QCADSP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x90), 12 cases cycling slices [0xb6dd8,0xb6e08), [0xb99bb,0xb99de),
[0xb6e88,0xb6eb8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane90/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane90"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane89 = _load("test_wifilane89", "test-wifilane89.py")
lane10 = lane89.lane10
uruns, mut_region, classifier_sanity = lane89.uruns, lane89.mut_region, lane89.classifier_sanity
FILES, BS, QCADSP_TEXT = lane89.FILES, lane89.BS, lane89.QCADSP_TEXT
VERDICT = "WIFILANE90-CHILDREM2-NAME2-FUZZ12-0VIOL"
CHILD90_NEIGH = ((0xb6dd8,"FakeCrashTimer"),(0xb6e20,"SubsytemRestartCrashDetection"))
NAME90_NEIGH = ((0xb99bb,"Data"),(0xb99dc,"data"))
QCADSP_NEIGH = ((0xb6e20,"SubsytemRestartCrashDetection"),(0xb6eb8,"LoadTimer"))
CHILD_OFFS = [0x36a80,0xb6df8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x90, 12, 2.0, 45.0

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
    # Task1 FakeCrash recheck
    _i, _p, fc, _n = neigh(U, 0xb6dd8)
    assert (fc[0],fc[1],fc[2]) == (0xb6dd8,0xb6df4,"FakeCrashTimer") and len(fc[2]) == 14, "FakeCrash == lane89 (drift headline)"
    print(f"TASK1 FakeCrash @{hex(fc[0])} len{len(fc[2])} MATCH")
    # Task2 ChildRemovalTimeout row
    ci, cp, cc, cn = neigh(U, 0xb6df8)
    assert (cc[0],cc[1],cc[2]) == (0xb6df8,0xb6e1e,"ChildRemovalTimeout") and len(cc[2]) == 19, "ChildRemoval row text/len19 exact (drift headline)"
    assert (cp, cn) == CHILD90_NEIGH, "ChildRemoval prev/next exact (whole-file U-run order)"
    assert cp == (0xb6dd8,"FakeCrashTimer"), "ChildRemoval prev==FakeCrash@0xb6dd8 yes exact"
    assert len(cn[1]) <= 60, "ChildRemoval next <=60c"
    gap_c = cn[0] - 0xb6df8
    assert gap_c == 0x28 == 40, "gap ChildRemoval-next 0x28(40B) exact"
    print(f"TASK2 ChildRemoval {cc[2]!r} len19 prev@{hex(cp[0])} {cp[1]!r} prev==FakeCrash={'yes' if cp==(0xb6dd8,'FakeCrashTimer') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 Name2 row
    ni, np_, nc, nn = neigh(U, 0xb99ce)
    assert (nc[0],nc[1],nc[2]) == (0xb99ce,0xb99d6,"Name") and len(nc[2]) == 4, "Name2 row text/len4 exact (drift headline)"
    assert (np_, nn) == NAME90_NEIGH, "Name2 prev/next exact"
    assert np_ == (0xb99bb,"Data"), "Name2 prev==Data2@0xb99bb yes exact"
    assert len(nn[1]) <= 60, "Name2 next <=60c"
    gap_n = nn[0] - 0xb99ce
    assert gap_n == 0xe == 14, "gap Name2-next 0xe(14B) exact"
    print(f"TASK3 Name2 {nc[2]!r} len4 prev@{hex(np_[0])} {np_[1]!r} prev==Data2={'yes' if np_==(0xb99bb,'Data') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task4 qcadsp row
    qi, qp, qc, qn = neigh(U, 0xb6e78)
    assert (qc[0],qc[1],qc[2]) == (0xb6e78,0xb6eb6,QCADSP_TEXT) and len(qc[2]) == 31, "qcadsp row @0xb6e78 text/len31 exact"
    assert (qp, qn) == QCADSP_NEIGH, "qcadsp prev/next exact"
    assert qn == (0xb6eb8,"LoadTimer"), "qcadsp next==LoadTimer@0xb6eb8 yes exact"
    assert len(qp[1]) <= 60, "qcadsp prev <=60c"
    gap_q = 0xb6eb8 - 0xb6e78
    assert gap_q == 0x40 == 64, "gap LoadTimer-qcadsp 0x40(64B) exact"
    print(f"TASK4 qcadsp @{hex(qc[0])} len31 {qc[2]!r} prev@{hex(qp[0])} {qp[1][:60]!r} "
          f"next@{hex(qn[0])} {qn[1]!r} next==LoadTimer={'yes' if qn==(0xb6eb8,'LoadTimer') else 'no'} gap={hex(gap_q)}({gap_q}B)")
    # Task5 ChildRemovalTimeout census
    ch = [(s,t) for s,e,t in U if "ChildRemovalTimeout" in t]
    assert [s for s,_t in ch] == CHILD_OFFS and len(ch) == 2, "ChildRemoval-containing x2 exact plainly actual (@0x36a80 basis + @0xb6df8)"
    assert (0xb6df8,"ChildRemovalTimeout") in ch, "@0xb6df8 membership yes"
    print(f"TASK5 ChildRemoval-CS x{len(ch)} offsets={[hex(s) for s,_ in ch]} @b6df8-membership={'yes' if (0xb6df8,'ChildRemovalTimeout') in ch else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-89)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("childrem90", d[0xb6dd8:0xb6e08]), ("name2", d[0xb99bb:0xb99de]), ("qcadsp", d[0xb6e88:0xb6eb8])]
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
    print(f"FUZZ-DONE seed=0x90 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane90)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; FakeCrash no drift; ChildRemoval next=SubsytemCrashSig gap40; Name2 next=data gap14; "
              f"qcadsp@b6e78 gap64 next=LoadTimer yes; ChildRemovalx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
