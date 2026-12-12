#!/usr/bin/env python3
"""WIFILANE15 harness: 19 identifier-format runs + bare-31 classification (stdlib only).

Basis quoted: scripts/test-wifilane14.py imported (lane14) for pct_runs_of (ASCII>=8 maximal
0x20-0x7e runs containing '%', >=6-regex + len>=8 filter), placeholders12 (lane12 regex
r'%[0-9]*[a-zA-Z%]+'), uruns/classify_region7 (lane8/9 other194 basis), maximal_ascii_run,
mut_region (fuzz9 kinds 0..6), classifier_sanity, BS, REGION_LO/HI [0x1de858,0x1e0858).
Other194 slice stated: whole-file uruns region-filtered to [0x1de858,0x1e0858), classify7
'other'; asserted span first@0x1dea60 last-end@0x1e086c. No audit doc.

Task2: per %-run, identifiers contained = other194 texts occurring as case-sensitive substrings
(overlapping occurrences, step-1 find); positions are char offsets in run text. Display text[:140]
(actual max len 109 asserted, no truncation). Distinct idents + occurrence counts.
Task3: position census per OCCURRENCE: pos0 (pos==0) vs mid (pos>0). Preceding-placeholder =
text[pos-2:pos] in {'%s','%d'} directly before occurrence start.
Task4 bare-31: %-runs with zero lane12-regex matches. Per run: has-space, has-dot, alpha-ratio
bucket (alpha_chars/len: zero==0, low (0,0.5], high >0.5). %-follow buckets per '%' occurrence:
next char digit/letter/space/punct-other/end-of-run. Reconcile: %<letter> must be 0 (direct match
would satisfy lane12 regex); %<digit> cases fail because after digits comes punct/space/end.
Task5 fuzz: Random(0x15), 12 cases cycling first-12 identifier-format run slices, mut_region
kinds i%7 (flips inside those bytes), scratch tmp/phase-wifilane15/. Checks: readback, classifier
sanity, substring-occ bounded (positions in-text, pos0+mid==occ total, containing<=pct runs),
elapsed<=2s, wall<=45s. Baseline %-total 5643 + ident rows 19 asserted (seed flips 19->20 FAIL rc1).
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane15"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane14 = _load("test_wifilane14", "test-wifilane14.py")
lane10 = lane14.lane10
pct_runs_of, placeholders12 = lane14.pct_runs_of, lane14.placeholders12
uruns, classify_region7, maximal_ascii_run, mut_region = (
    lane14.uruns, lane14.classify_region7, lane14.maximal_ascii_run, lane14.mut_region)
classifier_sanity = lane14.classifier_sanity
REGION_LO, REGION_HI = lane14.REGION_LO, lane14.REGION_HI
VERDICT = "WIFILANE15-IDENTFMT19-BARE31-FUZZ12-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
PCT_TOTAL = 5643
# (run_off, [(ident,pos),...] sorted by pos)
IDENT_ROWS = [
 (0x18b5c0,[("maxBssListIdicateSize",77)]),(0x18d798,[("roamChannelListType",4)]),
 (0x18e9c8,[("BIPEnable",4)]),(0x18e9e8,[("DFSEnhancement",4)]),(0x1930d8,[("TxBatchSize",0)]),
 (0x1947d8,[("fwVersion",14)]),(0x19eda8,[("KeepAlivePatternNum",18)]),
 (0x19eeb0,[("RejuvenateMask",12),("RejuvenateMask",39)]),
 (0x19fe00,[("enableRandomizeScanChannelList",70)]),
 (0x1c6c48,[("IdlePowerSave",71),("ProtocolPowerSave",89)]),
 (0x1c7448,[("IdlePowerSave",70),("ProtocolPowerSave",88)]),
 (0x1c8c30,[("extapEnable",68)]),(0x1ca960,[("P2pWFDPerf",49)]),
 (0x1cf108,[("RejuvenateMask",11)]),(0x1d7dd8,[("TxBatchSize",10)]),
 (0x1d8400,[("enableRscOffload",42)]),(0x1f1318,[("WlanLocationClient",0)]),
 (0x1f29f0,[("MaxTxPower",8)]),(0x1f5fa8,[("ApplyFWConfigWithClientNum",3)])]
IDENT_OCC = {"RejuvenateMask":3,"TxBatchSize":2,"IdlePowerSave":2,"ProtocolPowerSave":2}
POS_COUNTS = {"pos0":2,"mid":20}
PREC_PH_N = 0
BARE31 = [(0x6b1af,"4,%@9hB*"),(0x701eb,"TI%@9h%@9"),(0x7024b,"TI%@9h%@9"),(0x7031b,"TI%@9h%@9"),
 (0x70383,"TI%@9h%@9"),(0x704a7,"TI%@9h%@9"),(0x70503,"TI%@9h%@9"),(0x7066d,"%@9'%@9("),
 (0x114611,"#@yH%@y("),(0x115db1,"&@yi%@y("),(0x166bb3,"TI%@9H=@9?"),
 (0x1a6728,"calculated updaterates %#x"),(0x1a6748,"ni_htcap=%#x"),
 (0x1a93b8,"Received pspoll from %#x"),
 (0x1fc100,"Unable to bring up the interface for ath_dev,bssid = % 02x: % 02x : % 02x : % 02x : % 02x : % 02x"),
 (0x207e30,"STA_SMPS Create PDEV ctx %#x"),(0x207e50,"STA_SMPS Create Virtual Chan ctx %#x"),
 (0x207e78,"STA_SMPS Delete Virtual Chan ctx %#x"),(0x207ea0,"STA_SMPS Create STA ctx %#x"),
 (0x207ec0,"STA_SMPS Delete STA ctx %#x"),(0x20e210,"HTC Service TX : 0x%2.2X : allocation is zero! "),
 (0x2114b0,"RTT_HOST: Request dest_mac is:%.2x:%.2x:%.2x:%.2x:%.2x:%.2x"),
 (0x27a876,"Microsoft Corporation1%0#"),(0x27a896,"Microsoft America Operations1'0%"),
 (0x27a8bd,"nShield TSS ESN:A000-05E0-D9471%0#"),(0x27aa17,"Microsoft Corporation1%0#"),
 (0x27aa37,"Microsoft America Operations1'0%"),(0x27aa5e,"nShield TSS ESN:A000-05E0-D9471%0#"),
 (0x27b7f5,"Microsoft Corporation1%0#"),(0x27b815,"Microsoft America Operations1'0%"),
 (0x27b83c,"nShield TSS ESN:A000-05E0-D9471%0#")]
BARE_COUNTS = {"space":19,"nospace":12,"dot":2,"nodot":29,
 "combo_nospace_nodot":12,"combo_space_nodot":17,"combo_space_dot":2,
 "alpha_zero":1,"alpha_low":15,"alpha_high":15,
 "follow_digit":7,"follow_letter":0,"follow_space":6,"follow_punct":32,"follow_end":3}
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x15, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def occ_positions(text, ident):
    out, i = [], 0
    while True:
        j = text.find(ident, i)
        if j < 0: return out
        out.append(j); i = j + 1
def alpha_bucket(t):
    r = sum(c.isalpha() for c in t) / len(t)
    return "zero" if r == 0 else ("low" if r <= 0.5 else "high")
def follow_class(t, i):
    if i+1 >= len(t): return "end"
    c = t[i+1]
    return "digit" if c.isdigit() else ("letter" if c.isalpha() else ("space" if c == " " else "punct"))

def check_census(expect_rows=19):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH (slice: whole-file uruns filtered [{hex(REGION_LO)},{hex(REGION_HI)}), classify7 other)")
    d = p.read_bytes()
    pct = pct_runs_of(d)
    assert len(pct) == PCT_TOTAL, f"%-runs>=8 total x{PCT_TOTAL} exact (drift headline if !=)"
    print(f"TASK1 %-runs>=8 total={len(pct)} MATCH lane14")
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == 202, "region runs x202 exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194 and other[0][0] == 0x1dea60 and other[-1][1] == 0x1e086c, \
        "other194 x194 span [0x1dea60,0x1e086c) exact"
    other_texts = [t for _,_,t in other]
    print(f"  other194 x194 span [{hex(other[0][0])},{hex(other[-1][1])}) first={other[0][2]!r} last={other[-1][2]!r}")
    # Task2/3 identifier rows
    rows, ident_occ, posc, prec_n = [], Counter(), Counter(), 0
    for s,e,t in pct:
        hits = []
        for ident in other_texts:
            for pp in occ_positions(t, ident):
                hits.append((ident, pp)); ident_occ[ident] += 1
                posc["pos0" if pp == 0 else "mid"] += 1
                if pp >= 2 and t[pp-2:pp] in ("%s","%d"): prec_n += 1
        if hits: rows.append((s, sorted(hits, key=lambda x: (x[1], x[0])), t))
    assert len(rows) == expect_rows, f"identifier-format rows x{expect_rows} (seed mutates this)"
    assert len(rows) == 19, "identifier-format rows x19 exact (drift headline if !=19)"
    got_rows = [(s,hits) for s,hits,_t in rows]
    assert got_rows == IDENT_ROWS, "19-row table (offset, ident+pos) exact"
    assert all(len(t) <= 140 for _,_,t in rows), "all 19 run texts <=140 (display trunc at 140, none needed)"
    print("TASK2 identifier-in-format rows x19 (text[:140], ident@pos):")
    for s,hits,t in rows:
        print(f"  IDENTFMT {hex(s)} text={t[:140]!r} hits={hits}")
    distinct = len(ident_occ); ge2 = {k:v for k,v in ident_occ.items() if v >= 2}
    assert distinct == 17 and ge2 == IDENT_OCC, "distinct idents x17 + >=2-occ names exact"
    assert sum(ident_occ.values()) == 22, "total identifier occurrences x22 exact"
    print(f"  DISTINCT idents={distinct} names>=2occ={ge2}")
    assert dict(posc) == POS_COUNTS and prec_n == PREC_PH_N, "pos0/mid + preceding-%s/%d counts exact"
    print(f"TASK3 position census per-occurrence: pos0={posc['pos0']} mid={posc['mid']} total={sum(posc.values())}; "
          f"%s/%d-immediately-before-ident x{prec_n}")
    # Task4 bare-31
    bare = [(s,t) for s,e,t in pct if placeholders12(t) == ()]
    assert bare == BARE31, "bare-31 (offset,text) exact"
    bc = Counter()
    for s,t in bare:
        bc["space" if " " in t else "nospace"] += 1
        bc["dot" if "." in t else "nodot"] += 1
        bc[f"combo_{'space' if ' ' in t else 'nospace'}_{'dot' if '.' in t else 'nodot'}"] += 1
        bc[f"alpha_{alpha_bucket(t)}"] += 1
        for i,c in enumerate(t):
            if c == "%": bc[f"follow_{follow_class(t,i)}"] += 1
        print(f"  BARE31 {hex(s)} {t!r} space={int(' ' in t)} dot={int('.' in t)} alpha={alpha_bucket(t)}")
    bc.setdefault("follow_letter", 0)
    assert dict(bc) == BARE_COUNTS, "bare-31 class counts exact"
    assert bc["follow_digit"]+bc["follow_letter"]+bc["follow_space"]+bc["follow_punct"]+bc["follow_end"] == 48, \
        "bare %-follow occurrences total x48 exact"
    print(f"TASK4 bare counts space={bc['space']} nospace={bc['nospace']} dot={bc['dot']} nodot={bc['nodot']} "
          f"combos nospace/nodot={bc['combo_nospace_nodot']} space/nodot={bc['combo_space_nodot']} space/dot={bc['combo_space_dot']} "
          f"alpha zero/low<=.5/high={bc['alpha_zero']}/{bc['alpha_low']}/{bc['alpha_high']}")
    print(f"  %-follow buckets digit={bc['follow_digit']} letter={bc['follow_letter']} space={bc['follow_space']} "
          f"punct={bc['follow_punct']} end={bc['follow_end']} (letter0 by construction; digit7 fail lane-regex: digits then punct/space/end)")
    return d, rows, other_texts

def run_fuzz(d, rows, other_texts):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    rowmap = {s: hits for s,hits,_t in rows}
    for i in range(N_FUZZ):
        s0, hits0, _t0 = rows[i % len(rows)]; kind = i % 7; t0 = time.monotonic()
        # slice = exact run bytes (find run end via maximal run from s0)
        _s, e0, _rt = maximal_ascii_run(d, s0)
        orig = d[s0:e0]
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            runs = pct_runs_of(data); containing = 0; occ_total = 0; pos0 = mid = 0
            for _s,_e,t in runs:
                rhits = []
                for ident in other_texts:
                    for pp in occ_positions(t, ident):
                        rhits.append(pp); occ_total += 1
                        assert 0 <= pp < len(t), "ident position in-text"
                        if pp == 0: pos0 += 1
                        else: mid += 1
                if rhits: containing += 1
            assert containing <= len(runs), "containing <= pct runs"
            assert pos0 + mid == occ_total, "pos0+mid == occ total"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice@{hex(s0)} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} "
                  f"pct_runs={len(runs)} containing={containing} occ={occ_total} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}(@{hex(s0)}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice@{hex(s0)} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}(@{hex(s0)}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice@{hex(s0)} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x15 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated identifier-format rows 19->20\n")
            check_census(expect_rows=20)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d, rows, other_texts = check_census()
        wall, maxt = run_fuzz(d, rows, other_texts)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane15)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; pct5643; identrows19 distinct17 occ22 ge2{IDENT_OCC}; pos0=2 mid=20 precPH=0; "
              f"bare31 space19/dot2/alpha0-1-low15-high15 follow digit7-letter0; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
