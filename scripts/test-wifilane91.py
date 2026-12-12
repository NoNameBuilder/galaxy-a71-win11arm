#!/usr/bin/env python3
"""WIFILANE91 harness: Subsytem1 row + data3 row + PrevOfQcadsp row + Subsytem census (stdlib only).

Basis quoted: scripts/test-wifilane90.py imported (lane90) for FILES, QCADSP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: Subsytem1@0xb6e20 IS prev-of-qcadsp row (Task4 recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x91), 12 cases cycling slices [0xb6df8,0xb6e28), [0xb99ce,0xb99ec),
[0xb6e48,0xb6e78) of base, mut_region kinds i%7, scratch tmp/phase-wifilane91/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane91"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane90 = _load("test_wifilane90", "test-wifilane90.py")
lane10 = lane90.lane10
uruns, mut_region, classifier_sanity = lane90.uruns, lane90.mut_region, lane90.classifier_sanity
FILES, BS, QCADSP_TEXT = lane90.FILES, lane90.BS, lane90.QCADSP_TEXT
VERDICT = "WIFILANE91-SUBSYTEM2-DATA3-FUZZ12-0VIOL"
SUBSYTEM_TEXT = "SubsytemRestartCrashDetection"
SUBS91_NEIGH = ((0xb6df8,"ChildRemovalTimeout"),(0xb6e78,QCADSP_TEXT))
DATA91_NEIGH = ((0xb99ce,"Name"),(0xb99f5,"Data"))
SUBS_OFFS = [0x36a28,0xb6e20]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x91, 12, 2.0, 45.0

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
    # Task1 ChildRemoval recheck
    _i, _p, cc, _n = neigh(U, 0xb6df8)
    assert (cc[0],cc[1],cc[2]) == (0xb6df8,0xb6e1e,"ChildRemovalTimeout") and len(cc[2]) == 19, "ChildRemoval == lane90 (drift headline)"
    print(f"TASK1 ChildRemoval @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 Subsytem1 row
    si, sp, sc, sn = neigh(U, 0xb6e20)
    assert (sc[0],sc[1],sc[2]) == (0xb6e20,0xb6e5a,SUBSYTEM_TEXT) and len(sc[2]) == 29, "Subsytem1 row text/len29 exact (drift headline)"
    assert (sp, sn) == SUBS91_NEIGH, "Subsytem1 prev/next exact (whole-file U-run order)"
    assert sp == (0xb6df8,"ChildRemovalTimeout"), "Subsytem1 prev==ChildRemoval@0xb6df8 yes exact"
    assert len(sn[1]) <= 60, "Subsytem1 next <=60c"
    gap_s = sn[0] - 0xb6e20
    assert gap_s == 0x58 == 88, "gap Subsytem1-next 0x58(88B) exact"
    print(f"TASK2 Subsytem1 {sc[2]!r} len29 prev@{hex(sp[0])} {sp[1]!r} prev==ChildRemoval={'yes' if sp==(0xb6df8,'ChildRemovalTimeout') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task3 data3 row
    di, dp, dc, dn = neigh(U, 0xb99dc)
    assert (dc[0],dc[1],dc[2]) == (0xb99dc,0xb99e4,"data") and len(dc[2]) == 4, "data3 row text/len4 exact (drift headline)"
    assert (dp, dn) == DATA91_NEIGH, "data3 prev/next exact"
    assert dp == (0xb99ce,"Name"), "data3 prev==Name2@0xb99ce yes exact"
    assert len(dn[1]) <= 60, "data3 next <=60c"
    gap_d = dn[0] - 0xb99dc
    assert gap_d == 0x19 == 25, "gap data3-next 0x19(25B) exact"
    print(f"TASK3 data3 {dc[2]!r} len4 prev@{hex(dp[0])} {dp[1]!r} prev==Name2={'yes' if dp==(0xb99ce,'Name') else 'no'} "
          f"next@{hex(dn[0])} {dn[1][:60]!r} gap={hex(gap_d)}({gap_d}B)")
    # Task4 Prev-of-qcadsp row (same row @0xb6e20, re-derived via qcadsp neighbours)
    qi, qp2, qc2, qn2 = neigh(U, 0xb6e78)
    assert qp2 == (0xb6e20,SUBSYTEM_TEXT), "PrevOfQcadsp == Subsytem1@0xb6e20 plainly actual (same row as Task2)"
    assert qn2 == (0xb6eb8,"LoadTimer"), "qcadsp next==LoadTimer (basis)"
    gap_q = 0xb6e78 - 0xb6e20
    assert gap_q == 0x58 == 88, "gap qcadsp-PrevOfQcadsp 0x58(88B) exact"
    print(f"TASK4 PrevOfQcadsp @{hex(qp2[0])} len{len(qp2[1])} {qp2[1]!r} next==qcadsp={'yes' if qp2==(0xb6e20,SUBSYTEM_TEXT) else 'no'} gap={hex(gap_q)}({gap_q}B)")
    # Task5 SubsytemRestartCrashDetection census
    ss = [(s,t) for s,e,t in U if SUBSYTEM_TEXT in t]
    assert [s for s,_t in ss] == SUBS_OFFS and len(ss) == 2, "Subsytem-containing x2 exact plainly actual (@0x36a28 basis + @0xb6e20 prev-of-qcadsp)"
    assert (0xb6e20,SUBSYTEM_TEXT) in ss, "@0xb6e20 membership yes"
    print(f"TASK5 Subsytem-CS x{len(ss)} offsets={[hex(s) for s,_ in ss]} @b6e20-membership={'yes' if (0xb6e20,SUBSYTEM_TEXT) in ss else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-90)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("subsytem1", d[0xb6df8:0xb6e28]), ("data3", d[0xb99ce:0xb99ec]), ("prevqcadsp", d[0xb6e48:0xb6e78])]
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
    print(f"FUZZ-DONE seed=0x91 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane91)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; ChildRemoval no drift; Subsytem1 next=qcadsp gap88; data3 next=Data gap25; "
              f"PrevOfQcadsp@b6e20 gap88 next=qcadsp yes (same row); Subsytemx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
