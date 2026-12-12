#!/usr/bin/env python3
"""WIFILANE21 harness: pd_dump x9 text forms (stdlib only).

Basis quoted: scripts/test-wifilane20.py imported (lane20) for FILES (rel/size/sha), PD_TEXTS,
PD_OFFS, uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity.
Method stated: prefix-form by text startswith 'pd_dump_' / 'pd_dump*' / else other.
Subsystem token: idx=text.find('pd_dump'); rest starts at idx+8 (skip '_'/'*' after 'pd_dump');
token = rest up to next '.' or '*' (or end). Suffix = text after last '.' ('' if none -> other).
No audit doc. Binaries read-only.

Task5 fuzz: Random(0x21), 12 cases on base pd-region slice [first_pd_start,last_pd_end),
mut_region kinds i%7, scratch tmp/phase-wifilane21/. Checks: readback, classifier sanity,
uruns bound n*8<=len, pd count <= uruns count, form-classifier outputs bounded (prefix class in
set, 0<=subsys len<=text len, suffix len<=text len), elapsed<=2s, wall<=45s. Baseline pd9 count
asserted (seed flips 9->8 FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane21"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane20 = _load("test_wifilane20", "test-wifilane20.py")
lane10 = lane20.lane10
uruns, mut_region, classifier_sanity = lane20.uruns, lane20.mut_region, lane20.classifier_sanity
FILES, PD_TEXTS, PD_OFFS = lane20.FILES, lane20.PD_TEXTS, lane20.PD_OFFS
VERDICT = "WIFILANE21-PDFORM9-FUZZ12-0VIOL"
PREFIX_COUNTS = {"pd_dump_":6,"pd_dump*":2,"other":1}
STAR_COUNTS = [1,0,2,0,2,0,2,0,0]
SUBSYS_COUNTS = {"wlan_process":2,"audio":1,"audio_process":1,"charger":1,"charger_process":1,
 "sensor":1,"sensor_process":1,"M8998AAAAAAAAQ1234_AUDIO":1}
SUFFIX_COUNTS = {"elf":4,"count":5,"other":0}
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x21, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def prefix_form(t):
    if t.startswith("pd_dump_"): return "pd_dump_"
    if t.startswith("pd_dump*"): return "pd_dump*"
    return "other"
def subsystem_token(t):
    idx = t.find("pd_dump")
    if idx < 0: return ""
    rest = t[idx+8:]
    end = len(rest)
    for ch in (".","*"):
        j = rest.find(ch)
        if 0 <= j < end: end = j
    return rest[:end]
def suffix_class(t):
    suf = t.rsplit(".",1)[-1] if "." in t else ""
    return suf if suf in ("elf","count") else "other"

def check_census(expect_base_n=9):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    pd = [(s,t) for s,e,t in U if "pd_dump" in t]
    assert len(pd) == expect_base_n, f"base pd count x{expect_base_n} (seed mutates this)"
    assert len(pd) == 9 and pd == list(zip(PD_OFFS["base"], PD_TEXTS)), "base pd9 (offset,text) exact (drift headline)"
    assert len(set(PD_TEXTS)) == 9, "distinct9 recheck exact"
    print("TASK1 base pd9 verbatim (offset len text):")
    for off,t in pd: print(f"  PD9 {hex(off)} len={len(t)} {t!r}")
    # Task2 forms
    forms = [prefix_form(t) for t in PD_TEXTS]
    stars = [t.count("*") for t in PD_TEXTS]
    assert {k: forms.count(k) for k in PREFIX_COUNTS} == PREFIX_COUNTS, "prefix-form counts 6/2/1 exact"
    assert stars == STAR_COUNTS, "star occurrences per text exact"
    n_star = sum(1 for x in stars if x > 0); n_dotstar = sum(1 for t in PD_TEXTS if ".*." in t)
    assert (n_star, n_dotstar) == (4,1), "texts-with-* x4, .*.-texts x1 exact"
    print(f"TASK2 prefix counts {PREFIX_COUNTS}; stars/text={stars} texts-with-*={n_star} '.*.'-texts={n_dotstar}")
    for (off,t),f,st in zip(pd, forms, stars):
        print(f"  FORM {hex(off)} prefix={f} stars={st} {t!r}")
    # Task3 subsystems
    subs = [subsystem_token(t) for t in PD_TEXTS]
    subc = Counter(subs)
    assert dict(subc) == SUBSYS_COUNTS and len(subc) == 8, "subsystem token counts/distinct8 exact"
    print(f"TASK3 subsystem tokens distinct={len(subc)}:")
    for tok,c in subc.items(): print(f"  SUBSYS {tok!r} count={c}")
    # Task4 suffixes
    sufs = [suffix_class(t) for t in PD_TEXTS]
    assert {k: sufs.count(k) for k in SUFFIX_COUNTS} == SUFFIX_COUNTS, "suffix elf4/count5/other0 exact (drift headline if !=)"
    others = [t for t in PD_TEXTS if suffix_class(t) == "other"]
    assert others == [], "other-suffix texts x0 exact"
    print(f"TASK4 suffix elf={sufs.count('elf')} count={sufs.count('count')} other={sufs.count('other')} other-texts={others}")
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
            pd_runs = [t for _s,_e,_enc,t in U if "pd_dump" in t]
            assert len(pd_runs) <= len(U), "pd count bounded by uruns count"
            for t in pd_runs:
                assert prefix_form(t) in PREFIX_COUNTS, "prefix class sane"
                assert 0 <= len(subsystem_token(t)) <= len(t), "subsystem token bounded"
                assert suffix_class(t) in SUFFIX_COUNTS, "suffix class sane"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} pd={len(pd_runs)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x21 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane21)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pd9 no drift distinct9; prefix 6/2/1 stars-with4 dotstar1; subsys8 {list(SUBSYS_COUNTS)}; "
              f"suffix elf4/count5/other0; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
