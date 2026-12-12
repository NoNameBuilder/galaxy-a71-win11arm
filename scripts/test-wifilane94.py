#!/usr/bin/env python3
"""WIFILANE94 harness: IsBugCheck row FULL + count row + PrevOfSubsys row + IsBug census (stdlib only).

Basis quoted: scripts/test-wifilane93.py imported (lane93) for FILES, QCADSP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: IsBugCheckEnabled@0xb6ed0 IS prev-of-SubsysCrashSig row (Task4 recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x94), 12 cases cycling slices [0xb6eb8,0xb6ee8), [0xb9a08,0xb9a26),
[0xb6ed0,0xb6f00) of base, mut_region kinds i%7, scratch tmp/phase-wifilane94/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane94"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane93 = _load("test_wifilane93", "test-wifilane93.py")
lane10 = lane93.lane10
uruns, mut_region, classifier_sanity = lane93.uruns, lane93.mut_region, lane93.classifier_sanity
FILES, BS, QCADSP_TEXT = lane93.FILES, lane93.BS, lane93.QCADSP_TEXT
VERDICT = "WIFILANE94-ISBUG2-COUNT94-FUZZ12-0VIOL"
ISBUG_TEXT = "IsBugCheckEnabled"
SUBSIG_TEXT = "SubsysCrashDetectionSignature"
ISBUG94_NEIGH = ((0xb6eb8,"LoadTimer"),(0xb6f00,SUBSIG_TEXT))
COUNT94_NEIGH = ((0xb9a08,"Name"),(0xb9a54,"data"))
ISBUG_OFFS = [0x36b40,0xb6ed0]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x94, 12, 2.0, 45.0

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
    # Task1 LoadTimer recheck
    _i, _p, lc, _n = neigh(U, 0xb6eb8)
    assert (lc[0],lc[1],lc[2]) == (0xb6eb8,0xb6eca,"LoadTimer") and len(lc[2]) == 9, "LoadTimer == lane93 (drift headline)"
    print(f"TASK1 LoadTimer @{hex(lc[0])} len{len(lc[2])} MATCH")
    # Task2 IsBugCheckEnabled row FULL
    ii, ip, ic, in_ = neigh(U, 0xb6ed0)
    assert (ic[0],ic[1],ic[2]) == (0xb6ed0,0xb6ef2,ISBUG_TEXT) and len(ic[2]) == 17, "IsBugCheck row text/len17 exact (drift headline)"
    assert (ip, in_) == ISBUG94_NEIGH, "IsBugCheck prev/next exact (whole-file U-run order)"
    assert ip == (0xb6eb8,"LoadTimer"), "IsBugCheck prev==LoadTimer@0xb6eb8 yes exact"
    assert len(in_[1]) <= 60, "IsBugCheck next <=60c"
    gap_i = in_[0] - 0xb6ed0
    assert gap_i == 0x30 == 48, "gap IsBugCheck-next 0x30(48B) exact"
    print(f"TASK2 IsBugCheck {ic[2]!r} len17 prev@{hex(ip[0])} {ip[1]!r} prev==LoadTimer={'yes' if ip==(0xb6eb8,'LoadTimer') else 'no'} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task3 count row
    ci, cp, cc, cn = neigh(U, 0xb9a16)
    assert (cc[0],cc[1],cc[2]) == (0xb9a16,0xb9a20,"count") and len(cc[2]) == 5, "count row text/len5 exact (drift headline)"
    assert (cp, cn) == COUNT94_NEIGH, "count prev/next exact"
    assert cp == (0xb9a08,"Name"), "count prev==Name3@0xb9a08 yes exact"
    assert len(cn[1]) <= 60, "count next <=60c"
    gap_c = cn[0] - 0xb9a16
    assert gap_c == 0x3e == 62, "gap count-next 0x3e(62B) exact"
    print(f"TASK3 count {cc[2]!r} len5 prev@{hex(cp[0])} {cp[1]!r} prev==Name3={'yes' if cp==(0xb9a08,'Name') else 'no'} "
          f"next@{hex(cn[0])} {cn[1][:60]!r} gap={hex(gap_c)}({gap_c}B)")
    # Task4 Prev-of-SubsysCrashSig row (same row @0xb6ed0, re-derived via SubsysCrashSig neighbours)
    si, sp2, sc2, sn2 = neigh(U, 0xb6f00)
    assert sp2 == (0xb6ed0,ISBUG_TEXT), "PrevOfSubsys == IsBugCheck@0xb6ed0 plainly actual (same row as Task2)"
    assert sn2 == (0xb6f40,"Force9fBugcheck"), "SubsysCrashSig next==Force9f (basis)"
    gap_s = 0xb6f00 - 0xb6ed0
    assert gap_s == 0x30 == 48, "gap SubsysCrashSig-PrevOfSubsys 0x30(48B) exact"
    print(f"TASK4 PrevOfSubsys @{hex(sp2[0])} len{len(sp2[1])} {sp2[1]!r} next==SubsysCrashSig={'yes' if sp2==(0xb6ed0,ISBUG_TEXT) else 'no'} gap={hex(gap_s)}({gap_s}B)")
    # Task5 IsBugCheckEnabled census
    ib = [(s,t) for s,e,t in U if ISBUG_TEXT in t]
    assert [s for s,_t in ib] == ISBUG_OFFS and len(ib) == 2, "IsBugCheck-containing x2 exact plainly actual (candidate x1 refuted; @0x36b40 basis + @0xb6ed0)"
    assert (0xb6ed0,ISBUG_TEXT) in ib, "@0xb6ed0 membership yes"
    print(f"TASK5 IsBugCheck-CS x{len(ib)} offsets={[hex(s) for s,_ in ib]} @b6ed0-membership={'yes' if (0xb6ed0,ISBUG_TEXT) in ib else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-93)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("isbug94", d[0xb6eb8:0xb6ee8]), ("count94", d[0xb9a08:0xb9a26]), ("prevsubsys", d[0xb6ed0:0xb6f00])]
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
    print(f"FUZZ-DONE seed=0x94 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane94)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; LoadTimer no drift; IsBugCheck next=SubsysCrashSig gap48; count next=data gap62; "
              f"PrevOfSubsys@b6ed0 gap48 next=SubsysCrashSig yes (same row); IsBugCheckx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
