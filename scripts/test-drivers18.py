#!/usr/bin/env python3
"""DRIVERS18 harness (permanent drivers lane): distinct==2 offsets detail + non-common gap ranges [0,L) 231 set + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers17.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, shrink-or-equal invariant recorded, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers18/. No audit doc; logs/phase-drivers18-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers18"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS18-EQ2X15-HWMIN14-FUZZ10"
FUZZ_SEED = 0xD18
EXP_TOTAL, EXP_INF, EXP_VER, EXP_HW, EXP_SW = 770, 110, 231, 3, 228
EXP_L, EXP_RANGES17, EXP_COMMON17 = 13536, 20, 11422
EXP_EQ2_COUNT = 15
# per eq2 offset ascending: (offset, [(byte,count) sorted by byte], minority_byte, minority_count, hw_minority_count)
EXP_EQ2_ROWS = [
 (94,[(0,227),(1,4)],1,4,3),(98,[(0,227),(1,4)],1,4,3),(134,[(0,228),(1,3)],1,3,3),(138,[(0,228),(1,3)],1,3,3),
 (4122,[(0,227),(1,4)],1,4,3),(4130,[(0,227),(1,4)],1,4,3),
 (4871,[(54,58),(55,173)],54,58,3),(4872,[(48,173),(53,58)],53,58,3),
 (4886,[(54,58),(55,173)],54,58,3),(4887,[(48,173),(53,58)],53,58,3),
 (12294,[(0,3),(1,228)],0,3,3),(12314,[(0,228),(1,3)],1,3,3),
 (12316,[(1,156),(2,75)],2,75,3),(12321,[(0,229),(3,2)],3,2,0),(12324,[(7,156),(47,75)],47,75,3),
]
EXP_EQ2_FIRST5_CARRIERS = [
 ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.72'],
 ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.72'],
 ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90'],
 ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90'],
 ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.72'],
]
EXP_HW_ALL3_MINORITY = 14
EXP_GAPS = [(93,94,2),(97,98,2),(132,134,3),(136,138,3),(4121,4122,2),(4129,4130,2),(4264,4311,48),(4360,4663,304),(4871,4875,5),(4886,4890,5),(5029,5284,256),(5443,5698,256),(12294,12294,1),(12296,12296,1),(12300,12300,1),(12308,12310,3),(12312,12314,3),(12316,12317,2),(12320,12322,3),(12324,13535,1212)]
EXP_GAP_COUNT, EXP_GAP_TOTAL, EXP_GAP_LONGEST = 20, 2114, (12324,13535,1212)
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def common_ranges(datas):
    """Lane17 fn: per-offset column distinct==1 -> maximal ranges; also returns distinct_counts."""
    if not datas: return [], []
    L = len(datas[0]); ranges = []; dcounts = []; start = None
    for off, col in enumerate(zip(*datas)):
        dc = len(set(col)); dcounts.append(dc)
        if dc == 1 and start is None: start = off
        elif dc != 1 and start is not None: ranges.append((start, off-1, off-start)); start = None
    if start is not None: ranges.append((start, L-1, L-start))
    return ranges, dcounts
def gap_ranges(ranges, L):
    gaps = []; prev_end = -1
    for s, e, _ in ranges:
        if s > prev_end + 1: gaps.append((prev_end+1, s-1, s-prev_end-1))
        prev_end = e
    if prev_end < L - 1: gaps.append((prev_end+1, L-1, L-prev_end-1))
    return gaps

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("EQ2X15", "EQ2X99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS18 ROOT vendor/drivers (read-only)")
        print("COMMON_METHOD lane17: per-offset distinct==1 across all231 truncated to L=minSize; GAPS=complement ranges in [0,L)")
        print(f"FUZZ reuse test-drivers17.py basis: Random(0xD18)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. set+L+ranges17 drift headline
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        hw_files = [p for p in ver if p.name.lower().startswith("mcfg_hw")]; sw = [p for p in ver if p.name.lower().startswith("mcfg_sw")]
        minp = min(ver, key=lambda p: p.stat().st_size); L = minp.stat().st_size
        datas = [p.read_bytes()[:L] for p in ver]; names = [p.name for p in ver]
        ranges, dcounts = common_ranges(datas); common_total = sum(r_[2] for r_ in ranges)
        print(f"VERSIONED total={len(ver)} hw={len(hw_files)} sw={len(sw)} L={L} minfile={minp.name} ranges17={len(ranges)} common17={common_total} drift_vs_231/13536/20/11422={(len(ver)-231,L-13536,len(ranges)-20,common_total-11422)}")
        check((len(ver), len(hw_files), len(sw), L, len(ranges), common_total) == (EXP_VER, EXP_HW, EXP_SW, EXP_L, EXP_RANGES17, EXP_COMMON17),
              f"set/L/ranges {(len(ver),len(hw_files),len(sw),L,len(ranges),common_total)} == {(EXP_VER,EXP_HW,EXP_SW,EXP_L,EXP_RANGES17,EXP_COMMON17)}")

        # 2+4. distinct==2 detail + hw split
        hw_idx = [i for i, p in enumerate(ver) if p.name.lower().startswith("mcfg_hw")]
        eq2_offsets = [i for i, d in enumerate(dcounts) if d == 2]
        eq2_rows = []; first5_carriers = []; hw_table = []
        for j, off in enumerate(eq2_offsets):
            col = [d[off] for d in datas]; vals_sorted = sorted(Counter(col).items())
            minb, minc = min(vals_sorted, key=lambda kv: kv[1])
            carriers = [names[i] for i in range(len(ver)) if datas[i][off] == minb]
            hw_min = sum(1 for i in hw_idx if datas[i][off] == minb)
            eq2_rows.append((off, vals_sorted, minb, minc, hw_min)); hw_table.append((off, hw_min))
            if j < 5:
                first5_carriers.append(carriers)
                print(f"EQ2 off={off} values={[(hex(v),c) for v,c in vals_sorted]} minority={hex(minb)}x{minc} carriers_names_first5offsets={carriers} hw_minority={hw_min}")
            else:
                print(f"EQ2 off={off} values={[(hex(v),c) for v,c in vals_sorted]} minority={hex(minb)}x{minc} carriers_count_only={len(carriers)} hw_minority={hw_min}")
        all3 = sum(1 for _, h in hw_table if h == 3)
        print(f"HW_SPLIT offsets_hwmin_count={hw_table} all3hw_minority_offsets={all3} hw_files={[names[i] for i in hw_idx]}")
        print(f"EQ2_COUNT actual={len(eq2_offsets)} expected=15 drift={len(eq2_offsets)-EXP_EQ2_COUNT} offsets={eq2_offsets}")
        check(len(eq2_offsets) == EXP_EQ2_COUNT and eq2_rows == EXP_EQ2_ROWS,
              f"eq2 rows {(len(eq2_offsets),eq2_rows)} == {(EXP_EQ2_COUNT,EXP_EQ2_ROWS)} (drift {len(eq2_offsets)-EXP_EQ2_COUNT})")
        check(first5_carriers == EXP_EQ2_FIRST5_CARRIERS, f"eq2 first5 carriers {first5_carriers} == EXP_EQ2_FIRST5_CARRIERS")
        check(all3 == EXP_HW_ALL3_MINORITY, f"all3hw-minority offsets {all3} == {EXP_HW_ALL3_MINORITY}")

        # 3. gap ranges
        gaps = gap_ranges(ranges, L); gap_total = sum(g[2] for g in gaps)
        longest_gap = max(gaps, key=lambda g: g[2]) if gaps else None
        shortest_len = min(g[2] for g in gaps) if gaps else None
        print(f"GAP_RANGES count={len(gaps)} total={gap_total} L-common={L-common_total} longest={longest_gap} shortest_len={shortest_len} arithmetic: ranges19_between+1_trailing(no_leading,start0)=20")
        for g in gaps: print(f"  GAP start={g[0]} endInclusive={g[1]} len={g[2]}")
        check(gaps == EXP_GAPS and len(gaps) == EXP_GAP_COUNT and gap_total == EXP_GAP_TOTAL and longest_gap == EXP_GAP_LONGEST,
              f"gaps {(gaps,len(gaps),gap_total,longest_gap)} == {(EXP_GAPS,EXP_GAP_COUNT,EXP_GAP_TOTAL,EXP_GAP_LONGEST)} (drift total {gap_total-2114})")

        # 5. FUZZ (lane17 basis): Random(0xD18) flips incl eq2 offsets; new byte chosen outside column distinct set -> subset guaranteed
        common_offsets = [o for s_, e_, _ in ranges for o in range(s_, e_+1)]
        base_set = set(common_offsets)
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            pool = eq2_offsets if ci % 2 == 0 else common_offsets
            kind = "eq2" if ci % 2 == 0 else "common"
            off = rng.choice(pool); fi = rng.randrange(len(ver))
            col_vals = {d[off] for d in datas}
            candidates = [b for b in range(256) if b not in col_vals]
            newb = rng.choice(candidates)
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / ver[fi].name
            mut = bytearray(datas[fi]); mut[off] = newb; cp_path.write_bytes(bytes(mut))
            t1 = time.monotonic()
            try:
                mdatas = list(datas); mdatas[fi] = cp_path.read_bytes()[:L]
                mranges, mdcounts = common_ranges(mdatas)
                mcommon = {o for s_, e_, _ in mranges for o in range(s_, e_+1)}
                shrink = mcommon.issubset(base_set); mtotal = sum(r_[2] for r_ in mranges)
                bad = []
                if not shrink: bad.append("not-subset")
                if mtotal > common_total: bad.append("grew")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} file={ver[fi].name} flip_off={off} new_byte={hex(newb)} ranges={len(mranges)} total_common={mtotal} shrink_subset={shrink} eq2_after={sum(1 for d in mdcounts if d==2)} dt={dt:.4f}s")
                if bad: violations.append(f"{ver[fi].name}@{off} {bad}")
            except Exception as e:
                violations.append(f"{ver[fi].name}@{off} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=eq2-count15 asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(time.monotonic() - t0 <= 45, f"fuzz wall {time.monotonic()-t0:.2f}s <= 45s")

        print(f"VERDICT {VERDICT}")
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH)
        absent = not SCRATCH.exists()
        print(f"SCRATCH {'ABSENT' if absent else 'PRESENT'} {SCRATCH}")
        if not absent: failures.append("scratch not absent")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures)"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
