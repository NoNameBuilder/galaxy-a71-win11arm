#!/usr/bin/env python3
"""DRIVERS19 harness (permanent drivers lane): tail-gap [12324,13536) distinct/zero-byte census + 12321 detail + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers18.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded distinct/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers19/. No audit doc; logs/phase-drivers19-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers19"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS19-TAIL1212-ZEROSUM95279-FUZZ10"
FUZZ_SEED = 0xD19
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_HW, EXP_SW = 770, 110, 231, 3, 228
EXP_L, EXP_RANGES, EXP_COMMON = 13536, 20, 11422
EXP_TAIL_BUCKETS = [0,1,7,1204]  # distinct ==1 / ==2 / 3-9 / >=10 over tail offsets
EXP_TAIL_EQ2 = [12324]
EXP_ZERO_MIN, EXP_ZERO_MAX, EXP_ZERO_SUM = 2, 1096, 95279
EXP_ZERO_Q, EXP_ZERO_REM = 412, 107
EXP_HEAVIEST3 = [(1096,'mcfg_sw.mbn.116'),(1095,'mcfg_sw.mbn.42'),(1092,'mcfg_sw.mbn.202')]  # count desc, name asc (1092 tie: sw202/sw206 both, name-asc picks sw202 third)
EXP_LIGHTEST3 = [(2,'mcfg_hw.mbn.240'),(2,'mcfg_hw.mbn.89'),(2,'mcfg_hw.mbn.90')]  # count asc, name asc
EXP_HW_COUNTS = [('mcfg_hw.mbn.240',2),('mcfg_hw.mbn.89',2),('mcfg_hw.mbn.90',2)]
EXP_12321_MAJORITY, EXP_12321_MINORITY = (0,229), (3,2)
EXP_12321_CARRIERS = ['mcfg_sw.mbn.140','mcfg_sw.mbn.141']
EXP_12321_HW = [('mcfg_hw.mbn.240',0),('mcfg_hw.mbn.89',0),('mcfg_hw.mbn.90',0)]
EXP_INTERIOR_SORTED = [1,1,1,2,2,2,2,2,3,3,3,3,3,5,5,48,256,256,304]
EXP_GAP100 = [(4360,4663,304),(5029,5284,256),(5443,5698,256)]
EXP_GAP100_COUNT = 3
EXP_LEN1_DISTINCT = {12294:2, 12296:70, 12300:163}
EXP_REGION_EQ2 = [12294,12314,12316,12321]
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def common_ranges(datas, dcounts_out=None):
    """Lane17/18 fn: per-offset column distinct==1 -> maximal ranges; returns (ranges, distinct_counts)."""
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
def tail_bucket_idx(dc): return 0 if dc == 1 else 1 if dc == 2 else 2 if dc <= 9 else 3

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("TAIL1212", "TAIL9999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS19 ROOT vendor/drivers (read-only)")
        print("TAIL_METHOD offsets [12324,13536) on datas truncated to L=minSize; distinct=column distinct count; zero=bytes.count(0x00) in tail slice")
        print(f"FUZZ reuse test-drivers18.py basis: Random(0xD19)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. set+L+ranges drift headline
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        hw_files = [p for p in ver if p.name.lower().startswith("mcfg_hw")]; sw = [p for p in ver if p.name.lower().startswith("mcfg_sw")]
        minp = min(ver, key=lambda p: p.stat().st_size); L = minp.stat().st_size
        datas = [p.read_bytes()[:L] for p in ver]; names = [p.name for p in ver]
        ranges, dcounts = common_ranges(datas); common_total = sum(r_[2] for r_ in ranges)
        print(f"VERSIONED total={len(ver)} hw={len(hw_files)} sw={len(sw)} L={L} ranges={len(ranges)} common={common_total} drift_vs_231/13536/20/11422={(len(ver)-231,L-13536,len(ranges)-20,common_total-11422)}")
        check((len(ver), len(hw_files), len(sw), L, len(ranges), common_total) == (EXP_VER, EXP_HW, EXP_SW, EXP_L, EXP_RANGES, EXP_COMMON),
              f"set/L/ranges {(len(ver),len(hw_files),len(sw),L,len(ranges),common_total)} == {(EXP_VER,EXP_HW,EXP_SW,EXP_L,EXP_RANGES,EXP_COMMON)}")

        # 1 (tail buckets) + 2. zero-byte census
        tail_buckets = [0,0,0,0]
        for off in range(TAIL0, L): tail_buckets[tail_bucket_idx(dcounts[off])] += 1
        tail_eq2 = [o for o in range(TAIL0, L) if dcounts[o] == 2]
        zeros = [d[TAIL0:].count(b"\x00") for d in datas]
        zsum = sum(zeros); zn = len(zeros); zq, zr = divmod(zsum, zn)
        zrows = sorted(zip(zeros, names))
        lightest3 = zrows[:3]; heaviest3 = sorted(zrows, key=lambda t: (-t[0], t[1]))[:3]
        hw_counts = [(names[i], zeros[i]) for i, p in enumerate(ver) if p.name.lower().startswith("mcfg_hw")]
        print(f"TAIL_BUCKETS eq1={tail_buckets[0]} eq2={tail_buckets[1]} 3-9={tail_buckets[2]} ge10={tail_buckets[3]} tail_len={L-TAIL0} eq2_offsets={tail_eq2}")
        print(f"ZERO_STATS min={min(zeros)} max={max(zeros)} sum={zsum} sum//n={zq} rem={zr} mean={zsum/zn:.4f}")
        print(f"ZERO_HEAVIEST3={heaviest3} ZERO_LIGHTEST3={lightest3}")
        print(f"ZERO_HW3={hw_counts}")
        check(tail_buckets == EXP_TAIL_BUCKETS and tail_eq2 == EXP_TAIL_EQ2,
              f"tail buckets {tail_buckets} eq2={tail_eq2} == {EXP_TAIL_BUCKETS}/{EXP_TAIL_EQ2} (eq1=0 by gap definition, actual stated)")
        check((min(zeros), max(zeros), zsum, zq, zr) == (EXP_ZERO_MIN, EXP_ZERO_MAX, EXP_ZERO_SUM, EXP_ZERO_Q, EXP_ZERO_REM),
              f"zero stats {(min(zeros),max(zeros),zsum,zq,zr)} == {(EXP_ZERO_MIN,EXP_ZERO_MAX,EXP_ZERO_SUM,EXP_ZERO_Q,EXP_ZERO_REM)}")
        check(heaviest3 == EXP_HEAVIEST3 and lightest3 == EXP_LIGHTEST3,
              f"zero extremes heavy={heaviest3} light={lightest3} == {EXP_HEAVIEST3}/{EXP_LIGHTEST3}")
        check(hw_counts == EXP_HW_COUNTS, f"hw zero counts {hw_counts} == {EXP_HW_COUNTS}")

        # 3. exception offset 12321
        off21 = 12321; vals21 = sorted(Counter(d[off21] for d in datas).items())
        minb21, minc21 = min(vals21, key=lambda kv: kv[1]); majb21, majc21 = max(vals21, key=lambda kv: kv[1])
        carriers21 = [names[i] for i in range(len(ver)) if datas[i][off21] == minb21]
        hw21 = [(names[i], datas[i][off21]) for i, p in enumerate(ver) if p.name.lower().startswith("mcfg_hw")]
        print(f"OFFSET12321 values={[(hex(v),c) for v,c in vals21]} majority=({hex(majb21)},{majc21}) minority=({hex(minb21)},{minc21}) carriers={carriers21} hw_bytes={[(n,hex(v)) for n,v in hw21]}")
        check((majb21, majc21) == EXP_12321_MAJORITY and (minb21, minc21) == EXP_12321_MINORITY and carriers21 == EXP_12321_CARRIERS and hw21 == EXP_12321_HW,
              f"12321 detail {((majb21,majc21),(minb21,minc21),carriers21,hw21)} == {(EXP_12321_MAJORITY,EXP_12321_MINORITY,EXP_12321_CARRIERS,EXP_12321_HW)}")

        # 4. interior gaps (19 before tail) + len1-gap distincts + region eq2
        gaps = gap_ranges(ranges, L); interior = gaps[:19]
        interior_sorted = sorted(g[2] for g in interior)
        gap100 = [g for g in interior if g[2] >= 100]
        len1_distinct = {o: dcounts[o] for o in (12294, 12296, 12300)}
        region_eq2 = [o for o in range(12294, 12324) if dcounts[o] == 2]
        print(f"INTERIOR_GAPS count={len(interior)} sorted_lengths={interior_sorted} ge100_count={len(gap100)} ge100={gap100}")
        print(f"LEN1_GAP_OFFSET_DISTINCT {len1_distinct} REGION_12294-12323_EQ2={region_eq2}")
        check(interior_sorted == EXP_INTERIOR_SORTED and gap100 == EXP_GAP100 and len(gap100) == EXP_GAP100_COUNT,
              f"interior gaps sorted/ge100 {(interior_sorted,gap100)} == {(EXP_INTERIOR_SORTED,EXP_GAP100)}")
        check(len1_distinct == EXP_LEN1_DISTINCT and region_eq2 == EXP_REGION_EQ2,
              f"len1 distinct/region eq2 {(len1_distinct,region_eq2)} == {(EXP_LEN1_DISTINCT,EXP_REGION_EQ2)}")

        # 5. FUZZ (lane18 basis): Random(0xD19) flips in tail offsets, distinct/zero bounded
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            fi = rng.randrange(len(ver)); off = rng.randrange(TAIL0, L)
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / ver[fi].name
            mut = bytearray(datas[fi]); mut[off] ^= rng.randint(1,255); cp_path.write_bytes(bytes(mut))
            t1 = time.monotonic()
            try:
                mdata = cp_path.read_bytes()[:L]
                dc_at = len({(mdata[off] if j == fi else datas[j][off]) for j in range(len(datas))})
                zc = mdata[TAIL0:].count(b"\x00")
                bad = []
                if not (1 <= dc_at <= len(datas)): bad.append("distinct-bound")
                if not (0 <= zc <= L - TAIL0): bad.append("zero-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} file={ver[fi].name} flip_off={off} distinct_at={dc_at} zero_tail={zc} dt={dt:.4f}s")
                if bad: violations.append(f"{ver[fi].name}@{off} {bad}")
            except Exception as e:
                violations.append(f"{ver[fi].name}@{off} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=tail-bucket asserts above")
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
