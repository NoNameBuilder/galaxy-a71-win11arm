#!/usr/bin/env python3
"""DRIVERS17 harness (permanent drivers lane): universal-common byte ranges across all 231 versioned-mcfg files + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers16.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded/shrink-invariant outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers17/. No audit doc; logs/phase-drivers17-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers17"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS17-UNI20RANGES-11422B-FUZZ10"
FUZZ_SEED = 0xD17
EXP_TOTAL, EXP_INF, EXP_VER, EXP_HW, EXP_SW = 770, 110, 231, 3, 228
EXP_MINFILE = ('mcfg_sw.mbn.77', 13536)
EXP_L = 13536
EXP_RANGES = [(0,92,93),(95,96,2),(99,131,33),(135,135,1),(139,4120,3982),(4123,4128,6),(4131,4263,133),(4312,4359,48),(4664,4870,207),(4876,4885,10),(4891,5028,138),(5285,5442,158),(5699,12293,6595),(12295,12295,1),(12297,12299,3),(12301,12307,7),(12311,12311,1),(12315,12315,1),(12318,12319,2),(12323,12323,1)]
EXP_RANGE_COUNT, EXP_COMMON_TOTAL = 20, 11422
EXP_LONGEST = (5699,12293,6595)
EXP_START0_LEN = 93
EXP_B2_FULLY_INSIDE, EXP_B2_COVERED = 0, 0
EXP_B2_OVERLAP_COVERED = 4096
EXP_B1_OVERLAP_COUNT, EXP_B1_OVERLAP_COVERED, EXP_B1_FULLY_CONTAINING = 9, 3218, 0
EXP_DISTINCT_1, EXP_DISTINCT_2, EXP_DISTINCT_GE10 = 11422, 15, 2084
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    m = re.search(r"\.mbn\.(\d+)$", Path(name).name, re.I)  # lane11-16 basis: trailing digits after .mbn.
    return int(m.group(1)) if m else None
def common_ranges(datas):
    """Per-offset column compare (zip over equal-length truncated datas): common iff distinct byte count==1.
    Returns (ranges [(start,endInclusive,length)], distinct_counts per offset)."""
    if not datas: return [], []
    L = len(datas[0]); dcounts = []; ranges = []; start = None
    for off, col in enumerate(zip(*datas)):
        dc = len(set(col)); dcounts.append(dc)
        if dc == 1 and start is None: start = off
        elif dc != 1 and start is not None:
            ranges.append((start, off-1, off-start)); start = None
    if start is not None: ranges.append((start, L-1, L-start))
    return ranges, dcounts
def overlap_len(ranges, lo, hi):  # [lo,hi) interval
    return sum(max(0, min(e, hi-1) - max(s, lo) + 1) for s, e, _ in ranges)

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("UNI20RANGES", "UNI99RANGES")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS17 ROOT vendor/drivers (read-only)")
        print("COMMON_METHOD per offset<minSize column distinct==1 across all231 (zip columns); ranges=maximal consecutive common offsets")
        print(f"FUZZ reuse test-drivers16.py basis: Random(0xD17)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. versioned set + min-size file
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        hw = [p for p in ver if p.name.lower().startswith("mcfg_hw")]; sw = [p for p in ver if p.name.lower().startswith("mcfg_sw")]
        minp = min(ver, key=lambda p: p.stat().st_size); L = minp.stat().st_size
        print(f"VERSIONED total={len(ver)} hw={len(hw)} sw={len(sw)} drift={len(ver)-EXP_VER} minfile={minp.name} size={L} L={L}")
        check((len(ver), len(hw), len(sw)) == (EXP_VER, EXP_HW, EXP_SW) and (minp.name, L) == EXP_MINFILE,
              f"versioned {(len(ver),len(hw),len(sw),minp.name,L)} == {(EXP_VER,EXP_HW,EXP_SW,EXP_MINFILE[0],EXP_L)}")

        # 2+3+4. universal-common ranges + block coverage + distinct census
        datas = [p.read_bytes()[:L] for p in ver]
        ranges, dcounts = common_ranges(datas)
        total_common = sum(r_[2] for r_ in ranges)
        longest = max(ranges, key=lambda r_: r_[2]) if ranges else None
        start0 = next((r_ for r_ in ranges if r_[0] == 0), None)
        b2_inside = [r_ for r_ in ranges if r_[0] >= 8192 and r_[1] < 12288]
        b2_cov = sum(r_[2] for r_ in b2_inside); b2_overlap_cov = overlap_len(ranges, 8192, 12288)
        b1_overlap = [r_ for r_ in ranges if r_[0] < 8192 and r_[1] >= 4096]
        b1_cov = overlap_len(b1_overlap, 4096, 8192)
        b1_containing = [r_ for r_ in ranges if r_[0] <= 4096 and r_[1] >= 8191]
        dc1 = sum(1 for d in dcounts if d == 1); dc2 = sum(1 for d in dcounts if d == 2); dc10 = sum(1 for d in dcounts if d >= 10)
        print(f"COMMON_RANGES count={len(ranges)} total_common_bytes={total_common} longest={longest}")
        for r_ in ranges[:40]: print(f"  RANGE start={r_[0]} endInclusive={r_[1]} length={r_[2]}")
        if len(ranges) > 40: print(f"  RANGE_LIST_TRUNCATED shown=40 total={len(ranges)}")
        print(f"START0 range={start0} len={start0[2] if start0 else 0} adjacent_min_firstdiff_token=93")
        print(f"BLOCK2 fully_inside_count={len(b2_inside)} covered_bytes={b2_cov} overlap_covered_bytes={b2_overlap_cov} (longest range straddles block2 boundaries)")
        print(f"BLOCK1 overlap_count={len(b1_overlap)} overlap_covered_bytes={b1_cov} fully_containing_count={len(b1_containing)} ranges_overlap={b1_overlap}")
        print(f"DISTINCT_CENSUS eq1={dc1} eq2={dc2} ge10={dc10} offsets_L={len(dcounts)}")
        check(ranges == EXP_RANGES and len(ranges) == EXP_RANGE_COUNT and total_common == EXP_COMMON_TOTAL,
              f"ranges/count/total {(ranges,len(ranges),total_common)} == EXP_RANGES/{EXP_RANGE_COUNT}/{EXP_COMMON_TOTAL}")
        check(longest == EXP_LONGEST and start0 is not None and start0[2] == EXP_START0_LEN,
              f"longest/start0 {(longest,start0)} == {EXP_LONGEST}/len{EXP_START0_LEN}")
        check((len(b2_inside), b2_cov, b2_overlap_cov) == (EXP_B2_FULLY_INSIDE, EXP_B2_COVERED, EXP_B2_OVERLAP_COVERED),
              f"block2 inside/covered/overlap {(len(b2_inside),b2_cov,b2_overlap_cov)} == {(EXP_B2_FULLY_INSIDE,EXP_B2_COVERED,EXP_B2_OVERLAP_COVERED)}")
        check((len(b1_overlap), b1_cov, len(b1_containing)) == (EXP_B1_OVERLAP_COUNT, EXP_B1_OVERLAP_COVERED, EXP_B1_FULLY_CONTAINING),
              f"block1 overlap/covered/containing {(len(b1_overlap),b1_cov,len(b1_containing))} == {(EXP_B1_OVERLAP_COUNT,EXP_B1_OVERLAP_COVERED,EXP_B1_FULLY_CONTAINING)}")
        check((dc1, dc2, dc10) == (EXP_DISTINCT_1, EXP_DISTINCT_2, EXP_DISTINCT_GE10) and dc1 == total_common,
              f"distinct census {(dc1,dc2,dc10)} == {(EXP_DISTINCT_1,EXP_DISTINCT_2,EXP_DISTINCT_GE10)} and eq1==total_common {dc1==total_common}")

        # 5. FUZZ (lane16 basis): Random(0xD17) single-file scratch copies, flips at seeded common offsets
        common_offsets = [off for s_, e_, _ in ranges for off in range(s_, e_+1)]
        base_common_set = set(common_offsets)
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            fi = rng.randrange(len(ver)); off = rng.choice(common_offsets)
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / ver[fi].name
            mut = bytearray(datas[fi]); orig = mut[off]; mut[off] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(mut))
            t1 = time.monotonic()
            try:
                mut_datas = list(datas); mut_datas[fi] = cp_path.read_bytes()[:L]
                mranges, _ = common_ranges(mut_datas)
                mcommon = {o for s_, e_, _ in mranges for o in range(s_, e_+1)}
                mtotal = sum(r_[2] for r_ in mranges)
                shrink = mcommon.issubset(base_common_set)
                bad = []
                if not shrink: bad.append("not-subset")
                if mtotal != total_common - 1: bad.append(f"total {mtotal} != baseline-1")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} file={ver[fi].name} flip_off={off} orig_byte={orig} ranges={len(mranges)} total_common={mtotal} subset_baseline={shrink} dt={dt:.4f}s")
                if bad: violations.append(f"{ver[fi].name}@{off} {bad}")
            except Exception as e:
                violations.append(f"{ver[fi].name}@{off} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=range-count asserts above")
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
