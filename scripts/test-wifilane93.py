#!/usr/bin/env python3
"""WIFILANE93 harness: LoadTimer row FULL + Name3 row + PrevOfIsBug row + LoadTimer census (stdlib only).

Basis quoted: scripts/test-wifilane92.py imported (lane92) for FILES, QCADSP_TEXT, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (whole-file U-run order); idx0 no prev. Gaps = start-offset
arithmetic (startdiff basis). Note: LoadTimer@0xb6eb8 IS prev-of-IsBugCheckEnabled row (Task4 recheck same row).
No audit doc. Binaries read-only.

Task6 fuzz: Random(0x93), 12 cases cycling slices [0xb6e78,0xb6ec8), [0xb99f5,0xb9a18),
[0xb6ea8,0xb6ed0) of base, mut_region kinds i%7, scratch tmp/phase-wifilane93/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane93"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane92 = _load("test_wifilane92", "test-wifilane92.py")
lane10 = lane92.lane10
uruns, mut_region, classifier_sanity = lane92.uruns, lane92.mut_region, lane92.classifier_sanity
FILES, BS, QCADSP_TEXT = lane92.FILES, lane92.BS, lane92.QCADSP_TEXT
VERDICT = "WIFILANE93-LOADTIMER2-NAME3-FUZZ12-0VIOL"
LT93_NEIGH = ((0xb6e78,QCADSP_TEXT),(0xb6ed0,"IsBugCheckEnabled"))
NAME93_NEIGH = ((0xb99f5,"Data"),(0xb9a16,"count"))
LT_OFFS = [0x36a68,0xb6eb8]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x93, 12, 2.0, 45.0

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
    # Task1 qcadsp recheck
    _i, _p, qc, _n = neigh(U, 0xb6e78)
    assert (qc[0],qc[1],qc[2]) == (0xb6e78,0xb6eb6,QCADSP_TEXT) and len(qc[2]) == 31, "qcadsp == lane92 (drift headline)"
    print(f"TASK1 qcadsp @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 LoadTimer row FULL
    li, lp, lc, ln = neigh(U, 0xb6eb8)
    assert (lc[0],lc[1],lc[2]) == (0xb6eb8,0xb6eca,"LoadTimer") and len(lc[2]) == 9, "LoadTimer row text/len9 exact (drift headline)"
    assert (lp, ln) == LT93_NEIGH, "LoadTimer prev/next exact (whole-file U-run order)"
    assert lp == (0xb6e78,QCADSP_TEXT), "LoadTimer prev==qcadsp@0xb6e78 yes exact"
    assert len(ln[1]) <= 60, "LoadTimer next <=60c"
    gap_l = ln[0] - 0xb6eb8
    assert gap_l == 0x18 == 24, "gap LoadTimer-next 0x18(24B) exact"
    print(f"TASK2 LoadTimer {lc[2]!r} len9 prev@{hex(lp[0])} {lp[1]!r} prev==qcadsp={'yes' if lp==(0xb6e78,QCADSP_TEXT) else 'no'} "
          f"next@{hex(ln[0])} {ln[1][:60]!r} gap={hex(gap_l)}({gap_l}B)")
    # Task3 Name3 row
    ni, np_, nc, nn = neigh(U, 0xb9a08)
    assert (nc[0],nc[1],nc[2]) == (0xb9a08,0xb9a10,"Name") and len(nc[2]) == 4, "Name3 row text/len4 exact (drift headline)"
    assert (np_, nn) == NAME93_NEIGH, "Name3 prev/next exact"
    assert np_ == (0xb99f5,"Data"), "Name3 prev==Data3@0xb99f5 yes exact"
    assert len(nn[1]) <= 60, "Name3 next <=60c"
    gap_n = nn[0] - 0xb9a08
    assert gap_n == 0xe == 14, "gap Name3-next 0xe(14B) exact"
    print(f"TASK3 Name3 {nc[2]!r} len4 prev@{hex(np_[0])} {np_[1]!r} prev==Data3={'yes' if np_==(0xb99f5,'Data') else 'no'} "
          f"next@{hex(nn[0])} {nn[1][:60]!r} gap={hex(gap_n)}({gap_n}B)")
    # Task4 Prev-of-IsBugCheckEnabled row (same row @0xb6eb8, re-derived via IsBug neighbours)
    ii, ip2, ic2, in2 = neigh(U, 0xb6ed0)
    assert ip2 == (0xb6eb8,"LoadTimer"), "PrevOfIsBug == LoadTimer@0xb6eb8 plainly actual (same row as Task2)"
    assert in2 == (0xb6f00,"SubsysCrashDetectionSignature"), "IsBug next==SubsysCrashSig (basis)"
    gap_i = 0xb6ed0 - 0xb6eb8
    assert gap_i == 0x18 == 24, "gap IsBug-PrevOfIsBug 0x18(24B) exact"
    print(f"TASK4 PrevOfIsBug @{hex(ip2[0])} len{len(ip2[1])} {ip2[1]!r} next==IsBug={'yes' if ip2==(0xb6eb8,'LoadTimer') else 'no'} gap={hex(gap_i)}({gap_i}B)")
    # Task5 LoadTimer census
    lt = [(s,t) for s,e,t in U if "LoadTimer" in t]
    assert [s for s,_t in lt] == LT_OFFS and len(lt) == 2, "LoadTimer-containing x2 exact plainly actual (@0x36a68 basis + @0xb6eb8)"
    assert (0xb6eb8,"LoadTimer") in lt, "@0xb6eb8 membership yes"
    print(f"TASK5 LoadTimer-CS x{len(lt)} offsets={[hex(s) for s,_ in lt]} @b6eb8-membership={'yes' if (0xb6eb8,'LoadTimer') in lt else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-92)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("loadtimer93", d[0xb6e78:0xb6ec8]), ("name3", d[0xb99f5:0xb9a18]), ("previsbug", d[0xb6ea8:0xb6ed0])]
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
    print(f"FUZZ-DONE seed=0x93 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane93)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; qcadsp no drift; LoadTimer next=IsBugCheckEnabled gap24; Name3 next=count gap14; "
              f"PrevOfIsBug@b6eb8 gap24 next=IsBug yes (same row); LoadTimerx2; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
