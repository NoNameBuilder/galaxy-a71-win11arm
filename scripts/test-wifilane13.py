#!/usr/bin/env python3
"""WIFILANE13 harness: window dumps verbatim + prec7 + union + SYSROOT5 + fuzz (stdlib only).

Basis quoted: scripts/test-wifilane12.py imported (lane12) for BW_WIN/QCA_WIN/PAIRING/SYSROOT5/
placeholders12/PH_RE/aruns6/uruns/classify_region7/byte_hits/context_classes/maximal_ascii_run/
byte_offsets/mut_region/classifier_sanity/PATH_TXT/NAMES9/DEMAND11 and lane11 PCT_RUNS/NONE_CTX
via lane12.lane11, lane10 REUSED29/REUSED_CTX via lane12.lane10. Region/other194 as lane9-12.

Task1 dumps: ASCII>=6 runs with START in [centre-256, centre+256) HALF-OPEN (lane13 def; note
lane12 used <=centre+256 — same 12/12 result asserted vs lane12.BW_WIN/QCA_WIN, no drift).
Centres = run starts 0x1f7908 (bdwlan30), 0x1f7870 (qca61x4). Classify per run MULTI-CLASS flags:
'bin' ('.bin' in text), 'pct' ('%' in text), 'bs' (BS in text), 'other' (none of bin/pct/bs);
'path-seg-case' reported separately for bs runs: per non-empty BS-segment alpha-case tuple
(lower=all alpha lower, upper=all alpha upper, mixed=otherwise; digits/dot ignored).

Task2 prec7: pairing-8 re-derived lane12 method (nearest-% maximal run per reused-8, preceding =
ASCII>=6 start in [pctrun_start-128,pctrun_start) max-start) asserted == lane12.PAIRING; drop the
other194-class row (DFSEnhancement) -> 7 'other' rows. Display text[:120] (actual max 79, no trunc).
Following-%-run placeholders = lane12 regex %[0-9]*[a-zA-Z%]+. Membership tests stated: EXACT
equality of full prec text vs other194 texts / reused29 texts / value-name9 names, PLUS lane12-basis
identifier-substring-in-prec-text (case-sensitive). Counts asserted.

Task3 union: exact-string sets of both window dumps; shared/unique counts+lists. .bin table both.

Task4 SYSROOT5: re-derived whole-file startswith BS+'SystemRoot'+BS ASCII>=6 runs (offset,
seg-count via lane11 backslash_segs, final segment) asserted == lane12.SYSROOT5 (drift if !=5).

Task5 fuzz: Random(0x13), 12 cases cycling both centres' [c-256,c+256) byte slices,
mut_region kinds i%7 (all mutation inside window bytes), scratch tmp/phase-wifilane13/.
Checks: readback, run-dump/classify bounds (n*6<=len, flag counts<=n, segcase len<=seps+1),
elapsed<=2s, wall<=45s. Baseline window counts 12/12 asserted (seed flips bdwlan 12->13 FAIL rc1).
Scratch removed all modes; normal asserts absent. Binary read-only.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane13"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane12 = _load("test_wifilane12", "test-wifilane12.py")
lane11, lane10 = lane12.lane11, lane12.lane10
aruns6, uruns, classify_region7, byte_hits = lane12.aruns6, lane12.uruns, lane12.classify_region7, lane12.byte_hits
context_classes, maximal_ascii_run, byte_offsets, mut_region = (
    lane12.context_classes, lane12.maximal_ascii_run, lane12.byte_offsets, lane12.mut_region)
REGION_LO, REGION_HI, BS = lane12.REGION_LO, lane12.REGION_HI, lane12.BS
NAMES9, DEMAND11 = lane12.NAMES9, lane12.DEMAND11
placeholders12 = lane12.placeholders12
VERDICT = "WIFILANE13-WIND12X2-PREC7-UNION16-FUZZ12-0VIOL"
QCWLAN = ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
          "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16")
CENTRES = [("bdwlan30", 0x1f7908, lane12.BW_WIN), ("qca61x4", 0x1f7870, lane12.QCA_WIN)]
SEGCASE_WANT = {  # path-run text -> alpha-case tuple per BS segment
 lane12.PATH_TXT["qca61x4.bin"]: ("mixed","mixed","lower","lower"),
 lane12.PATH_TXT["fakeBoardData_AR6320.bin"]: ("mixed","mixed","lower","mixed"),
 lane12.PATH_TXT["qwlan30.bin"]: ("mixed","mixed","upper","lower"),
 lane12.PATH_TXT["bdwlan30.bin"]: ("mixed","mixed","upper","lower")}
PREC7 = [  # (reused_id, prec_off, prec_text, following_ph)
 ("ApplyFWConfigWithClientNum",0x1f5f80,"%s FTM mode, support less client (%d)",("%s","%d","%d")),
 ("BIPEnable",0x18e970,"%s: Port=%d wlan_scan_register_event_handler() failed handler=%08p,%08p rc=%08X",("%s","%d")),
 ("ClaimACForMSA0",0x1ce6c0,"%s: already claimed",("%s","%llx","%llx","%d")),
 ("CoexConfig",0x1c5bb8,"%s, Qmux:: Irp %p was called by other routine! ",("%s","%p")),
 ("IdlePowerSave",0x1c6c28,"MPDEV: %s, invalid poiters.",("%d","%d")),
 ("KeepAlivePatternNum",0x19ed88,"Port11GetNATkeepAlivePatternId",("%s","%d","%d","%d")),
 ("MPGlobalDebugLevel",0x192260,"%s - U11_PROT_EVENT_IND_RX_FRM",("%02x",)*6)]
SHARED8_SORTED = ["%s: BMI operation failed: %d","%s: Eeprom memory allocation failed",
 "%s: no Board data file defined","BoarddataFileName registry exist failed,  get from DPP",
 lane12.PATH_TXT["bdwlan30.bin"], lane12.PATH_TXT["qwlan30.bin"],
 lane12.PATH_TXT["fakeBoardData_AR6320.bin"], lane12.PATH_TXT["qca61x4.bin"]]
BIN_TABLE = [(0x1f7870,"qca61x4.bin"),(0x1f78a0,"fakeBoardData_AR6320.bin"),
             (0x1f78d8,"qwlan30.bin"),(0x1f7908,"bdwlan30.bin")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x13, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def segcase_tuple(t):
    out = []
    for seg in t.split(BS):
        if not seg: continue
        alpha = [c for c in seg if c.isalpha()]
        out.append("lower" if all(c.islower() for c in alpha) else
                   ("upper" if all(c.isupper() for c in alpha) else "mixed"))
    return tuple(out)
def classify_run(t):
    flags = []
    if ".bin" in t: flags.append("bin")
    if "%" in t: flags.append("pct")
    if BS in t: flags.append("bs")
    if not flags: flags = ["other"]
    return tuple(flags), (segcase_tuple(t) if BS in t else ())

def check_census(expect_bw_n=12):
    rel, size, want = QCWLAN
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "qcwlan7150.sys size/sha MATCH"
    print(f"SHA qcwlan7150.sys size={size} sha256={want} MATCH")
    d = p.read_bytes(); a6 = aruns6(d)
    # Task1+3 windows half-open
    wins = {}
    print("TASK1 window dumps [centre-256,centre+256) ASCII>=6 start-in, flags multi-class bin/pct/bs/other + path-seg-case(bs runs)")
    for label, centre, want_win in CENTRES:
        win = [(s,e,t) for s,e,_enc,t in a6 if centre-256 <= s < centre+256]
        assert win == want_win, f"{label} window dump == lane12 BW/QCA_WIN exact (no drift)"
        if label == "bdwlan30":
            assert len(win) == expect_bw_n, f"bdwlan window n x{expect_bw_n} (seed mutates this)"
        assert len(win) == 12, f"{label} window n=12 exact"
        wins[label] = win
        fc = Counter()
        print(f"  WIN-{label} centre@{hex(centre)} n={len(win)}:")
        for s,e,t in win:
            flags, sc = classify_run(t)
            for f in flags: fc[f] += 1
            if BS in t: assert sc == SEGCASE_WANT[t], f"{label}@{hex(s)} path-seg-case exact"
            print(f"    WINRUN {label} {hex(s)}..{hex(e)} flags={'+'.join(flags)} segcase={list(sc) if sc else ''} {t!r}")
        assert fc == Counter({"pct":7,"bin":4,"bs":4,"other":1}), f"{label} flag counts pct7/bin4/bs4/other1 exact"
        print(f"  WIN-{label} flag-counts bin={fc['bin']} pct={fc['pct']} bs={fc['bs']} other={fc['other']}")
    # Task3 union + bin table
    bw_set = {t for _,_,t in wins["bdwlan30"]}; qc_set = {t for _,_,t in wins["qca61x4"]}
    shared = sorted(bw_set & qc_set)
    assert shared == SHARED8_SORTED and len(shared) == 8, "union shared texts x8 sorted exact"
    assert len(bw_set | qc_set) == 16, "union texts x16 exact"
    assert len(bw_set - qc_set) == 4 and len(qc_set - bw_set) == 4, "unique-per-window 4/4 exact"
    print(f"UNION total={len(bw_set|qc_set)} shared={len(shared)} bw_unique={len(bw_set-qc_set)} qca_unique={len(qc_set-bw_set)}")
    print(f"  SHARED8 sorted={shared}")
    print(f"  BW-UNIQUE4 sorted={sorted(bw_set-qc_set)}")
    print(f"  QCA-UNIQUE4 sorted={sorted(qc_set-bw_set)}")
    for label in ("bdwlan30","qca61x4"):
        bt = [(s,t) for s,e,t in wins[label] if ".bin" in t]
        want_bt = [(off, lane12.PATH_TXT[name]) for off,name in BIN_TABLE]
        assert bt == want_bt, f"{label} .bin table == path4 set exact"
        print(f"  BIN-TABLE {label} (offset,text): {[(hex(s),t) for s,t in bt]}")
    # Basis other194/reused sets
    region = [(s,e,t) for s,e,enc,t in uruns(d) if REGION_LO <= s < REGION_HI]
    assert len(region) == 202, "region runs x202 exact"
    other = [(s,e,t) for s,e,t in region if classify_region7(t) == "other"]
    assert len(other) == 194, "other194 exact"
    other_texts = [t for _,_,t in other]
    reused_texts = [r[0] for r in lane10.REUSED29]
    # Task2 prec7 re-derive
    reused = []
    for s,e,t in other:
        ah, uh = byte_hits(d, t, "A"), byte_hits(d, t, "U")
        if ah == [] and len(uh) == 1: continue
        outside = sorted([(x,"A") for x in ah] + [(x,"U") for x in uh if not (REGION_LO <= x < REGION_HI)])
        second = None
        if not outside:
            inr = [x for x in uh if REGION_LO <= x < REGION_HI]; second = inr[0] if inr[1] == s else inr[1]
        reused.append((t, s, len(ah), len(uh), outside[0][0] if outside else None,
                       outside[0][1] if outside else None, second))
    assert sorted(reused) == lane10.REUSED29, "reused29 re-derived == W10 exact"
    mix = sorted(aruns6(d) + uruns(d)); first10 = sorted(reused)[:10]
    pct_offsets = byte_offsets(d, b"%"); pair8 = []
    for t,s,a,u,o,form,second in first10:
        win = [r for r in mix if o-64 <= r[0] <= o+64]
        want_cls, want_win = lane10.REUSED_CTX[t]
        assert win == want_win and context_classes(win) == want_cls, f"{t} W10 ctx exact"
        if "%" not in want_cls: continue
        pct = min(pct_offsets, key=lambda x: (abs(x-o), x))
        rs2, re2, rt = maximal_ascii_run(d, pct)
        w11 = lane11.PCT_RUNS[t]
        assert (o, pct, pct-o, rs2, re2, rt) == w11[:6], f"{t} pct-run == lane11 exact"
        cand = [r for r in a6 if rs2-128 <= r[0] < rs2]
        prec = max(cand, key=lambda r: r[0]) if cand else None
        assert prec is not None, f"{t} preceding run exists"
        pdoc = lane12.PAIRING[t]
        assert (prec[0], prec[3], pdoc[2], pdoc[3]) == (prec[0], prec[3], pdoc[2], pdoc[3]) and \
               prec[0] == pdoc[0] and prec[3] == pdoc[1], f"{t} pairing == lane12 exact"
        pair8.append((t, prec[0], prec[3], placeholders12(rt), pdoc[2]))
    assert len(pair8) == 8, "pairing-8 re-derived exact"
    prec7 = [(t,o,txt,ph) for t,o,txt,ph,cls in pair8 if cls != "other194"]
    assert prec7 == PREC7, "prec7 (id,prec_off,prec_text,following_ph) exact"
    assert [r for r in pair8 if r[4] == "other194"] == [
        ("DFSEnhancement",0x18e9c8,"%s: BIPEnable value is %d",("%s","%d"),"other194")], "excluded other194 row (DFSEnhancement) exact"
    print("TASK2 prec7: preceding ASCII>=6 in [pctrun-128,pctrun) nearest; text[:120] display; following-ph=lane12 regex")
    n_exact_other = n_exact_reused = n_exact9 = n_sub_other = n_sub9 = 0
    for t,o,txt,ph in prec7:
        assert len(txt) <= 120, f"{t} prec text <=120 (no truncation)"
        n_exact_other += txt in other_texts; n_exact_reused += txt in reused_texts; n_exact9 += txt in NAMES9
        n_sub_other += any(x in txt for x in other_texts); n_sub9 += any(x in txt for x in NAMES9)
        print(f"  PREC7 {t!r} prec@{hex(o)} text={txt[:120]!r} following_ph={list(ph)}")
    assert (n_exact_other, n_exact_reused, n_exact9, n_sub_other, n_sub9) == (0,0,0,0,0), \
        "prec7 membership counts exact-equality other194/reused29/value9 =0/7 each; substring-in-prec other/value9 =0/7"
    print(f"  PREC7-MEMBERSHIP exact-eq counts other194={n_exact_other}/7 reused29={n_exact_reused}/7 value-name9={n_exact9}/7; "
          f"identifier-substring-in-prec other194={n_sub_other}/7 value-name9={n_sub9}/7")
    # Task4 SYSROOT5
    root_runs = [(s,t) for s,e,_enc,t in a6 if t.startswith(BS+"SystemRoot"+BS)]
    table = [(s, len(lane11.backslash_segs(t)), lane11.backslash_segs(t)[-1]) for s,t in root_runs]
    assert table == lane12.SYSROOT5 and len(table) == 5, "SYSROOT5 table == lane12 exact (drift headline if !=5)"
    print("SYSROOT5 full table (offset seg-count final-segment):")
    for off,cnt,fin in table: print(f"  SYSROOT5 {hex(off)} seg_count={cnt} final={fin!r}")
    return d

def run_fuzz(d):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    for i in range(N_FUZZ):
        label, centre, _w = CENTRES[i % 2]; kind = i % 7; t0 = time.monotonic()
        orig = d[centre-256:centre+256]
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            runs = aruns6(data); n = len(runs)
            assert n*6 <= len(data), "dump count bounded n*6<=len"
            fc = Counter()
            for _s,_e,_enc,t in runs:
                flags, sc = classify_run(t)
                for f in flags: fc[f] += 1
                assert len(sc) <= t.count(BS)+1, "segcase count bounded by separators+1"
            assert all(v <= n for v in fc.values()), "flag counts bounded by n_runs"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} win={label} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} runs={n} "
                  f"flags={dict(fc)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({label}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} win={label} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({label}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} win={label} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x13 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated bdwlan window count 12->13\n")
            check_census(expect_bw_n=13)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        d = check_census()
        wall, maxt = run_fuzz(d)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane13)"
        assert sha(ROOT / QCWLAN[0]) == QCWLAN[2], "qcwlan read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; windows12/12 flags pct7/bin4/bs4/other1 each; bin table path4x2; prec7 membership0; "
              f"union16 shared8 uniq4/4; sysroot5 exact; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
