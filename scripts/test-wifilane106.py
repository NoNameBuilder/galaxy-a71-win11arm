#!/usr/bin/env python3
"""WIFILANE106 harness: ChildRemoval row FULL + FileDescription row + NextOfChild row + census (stdlib only).

Basis quoted: scripts/test-wifilane105.py imported (lane105) for FILES, REGPATH_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: NextOfChild@0xb7198 (SupriseRemoval) is next row of Task2 (recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0xA6), 12 cases cycling slices [0xb70f8,0xb7188), [0xb9ca8,0xb9cf6),
[0xb7178,0xb71a8) of base, mut_region kinds i%7, scratch tmp/phase-wifilane106/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane106"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane105 = _load("test_wifilane105", "test-wifilane105.py")
lane10 = lane105.lane10
uruns, mut_region, classifier_sanity = lane105.uruns, lane105.mut_region, lane105.classifier_sanity
FILES, BS, REGPATH_TEXT = lane105.FILES, lane105.BS, lane105.REGPATH_TEXT
VERDICT = "WIFILANE106-CHILDREM3-FILEDESC106-FUZZ12-0VIOL"
CHILD106_NEIGH = ((0xb70f8,REGPATH_TEXT),(0xb7198,"SupriseRemoval"))
FD106_NEIGH = ((0xb9ca8,"Qualcomm Technologies, Inc."),(0xb9d08,"Qualcomm Audio DSP Subsystem Driver"))
CHILD_OFFS = [0x36a80,0xb6df8,0xb7178]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xA6, 12, 2.0, 45.0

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
    # Task1 RILAdaptat recheck
    _i, _p, rc, _n = neigh(U, 0xb70f8)
    assert (rc[0],rc[1],rc[2]) == (0xb70f8,0xb7172,REGPATH_TEXT) and len(rc[2]) == 61, "RILAdaptat == lane105 (drift headline)"
    print(f"TASK1 RILAdaptat @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 ChildRemoval row FULL
    ci, cp, cc, cn = neigh(U, 0xb7178)
    assert (cc[0],cc[1],cc[2]) == (0xb7178,0xb7190,"ChildRemoval") and len(cc[2]) == 12, "ChildRemoval row text/len12 exact (drift headline)"
    assert (cp, cn) == CHILD106_NEIGH, "ChildRemoval prev/next exact (whole-file U-run order)"
    assert cp == (0xb70f8,REGPATH_TEXT), "ChildRemoval prev==RILAdaptat@0xb70f8 yes exact"
    assert len(cn[1]) <= 60, "ChildRemoval next <=60c"
    gap_c = cn[0] - 0xb7178
    assert gap_c == 0x20 == 32, "gap ChildRemoval-next 0x20(32B) exact"
    print(f"TASK2 ChildRemoval {cc[2]!r} len12 prev@{hex(cp[0])} {cp[1][:60]!r} prev==RILAdaptat={'yes' if cp==(0xb70f8,REGPATH_TEXT) else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task3 FileDescription row
    fi, fp, fc, fn = neigh(U, 0xb9ce6)
    assert (fc[0],fc[1],fc[2]) == (0xb9ce6,0xb9d04,"FileDescription") and len(fc[2]) == 15, "FileDescription row text/len15 exact (drift headline)"
    assert (fp, fn) == FD106_NEIGH, "FileDescription prev/next exact"
    assert fp == (0xb9ca8,"Qualcomm Technologies, Inc."), "FileDescription prev==QualcommTech@0xb9ca8 yes exact"
    assert len(fn[1]) <= 60, "FileDescription next <=60c"
    gap_f = fn[0] - 0xb9ce6
    assert gap_f == 0x22 == 34, "gap FileDescription-next 0x22(34B) exact"
    print(f"TASK3 FileDescription {fc[2]!r} len15 prev@{hex(fp[0])} {fp[1]!r} prev==QualcommTech={'yes' if fp==(0xb9ca8,'Qualcomm Technologies, Inc.') else 'no'} "
          f"next@{hex(fn[0])} {fn[1][:60]!r} gap={hex(gap_f)}({gap_f}B)")
    # Task4 Next-of-ChildRemoval row (same row @0xb7198, re-derived via SupriseRemoval neighbours)
    si, sp2, sc2, sn2 = neigh(U, 0xb7198)
    assert sp2 == (0xb7178,"ChildRemoval"), "NextOfChild prev==ChildRemoval@0xb7178 plainly actual (same row as Task2 next)"
    assert (sc2[0],sc2[1],sc2[2]) == (0xb7198,0xb71b4,"SupriseRemoval") and len(sc2[2]) == 14, "NextOfChild row @0xb7198 text/len14 exact"
    assert sn2 == (0xb71b8,"SurpriseRemovePD"), "SupriseRemoval next==SurpriseRemovePD (basis)"
    assert len(sc2[2]) <= 60, "NextOfChild text <=60c"
    gap_s = 0xb7198 - 0xb7178
    assert gap_s == 0x20 == 32, "gap NextOfChild-ChildRemoval 0x20(32B) exact"
    print(f"TASK4 NextOfChild @{hex(sc2[0])} len14 {sc2[2]!r} prev@{hex(sp2[0])} {sp2[1]!r} prev==ChildRemoval={'yes' if sp2==(0xb7178,'ChildRemoval') else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 ChildRemoval census (containing CS; includes ChildRemovalTimeout rows)
    ch = [(s,t) for s,e,t in U if "ChildRemoval" in t]
    assert [s for s,_t in ch] == CHILD_OFFS and len(ch) == 3, "ChildRemoval-containing x3 exact plainly actual (candidate x1 refuted; Timeout x2 + exact x1)"
    assert (0xb7178,"ChildRemoval") in ch, "@0xb7178 membership yes"
    print(f"TASK5 ChildRemoval-CS x{len(ch)} offsets={[hex(s) for s,_ in ch]} @b7178-membership={'yes' if (0xb7178,'ChildRemoval') in ch else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-105)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("childrem106", d[0xb70f8:0xb7188]), ("filedesc106", d[0xb9ca8:0xb9cf6]), ("nextchild", d[0xb7178:0xb71a8])]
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
    print(f"FUZZ-DONE seed=0xA6 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane106)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; RILAdaptat no drift; ChildRemoval next=SupriseRemoval gap32; FileDescription next=QualcommAudioDSP gap34; "
              f"NextOfChild@b7198 SupriseRemoval gap32 prev=ChildRemoval yes (same row); ChildRemovalx3; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
