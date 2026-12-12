#!/usr/bin/env python3
"""WIFILANE9-FUZZ harness: deterministic fuzz of lane9 region-walk + INF census (stdlib only).

Reuses region-walk/classify functions from scripts/test-wifilane9.py (importlib load):
uruns (UTF16LE >=4 runs), classify_region7, classify_other8, byte_hits; constants
NAMES9/REGION_LO/REGION_HI. Basis region = [0x1de858, 0x1e0858) of qcwlan7150.sys.

Baseline (unmutated, same harness): qcwlan7150.sys + qcsubsys7150.inf + qcwlan7150.inf
size/sha256 MATCH; region UTF16 runs x202, classes7 value-name8/path0/format-or-log0/other194,
other194 subclass pure-identifier194/ext0/path-sep0/multi0/other0 (round-8 tokens verbatim);
bdwlctl.bin whole-file ASCII hits [0x1df8b8] x1, UTF16 x0; INF census exact (below).

Fuzz (a) region: 30 cases, kind=i%7, over SCRATCH copies of the 8192B region slice only.
Mutator: one random.Random(1909) consumed in fixed case order (region cases 0..29, then INF).
Kinds: 0 byte-flips(xor FF x1..32), 1 UTF16-breaking (randomize odd-index bytes in a span),
2 zero-span, 3 random-bytes span, 4 truncation, 5 UTF16 token overwrite ('FuzzFuzz' UTF16LE),
6 span-shuffle. Invariants per case: readback==mutated copy, no exception, elapsed<=2s,
runs sorted/non-overlapping/in-slice, n_runs <= len(copy)//8 (region-derived max: each
UTF16>=4 run costs >=8B, disjoint), classify_region7 counts sum==n_runs,
classify_other8 counts over 'other' subset sum==other_count, split_camel no-crash on others.

Fuzz (b) INF: 10 cases = 2 files x 5 kinds (truncate-fraction, byte-flips, random-span,
token-edit 'Local'->'Xxxxx' UTF16LE at first hit, odd-truncation) over SCRATCH copies of
qcsubsys7150.inf/qcwlan7150.inf. Census = decode('utf-16le', errors='replace').splitlines(),
per-token LINE counts (case-insens substring, lane5 grep style). Invariants: no exception,
elapsed<=2s, census keys exact, every count int >=0.

Fuzz wall <=45s total. Violations are collected per case and asserted empty at end (rc1 if any).
--seed mode: writes expectation-flip note in scratch, baseline with region_n mutated -> FAIL rc1.
Scratch ONLY tmp/phase-wifilane9-fuzz/, removed on exit all modes; normal mode asserts absent
after explicit cleanup. Originals read-only (shas re-checked in baseline). No audit doc.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane9-fuzz"
_spec = importlib.util.spec_from_file_location("test_wifilane9", ROOT / "scripts" / "test-wifilane9.py")
lane9 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(lane9)
uruns, classify_region7, classify_other8, split_camel, byte_hits = (
    lane9.uruns, lane9.classify_region7, lane9.classify_other8, lane9.split_camel, lane9.byte_hits)
REGION_LO, REGION_HI = lane9.REGION_LO, lane9.REGION_HI
SLICE_LEN = REGION_HI - REGION_LO
VERDICT = "WIFILANE9FUZZ-REGION30-INF10-0VIOL-BASELINE8MATCH"
FUZZ_SEED, N_REGION, N_INF = 1909, 30, 10
CASE_MAX_S, WALL_MAX_S = 2.0, 45.0
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
INFS = {
 "qcsubsys7150.inf": ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", 41340,
     "e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab",
     {"lines":509,"WlanPathMapping":1,"Remote":1,"Local":2,"%13%":2,"wlanmdsp":1,"WLAN_Hashmapping":4,"ServiceBinary":2}),
 "qcwlan7150.inf": ("vendor/drivers/Drivers/WLAN/qcwlan7150.inf", 28484,
     "2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe",
     {"lines":344,"WlanPathMapping":0,"Remote":0,"Local":3,"%13%":2,"wlanmdsp":3,"WLAN_Hashmapping":0,"ServiceBinary":1})}
INF_TOKENS = ["WlanPathMapping","Remote","Local","%13%","wlanmdsp","WLAN_Hashmapping","ServiceBinary"]
REGION_N, REGION_CLASSES7 = 202, {"value-name":8, "path":0, "format-or-log":0, "other":194}
OTHER_CLASSES = {"ext":0, "path-sep":0, "pure-identifier":194, "multi-word":0, "other-unmatched":0}
BDWLCTL_HIT = 0x1df8b8
REGION_KINDS = ["byte-flips","utf16-breaking-odd-bytes","zero-span","random-span",
                "truncation","utf16-token-overwrite","span-shuffle"]
INF_KINDS = ["truncate-fraction","byte-flips","random-span","token-edit-Local","odd-truncation"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def inf_census(data):
    lines = data.decode("utf-16le", errors="replace").splitlines()
    return {"lines": len(lines),
            **{t: sum(1 for l in lines if t.lower() in l.lower()) for t in INF_TOKENS}}
def check_baseline(expect_region_n=REGION_N):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes(); inf_data = {}
    for name, (irel, isize, iwant, icensus) in INFS.items():
        ip = ROOT / irel
        assert ip.exists() and ip.stat().st_size == isize and sha(ip) == iwant, f"{name} size/sha MATCH"
        inf_data[name] = ip.read_bytes()
        got = inf_census(inf_data[name])
        assert got == icensus, f"{name} INF census baseline exact"
        print(f"SHA {name} size={isize} sha256={iwant} MATCH; INF-CENSUS baseline={icensus}")
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == expect_region_n, f"baseline region UTF16 runs x{expect_region_n} (seed mutates this)"
    assert len(region) == REGION_N, "baseline region runs x202 exact"
    c7 = Counter(classify_region7(t) for _,_,t in region)
    assert {k:c7.get(k,0) for k in REGION_CLASSES7} == REGION_CLASSES7, "baseline region7 value8/path0/format0/other194 exact"
    other = [t for _,_,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "baseline other194 exact"
    c8 = Counter(classify_other8(t) for t in other)
    assert {k:c8.get(k,0) for k in OTHER_CLASSES} == OTHER_CLASSES, "baseline other8 pure194/ext0/path0/multi0/other0 exact"
    ah, uh = byte_hits(d, "bdwlctl.bin", "A"), byte_hits(d, "bdwlctl.bin", "U")
    assert ah == [BDWLCTL_HIT] and uh == [], "baseline bdwlctl.bin A x1 @0x1df8b8 / U x0 exact"
    print(f"BASELINE region={len(region)} classes7={REGION_CLASSES7} other8={OTHER_CLASSES} "
          f"bdwlctl.bin A={[hex(x) for x in ah]} U={uh}")
    return d, inf_data

def mut_region(orig, rng, kind):
    b = bytearray(orig); n = len(b)
    if kind == 0:
        for _ in range(rng.randint(1, 32)): b[rng.randrange(n)] ^= 0xFF
    elif kind == 1:
        st = rng.randrange(n); span = rng.randint(16, 512)
        for i in range(st, min(n, st+span)):
            if i % 2 == 1: b[i] = rng.randrange(256)
    elif kind == 2:
        st = rng.randrange(n); span = rng.randint(16, 1024)
        for i in range(st, min(n, st+span)): b[i] = 0
    elif kind == 3:
        st = rng.randrange(n); span = rng.randint(16, 512)
        for i in range(st, min(n, st+span)): b[i] = rng.randrange(256)
    elif kind == 4:
        return bytes(b[:rng.randrange(n)])
    elif kind == 5:
        pat = "FuzzFuzz".encode("utf-16le") * 4; st = rng.randrange(max(1, n-len(pat)))
        b[st:st+len(pat)] = pat
    else:
        st = rng.randrange(n); en = min(n, st+rng.randint(16, 512))
        seg = list(b[st:en]); rng.shuffle(seg); b[st:en] = seg
    if bytes(b) == orig and b: b[0] ^= 1
    return bytes(b)
def mut_inf(orig, rng, kind):
    b = bytearray(orig); n = len(b)
    if kind == 0:
        return bytes(b[:int(n * rng.uniform(0.3, 0.8))])
    if kind == 1:
        for _ in range(20): b[rng.randrange(n)] ^= 0xFF
    elif kind == 2:
        st = rng.randrange(n); span = rng.randint(64, 512)
        for i in range(st, min(n, st+span)): b[i] = rng.randrange(256)
    elif kind == 3:
        repl = "Xxxxx".encode("utf-16le")
        hits = [bytes(b).find(w.encode("utf-16le")) for w in ("Local", "local")]
        hits = [j for j in hits if j >= 0]
        if hits:
            j = min(hits); b[j:j+len(repl)] = repl
        else: b[rng.randrange(n)] ^= 0xFF
    else:
        return bytes(b[:rng.randint(0, 1000)])
    if bytes(b) == orig and b: b[0] ^= 1
    return bytes(b)

def run_fuzz(d, inf_data):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED)
    region_slice = d[REGION_LO:REGION_HI]
    assert len(region_slice) == SLICE_LEN, "region slice 8192B exact"
    violations, maxt = [], 0.0
    t_start = time.monotonic()
    for i in range(N_REGION):
        kind = i % len(REGION_KINDS); t0 = time.monotonic()
        try:
            mutated = mut_region(region_slice, rng, kind)
            path = TMP / f"region-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "region scratch readback == mutated copy"
            runs = uruns(data); n = len(runs)
            assert n <= len(data)//8, f"n_runs {n} <= region-derived max len//8 {len(data)//8}"
            assert all(s >= 0 and e <= len(data) and e-s >= 8 for s,e,_,_ in runs), "runs in-slice >=8B"
            assert all(runs[k][1] <= runs[k+1][0] for k in range(n-1)), "runs sorted/non-overlapping"
            c7 = Counter(classify_region7(t) for *_, t in runs)
            assert sum(c7.values()) == n, "region7 class counts sum == total runs"
            others = [t for *_, t in runs if classify_region7(t) == "other"]
            c8 = Counter(classify_other8(t) for t in others)
            assert sum(c8.values()) == len(others), "other8 class counts sum == other runs"
            for t in others: split_camel(t)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <= 2s"
            print(f"FUZZ-REG case={i:02d} kind={REGION_KINDS[kind]} len={len(data)} runs={n} "
                  f"other={len(others)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"region-{i:02d}({REGION_KINDS[kind]}): AssertionError: {ex}")
            print(f"FUZZ-REG case={i:02d} kind={REGION_KINDS[kind]} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"region-{i:02d}({REGION_KINDS[kind]}): {type(ex).__name__}: {ex}")
            print(f"FUZZ-REG case={i:02d} kind={REGION_KINDS[kind]} VIOLATION {type(ex).__name__}: {ex}")
    files = list(INFS)
    for i in range(N_INF):
        name, kind = files[i // 5], i % 5; t0 = time.monotonic()
        try:
            mutated = mut_inf(inf_data[name], rng, kind)
            path = TMP / f"inf-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "INF scratch readback == mutated copy"
            c = inf_census(data)
            assert set(c) == {"lines", *INF_TOKENS}, "INF census keys exact"
            assert all(isinstance(v, int) and v >= 0 for v in c.values()), "INF counts int >=0"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <= 2s"
            print(f"FUZZ-INF case={i:02d} file={name} kind={INF_KINDS[kind]} len={len(data)} "
                  f"census={c} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"inf-{i:02d}({name}/{INF_KINDS[kind]}): AssertionError: {ex}")
            print(f"FUZZ-INF case={i:02d} file={name} kind={INF_KINDS[kind]} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"inf-{i:02d}({name}/{INF_KINDS[kind]}): {type(ex).__name__}: {ex}")
            print(f"FUZZ-INF case={i:02d} file={name} kind={INF_KINDS[kind]} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed={FUZZ_SEED} region_cases={N_REGION} inf_cases={N_INF} "
          f"violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"fuzz wall {wall:.3f}s <= 45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated baseline region_n {REGION_N}->{REGION_N+1}\n")
            check_baseline(expect_region_n=REGION_N+1)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d, inf_data = check_baseline()
        wall, maxt = run_fuzz(d, inf_data)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane9-fuzz)"
        # originals untouched by scratch mutations
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; baseline round8 tokens verbatim + INF census; "
              f"fuzz region{N_REGION}/inf{N_INF} violations0 max_case={maxt:.3f}s wall={wall:.3f}s<=45s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
