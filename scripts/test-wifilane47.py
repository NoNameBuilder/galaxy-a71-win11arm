#!/usr/bin/env python3
"""WIFILANE47 harness: 8998 row + (null) row + WaitForVol row + Parameters-2nd (stdlib only).

Basis quoted: scripts/test-wifilane46.py imported (lane46) for FILES, uruns (maximal UTF16>=4
runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent
uruns file-order (U-run order); idx0 has no prev (no wrap). No audit doc. Binaries read-only.

Task6 fuzz: Random(0x47), 12 cases cycling slices [0x36740,0x367a0), [0x368f0,0x36940),
[0x36c30,0x36ca0), [0x370c0,0x37110) of base, mut_region kinds i%7, scratch tmp/phase-wifilane47/.
Checks: readback, classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s,
wall<=45s. Baseline .count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch
removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane47"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane46 = _load("test_wifilane46", "test-wifilane46.py")
lane10 = lane46.lane10
uruns, mut_region, classifier_sanity = lane46.uruns, lane46.mut_region, lane46.classifier_sanity
FILES, BS = lane46.FILES, lane46.BS
VERDICT = "WIFILANE47-8998-NULLFIRST-PARAM2-FUZZ12-0VIOL"
N8998_NEIGH = ((0x370c8,"QCPD"),(0x370e8,"pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count"))
WAIT_NEIGH = ((0x36c50,"Parameters"),(0x36ca8,"FirmwareID"))
Fuzz_SEED = 0x47
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x47, 12, 2.0, 45.0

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
    # Task1 QCPD recheck
    _i, _p, qc, _n = neigh(U, 0x370c8)
    assert (qc[0],qc[1],qc[2]) == (0x370c8,0x370d0,"QCPD") and len(qc[2]) == 4, "QCPD == lane46 (drift headline)"
    print(f"TASK1 QCPD @{hex(qc[0])} len{len(qc[2])} MATCH")
    # Task2 8998 row
    n8i, n8p, n8c, n8n = neigh(U, 0x370d8)
    assert (n8c[0],n8c[1],n8c[2]) == (0x370d8,0x370e0,"8998") and len(n8c[2]) == 4, "8998 row text/len4 exact (drift headline)"
    assert (n8p, n8n) == N8998_NEIGH, "8998 prev/next exact (U-run order)"
    assert n8p == (0x370c8,"QCPD"), "8998 prev==QCPD@0x370c8 yes exact"
    assert len(n8n[1]) <= 60, "8998 next <=60c"
    gap_8 = n8n[0] - 0x370d8
    assert gap_8 == 0x10 == 16, "gap 8998-next 0x10(16B) exact"
    print(f"TASK2 8998 {n8c[2]!r} len4 prev@{hex(n8p[0])} {n8p[1]!r} prev==QCPD={'yes' if n8p==(0x370c8,'QCPD') else 'no'} "
          f"next@{hex(n8n[0])} {n8n[1][:60]!r} gap={hex(gap_8)}({gap_8}B)")
    # Task3 (null) row -- idx0, no prev
    nui, nup, nuc, nun = neigh(U, 0x36778)
    assert (nuc[0],nuc[1],nuc[2]) == (0x36778,0x36784,"(null)") and len(nuc[2]) == 6, "(null) row text/len6 exact (drift headline, parens preserved)"
    assert nui == 0 and nup is None, "(null) is uruns idx0, no prev (no wrap)"
    assert nun == (0x36918,"NULL"), "(null) next==NULL@0x36918 yes exact"
    gap_null = 0x36918 - 0x36778
    assert gap_null == 0x1a0 == 416, "gap NULL-(null) 0x1a0(416B) exact"
    print(f"TASK3 (null) @{hex(nuc[0])} len6 {nuc[2]!r} idx={nui} prev=None(first) next@{hex(nun[0])} {nun[1]!r} "
          f"next==NULL={'yes' if nun==(0x36918,'NULL') else 'no'} gap={hex(gap_null)}({gap_null}B)")
    # Task4 WaitForVol row
    wi, wp, wc, wn = neigh(U, 0x36c68)
    assert (wc[0],wc[1],wc[2]) == (0x36c68,0x36ca0,"WaitForVolStartupAppComplete") and len(wc[2]) == 28, "WaitForVol row text/len28 exact (drift headline)"
    assert (wp, wn) == WAIT_NEIGH, "WaitForVol prev/next exact"
    assert wp == (0x36c50,"Parameters"), "WaitForVol prev==Parameters@0x36c50 yes exact"
    assert len(wn[1]) <= 60, "WaitForVol next <=60c"
    gap_w = wn[0] - 0x36c68
    assert gap_w == 0x40 == 64, "gap WaitForVol-next 0x40(64B) exact"
    print(f"TASK4 WaitForVol {wc[2]!r} len28 prev@{hex(wp[0])} {wp[1]!r} prev==Parameters={'yes' if wp==(0x36c50,'Parameters') else 'no'} "
          f"next@{hex(wn[0])} {wn[1][:60]!r} gap={hex(gap_w)}({gap_w}B)")
    # Task5 Parameters-2nd row
    par = [(s,t) for s,e,t in U if "Parameters" in t]
    assert par == [(0x36c50,"Parameters"),(0xb74b0,"Parameters")] and len(par) == 2, "Parameters x2 == lane46 exact"
    p2i, p2p, p2c, p2n = neigh(U, 0xb74b0)
    assert (p2c[0],p2c[1],p2c[2]) == (0xb74b0,0xb74c4,"Parameters") and len(p2c[2]) == 10, "Parameters-2nd @0xb74b0 text/len10 exact"
    assert p2c[2].count("Parameters") == 1, "'Parameters' substring count in 2nd text x1 exact plainly"
    print(f"TASK5 Parameters-2nd @{hex(p2c[0])} len10 {p2c[2]!r} substr-count={p2c[2].count('Parameters')} prev@{hex(p2p[0])} {p2p[1][:60]!r} next@{hex(p2n[0])} {p2n[1][:60]!r}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-46)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("nullstart", d[0x36740:0x367a0]), ("nullgap", d[0x368f0:0x36940]), ("wait", d[0x36c30:0x36ca0]), ("n8998", d[0x370c0:0x37110])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 4]; kind = i % 7; t0 = time.monotonic()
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
    print(f"FUZZ-DONE seed=0x47 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane47)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; QCPD no drift; 8998 next=M8998row gap16; (null) idx0 gap416 to NULL; "
              f"Wait next=FirmwareID gap64; Param2@b74b0 substr1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
