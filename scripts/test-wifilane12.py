#!/usr/bin/env python3
"""WIFILANE12 harness: 5th SystemRoot run + format pairing + window census + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane11.py imported (lane11) for uruns/aruns6/classify_region7/
split helpers/byte_hits/maximal_ascii_run/classifier_sanity/context_classes/backslash_segs/
byte_offsets/PCT_RUNS/NONE_CTX/PATH4_SEGS/WHOLE_ROOT_RUNS and mut_region (fuzz9 kinds 0..6 via
lane10 inside lane11). Region [0x1de858,0x1e0858) other194 basis as lane9-11. No audit doc.

Task1 5th run: maximal printable-ASCII run containing 0x1f6508 (expand while 0x20-0x7e).
Display truncation stated: text[:200] (+'...' if longer; actual len asserted <=200).
Segments: split on backslash only, drop empty (lane11 backslash_segs). Starts-with check exact
against BS+'SystemRoot'+BS. All-5 table re-derived whole-file: ASCII>=6 runs startswith that
prefix; segcount + final segment (last non-empty segment; 5th run ends with trailing backslash).

Task2 pairing: reused29 re-derived == lane10.REUSED29 (via lane11.lane10); first10-by-string
contexts re-derived == lane10.REUSED_CTX; 8 with '%' taken. Per run: nearest '%' byte (0x25,
min (abs(pct-hit),pct), hit=first outside offset) maximal ASCII run containing it (lane11 method)
asserted == lane11.PCT_RUNS (offsets/text). Placeholders per run with task regex
r'%[0-9]*[a-zA-Z%]+' (findall); asserted == lane11 placeholder tuples too. Preceding run:
ASCII>=6 candidates with START in [pctrun_start-128, pctrun_start), nearest = max start;
display text[:60]. Membership tests (case-sensitive substring in preceding FULL text, precedence
value-name9 > other194 > demanded-11, longest match quoted): value-name9 = any NAMES9 substring;
other194 = any other194 text substring; demanded = any demanded-11 name substring. Preceding
present but no match => 'other'; no preceding => 'none'.

Task3 windows: centres = path-run START offsets (bdwlan30 run start 0x1f7908, qca61x4 run start
0x1f7870 — distinct centres, overlapping but non-identical windows, so both censused; no SKIP).
Window runs: ASCII>=6 with START in [centre-256, centre+256] inclusive (start-in convention),
offset-sorted, all quoted (n=12 each <=20 cap). .bin-set: runs containing '.bin'; overlap =
|demanded11 names present as substrings in window runs|.

Task4 fuzz: Random(0x12)=18, 12 cases cycling the 5 SystemRoot run slices (orig = exact maximal
run bytes, so all mut_region(flips/truncations/token-overwrites/shuffles) stay inside those bytes),
kinds i%7, scratch tmp/phase-wifilane12/. Per case: readback, classifier_sanity, extractor at hit
rel offset, segment count <= separators+1 and <=len+1, task-regex placeholder count <= '%'-count
and <=len, elapsed<=2s, wall<=45s. Baseline asserts run-count(5) (seed flips 5->6 => FAIL rc1) and
placeholder first-seen set verbatim. Scratch removed all modes; normal asserts absent. Read-only.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane12"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane11 = _load("test_wifilane11", "test-wifilane11.py")
lane10 = lane11.lane10
uruns, aruns6, classify_region7, byte_hits = lane11.uruns, lane11.aruns6, lane11.classify_region7, lane11.byte_hits
context_classes, classifier_sanity, maximal_ascii_run = lane11.context_classes, lane11.classifier_sanity, lane11.maximal_ascii_run
backslash_segs, byte_offsets, mut_region = lane11.backslash_segs, lane11.byte_offsets, lane11.mut_region
REGION_LO, REGION_HI = lane11.REGION_LO, lane11.REGION_HI
NAMES9 = lane10.lane9.NAMES9 if hasattr(lane10, "lane9") else [
    "Parameters","BoardDataFileName","BoardDataCtlFileName","DBFileName","FWFileName",
    "MacLocation","LoadDppBDF","NaNMaxReqs","BoardDataFilePath"]
BS = chr(92)
def P(*segs, trail=False): return BS + BS.join(segs) + (BS if trail else "")
ROOT_PREFIX = BS + "SystemRoot" + BS
VERDICT = "WIFILANE12-SYSROOT5-PAIR8-WIN12X2-FUZZ12-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
DEMAND11 = lane10.DEMAND11
PH_RE = r"%[0-9]*[a-zA-Z%]+"
FIFTH = (0x1f6508, 0x1f6525, P("SystemRoot","System32","drivers", trail=True))
FIFTH_SEGS = ("SystemRoot","System32","drivers")
SYSROOT5 = [  # (run_start, seg_count, final_segment) offset order
 (0x1f6508,3,"drivers"),
 (0x1f7870,4,"qca61x4.bin"),
 (0x1f78a0,4,"fakeBoardData_AR6320.bin"),
 (0x1f78d8,4,"qwlan30.bin"),
 (0x1f7908,4,"bdwlan30.bin")]
# name -> (preceding_start, preceding_text_full, class, match_or_None)
PAIRING = {
 "ApplyFWConfigWithClientNum":(0x1f5f80,"%s FTM mode, support less client (%d)","other",None),
 "BIPEnable":(0x18e970,"%s: Port=%d wlan_scan_register_event_handler() failed handler=%08p,%08p rc=%08X","other",None),
 "ClaimACForMSA0":(0x1ce6c0,"%s: already claimed","other",None),
 "CoexConfig":(0x1c5bb8,"%s, Qmux:: Irp %p was called by other routine! ","other",None),
 "DFSEnhancement":(0x18e9c8,"%s: BIPEnable value is %d","other194","BIPEnable"),
 "IdlePowerSave":(0x1c6c28,"MPDEV: %s, invalid poiters.","other",None),
 "KeepAlivePatternNum":(0x19ed88,"Port11GetNATkeepAlivePatternId","other",None),
 "MPGlobalDebugLevel":(0x192260,"%s - U11_PROT_EVENT_IND_RX_FRM","other",None)}
PH_SET_FIRSTSEEN = ["%s","%d","%llx","%p","%02x"]
PATH_TXT = {n: lane10.DEMAND11_RUNS[n][3] for n in
            ["qca61x4.bin","fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin"]}
BW_WIN = [(0x1f7818,0x1f7836,"%s: no Board data file defined"),
 (0x1f7838,0x1f786e,"BoarddataFileName registry exist failed,  get from DPP"),
 (0x1f7870,0x1f7898,PATH_TXT["qca61x4.bin"]),(0x1f78a0,0x1f78d5,PATH_TXT["fakeBoardData_AR6320.bin"]),
 (0x1f78d8,0x1f7900,PATH_TXT["qwlan30.bin"]),(0x1f7908,0x1f7931,PATH_TXT["bdwlan30.bin"]),
 (0x1f7938,0x1f795b,"%s: Eeprom memory allocation failed"),(0x1f7960,0x1f797c,"%s: BMI operation failed: %d"),
 (0x1f7980,0x1f79aa,"Board extended Data download address: 0x%x"),(0x1f79b0,0x1f79c4,"%s: file size error!"),
 (0x1f79c8,0x1f79ed,"%s: one binary magic num is error: %d"),(0x1f79f0,0x1f7a1c,"%s: one binary first tag offset is error: %d")]
QCA_WIN = [(0x1f7778,0x1f778d,"%s: Firmware file %wZ"),(0x1f7790,0x1f77a9,"%s: no Patch file defined"),
 (0x1f77b0,0x1f77d1,"%s: Configured board data file %s"),
 (0x1f77d8,0x1f780f,"%s: Cached board data file found! Buffer = %p, Len = %d"),
 (0x1f7818,0x1f7836,"%s: no Board data file defined"),
 (0x1f7838,0x1f786e,"BoarddataFileName registry exist failed,  get from DPP"),
 (0x1f7870,0x1f7898,PATH_TXT["qca61x4.bin"]),(0x1f78a0,0x1f78d5,PATH_TXT["fakeBoardData_AR6320.bin"]),
 (0x1f78d8,0x1f7900,PATH_TXT["qwlan30.bin"]),(0x1f7908,0x1f7931,PATH_TXT["bdwlan30.bin"]),
 (0x1f7938,0x1f795b,"%s: Eeprom memory allocation failed"),(0x1f7960,0x1f797c,"%s: BMI operation failed: %d")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x12, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def placeholders12(t): return tuple(re.findall(PH_RE, t))
def longest_match(text, cands):
    ms = [c for c in cands if c in text]
    return max(ms, key=len) if ms else None

def check_census(expect_root_n=5):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes()
    # Task1 5th run + all-5 table
    s, e, t = maximal_ascii_run(d, 0x1f6508)
    assert (s, e, t) == FIFTH, "5th SystemRoot maximal run exact"
    assert len(t) <= 200, "5th run len<=200 (display truncation at 200, none needed)"
    segs = backslash_segs(t)
    assert segs == FIFTH_SEGS, "5th segments exact"
    assert t.startswith(ROOT_PREFIX), "5th starts-with backslash-SystemRoot-backslash exact"
    assert t.endswith(BS), "5th ends with trailing backslash (prefix-only)"
    disp = t[:200] + ("..." if len(t) > 200 else "")
    print(f"TASK1 5TH run[{hex(s)}..{hex(e)}) len={len(t)} text={disp!r}")
    print(f"  5TH segments={list(segs)} seg_count={len(segs)} startswith_SystemRoot={t.startswith(ROOT_PREFIX)} "
          f"end_segments(last2)={list(segs[-2:])} trailing_backslash={t.endswith(BS)}")
    root_runs = [(ss,t2) for ss,ee,_enc,t2 in aruns6(d) if t2.startswith(ROOT_PREFIX)]
    assert len(root_runs) == expect_root_n, f"SystemRoot-start run count x{expect_root_n} (seed mutates this)"
    assert len(root_runs) == 5, "SystemRoot-start run count x5 exact (no drift)"
    table = []
    for ss, t2 in root_runs:
        sg = backslash_segs(t2)
        table.append((ss, len(sg), sg[-1]))
    assert table == SYSROOT5, "all-5 SystemRoot table (offset,segcount,final-seg) exact"
    print(f"  SYSROOT5 x{len(table)} table (offset seg_count final_segment):")
    for off, cnt, fin in table: print(f"    SYSROOT5 {hex(off)} seg_count={cnt} final={fin!r}")
    # Basis other194 (lane9-11)
    region = [(ss,ee,tt) for ss,ee,enc,tt in uruns(d) if REGION_LO <= ss < REGION_HI]
    assert len(region) == 202, "region runs x202 exact"
    other = [(ss,ee,tt) for ss,ee,tt in region if classify_region7(tt) == "other"]
    assert len(other) == 194, "other194 exact"
    other_texts = [tt for _,_,tt in other]
    # Task2 reused-8 %-runs re-derived (lane11 method) + pairing
    reused = []
    for ss,ee,tt in other:
        ah, uh = byte_hits(d, tt, "A"), byte_hits(d, tt, "U")
        if ah == [] and len(uh) == 1: continue
        outside = sorted([(x,"A") for x in ah] + [(x,"U") for x in uh if not (REGION_LO <= x < REGION_HI)])
        second = None
        if not outside:
            inr = [x for x in uh if REGION_LO <= x < REGION_HI]
            second = inr[0] if inr[1] == ss else inr[1]
        reused.append((tt, ss, len(ah), len(uh), outside[0][0] if outside else None,
                       outside[0][1] if outside else None, second))
    assert sorted(reused) == lane10.REUSED29, "reused29 re-derived == W10 table exact"
    mix = sorted(aruns6(d) + uruns(d))
    first10 = sorted(reused)[:10]
    assert [tt for tt,*_ in first10] == list(lane10.REUSED_CTX), "first10 names == W10 REUSED_CTX"
    pct_offsets = byte_offsets(d, b"%")
    a6 = aruns6(d)
    seen_ph, pair_names = [], []
    print("TASK2 pairing: placeholders regex %[0-9]*[a-zA-Z%]+; preceding = ASCII>=6 start in [runstart-128,runstart) nearest=max-start, text[:60] display; "
          "membership=CS substring in preceding full text, precedence value-name9>other194>demanded, longest match")
    for tt,ss,a,u,o,form,second in first10:
        win = [r for r in mix if o-64 <= r[0] <= o+64]
        want_cls, want_win = lane10.REUSED_CTX[tt]
        assert win == want_win and context_classes(win) == want_cls, f"{tt} W10 context re-derived exact"
        if "%" not in want_cls:
            assert lane11.NONE_CTX[tt] == (o, form), f"{tt} none-context re-quote exact"
            continue
        pair_names.append(tt)
        pct = min(pct_offsets, key=lambda x: (abs(x-o), x))
        rs2, re2, rt = maximal_ascii_run(d, pct)
        want11 = lane11.PCT_RUNS[tt]
        assert (o, pct, pct-o, rs2, re2, rt) == want11[:6], f"{tt} nearest-% run re-derived == lane11 exact"
        ph12 = placeholders12(rt)
        assert ph12 == want11[6], f"{tt} task-regex placeholders == lane11 tuples exact"
        for x in ph12:
            if x not in seen_ph: seen_ph.append(x)
        cand = [r for r in a6 if rs2-128 <= r[0] < rs2]
        prec = max(cand, key=lambda r: r[0]) if cand else None
        if prec is None:
            got = (None, None, "none", None)
        else:
            mv = longest_match(prec[3], NAMES9); mo = longest_match(prec[3], other_texts); md = longest_match(prec[3], DEMAND11)
            if mv: cls, match = "value-name9", mv
            elif mo: cls, match = "other194", mo
            elif md: cls, match = "demanded", md
            else: cls, match = "other", None
            got = (prec[0], prec[3], cls, match)
        assert got == PAIRING[tt], f"{tt} pairing (prec_off,prec_text,class,match) exact"
        pdisp = prec[3][:60] + ("..." if prec and len(prec[3]) > 60 else "") if prec else None
        print(f"  PAIR {tt!r} hit@{hex(o)} pctrun@{hex(rs2)} ph={list(ph12)} prec@{hex(prec[0]) if prec else None} "
              f"text60={pdisp!r} class={got[2]} match={got[3]!r} ncand={len(cand)}")
    assert pair_names == list(PAIRING) and len(pair_names) == 8, "reused %-run pairing rows x8 exact"
    assert seen_ph == PH_SET_FIRSTSEEN, "placeholder first-seen set verbatim exact"
    print(f"  PH-SET firstseen={seen_ph} sorted={sorted(seen_ph)}")
    # Task3 windows
    print("TASK3 window census: ASCII>=6 start-in [centre-256,centre+256], centres=run starts bdwlan30@0x1f7908 qca61x4@0x1f7870 (distinct, both done)")
    for label, centre, want_win in [("bdwlan30",0x1f7908,BW_WIN),("qca61x4",0x1f7870,QCA_WIN)]:
        win = [(ss,ee,t2) for ss,ee,_enc,t2 in a6 if centre-256 <= ss <= centre+256]
        assert win == want_win, f"{label} window runs exact"
        assert len(win) <= 20, f"{label} window quoted <=20"
        binruns = [(ss,t2) for ss,ee,t2 in win if ".bin" in t2]
        present = [n for n in DEMAND11 if any(n in t2 for _,_,t2 in win)]
        assert len(binp := binruns) == 4 and present == ["qca61x4.bin","fakeBoardData_AR6320.bin","qwlan30.bin","bdwlan30.bin"], f"{label} .bin-set/overlap exact"
        print(f"  WIN {label} centre@{hex(centre)} n={len(win)} .bin_runs={[(hex(x),y) for x,y in binruns]} demanded_overlap={len(present)} {present}")
        for ss,ee,t2 in win: print(f"    WINRUN {label} {hex(ss)}..{hex(ee)} {t2!r}")
    return d

def run_fuzz(d):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    root_runs = [(ss,ee,t2) for ss,ee,_enc,t2 in aruns6(d) if t2.startswith(ROOT_PREFIX)]
    for i in range(N_FUZZ):
        rs, re_, run_text = root_runs[i % 5]; kind = i % 7; t0 = time.monotonic()
        orig = d[rs:re_]
        off = (lane10.DEMAND11_RUNS[run_text.split(BS)[-1]][0] - rs) if run_text.split(BS)[-1] in DEMAND11 else 0
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            n, nother = classifier_sanity(data)
            s, e, t = maximal_ascii_run(data, off)
            assert 0 <= s <= e <= len(data), "extractor run in-buffer"
            segs = backslash_segs(t)
            assert len(segs) <= t.count(BS) + t.count("/") + 1, "segment count bounded by separators+1"
            assert len(segs) <= len(t) + 1, "segment count bounded by run length"
            ph = placeholders12(t)
            assert len(ph) <= t.count("%") and len(ph) <= len(t), "placeholder count bounded by %-count and run length"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} run@{hex(rs)} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} runs={n} other={nother} "
                  f"extract={t[:50]!r} segs={len(segs)} ph={len(ph)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}(@{hex(rs)}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} run@{hex(rs)} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}(@{hex(rs)}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} run@{hex(rs)} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x12 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated SystemRoot run-count 5->6\n")
            check_census(expect_root_n=6)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d = check_census()
        wall, maxt = run_fuzz(d)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane12)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; 5th run prefix-only segs3; sysroot5 exact; pairing other194x1/otherx7; "
              f"phset{PH_SET_FIRSTSEEN}; windows n12/n12 overlap4/4; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
