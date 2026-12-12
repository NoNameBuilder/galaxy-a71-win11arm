#!/usr/bin/env python3
"""DRIVERS16 harness (permanent drivers lane): identical-block INDEX distribution over adjacent mcfg_sw pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers15.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded block-index outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers16/. No audit doc; logs/phase-drivers16-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers16"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS16-BLK2X226-SINGLE205-FUZZ10"
FUZZ_SEED = 0xD16
BS = 4096
EXP_TOTAL, EXP_INF, EXP_VER, EXP_SW, EXP_PAIRS = 770, 110, 231, 228, 226
EXP_LANE15_BUCKETS = [0,217,9,0]  # identicalBlocks 0/1-4/5-16/>16 drift check vs lane15
EXP_INDEX_TABLE = [(0,1,226),(1,0,226),(2,226,226),(3,0,226),(4,19,220),(5,12,220),(6,11,207),(7,9,197),(8,2,197),(9,2,197),(10,1,182),(11,1,155),(12,1,48),(13,1,21),(14,0,5),(15,0,2),(16,0,1),(17,0,1)]  # (index,identicalPairs,denominator totalBlocks>i)
EXP_TOP_INDEX = (2,226)
EXP_SINGLE, EXP_SCATTERED = 205, 21
EXP_LONGEST_MIN, EXP_LONGEST_MAX, EXP_LONGEST_SUM = 1, 8, 263
EXP_LONGEST_Q, EXP_LONGEST_REM, EXP_LONGEST_MEDIAN = 1, 37, 1.0
EXP_RUN_GE3_COUNT = 9
EXP_RUN_GE3_FIRST5 = [('mcfg_sw.mbn.66','mcfg_sw.mbn.67'),('mcfg_sw.mbn.100','mcfg_sw.mbn.101'),('mcfg_sw.mbn.195','mcfg_sw.mbn.196'),('mcfg_sw.mbn.196','mcfg_sw.mbn.197'),('mcfg_sw.mbn.197','mcfg_sw.mbn.198')]
EXP_SW66_IDX = [2,6,7,8,9,10,11,12,13]
EXP_SW197_IDX = [0,2,4,5,6,7]
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    m = re.search(r"\.mbn\.(\d+)$", Path(name).name, re.I)  # lane11-15 basis: trailing digits after .mbn.
    return int(m.group(1)) if m else None
def identical_indices(da, db):
    """Lane15 block rule exact: 4096B blocks from offset0, total=ceil(minSize/4096), last partial on minSize bytes."""
    mn = min(len(da), len(db)); total = (mn + BS - 1) // BS; idx = []
    for i in range(total):
        lo = i * BS; hi = min(lo + BS, mn)
        if da[lo:hi] == db[lo:hi]: idx.append(i)
    return idx, total
def runs_of(idx):
    if not idx: return []
    out = []; s = prev = idx[0]
    for x in idx[1:]:
        if x == prev + 1: prev = x
        else: out.append((s, prev)); s = prev = x
    out.append((s, prev)); return out
def bucket_idx(x): return 0 if x == 0 else 1 if x <= 4 else 2 if x <= 16 else 3

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("BLK2X226", "BLK2X999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS16 ROOT vendor/drivers (read-only)")
        print("BLOCK_RULE lane15 exact: 4096B from offset0; total=ceil(minSize/4096); last partial on minSize bytes; identical=all bytes equal in block")
        print("TENSION_RESOLUTION first-diff byte93 in block0 (225 pairs) yet identicalBlocks>=1: identical blocks are later indices (block2 x226 below)")
        print(f"FUZZ reuse test-drivers15.py basis: Random(0xD16)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. pair set, index census, run patterns
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suffix_int)
        pairs = [(a, b) for a, b in zip(sw, sw[1:]) if suffix_int(b.name) - suffix_int(a.name) == 1]
        print(f"VERSIONED total={len(ver)} sw={len(sw)} adjacent_pairs={len(pairs)} drift_pairs={len(pairs)-EXP_PAIRS}")
        check(len(pairs) == EXP_PAIRS and len(ver) == EXP_VER and len(sw) == EXP_SW,
              f"versioned/sw/pairs {(len(ver),len(sw),len(pairs))} == {(EXP_VER,EXP_SW,EXP_PAIRS)} (drift {len(pairs)-EXP_PAIRS})")

        rows = []  # (A,sizeA,B,sizeB,total,identIndices)
        for a, b in pairs:
            da, db = a.read_bytes(), b.read_bytes()
            idx, total = identical_indices(da, db)
            rows.append((a.name, len(da), b.name, len(db), total, idx))
        buckets = [0,0,0,0]
        for r_ in rows: buckets[bucket_idx(len(r_[5]))] += 1
        print(f"LANE15_DRIFT_CHECK identicalBlocks buckets={buckets} lane15={EXP_LANE15_BUCKETS} drift={[buckets[i]-EXP_LANE15_BUCKETS[i] for i in range(4)]}")
        check(buckets == EXP_LANE15_BUCKETS, f"lane15 buckets drift check {buckets} == {EXP_LANE15_BUCKETS}")

        maxt = max(r_[4] for r_ in rows)
        index_table = []
        for i in range(maxt):
            denom = sum(1 for r_ in rows if r_[4] > i)
            cnt = sum(1 for r_ in rows if i in r_[5])
            index_table.append((i, cnt, denom))
            print(f"INDEX i={i} identical_pairs={cnt} denominator_total_gt_i={denom}")
        top_by_count = sorted(index_table, key=lambda t: (-t[1], t[0]))[:5]
        print(f"INDEX_TOP5_BY_COUNT={top_by_count} maxTotalBlocks={maxt}")
        check(index_table == EXP_INDEX_TABLE, f"index table {index_table} == EXP_INDEX_TABLE")
        check(top_by_count[0][0] == EXP_TOP_INDEX[0] and top_by_count[0][1] == EXP_TOP_INDEX[1],
              f"top index {(top_by_count[0])} == index/count {EXP_TOP_INDEX}")

        single = scattered = 0; longest = []; ge3 = []
        for r_ in rows:
            rr = runs_of(r_[5]); lg = max((e - s + 1 for s, e in rr), default=0)
            longest.append(lg)
            if len(rr) <= 1: single += 1
            else: scattered += 1
            if lg >= 3: ge3.append((r_[0], r_[2], r_[5]))
        lsum = sum(longest); ln = len(longest); lq, lr = divmod(lsum, ln)
        sl = sorted(longest); lmedian = (sl[ln//2 - 1] + sl[ln//2]) / 2 if ln % 2 == 0 else sl[ln//2]
        print(f"RUN_PATTERN single_contiguous={single} scattered={scattered} longest_run min={min(longest)} max={max(longest)} sum={lsum} sum//n={lq} rem={lr} median={lmedian}")
        print(f"RUN_GE3 count={len(ge3)} first5={[(g[0],g[1]) for g in ge3[:5]]} first5_indices={[g[2] for g in ge3[:5]]}")
        check((single, scattered) == (EXP_SINGLE, EXP_SCATTERED), f"single/scattered {(single,scattered)} == {(EXP_SINGLE,EXP_SCATTERED)}")
        check((min(longest), max(longest), lsum, lq, lr, lmedian) == (EXP_LONGEST_MIN, EXP_LONGEST_MAX, EXP_LONGEST_SUM, EXP_LONGEST_Q, EXP_LONGEST_REM, EXP_LONGEST_MEDIAN),
              f"longest stats {(min(longest),max(longest),lsum,lq,lr,lmedian)} == {(EXP_LONGEST_MIN,EXP_LONGEST_MAX,EXP_LONGEST_SUM,EXP_LONGEST_Q,EXP_LONGEST_REM,EXP_LONGEST_MEDIAN)}")
        check(len(ge3) == EXP_RUN_GE3_COUNT and [(g[0], g[1]) for g in ge3[:5]] == EXP_RUN_GE3_FIRST5,
              f"run>=3 {len(ge3)}/first5 {[(g[0],g[1]) for g in ge3[:5]]} == {(EXP_RUN_GE3_COUNT,EXP_RUN_GE3_FIRST5)}")

        sw66 = next((r_ for r_ in rows if r_[0] == 'mcfg_sw.mbn.66'), None)
        sw197 = next((r_ for r_ in rows if r_[0] == 'mcfg_sw.mbn.197'), None)
        print(f"SW66_ROW A={sw66[0]} size={sw66[1]} B={sw66[2]} size={sw66[3]} total={sw66[4]} identical_indices={sw66[5]}")
        print(f"SW197_ROW A={sw197[0]} size={sw197[1]} B={sw197[2]} size={sw197[3]} total={sw197[4]} identical_indices={sw197[5]}")
        check(sw66[5] == EXP_SW66_IDX and len(sw66[5]) == 9 and sw66[4] == 15, f"sw66 indices {sw66[5]} == {EXP_SW66_IDX} (9/15)")
        check(sw197[5] == EXP_SW197_IDX and len(sw197[5]) == 6 and sw197[4] == 14, f"sw197 indices {sw197[5]} == {EXP_SW197_IDX} (6/14)")

        # 5. FUZZ (lane15 basis): Random(0xD16) flips in seeded blocks on scratch pair copies
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(pairs, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE pairs={[(a.name,b.name) for a,b in sample]}")
        violations = []; cases = 0
        for ci, (a, b) in enumerate(sample):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; (case_dir/"a").mkdir(parents=True, exist_ok=True); (case_dir/"b").mkdir(parents=True, exist_ok=True)
            pa = case_dir/"a"/a.name; pb = case_dir/"b"/b.name
            pa.write_bytes(a.read_bytes()); pb.write_bytes(b.read_bytes())
            db2 = bytearray(pb.read_bytes()); mn = min(len(pa.read_bytes()), len(db2)); total0 = (mn + BS - 1) // BS
            blk = rng.randrange(total0) if total0 else 0
            off = rng.randrange(blk*BS, min((blk+1)*BS, mn)) if mn else 0
            if db2 and off < len(db2): db2[off] ^= rng.randint(1,255)
            pb.write_bytes(bytes(db2))
            t1 = time.monotonic()
            try:
                idx, total = identical_indices(pa.read_bytes(), pb.read_bytes())
                bad = []
                if not (0 <= len(idx) <= total): bad.append("ident-bound")
                if idx and (min(idx) < 0 or max(idx) >= total): bad.append("index-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} pair={a.name}/{b.name} flip_block={blk} flip_off={off} ident={len(idx)} total={total} indices={idx} dt={dt:.4f}s")
                if bad: violations.append(f"{a.name}/{b.name} {bad}")
            except Exception as e:
                violations.append(f"{a.name}/{b.name} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=top-index-count asserts above")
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
