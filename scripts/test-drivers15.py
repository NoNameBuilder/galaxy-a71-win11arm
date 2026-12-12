#!/usr/bin/env python3
"""DRIVERS15 harness (permanent drivers lane): 4KiB-block identity census over adjacent mcfg_sw pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers14.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded block outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers15/. No audit doc; logs/phase-drivers15-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers15"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS15-BLK4K-MAX9-MIN1-FUZZ10"
FUZZ_SEED = 0xD15
BS = 4096
EXP_TOTAL, EXP_INF, EXP_VER, EXP_SW, EXP_PAIRS = 770, 110, 231, 228, 226
EXP_ID_MIN, EXP_ID_MAX, EXP_ID_SUM = 1, 9, 286
EXP_ID_Q, EXP_ID_REM, EXP_ID_MEDIAN = 1, 60, 1.0
EXP_BUCKETS = [0,217,9,0]  # identicalBlocks 0 / 1-4 / 5-16 / >16
EXP_IDENT0, EXP_TOTAL_MINUS1 = 0, 0
EXP_MAXROW = ('mcfg_sw.mbn.66',60652,'mcfg_sw.mbn.67',60648,9,15)  # A,size,B,size,ident,total -- expected candidate confirmed, no drift
EXP_MINPOS_ROW = ('mcfg_sw.mbn.10',48340,'mcfg_sw.mbn.11',47704,1,12)  # min ident>0, tie-break A-name asc (stated)
EXP_SW197_ROW = ('mcfg_sw.mbn.197',56256,'mcfg_sw.mbn.198',56256,6,14)
EXP_FIRSTDIFF_TOP = [(0,225),(1,1)]
EXP_LASTDIFF_MAX_ROW = ('mcfg_sw.mbn.71',70192,'mcfg_sw.mbn.72',76964,1,18,17)  # A,size,B,size,ident,total,lastdiff-block
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    m = re.search(r"\.mbn\.(\d+)$", Path(name).name, re.I)  # lane11-14 basis: trailing digits after .mbn.
    return int(m.group(1)) if m else None
def block_census(da, db):
    """Block rule exact: 4096B blocks from offset0; total=ceil(minSize/4096); last partial block on minSize bytes only;
    block identical iff all bytes equal in its [lo,hi) range within minSize. Returns (ident,total,firstDiff,lastDiff)."""
    mn = min(len(da), len(db)); total = (mn + BS - 1) // BS
    ident = 0; first = None; last = None
    for i in range(total):
        lo = i * BS; hi = min(lo + BS, mn)
        if da[lo:hi] == db[lo:hi]: ident += 1
        else:
            if first is None: first = i
            last = i
    return ident, total, first, last
def bucket_idx(x): return 0 if x == 0 else 1 if x <= 4 else 2 if x <= 16 else 3

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("MAX9", "MAX99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS15 ROOT vendor/drivers (read-only)")
        print("BLOCK_RULE 4096B from offset0; totalBlocks=ceil(minSize/4096); last partial block compared on minSize bytes only; identical=all bytes equal in block range")
        print(f"FUZZ reuse test-drivers14.py basis: Random(0xD15)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. pair set + block census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suffix_int)
        pairs = [(a, b) for a, b in zip(sw, sw[1:]) if suffix_int(b.name) - suffix_int(a.name) == 1]
        print(f"VERSIONED total={len(ver)} sw={len(sw)} adjacent_pairs={len(pairs)} drift_pairs={len(pairs)-EXP_PAIRS}")
        check((len(ver), len(sw), len(pairs)) == (EXP_VER, EXP_SW, EXP_PAIRS),
              f"versioned/sw/pairs {(len(ver),len(sw),len(pairs))} == {(EXP_VER,EXP_SW,EXP_PAIRS)} (drift {len(pairs)-EXP_PAIRS})")

        rows = []
        for a, b in pairs:
            da, db = a.read_bytes(), b.read_bytes()
            ident, total, first, last = block_census(da, db)
            rows.append((a.name, len(da), b.name, len(db), ident, total, first, last))
        vals = [r_[4] for r_ in rows]; n = len(vals); ssum = sum(vals); q, r = divmod(ssum, n)
        sv = sorted(vals); median = (sv[n//2 - 1] + sv[n//2]) / 2 if n % 2 == 0 else sv[n//2]
        buckets = [0,0,0,0]
        for x in vals: buckets[bucket_idx(x)] += 1
        ident0 = sum(1 for x in vals if x == 0)
        total_m1 = sum(1 for r_ in rows if r_[4] == r_[5] - 1)
        maxrow = max(rows, key=lambda r_: (r_[4], r_[0]))
        minpos = min((r_ for r_ in rows if r_[4] > 0), key=lambda r_: (r_[4], r_[0]))
        sw197 = [r_ for r_ in rows if r_[0] == 'mcfg_sw.mbn.197']
        first_counter = Counter(r_[6] for r_ in rows)
        first_top = first_counter.most_common(5)
        last_max_val = max(r_[7] for r_ in rows if r_[7] is not None)
        last_max_rows = [r_ for r_ in rows if r_[7] == last_max_val]
        print(f"IDENTBLOCK_STATS min={min(vals)} max={max(vals)} sum={ssum} sum//n={q} rem={r} median={median}")
        print(f"IDENTBLOCK_BUCKETS 0={buckets[0]} 1-4={buckets[1]} 5-16={buckets[2]} gt16={buckets[3]} ident0={ident0} ident_eq_total_minus1={total_m1}")
        print(f"MAXROW A={maxrow[0]} size={maxrow[1]} B={maxrow[2]} size={maxrow[3]} ident={maxrow[4]}/total={maxrow[5]} firstdiff={maxrow[6]} lastdiff={maxrow[7]}")
        print(f"MINPOS_ROW A={minpos[0]} size={minpos[1]} B={minpos[2]} size={minpos[3]} ident={minpos[4]}/total={minpos[5]} (tie-break ident asc, A-name asc)")
        for r_ in sw197: print(f"SW197_ROW A={r_[0]} size={r_[1]} B={r_[2]} size={r_[3]} ident={r_[4]}/total={r_[5]} firstdiff={r_[6]} lastdiff={r_[7]}")
        print(f"FIRSTDIFF_BLOCK distinct={len(first_counter)} top5={first_top}")
        print(f"LASTDIFF_BLOCK_MAX value={last_max_val} pairs={[(r_[0],r_[2],r_[4],r_[5]) for r_ in last_max_rows]} last_eq_total_minus1={sum(1 for r_ in rows if r_[7]==r_[5]-1)}")
        check((min(vals), max(vals), ssum, q, r, median) == (EXP_ID_MIN, EXP_ID_MAX, EXP_ID_SUM, EXP_ID_Q, EXP_ID_REM, EXP_ID_MEDIAN),
              f"identblock stats {(min(vals),max(vals),ssum,q,r,median)} == {(EXP_ID_MIN,EXP_ID_MAX,EXP_ID_SUM,EXP_ID_Q,EXP_ID_REM,EXP_ID_MEDIAN)}")
        check(buckets == EXP_BUCKETS and ident0 == EXP_IDENT0 and total_m1 == EXP_TOTAL_MINUS1,
              f"buckets/ident0/total-1 {(buckets,ident0,total_m1)} == {(EXP_BUCKETS,EXP_IDENT0,EXP_TOTAL_MINUS1)}")
        check((maxrow[0], maxrow[1], maxrow[2], maxrow[3], maxrow[4], maxrow[5]) == EXP_MAXROW,
              f"maxrow {(maxrow[0],maxrow[1],maxrow[2],maxrow[3],maxrow[4],maxrow[5])} == {EXP_MAXROW} (sw66/67 expected confirmed)")
        check((minpos[0], minpos[1], minpos[2], minpos[3], minpos[4], minpos[5]) == EXP_MINPOS_ROW,
              f"minpos {(minpos[0],minpos[1],minpos[2],minpos[3],minpos[4],minpos[5])} == {EXP_MINPOS_ROW}")
        check(len(sw197) == 1 and (sw197[0][0], sw197[0][1], sw197[0][2], sw197[0][3], sw197[0][4], sw197[0][5]) == EXP_SW197_ROW,
              f"sw197 row {sw197} == {EXP_SW197_ROW}")
        check(first_top == EXP_FIRSTDIFF_TOP, f"firstdiff-block top5 {first_top} == {EXP_FIRSTDIFF_TOP}")
        lm = last_max_rows[0] if last_max_rows else None
        check(lm is not None and (lm[0], lm[1], lm[2], lm[3], lm[4], lm[5], lm[7]) == EXP_LASTDIFF_MAX_ROW and len(last_max_rows) == 1,
              f"lastdiff-block max {(lm, len(last_max_rows))} == {(EXP_LASTDIFF_MAX_ROW, 1)}")

        # 5. FUZZ (lane14 basis): Random(0xD15) flips in seeded blocks on scratch pair copies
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
                ident, total, first, last = block_census(pa.read_bytes(), pb.read_bytes())
                bad = []
                if not (0 <= ident <= total): bad.append("ident-bound")
                if first is not None and not (0 <= first < total): bad.append("first-bound")
                if last is not None and not (0 <= last < total): bad.append("last-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} pair={a.name}/{b.name} flip_block={blk} flip_off={off} ident={ident} total={total} first={first} last={last} dt={dt:.4f}s")
                if bad: violations.append(f"{a.name}/{b.name} {bad}")
            except Exception as e:
                violations.append(f"{a.name}/{b.name} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=identblock-bucket asserts above")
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
