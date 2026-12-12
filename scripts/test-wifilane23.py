#!/usr/bin/env python3
"""WIFILANE23 harness: DosDevices census + 8998 U-runs (stdlib only).

Basis quoted: scripts/test-wifilane22.py imported (lane22) for FILES (rel/size/sha), PD_OFFS/
PD_TEXTS (via lane21), M_NEIGH, uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds),
classifier_sanity. Method stated: maximal U-runs>=4 (uruns regex) containing CS substring.
No audit doc. Binaries read-only.

Task4 arithmetic: gap = Dos_start - last_pd_start (hex+dec) and Dos_start - M_run_end.
Interval (last_pd_start, Dos_start] start-in count asserted actual (plainly 1: only the
DosDevices run itself starts in interval; prev '8998' run starts BEFORE last_pd_start).
Task5 fuzz: Random(0x23), 12 cases on base slice [0x370d8,0x37158] (8998-run..Dos-run),
mut_region kinds i%7, scratch tmp/phase-wifilane23/. Checks: readback, classifier sanity,
uruns bound n*8<=len, 8998-U count in slice bounded, elapsed<=2s, wall<=45s. Baseline whole-sys
8998-U count 2 asserted (seed flips 2->3 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane23"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane22 = _load("test_wifilane22", "test-wifilane22.py")
lane10 = lane22.lane10
uruns, mut_region, classifier_sanity = lane22.uruns, lane22.mut_region, lane22.classifier_sanity
FILES, PD_OFFS, PD_TEXTS = lane22.FILES, lane22.PD_OFFS, lane22.PD_TEXTS
BS = chr(92)
VERDICT = "WIFILANE23-DOSDEV3-8998X2-FUZZ12-0VIOL"
MTEXT = lane22.MTEXT
DOS_U = [(0x37140,0x37158,BS+"DosDevices"+BS),
 (0xb6fe8,0xb7012,BS+"DosDevices"+BS+"AMSSStats"),
 (0xb74e0,0xb74fe,BS+"DosDevices"+BS+"QSM")]
N8998_U = [(0x370d8,0x370e0,"8998"),(0x370e8,0x3713c,MTEXT)]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x23, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_census(expect_8998=2):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 M-row neighbors recheck
    m_off = PD_OFFS["base"][8]
    assert PD_TEXTS[8] == MTEXT, "M-row text token exact"
    i = [j for j,(s,e,t) in enumerate(U) if s == m_off][0]
    prev, cur, nxt = U[i-1], U[i], U[i+1]
    assert (prev[0],prev[2]) == lane22.M_NEIGH[0] and (nxt[0],nxt[2]) == lane22.M_NEIGH[1], \
        "M neighbors == lane22 tokens (8998@0x370d8 / DosDevices@0x37140) exact (drift headline)"
    assert (cur[0],cur[1],cur[2]) == (0x370e8,0x3713c,MTEXT), "M-row span/text exact"
    print(f"TASK1 M neighbors recheck: prev@{hex(prev[0])} {prev[2]!r} cur[{hex(cur[0])}..{hex(cur[1])}) {cur[2]!r} next@{hex(nxt[0])} {nxt[2]!r}")
    # Task2 DosDevices census
    dd = [(s,e,t) for s,e,t in U if "DosDevices" in t]
    assert dd == DOS_U and len(dd) == 3, "DosDevices U-CS whole-base x3 exact"
    print(f"TASK2 DosDevices U-CS x{len(dd)} (ALL <=8 quoted):")
    for s,e,t in dd: print(f"  DOSDEV {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    assert dd[0] == (0x37140,0x37158,BS+"DosDevices"+BS), "@0x37140 row full text exact (drift headline)"
    # Task3 8998 census
    n8 = [(s,e,t) for s,e,t in U if "8998" in t]
    assert len(n8) == expect_8998, f"8998-U count x{expect_8998} (seed mutates this)"
    assert n8 == N8998_U, "8998 U runs x2 (offset-sorted) exact"
    not_m = [(s,t) for s,e,t in n8 if t != MTEXT]
    assert not_m == [(0x370d8,"8998")], "8998 texts != M-row x1 exact"
    print(f"TASK3 8998 U-CS x{len(n8)} offsets={[hex(s) for s,_,_ in n8]}; !=M-row texts={not_m}")
    # Task4 geography
    last_start = PD_OFFS["base"][-1]; dos_start = dd[0][0]; m_end = cur[1]
    gap_start = dos_start - last_start; gap_end = dos_start - m_end
    assert (last_start, dos_start, gap_start, gap_end) == (0x370e8, 0x37140, 0x58, 0x4), "post-pd gap arithmetic exact"
    mid = [(s,t) for s,e,t in U if last_start < s <= dos_start]
    assert mid == [(0x37140, BS+"DosDevices"+BS)] and len(mid) == 1, "starts-in (last_pd,Dos] x1 actual exact"
    print(f"TASK4 last_pd_start={hex(last_start)} Dos_start={hex(dos_start)} gap_start={hex(gap_start)}({gap_start}B) "
          f"M_end={hex(m_end)} gap_end={hex(gap_end)}({gap_end}B); starts-in-interval x{len(mid)}:")
    for s,t in mid: print(f"  INTERVAL {hex(s)} {t[:60]!r}")
    print(f"  (prev '8998' run starts @{hex(prev[0])} BEFORE last_pd_start, hence not in interval)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    orig_all = datas["base"][0x370d8:0x37158]
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig_all, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            n8 = sum(1 for _s,_e,_enc,t in U if "8998" in t)
            assert 0 <= n8 <= len(U), "8998-U slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} n8998={n8} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x23 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated 8998-U count 2->3\n")
            check_census(expect_8998=3)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane23)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; neighbors no drift; DosDevices x3; 8998 x2 offsets 370d8/370e8; "
              f"gap 0x58 start / 0x4 end interval-starts1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
