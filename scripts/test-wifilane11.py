#!/usr/bin/env python3
"""WIFILANE11 harness: path4 segments + reused % runs + remaining17 + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane10.py imported (lane10) for uruns/aruns6/classify_region7/
classify_other8/split_camel/byte_hits/context_classes/classifier_sanity/maximal_ascii_run,
constants DEMAND11_RUNS/REUSED29/REUSED_CTX, and mut_region (fuzz9 generator kinds 0..6,
via lane10). Region [0x1de858,0x1e0858) other194 basis as lane9/10. No audit doc.

Task1 path4: maximal printable-ASCII run containing hit (expand while 0x20-0x7e, lane10
maximal_ascii_run). Segment split method: split on '\\\\' ONLY (t.split('\\\\')), drop empty
segments (leading backslash); segment count/list per run. Common prefix/suffix across 4 runs
by CASE-SENSITIVE segment equality; intersection = segments present in all 4 (case-sensitive),
CI variant also logged. Final-segment==name checked exact. Hardcode-window check: ASCII>=6
runs with START in [bdwlan30_hit-256, bdwlan30_hit+256] starting '\\SystemRoot\\' (lane8/9/10
start-in convention) — bdwlan run + other 3 literals expected. Whole-file count of ASCII>=6
runs startswith '\\SystemRoot\\' also asserted (extra prefix-only run elsewhere).

Task2 reused % runs: reused29 re-derived (W10 method: other194 not(A0,U1)) asserted ==
lane10.REUSED29; first10 by string (codepoint) contexts re-derived +-64 start-in asserted ==
lane10.REUSED_CTX; 8 with '%' class taken. For each: nearest '%' = byte 0x25 in whole file
minimizing (abs(pct-hit), pct), hit = first outside-region offset. Maximal ASCII run
containing that '%' (same expand method). Display truncation: log text[:120] (+ '...' if
longer; actual max len asserted <=120, so no truncation occurs). Placeholders (full run,
display-independent) = re.findall(r"%[-+0-9.*]*(?:hh|ll|[hlztj])?[A-Za-z%]", run) — length
modifiers included so %llx/%ls/%02d tokenize whole. 2 none-context rows re-quoted from
re-derived table (outside offset+form).

Task3 remaining17: families re.match(r'(?i)tx')/r'(?i)enable' over other194 region order
(W10 basis); remaining = combined[40:] (after W10 quoted first40). Offsets+strings asserted.
Hump counts via lane9/10 split_camel (boundary before uppercase if prev lower/digit or
prev-upper & next-lower; digits attach).

Task4 fuzz: Random(0x11)=17, 12 cases (path4 names cycle x3), orig = exact path-run bytes
only (all flips/truncations/token-overwrites/shuffles therefore inside path-run bytes),
mut_region kinds i%7 (fuzz9/lane10 generator), scratch copies in tmp/phase-wifilane11/.
Per case: readback==mutated, extractor (maximal run at hit rel offset) + backslash-segment
classifier + lane10 classifier_sanity (UTF16 runs/class sums), segment count <= separators+1
and <=len(run)+1, class in {format-present,path-present,plain-filename-only,none}, elapsed
<=2s, violations collected; wall <=45s asserted. Baseline asserts Task1 segment counts
[4,4,4,4] (sum param; --seed flips sum -> FAIL rc1). Scratch removed all modes; normal
asserts absent after cleanup. Binary read-only.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane11"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane10 = _load("test_wifilane10", "test-wifilane10.py")
uruns, aruns6, classify_region7, split_camel, byte_hits = (
    lane10.uruns, lane10.aruns6, lane10.classify_region7, lane10.split_camel, lane10.byte_hits)
context_classes, classifier_sanity, maximal_ascii_run, mut_region = (
    lane10.context_classes, lane10.classifier_sanity, lane10.maximal_ascii_run, lane10.mut_region)
REGION_LO, REGION_HI = lane10.REGION_LO, lane10.REGION_HI
VERDICT = "WIFILANE11-PATH4SEG4X4-PCTRUN8-REMAIN17-FUZZ12-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
PATH4 = ["qca61x4.bin","fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin"]
PATH4_SEGS = {
 "qca61x4.bin":("SystemRoot","System32","drivers","qca61x4.bin"),
 "fakeBoardData_AR6320.bin":("SystemRoot","System32","drivers","fakeBoardData_AR6320.bin"),
 "qwlan30.bin":("SystemRoot","System32","DRIVERS","qwlan30.bin"),
 "bdwlan30.bin":("SystemRoot","System32","DRIVERS","bdwlan30.bin")}
PATH4_SEG_COUNTS = [4,4,4,4]
COMMON_PREFIX_CS = ["SystemRoot","System32"]; COMMON_SUFFIX_CS = []
COMMON_INTERSECTION_CS = ["SystemRoot","System32"]  # in first-run order
COMMON_INTERSECTION_CI = ["drivers","system32","systemroot"]  # sorted, lowercased
WHOLE_ROOT_RUNS = [(0x1f6508,"\\SystemRoot\\System32\\drivers\\"),
 (0x1f7870,"\\SystemRoot\\System32\\drivers\\qca61x4.bin"),
 (0x1f78a0,"\\SystemRoot\\System32\\drivers\\fakeBoardData_AR6320.bin"),
 (0x1f78d8,"\\SystemRoot\\System32\\DRIVERS\\qwlan30.bin"),
 (0x1f7908,"\\SystemRoot\\System32\\DRIVERS\\bdwlan30.bin")]
# name -> (hit, pct_off, dist, run_s, run_e, run_text, placeholders)
PCT_RUNS = {
 "ApplyFWConfigWithClientNum":(0x1f5fab,0x1f5fa8,-3,0x1f5fa8,0x1f5fe1,"%s ApplyFWConfigWithClientNum = %d, supportClientNum = %d",("%s","%d","%d")),
 "BIPEnable":(0x18e9cc,0x18e9c8,-4,0x18e9c8,0x18e9e1,"%s: BIPEnable value is %d",("%s","%d")),
 "ClaimACForMSA0":(0x1ce6f8,0x1ce6f4,-4,0x1ce6d8,0x1ce6f6,"%s: v 0x%llx, p 0x%llx, len %d",("%s","%llx","%llx","%d")),
 "CoexConfig":(0x1c5c14,0x1c5c05,-15,0x1c5bf0,0x1c5c09,"%s, Qmux:: CancelIrp %p. ",("%s","%p")),
 "DFSEnhancement":(0x18e9ec,0x18e9e8,-4,0x18e9e8,0x18ea06,"%s: DFSEnhancement value is %d",("%s","%d")),
 "IdlePowerSave":(0x1c6c8f,0x1c6c9d,14,0x1c6c48,0x1c6cb5,"MPDEV: can't write register value, need to disable powersave manually. IdlePowerSave %d, ProtocolPowerSave %d",("%d","%d")),
 "KeepAlivePatternNum":(0x19edba,0x19edb6,-4,0x19eda8,0x19ede3,"%s: PortType: %d, KeepAlivePatternNum : %d, pattern_id: %d.",("%s","%d","%d","%d")),
 "MPGlobalDebugLevel":(0x1922a0,0x192299,-7,0x192280,0x19229d,"%02x:%02x:%02x:%02x:%02x:%02x",("%02x",)*6)}
NONE_CTX = {"ForceDisableStaScan":(0x1ca863,"A"), "MPGlobalDebugComponents":(0x1922c8,"U")}
REMAINING17 = [(0x1dfa70,"enableNANWakeup"),(0x1dfb88,"EnableRandomMacFile"),
 (0x1dfd28,"enableDbgTargetNackFailure"),(0x1dfda8,"enableFwDebugModeFeature"),
 (0x1dfde0,"enableRandomizeScanChannelList"),(0x1dfe20,"enableSafeMode"),
 (0x1dfea8,"TxFixedSpeedValue"),(0x1dfef8,"TxTimedDataHangCheckConfig"),
 (0x1dff60,"enableFwVerValidation"),(0x1dffa8,"enableMCFilter"),
 (0x1dffc8,"enableDBSSARbackoff"),(0x1e0098,"enableSAR2DPPRead"),
 (0x1e00c0,"enableAp80211d"),(0x1e00e0,"enableApBridge"),
 (0x1e0300,"enableearlystopscan"),(0x1e0398,"enablepnochannelprediction"),
 (0x1e0680,"txRateChangeThresh")]
HUMPS17 = {1:2, 2:1, 3:5, 4:5, 5:3, 6:1}
PH_RE = r"%[-+0-9.*]*(?:hh|ll|[hlztj])?[A-Za-z%]"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x11, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def backslash_segs(t): return tuple(x for x in t.split("\\") if x)
def placeholders(t): return tuple(re.findall(PH_RE, t))
def common_prefix(lists):
    out = []
    for i in range(min(len(x) for x in lists)):
        if len({x[i] for x in lists}) == 1: out.append(lists[0][i])
        else: break
    return out
def common_suffix(lists):
    out = []
    for i in range(1, min(len(x) for x in lists)+1):
        if len({x[-i] for x in lists}) == 1: out.append(lists[0][-i])
        else: break
    return out[::-1]
def byte_offsets(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1

def check_census(expect_seg_total=16):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    # Task1 path4
    print("TASK1 path4 maximal-ASCII-run (expand 0x20-0x7e); segments=split on backslash only, drop empty")
    seglists, counts = [], []
    for name in PATH4:
        hit_off, rs, re_, run_text, run_class, _ph, _seg = lane10.DEMAND11_RUNS[name]
        ah = byte_hits(d, name, "A")
        assert ah == [hit_off], f"{name} sole ASCII hit exact"
        s, e, t = maximal_ascii_run(d, hit_off)
        assert (s, e, t) == (rs, re_, run_text), f"{name} maximal run exact"
        segs = backslash_segs(t)
        assert segs == PATH4_SEGS[name] and len(segs) <= 6, f"{name} segments exact <=6"
        seglists.append(list(segs)); counts.append(len(segs))
        print(f"  PATH4 {name} hit@{hex(hit_off)} run[{hex(s)}..{hex(e)})={t!r} seg_count={len(segs)} segments={list(segs)!r} final==name:{segs[-1]==name}")
    assert counts == PATH4_SEG_COUNTS, "path4 segment counts [4,4,4,4] exact"
    assert sum(counts) == expect_seg_total, f"path4 segment total x{expect_seg_total} (seed mutates this)"
    assert all(lst[-1] == n for lst, n in zip(seglists, PATH4)), "final segment == demanded name x4 yes"
    cp, csuf = common_prefix(seglists), common_suffix(seglists)
    inter = [x for x in seglists[0] if all(x in lst for lst in seglists)]
    inter_ci = sorted({x.lower() for x in seglists[0]} & set.intersection(*[{y.lower() for y in lst} for lst in seglists]))
    assert cp == COMMON_PREFIX_CS and csuf == COMMON_SUFFIX_CS, "common prefix/suffix (case-sensitive) exact"
    assert inter == COMMON_INTERSECTION_CS, "segments present in all4 (case-sensitive) exact"
    assert inter_ci == COMMON_INTERSECTION_CI, "segments present in all4 (case-insensitive) exact"
    print(f"  COMMON prefix(case-sensitive)={cp} suffix(case-sensitive)={csuf} present-in-all4(CS, first-run order)={inter} present-in-all4(CI lowercased sorted)={inter_ci}")
    bh = lane10.DEMAND11_RUNS["bdwlan30.bin"][0]
    win_root = [(s,e,t) for s,e,_enc,t in aruns6(d) if bh-256 <= s <= bh+256 and t.startswith("\\SystemRoot\\")]
    want_win = [(lane10.DEMAND11_RUNS[n][1], lane10.DEMAND11_RUNS[n][2], lane10.DEMAND11_RUNS[n][3]) for n in PATH4]
    assert win_root == want_win, "bdwlan +-256 window \\SystemRoot\\ runs x4 (bdwlan + other3) exact"
    whole_root = [(s,t) for s,e,_enc,t in aruns6(d) if t.startswith("\\SystemRoot\\")]
    assert whole_root == WHOLE_ROOT_RUNS, "whole-file startswith \\SystemRoot\\ runs x5 exact"
    print(f"  HARDCODE bdwlan30 run={lane10.DEMAND11_RUNS['bdwlan30.bin'][3]!r} @{hex(bh)}; +-256 window other3 literals re-found x3:")
    for s,e,t in win_root[:3]: print(f"    HARDCODE-OTHER {hex(s)}..{hex(e)} {t!r}")
    print(f"  WHOLE-FILE startswith-backslash-SystemRoot-backslash ASCII>=6 runs x{len(whole_root)} (4 path4 + prefix-only @0x1f6508)")
    # Basis other194 + reused re-derived (W10)
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == 202, "region runs x202 exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    reused = []
    for s,e,t in other:
        ah, uh = byte_hits(d, t, "A"), byte_hits(d, t, "U")
        if ah == [] and len(uh) == 1: continue
        outside = sorted([(x,"A") for x in ah] + [(x,"U") for x in uh if not (REGION_LO <= x < REGION_HI)])
        second = None
        if not outside:
            inr = [x for x in uh if REGION_LO <= x < REGION_HI]
            second = inr[0] if inr[1] == s else inr[1]
        reused.append((t, s, len(ah), len(uh), outside[0][0] if outside else None,
                       outside[0][1] if outside else None, second))
    reused_sorted = sorted(reused)
    assert reused_sorted == lane10.REUSED29, "reused29 re-derived == W10 table exact"
    print(f"REUSED29 re-derived == W10 (n={len(reused_sorted)}; first10-by-string contexts below)")
    mix = sorted(aruns6(d) + uruns(d))
    first10 = reused_sorted[:10]
    assert [t for t,*_ in first10] == list(lane10.REUSED_CTX), "first10 names == W10 REUSED_CTX"
    pct_offsets = byte_offsets(d, b"%")
    pct_names = []
    for t,s,a,u,o,form,second in first10:
        win = [r for r in mix if o-64 <= r[0] <= o+64]
        want_cls, want_win = lane10.REUSED_CTX[t]
        assert win == want_win and context_classes(win) == want_cls, f"{t} W10 context re-derived exact"
        if "%" not in want_cls:
            assert NONE_CTX[t] == (o, form), f"{t} none-context outside re-quote exact"
            print(f"  NONE-CTX {t!r} outside@{hex(o)} form={form} classes=none (W10 context x{len(win)})")
            continue
        pct_names.append(t)
        pct = min(pct_offsets, key=lambda x: (abs(x-o), x))
        rs2, re2, rt = maximal_ascii_run(d, pct)
        got = (o, pct, pct-o, rs2, re2, rt, placeholders(rt))
        assert got == PCT_RUNS[t], f"{t} nearest-% run tuple exact"
        assert len(rt) <= 120, f"{t} run len<=120 (display truncation at 120, none needed)"
        disp = rt[:120] + ("..." if len(rt) > 120 else "")
        print(f"  PCT-RUN {t!r} hit@{hex(o)} nearest%@{hex(pct)} dist={pct-o:+d} run[{hex(rs2)}..{hex(re2)}) len={len(rt)} text={disp!r} placeholders={list(placeholders(rt))}")
    assert pct_names == list(PCT_RUNS), "8 %-context identifiers exact (first10 minus 2 none)"
    assert len(pct_names) == 8, "reused % contexts x8 exact"
    # Task3 remaining17
    combined = [(s,t) for s,e,t in other if re.match(r"(?i)tx", t) or re.match(r"(?i)enable", t)]
    assert len(combined) == 57, "combined families x57 exact"
    rem = combined[40:]
    assert rem == REMAINING17, "remaining17 (offset,string) region-order exact"
    humps = {k:v for k,v in sorted(Counter(len(split_camel(t)) for _,t in rem).items())}
    assert humps == HUMPS17, "remaining17 hump distribution exact"
    print(f"REMAINING17 (combined[40:], W10 regexes tx=r'(?i)tx' enable=r'(?i)enable') humps={humps}:")
    for s,t in rem: print(f"  REMAIN17 {hex(s)} {t!r} humps={len(split_camel(t))} {split_camel(t)}")
    return d

def run_fuzz(d):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    for i in range(N_FUZZ):
        name = PATH4[i % 4]; kind = i % 7; t0 = time.monotonic()
        _hit, rs, re_, run_text, *_ = lane10.DEMAND11_RUNS[name]
        orig = d[rs:re_]; off = lane10.DEMAND11_RUNS[name][0] - rs
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            n, nother = classifier_sanity(data)
            s, e, t = maximal_ascii_run(data, off)
            assert 0 <= s <= e <= len(data), "extractor run in-buffer"
            segs = backslash_segs(t)
            assert len(segs) <= t.count("\\") + t.count("/") + 1, "segment count bounded by separators+1"
            assert len(segs) <= len(t) + 1, "segment count bounded by run length"
            cls = "format-present" if "%" in t else ("path-present" if ("\\" in t or "/" in t) else ("plain-filename-only" if t else "none"))
            assert cls in {"format-present","path-present","plain-filename-only","none"}, "run class sane"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} path={name} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} runs={n} other={nother} "
                  f"extract={t[:50]!r} class={cls} segs={len(segs)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({name}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} path={name} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({name}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} path={name} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x11 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated path4 seg-total 16->17\n")
            check_census(expect_seg_total=17)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d = check_census()
        wall, maxt = run_fuzz(d)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane11)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; path4 segs[4,4,4,4] common-prefix{COMMON_PREFIX_CS} suffix[]; "
              f"pct-runs x8 placeholders actual; remaining17 humps{HUMPS17}; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
