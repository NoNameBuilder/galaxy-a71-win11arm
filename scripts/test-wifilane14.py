#!/usr/bin/env python3
"""WIFILANE14 harness: whole-file ASCII %-run census (stdlib only).

Basis quoted: scripts/test-wifilane13.py imported (lane13) for aruns6 (ASCII>=6 maximal runs;
>=8 obtained by len filter on maximal runs — equivalent to lane10 maximal-expansion runs >=8),
uruns (UTF16>=4), classify_region7, placeholders12 (lane12 regex r'%[0-9]*[a-zA-Z%]+'),
maximal_ascii_run, mut_region (fuzz9 kinds 0..6 via lane10), BS, REGION_LO/HI; classifier_sanity
via lane13.lane12. Maximal ASCII run method: continuous bytes 0x20-0x7e (regex [\x20-\x7e]{6,}
whole file, len>=8 filter). No audit doc.

Task1: %-runs = maximal ASCII runs len>=8 containing '%'. Buckets len <=16 / 17-32 / 33-64 / >64.
UTF16 %-runs separate: uruns (UTF16>=4) containing '%', listed all.
Task2: placeholders over %-runs with lane12 regex; top12 by (-occurrences, first occurrence in
offset order) with run-containing counts. Bare-% runs: '%' present, zero regex matches.
Task3: %s-first = exists k in 0..2 with first k chars all non-alpha and text[k:k+2]=='%s'
(stated method). .bin+%% runs: ASCII>=8 runs containing both '.bin' and '%' anywhere.
Task4: region overlap = %-run START in [0x1de858,0x1e0858). Other194-containing = any other194
text as case-sensitive substring of the %-run text (lane13 method).
Task5 fuzz: Random(0x14), 12 cases cycling first-12 %-run byte slices, mut_region kinds i%7
(all flips inside %-run bytes), scratch tmp/phase-wifilane14/. Checks: readback, classifier sanity,
extractor at first-'%' rel offset, bucket sums, placeholder-occ <= '%' count, elapsed<=2s, wall<=45s.
Baseline asserts Task1 total verbatim (seed flips total -> FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane14"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane13 = _load("test_wifilane13", "test-wifilane13.py")
lane12, lane10 = lane13.lane12, lane13.lane10
aruns6, uruns, classify_region7 = lane13.aruns6, lane13.uruns, lane13.classify_region7
placeholders12, maximal_ascii_run, mut_region = lane13.placeholders12, lane13.maximal_ascii_run, lane13.mut_region
classifier_sanity = lane12.classifier_sanity
REGION_LO, REGION_HI, BS = lane13.REGION_LO, lane13.REGION_HI, lane13.BS
VERDICT = "WIFILANE14-PCTRUN5643-BARE31-SFIRST2619-FUZZ12-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
PCT_TOTAL = 5643
BUCKETS = {"<=16":289,"17-32":1660,"33-64":2746,">64":948}
TOP12 = [("%d",4818,2819),("%s",3653,3377),("%x",1411,737),("%02x",1257,181),("%u",889,560),
         ("%02X",420,62),("%p",390,309),("%08X",133,105),("%X",129,89),("%08x",124,118),
         ("%ul",80,2),("%lu",55,45)]
DISTINCT_TOK, TOTAL_OCC = 80, 13879
BARE_N = 31
BARE_FIRST5 = [(0x6b1af,"4,%@9hB*"),(0x701eb,"TI%@9h%@9"),(0x7024b,"TI%@9h%@9"),
               (0x7031b,"TI%@9h%@9"),(0x70383,"TI%@9h%@9")]
SFIRST_N = 2619
UTF16_PCT = [(0x1cdc80,"%swlfw_cal_%02d.bin"),(0x1cddd0,"%s%s"),(0x1cde30,".%02x"),
 (0x1cde40,"WLAN_CLPC.PROVISION%s"),(0x1cdef8,"%02X"),(0x1cdf18,"%sbdwlanu.b%s"),
 (0x1cdf38,"%sbdwlan.b%s"),(0x1ec1d2,BS.join(["/#10%"]) if False else "/#10%"),
 (0x1f7170,"%s"+BS+"%s"),(0x206078,"%sData.msc")]
OTHER194_CONTAINING_N = 19
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x14, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def pct_runs_of(data):
    return [(s,e,t) for s,e,_enc,t in aruns6(data) if len(t) >= 8 and "%" in t]
def bucket_of(n):
    return "<=16" if n <= 16 else ("17-32" if n <= 32 else ("33-64" if n <= 64 else ">64"))
def sfirst(t):
    return any(len(t) >= k+2 and all(not c.isalpha() for c in t[:k]) and t[k:k+2] == "%s" for k in range(3))

def check_census(expect_total=PCT_TOTAL):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    pct = pct_runs_of(d)
    assert len(pct) == expect_total, f"%-run total x{expect_total} (seed mutates this)"
    assert len(pct) == PCT_TOTAL, "ASCII>=8 %-run total exact"
    buckets = Counter(bucket_of(len(t)) for _,_,t in pct)
    assert {k: buckets.get(k,0) for k in BUCKETS} == BUCKETS and sum(buckets.values()) == len(pct), "length buckets exact/sum"
    print(f"TASK1 ASCII>=8 %-runs total={len(pct)} buckets={BUCKETS}")
    upct = [(s,t) for s,e,_enc,t in uruns(d) if "%" in t]
    assert upct == UTF16_PCT, "UTF16>=4 %-runs x10 exact"
    print(f"  UTF16-PCT x{len(upct)}: {[(hex(s),t) for s,t in upct]}")
    # Task2 placeholders
    occ, runcnt, first = Counter(), Counter(), {}
    for ri,(s,e,t) in enumerate(pct):
        toks = placeholders12(t)
        for oi,tok in enumerate(toks):
            occ[tok] += 1; first.setdefault(tok,(ri,oi))
        for tok in set(toks): runcnt[tok] += 1
    assert len(occ) == DISTINCT_TOK and sum(occ.values()) == TOTAL_OCC, "placeholder distinct/occ totals exact"
    top12 = [(tok,o,runcnt[tok]) for tok,o in sorted(occ.items(), key=lambda kv: (-kv[1], first[kv[0]]))[:12]]
    assert top12 == TOP12, "placeholder top12 (token,occ,run-containing) exact"
    print(f"TASK2 placeholders distinct={len(occ)} total_occ={sum(occ.values())} top12:")
    for tok,o,rc in top12: print(f"  PH {tok!r} occ={o} runs={rc}")
    bare = [(s,t) for s,e,t in pct if placeholders12(t) == ()]
    assert len(bare) == BARE_N and bare[:5] == BARE_FIRST5, "bare-% runs x31 + first5 exact"
    print(f"  BARE-PCT x{len(bare)} (zero regex matches despite %); first5:")
    for s,t in bare[:5]: print(f"    BARE {hex(s)} {t!r}")
    # Task3 %s-first + bin&pct
    sf = [(s,t) for s,e,t in pct if sfirst(t)]
    assert len(sf) == SFIRST_N, "%s-first runs x2619 exact"
    sfbin = [(s,t) for s,t in sf if ".bin" in t]
    assert sfbin == [], "%s-first containing .bin x0 exact"
    binpct = [(s,t) for s,e,t in pct if ".bin" in t]
    assert binpct == [], ".bin+%% ASCII>=8 runs x0 exact (demanded format0 recheck at run level)"
    print(f"TASK3 %-first count={len(sf)} (exists k<=2 non-alpha prefix then '%s'); of those .bin x{len(sfbin)} names=[]")
    print(f"  BIN-PCT runs containing both .bin and % x{len(binpct)} texts=[] (all <=8 cap vacuous; lane10 demanded format0 holds run-level)")
    # Task4 region overlap + other194-containing
    reg = [(s,t) for s,e,t in pct if REGION_LO <= s < REGION_HI]
    assert reg == [], "region-overlap %-runs x0 exact"
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == 202, "region runs x202 exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    other_texts = [t for _,_,t in other]
    containing = []
    for s,e,t in pct:
        ms = [x for x in other_texts if x in t]
        if ms: containing.append((s, max(ms, key=len), t))
    assert len(containing) == OTHER194_CONTAINING_N, "other194-containing %-runs x19 exact"
    print(f"TASK4 region-overlap %-runs x{len(reg)} offsets=[]; other194-containing %-runs x{len(containing)}; first5 examples:")
    for s,m,t in containing[:5]: print(f"    CONTAINS {hex(s)} ident={m!r} text={t[:80]!r}")
    return d, pct

def run_fuzz(d, pct):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    for i in range(N_FUZZ):
        s0, e0, t0txt = pct[i % 12]; kind = i % 7; t0 = time.monotonic()
        orig = d[s0:e0]; off = orig.find(b"%")
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            n_class, nother = classifier_sanity(data)
            runs = pct_runs_of(data)
            bk = Counter(bucket_of(len(t)) for _,_,t in runs)
            assert sum(bk.values()) == len(runs), "bucket sums == pct-run total"
            occ_total = sum(len(placeholders12(t)) for _,_,t in runs)
            pct_chars = sum(t.count("%") for _,_,t in runs)
            assert occ_total <= pct_chars, "placeholder occ bounded by %-char count"
            s, e, t = maximal_ascii_run(data, off if 0 <= off < len(data) else 0)
            assert 0 <= s <= e <= len(data), "extractor run in-buffer"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice@{hex(s0)} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} "
                  f"pct_runs={len(runs)} buckets={dict(bk)} ph_occ={occ_total} extract={t[:40]!r} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}(@{hex(s0)}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice@{hex(s0)} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}(@{hex(s0)}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice@{hex(s0)} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x14 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated %-run total {PCT_TOTAL}->{PCT_TOTAL+1}\n")
            check_census(expect_total=PCT_TOTAL+1)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d, pct = check_census()
        wall, maxt = run_fuzz(d, pct)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane14)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pct total{PCT_TOTAL} buckets{BUCKETS}; top %d/%s; bare{BARE_N}; sfirst{SFIRST_N}+bin0; "
              f"binpct0; region0; other194containing{OTHER194_CONTAINING_N}; utf16pct10; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
