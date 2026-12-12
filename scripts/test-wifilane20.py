#!/usr/bin/env python3
"""WIFILANE20 harness: pd_dump x9 shared U-run texts verbatim (stdlib only).

Basis quoted: scripts/test-wifilane19.py imported (lane19) for FILES (rel/size/sha), PD_TEXTS,
PD_OFFS (per-file offsets parallel to PD_TEXTS), uruns (maximal UTF16>=4 runs), mut_region
(fuzz9 kinds 0..6), classifier_sanity. Method stated: maximal U-runs >=4 chars (uruns regex
(?:[\\x20-\\x7e]\\x00){4,}) containing 'pd_dump' case-sensitive substring/recorded. Substring
classes CS: 'wlan', '.elf', '.count' (overlaps allowed, counts independent). No audit doc.

Task3 ti-equality: per base text, exact membership in ti pd-text set; ti offsets per matched
text logged (lane19 PD_OFFS['ti'] parallel list).
Task5 fuzz: Random(0x20), 12 cases on base pd_dump-region slice [first_pd_start,last_pd_end),
mut_region kinds i%7, scratch tmp/phase-wifilane20/. Checks: readback, classifier sanity,
uruns bound n*8<=len, pd_dump-CS count <= uruns count, elapsed<=2s, wall<=45s. Baseline base
pd-count 9 asserted (seed flips 9->8 FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane20"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane19 = _load("test_wifilane19", "test-wifilane19.py")
lane10 = lane19.lane10
uruns, mut_region, classifier_sanity = lane19.uruns, lane19.mut_region, lane19.classifier_sanity
FILES, PD_TEXTS, PD_OFFS = lane19.FILES, lane19.PD_TEXTS, lane19.PD_OFFS
VERDICT = "WIFILANE20-PD9-SHARED9-FUZZ12-0VIOL"
BASE_GAPS = [160,72,144,80,48,78,42,96]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x20, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_census(expect_base_n=9):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    per_file = {}
    for label in ("base","ti"):
        d = datas[label]
        U = [(s,e,t) for s,e,_enc,t in uruns(d)]
        pd = [(s,t) for s,e,t in U if "pd_dump" in t]
        per_file[label] = pd
        print(f"TASK1 {label} pd_dump U-runs(CS) x{len(pd)} offsets={[hex(s) for s,_ in pd]}")
    assert len(per_file["base"]) == expect_base_n, f"base pd count x{expect_base_n} (seed mutates this)"
    assert len(per_file["base"]) == 9 and len(per_file["ti"]) == 9, "pd counts 9/9 exact (drift headline if !=9)"
    assert per_file["base"] == list(zip(PD_OFFS["base"], PD_TEXTS)), "base pd (offset,text) == lane19 exact"
    assert per_file["ti"] == list(zip(PD_OFFS["ti"], PD_TEXTS)), "ti pd (offset,text) == lane19 exact"
    assert len(set(PD_TEXTS)) == 9, "distinct base texts x9 exact"
    n_wlan = sum("wlan" in t for t in PD_TEXTS); n_elf = sum(".elf" in t for t in PD_TEXTS); n_count = sum(".count" in t for t in PD_TEXTS)
    assert (n_wlan, n_elf, n_count) == (2,4,5), "substring classes wlan2/.elf4/.count5 exact"
    print("TASK2 base nine texts verbatim (offset len text):")
    for off, t in zip(PD_OFFS["base"], PD_TEXTS):
        print(f"  PD9 {hex(off)} len={len(t)} {t!r}")
    print(f"  CLASSES 'wlan'(CS)={n_wlan} '.elf'={n_elf} '.count'={n_count} (overlaps independent)")
    # Task3 ti equality matrix count only + ti offsets rows
    ti_set = {t for _s,t in per_file["ti"]}
    matched = [t for t in PD_TEXTS if t in ti_set]; unmatched = [t for t in PD_TEXTS if t not in ti_set]
    assert len(matched) == 9 and unmatched == [], "ti matched 9/9 unmatched x0 exact"
    print(f"TASK3 ti-equality matched={len(matched)}/9 unmatched={unmatched}")
    for t, off in zip(PD_TEXTS, PD_OFFS["ti"]):
        print(f"  TI-MATCH {t!r} ti_off={hex(off)}")
    # Task4 geography
    offs = PD_OFFS["base"]
    gaps = [b-a for a,b in zip(offs, offs[1:])]
    assert gaps == BASE_GAPS, "base gap diffs x8 exact"
    gi = max(range(len(gaps)), key=lambda i: gaps[i])
    print(f"TASK4 base pd offsets min={hex(min(offs))} max={hex(max(offs))} gaps={gaps} "
          f"largest={gaps[gi]} between {hex(offs[gi])}..{hex(offs[gi+1])}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    lo = PD_OFFS["base"][0]; hi = PD_OFFS["base"][-1] + 2*len(PD_TEXTS[-1])
    orig_all = datas["base"][lo:hi]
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
            pdn = sum(1 for _s,_e,_enc,t in U if "pd_dump" in t)
            assert 0 <= pdn <= len(U), "pd_dump count bounded by uruns count"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} pd={pdn} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x20 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated base pd-count 9->8\n")
            check_census(expect_base_n=8)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane20)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        gi = max(range(8), key=lambda i: BASE_GAPS[i])
        print(f"live OK: {VERDICT}; pd9/9 no drift; distinct9 wlan2/elf4/count5; ti matched9/9; "
              f"gaps largest{BASE_GAPS[gi]}@{hex(PD_OFFS['base'][gi])}..{hex(PD_OFFS['base'][gi+1])}; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
