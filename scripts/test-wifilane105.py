#!/usr/bin/env python3
"""WIFILANE105 harness: RILAdaptat row FULL + QualcommTech row + NextOfRIL row + RIL census (stdlib only).

Basis quoted: scripts/test-wifilane104.py imported (lane104) for FILES, REGPATH_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfRIL@0xb7178 (ChildRemoval) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA5), 12 cases cycling slices [0xb70d0,0xb7108), [0xb9c8e,0xb9cb8),
[0xb70f8,0xb7188) of base, mut_region kinds i%7, scratch tmp/phase-wifilane105/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane105"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane104 = _load("test_wifilane104", "test-wifilane104.py")
lane10 = lane104.lane10
uruns, mut_region, classifier_sanity = lane104.uruns, lane104.mut_region, lane104.classifier_sanity
FILES, BS, REGPATH_TEXT = lane104.FILES, lane104.BS, lane104.REGPATH_TEXT
VERDICT = "WIFILANE105-RIL1-QUALTECH105-FUZZ12-0VIOL"
RIL105_NEIGH = ((0xb70d0,"Buffers"),(0xb7178,"ChildRemoval"))
QT105_NEIGH = ((0xb9c8e,"CompanyName"),(0xb9ce6,"FileDescription"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA5, 12, 2.0, 45.0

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
    # Task1 Buffers recheck
    _i, _p, bc, _n = neigh(U, 0xb70d0)
    assert (bc[0],bc[1],bc[2]) == (0xb70d0,0xb70de,"Buffers") and len(bc[2]) == 7, "Buffers == lane104 (drift headline)"
    print(f"TASK1 Buffers @{hex(bc[0])} len{len(bc[2])} MATCH")
    # Task2 RILAdaptation row FULL
    ri, rp, rc, rn = neigh(U, 0xb70f8)
    assert (rc[0],rc[1],rc[2]) == (0xb70f8,0xb7172,REGPATH_TEXT) and len(rc[2]) == 61, "RILAdaptat row text/len61 exact (drift headline)"
    assert (rp, rn) == RIL105_NEIGH, "RILAdaptat prev/next exact (whole-file U-run order)"
    assert rp == (0xb70d0,"Buffers"), "RILAdaptat prev==Buffers@0xb70d0 yes exact"
    assert len(rn[1]) <= 60, "RILAdaptat next <=60c"
    gap_r = rn[0] - 0xb70f8
    assert gap_r == 0x80 == 128, "gap RILAdaptat-next 0x80(128B) exact"
    print(f"TASK2 RILAdaptat {rc[2][:60]!r} len61 prev@{hex(rp[0])} {rp[1]!r} prev==Buffers={'yes' if rp==(0xb70d0,'Buffers') else 'no'} "
          f"next@{hex(rn[0])} {rn[1][:60]!r} gap={hex(gap_r)}({gap_r}B)")
    # Task3 QualcommTech row
    qi, qp, qc, qn = neigh(U, 0xb9ca8)
    assert (qc[0],qc[1],qc[2]) == (0xb9ca8,0xb9cde,"Qualcomm Technologies, Inc.") and len(qc[2]) == 27, "QualcommTech row text/len27 exact (drift headline)"
    assert (qp, qn) == QT105_NEIGH, "QualcommTech prev/next exact"
    assert qp == (0xb9c8e,"CompanyName"), "QualcommTech prev==CompanyName@0xb9c8e yes exact"
    assert len(qn[1]) <= 60, "QualcommTech next <=60c"
    gap_q = qn[0] - 0xb9ca8
    assert gap_q == 0x3e == 62, "gap QualcommTech-next 0x3e(62B) exact"
    print(f"TASK3 QualcommTech {qc[2]!r} len27 prev@{hex(qp[0])} {qp[1]!r} prev==CompanyName={'yes' if qp==(0xb9c8e,'CompanyName') else 'no'} "
          f"next@{hex(qn[0])} {qn[1][:60]!r} gap={hex(gap_q)}({gap_q}B)")
    # Task4 Next-of-RILAdaptat row (same row @0xb7178, re-derived via ChildRemoval neighbours)
    ci, cp2, cc2, cn2 = neigh(U, 0xb7178)
    assert cp2 == (0xb70f8,REGPATH_TEXT), "NextOfRIL prev==RILAdaptat@0xb70f8 plainly actual (same row as Task2 next)"
    assert (cc2[0],cc2[1],cc2[2]) == (0xb7178,0xb7190,"ChildRemoval") and len(cc2[2]) == 12, "NextOfRIL row @0xb7178 text/len12 exact"
    assert cn2 == (0xb7198,"SupriseRemoval"), "ChildRemoval next==SupriseRemoval (basis)"
    assert len(cc2[2]) <= 60, "NextOfRIL text <=60c"
    gap_c = 0xb7178 - 0xb70f8
    assert gap_c == 0x80 == 128, "gap NextOfRIL-RILAdaptat 0x80(128B) exact"
    print(f"TASK4 NextOfRIL @{hex(cc2[0])} len12 {cc2[2]!r} prev@{hex(cp2[0])} {cp2[1][:60]!r} prev==RILAdaptat={'yes' if cp2==(0xb70f8,REGPATH_TEXT) else 'no'} gap={hex(gap_c)}({gap_c}B)")
    # Task5 RILAdaptat census (substring CS)
    rl = [(s,t) for s,e,t in U if "RILAdaptat" in t]
    assert rl == [(0xb70f8,REGPATH_TEXT)] and len(rl) == 1, "RILAdaptat-containing x1 exact (candidate x1 confirmed)"
    assert (0xb70f8,REGPATH_TEXT) in rl, "@0xb70f8 membership yes"
    print(f"TASK5 RILAdaptat-CS x{len(rl)} @b70f8-membership={'yes' if (0xb70f8,REGPATH_TEXT) in rl else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-104)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("ril105", d[0xb70d0:0xb7108]), ("qualtech105", d[0xb9c8e:0xb9cb8]), ("nextril", d[0xb70f8:0xb7188])]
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
    print(f"FUZZ-DONE seed=0xA5 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane105)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Buffers no drift; RILAdaptat next=ChildRemoval gap128; QualcommTech next=FileDescription gap62; "
              f"NextOfRIL@b7178 ChildRemoval gap128 prev=RILAdaptat yes (same row); RILAdaptatx1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
