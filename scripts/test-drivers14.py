#!/usr/bin/env python3
"""DRIVERS14 harness (permanent drivers lane): differing-span census + within-span identical fraction + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers13.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded span/ident outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers14/. No audit doc; logs/phase-drivers14-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers14"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS14-SPANMIN13440-IDENT0X0-FUZZ10"
FUZZ_SEED = 0xD14
EXP_TOTAL, EXP_INF, EXP_VER, EXP_SW, EXP_PAIRS = 770, 110, 231, 228, 226
EXP_SPAN_MIN, EXP_SPAN_MAX, EXP_SPAN_SUM = 13440, 70096, 10019890
EXP_SPAN_Q, EXP_SPAN_REM, EXP_SPAN_MEDIAN = 44335, 180, 47133.0
EXP_SPAN_BUCKETS = [0,6,219,1]  # <=1024 / 1025-16383 / 16384-65535 / >=65536
EXP_SMALLEST = [('mcfg_sw.mbn.76',49368,'mcfg_sw.mbn.77',13536,13440),('mcfg_sw.mbn.77',13536,'mcfg_sw.mbn.78',45436,13440),('mcfg_sw.mbn.21',48404,'mcfg_sw.mbn.22',14652,14556),('mcfg_sw.mbn.22',14652,'mcfg_sw.mbn.23',48400,14556),('mcfg_sw.mbn.48',40024,'mcfg_sw.mbn.49',14652,14556)]
EXP_LARGEST = ('mcfg_sw.mbn.71',70192,'mcfg_sw.mbn.72',76964,70096)
EXP_TASK_ARITH = 70188-4360+1  # 65829: task-text arithmetic quoted; actual sw197/198 span=51893, actual smallest=13440 (mismatch stated, evidence wins)
EXP_IDENT0, EXP_IDENT_SUM, EXP_IDENT_Q, EXP_IDENT_REM = 0, 6560317, 29027, 215
EXP_MAXIDENT = ('mcfg_sw.mbn.66',60652,'mcfg_sw.mbn.67',60648,48679,60513)  # names,sizes,ident,span
EXP_ISLAND_COUNTS = [8,8,8,8,8]  # runs>=32B for smallest5 in EXP_SMALLEST order; run lengths logged
EXP_SIZE_EQ_ROW = ('mcfg_sw.mbn.197',56256,'mcfg_sw.mbn.198',56256,4360,3,56252,51893,35271)  # names,sizes,prefix,suffix,last,span,ident
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    m = re.search(r"\.mbn\.(\d+)$", Path(name).name, re.I)  # lane11-13 basis: trailing digits after .mbn.
    return int(m.group(1)) if m else None
def common_prefix(da, db):
    n = min(len(da), len(db)); i = 0
    while i < n and da[i] == db[i]: i += 1
    return i
def common_suffix(da, db):
    n = min(len(da), len(db)); i = 0
    while i < n and da[-1-i] == db[-1-i]: i += 1
    return i
def span_ident(da, db, lo, hi):
    """Count i in [lo,hi] (hi<minsize by construction) with da[i]==db[i]; fraction stated ident/span exactly."""
    return sum(1 for i in range(lo, hi+1) if da[i] == db[i])
def island_runs(da, db, lo, hi, minrun=32):
    runs = []; run = 0
    for i in range(lo, hi+1):
        if da[i] == db[i]: run += 1
        else:
            if run >= minrun: runs.append(run)
            run = 0
    if run >= minrun: runs.append(run)
    return runs
def bucket_idx(x): return 0 if x <= 1024 else 1 if x <= 16383 else 2 if x <= 65535 else 3

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("SPANMIN13440", "SPANMIN99999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS14 ROOT vendor/drivers (read-only)")
        print("SPAN_METHOD firstDiff=commonPrefix, lastDiff=min(sizeA,sizeB)-suffixLen-1 (lane13), span=lastDiff-firstDiff+1; MEDIAN even-n avg middle two")
        print("IDENT_METHOD positions i in [firstDiff,lastDiff], i<minsize, count A[i]==B[i]; fraction=ident/span exact rational (no float claim)")
        print(f"FUZZ reuse test-drivers13.py basis: Random(0xD14)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+4. pair set, span census, ident census (one pass; keep datas only for smallest-island recompute via re-read)
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suffix_int)
        pairs = [(a, b) for a, b in zip(sw, sw[1:]) if suffix_int(b.name) - suffix_int(a.name) == 1]
        print(f"VERSIONED total={len(ver)} sw={len(sw)} adjacent_pairs={len(pairs)} drift_pairs={len(pairs)-EXP_PAIRS}")
        check((len(ver), len(sw), len(pairs)) == (EXP_VER, EXP_SW, EXP_PAIRS),
              f"versioned/sw/pairs {(len(ver),len(sw),len(pairs))} == {(EXP_VER,EXP_SW,EXP_PAIRS)} (drift {len(pairs)-EXP_PAIRS})")

        rows = []
        for a, b in pairs:
            da, db = a.read_bytes(), b.read_bytes(); sa, sb = len(da), len(db); mn = min(sa, sb)
            c = common_prefix(da, db); s = common_suffix(da, db); last = mn - s - 1; span = last - c + 1
            ident = span_ident(da, db, c, last)
            rows.append((a.name, sa, b.name, sb, c, s, last, span, ident, a, b))
        spans = [r[7] for r in rows]; ssum = sum(spans); n = len(spans); q, r = divmod(ssum, n)
        sv = sorted(spans); median = (sv[n//2 - 1] + sv[n//2]) / 2 if n % 2 == 0 else sv[n//2]
        buckets = [0,0,0,0]
        for x in spans: buckets[bucket_idx(x)] += 1
        by_span = sorted(rows, key=lambda r: (r[7], r[0], r[2]))
        smallest5 = [(r_[0], r_[1], r_[2], r_[3], r_[7]) for r_ in by_span[:5]]
        largest = by_span[-1]; largest_t = (largest[0], largest[1], largest[2], largest[3], largest[7])
        idents = [r_[8] for r_ in rows]; isum = sum(idents); iq, ir = divmod(isum, n)
        ident0 = sum(1 for x in idents if x == 0)
        maxident_row = max(rows, key=lambda r_: (r_[8], r_[0]))
        maxident_t = (maxident_row[0], maxident_row[1], maxident_row[2], maxident_row[3], maxident_row[8], maxident_row[7])
        size_eq = [r_ for r_ in rows if r_[1] == r_[3]]
        size_eq_t = [(r_[0], r_[1], r_[2], r_[3], r_[4], r_[5], r_[6], r_[7], r_[8]) for r_ in size_eq]
        print(f"SPAN_STATS min={min(spans)} max={max(spans)} sum={ssum} sum//n={q} rem={r} median={median}")
        print(f"SPAN_BUCKETS le1024={buckets[0]} 1025-16383={buckets[1]} 16384-65535={buckets[2]} ge65536={buckets[3]}")
        for t in smallest5: print(f"SMALLEST_SPAN {t[0]} size={t[1]} {t[2]} size={t[3]} span={t[4]}")
        print(f"LARGEST_SPAN {largest_t[0]} size={largest_t[1]} {largest_t[2]} size={largest_t[3]} span={largest_t[4]} first={largest[4]} last={largest[6]}")
        print(f"TASK_ARITHMETIC_CHECK quoted 70188-4360+1={EXP_TASK_ARITH} vs actual smallest={min(spans)} sw197/198_span={size_eq[0][7] if size_eq else None} (mismatch: task arithmetic does not equal either actual)")
        print(f"IDENT_CENSUS ident0={ident0} ident_gt0={sum(1 for x in idents if x>0)} sum={isum} sum//n={iq} rem={ir} max={max(idents)}")
        print(f"MAXIDENT {maxident_t[0]} size={maxident_t[1]} {maxident_t[2]} size={maxident_t[3]} ident={maxident_t[4]} span={maxident_t[5]} fraction={maxident_t[4]}/{maxident_t[5]}")
        print(f"SIZE_EQUAL_ROW {size_eq_t}")
        check((min(spans), max(spans), ssum, q, r, median) == (EXP_SPAN_MIN, EXP_SPAN_MAX, EXP_SPAN_SUM, EXP_SPAN_Q, EXP_SPAN_REM, EXP_SPAN_MEDIAN),
              f"span stats {(min(spans),max(spans),ssum,q,r,median)} == {(EXP_SPAN_MIN,EXP_SPAN_MAX,EXP_SPAN_SUM,EXP_SPAN_Q,EXP_SPAN_REM,EXP_SPAN_MEDIAN)}")
        check(buckets == EXP_SPAN_BUCKETS, f"span buckets {buckets} == {EXP_SPAN_BUCKETS}")
        check(smallest5 == EXP_SMALLEST and largest_t == EXP_LARGEST,
              f"smallest5/largest {(smallest5,largest_t)} == {(EXP_SMALLEST,EXP_LARGEST)}")
        check((ident0, isum, iq, ir) == (EXP_IDENT0, EXP_IDENT_SUM, EXP_IDENT_Q, EXP_IDENT_REM) and maxident_t == EXP_MAXIDENT,
              f"ident {(ident0,isum,iq,ir,maxident_t)} == {(EXP_IDENT0,EXP_IDENT_SUM,EXP_IDENT_Q,EXP_IDENT_REM,EXP_MAXIDENT)}")
        check(size_eq_t == [EXP_SIZE_EQ_ROW], f"size-equal row {size_eq_t} == {[EXP_SIZE_EQ_ROW]}")

        # 3. islands >=32B on 5 smallest-span pairs (re-read those files)
        island_counts = []
        for row in by_span[:5]:
            da, db = row[9].read_bytes(), row[10].read_bytes()
            runs = island_runs(da, db, row[4], row[6], 32)
            island_counts.append(len(runs))
            print(f"ISLANDS {row[0]}/{row[2]} span={row[7]} runs_ge32={len(runs)} lengths={runs}")
        check(island_counts == EXP_ISLAND_COUNTS, f"island counts smallest5 {island_counts} == {EXP_ISLAND_COUNTS}")

        # 5. FUZZ (lane13 basis): Random(0xD14) flips inside span slices (<=8192B) on scratch copies
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(pairs, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE pairs={[(a.name,b.name) for a,b in sample]}")
        violations = []; cases = 0
        for ci, (a, b) in enumerate(sample):
            cases += 1
            da0, db0 = a.read_bytes(), b.read_bytes()
            c0 = common_prefix(da0, db0); s0 = common_suffix(da0, db0); last0 = min(len(da0), len(db0)) - s0 - 1
            slen = min(last0 - c0 + 1, 8192)
            case_dir = SCRATCH / f"case{ci:02d}"; (case_dir/"a").mkdir(parents=True, exist_ok=True); (case_dir/"b").mkdir(parents=True, exist_ok=True)
            pa = case_dir/"a"/a.name; pb = case_dir/"b"/b.name
            pa.write_bytes(da0[c0:c0+slen])
            db2 = bytearray(db0[c0:c0+slen]); pb.write_bytes(bytes(db2))
            db2 = bytearray(pb.read_bytes()); offs = []
            for _ in range(rng.randint(1,8)):
                if db2:
                    o = rng.randrange(len(db2)); offs.append(o); db2[o] ^= rng.randint(1,255)
            pb.write_bytes(bytes(db2))
            t1 = time.monotonic()
            try:
                xa, xb = pa.read_bytes(), pb.read_bytes()
                ident = span_ident(xa, xb, 0, len(xa)-1) if xa else 0
                bad = []
                if not (0 <= ident <= len(xa)): bad.append("ident-bound")
                if len(xa) != len(xb): bad.append("slice-size")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} pair={a.name}/{b.name} slice_len={slen} flips={offs} ident={ident} fraction={ident}/{slen} dt={dt:.4f}s")
                if bad: violations.append(f"{a.name}/{b.name} {bad}")
            except Exception as e:
                violations.append(f"{a.name}/{b.name} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=span-bucket asserts above")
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
