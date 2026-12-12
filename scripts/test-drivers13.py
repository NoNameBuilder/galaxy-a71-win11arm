#!/usr/bin/env python3
"""DRIVERS13 harness (permanent drivers lane): (prefix,suffix) joint census + last-diff stats, adjacent mcfg_sw pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers12.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded prefix/suffix/lastdiff outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers13/. No audit doc; logs/phase-drivers13-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers13"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS13-JOINT10-TOP132-LASTMAX70188-FUZZ12"
FUZZ_SEED = 0xD13
EXP_TOTAL, EXP_INF, EXP_VER, EXP_SW, EXP_PAIRS = 770, 110, 231, 228, 226
EXP_JOINT_DISTINCT = 10
EXP_JOINT_ALL = [((93,2),1),((93,3),132),((93,8),2),((93,9),1),((132,2),2),((132,3),80),((132,7),3),((132,9),3),((133,3),1),((4360,3),1)]  # sorted by (prefix,suffix)
EXP_JOINT_TOP10 = [((93,3),132),((132,3),80),((132,7),3),((132,9),3),((93,8),2),((132,2),2),((93,2),1),((93,9),1),((133,3),1),((4360,3),1)]  # by -count,prefix,suffix
EXP_TOP_COMBO_COUNT = 132
EXP_P132_SUFFIX = [(2,2),(3,80),(7,3),(9,3)]
EXP_LAST_MIN, EXP_LAST_MAX, EXP_LAST_SUM = 13532, 70188, 10048421
EXP_LAST_Q, EXP_LAST_REM, EXP_LAST_MEDIAN = 44462, 9, 47260.0
EXP_LAST_BUCKETS = [0,29,196,1]  # <4096 / 4096-32767 / 32768-65535 / >=65536
EXP_LAST_MAX_ROW = ('mcfg_sw.mbn.71', 70192, 'mcfg_sw.mbn.72', 76964, 93, 3, 70188)
EXP_OVERLAP = 0
EXP_GROUPS = {'equal': (1, 4360, 0), 'A<B': (117, 109, 40), 'A>B': (108, 107, 48)}  # count, mean_prefix sum//n, rem (suffix order A=lower)
EXP_FUZZ_CASES = 12

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    m = re.search(r"\.mbn\.(\d+)$", Path(name).name, re.I)  # lane11/12 basis: trailing digits after .mbn.
    return int(m.group(1)) if m else None
def common_prefix(da, db):
    n = min(len(da), len(db)); i = 0
    while i < n and da[i] == db[i]: i += 1
    return i
def common_suffix(da, db):
    n = min(len(da), len(db)); i = 0
    while i < n and da[-1-i] == db[-1-i]: i += 1
    return i
def last_diff(sa, sb, suf): return min(sa, sb) - suf - 1
def bucket_idx(x):
    return 0 if x < 4096 else 1 if x <= 32767 else 2 if x <= 65535 else 3

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("JOINT10", "JOINT99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS13 ROOT vendor/drivers (read-only)")
        print("JOINT_METHOD per adjacent pair (commonPrefix,commonSuffix) lane12 fns; LASTDIFF min(sizeA,sizeB)-suffixLen-1; OVERLAP prefix+suffix>minsize")
        print(f"FUZZ reuse test-drivers12.py basis: Random(0xD13)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2. pair set + joint census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suffix_int)
        pairs = [(a, b) for a, b in zip(sw, sw[1:]) if suffix_int(b.name) - suffix_int(a.name) == 1]
        print(f"VERSIONED total={len(ver)} sw={len(sw)} adjacent_pairs={len(pairs)} drift_pairs={len(pairs)-EXP_PAIRS}")
        check((len(ver), len(sw), len(pairs)) == (EXP_VER, EXP_SW, EXP_PAIRS),
              f"versioned/sw/pairs {(len(ver),len(sw),len(pairs))} == {(EXP_VER,EXP_SW,EXP_PAIRS)} (drift {len(pairs)-EXP_PAIRS})")

        joint = Counter(); p132 = Counter(); lasts = []; last_rows = []
        groups = {'equal': [], 'A<B': [], 'A>B': []}; overlap = 0
        for a, b in pairs:
            da, db = a.read_bytes(), b.read_bytes(); sa, sb = len(da), len(db); mn = min(sa, sb)
            c = common_prefix(da, db); s = common_suffix(da, db); ld = last_diff(sa, sb, s)
            joint[(c, s)] += 1
            if c == 132: p132[s] += 1
            lasts.append(ld); last_rows.append((ld, a.name, sa, b.name, sb, c, s))
            if c + s > mn: overlap += 1
            groups['equal' if sa == sb else 'A<B' if sa < sb else 'A>B'].append(c)
        joint_all = sorted(joint.items())
        joint_top10 = sorted(joint.items(), key=lambda kv: (-kv[1], kv[0][0], kv[0][1]))[:10]
        print(f"JOINT distinct={len(joint)} full_sorted={joint_all}")
        print(f"JOINT_TOP10={joint_top10}")
        print(f"PREFIX132_SUFFIX sorted={sorted(p132.items())} total={sum(p132.values())}")
        check(len(joint) == EXP_JOINT_DISTINCT and joint_all == EXP_JOINT_ALL,
              f"joint distinct/all {(len(joint),joint_all)} == {(EXP_JOINT_DISTINCT,EXP_JOINT_ALL)}")
        check(joint_top10 == EXP_JOINT_TOP10 and joint_top10[0][1] == EXP_TOP_COMBO_COUNT,
              f"joint top10 {joint_top10} == EXP_JOINT_TOP10 topcount={EXP_TOP_COMBO_COUNT}")
        check(sorted(p132.items()) == EXP_P132_SUFFIX, f"prefix132 suffix {sorted(p132.items())} == {EXP_P132_SUFFIX}")

        # 3. last-diff stats
        ls = sorted(lasts); n = len(ls); ssum = sum(ls); q, r = divmod(ssum, n)
        median = (ls[n//2 - 1] + ls[n//2]) / 2 if n % 2 == 0 else ls[n//2]
        buckets = [0,0,0,0]
        for x in lasts: buckets[bucket_idx(x)] += 1
        max_row = max(last_rows)
        print(f"LASTDIFF min={min(ls)} max={max(ls)} sum={ssum} sum//n={q} rem={r} median={median}")
        print(f"LASTDIFF_BUCKETS lt4096={buckets[0]} 4096-32767={buckets[1]} 32768-65535={buckets[2]} ge65536={buckets[3]}")
        print(f"LASTDIFF_MAX last={max_row[0]} A={max_row[1]} size={max_row[2]} B={max_row[3]} size={max_row[4]} prefix={max_row[5]} suffix={max_row[6]}")
        print(f"OVERLAP prefix+suffix>minsize count={overlap}")
        check((min(ls), max(ls), ssum, q, r, median) == (EXP_LAST_MIN, EXP_LAST_MAX, EXP_LAST_SUM, EXP_LAST_Q, EXP_LAST_REM, EXP_LAST_MEDIAN),
              f"lastdiff stats {(min(ls),max(ls),ssum,q,r,median)} == {(EXP_LAST_MIN,EXP_LAST_MAX,EXP_LAST_SUM,EXP_LAST_Q,EXP_LAST_REM,EXP_LAST_MEDIAN)}")
        check(buckets == EXP_LAST_BUCKETS, f"lastdiff buckets {buckets} == {EXP_LAST_BUCKETS}")
        check((max_row[1], max_row[2], max_row[3], max_row[4], max_row[5], max_row[6], max_row[0]) == EXP_LAST_MAX_ROW
              and overlap == EXP_OVERLAP,
              f"lastdiff max row/overlap {(max_row,overlap)} == {(EXP_LAST_MAX_ROW,EXP_OVERLAP)}")

        # 4. size-delta groups (suffix order)
        got_groups = {}
        for g, vals in groups.items():
            gq, gr = divmod(sum(vals), len(vals)) if vals else (0, 0)
            got_groups[g] = (len(vals), gq, gr)
            print(f"SIZE_GROUP {g} count={len(vals)} mean_prefix_float={sum(vals)/len(vals) if vals else 0:.4f} sum//n={gq} rem={gr} prefix_sum={sum(vals)}")
        print(f"SIZE_EQUAL_PAIRS count_only={got_groups['equal'][0]} total_pairs={sum(v[0] for v in got_groups.values())}")
        check(got_groups == EXP_GROUPS, f"size groups {got_groups} == {EXP_GROUPS}")

        # 5. FUZZ (lane12 basis): Random(0xD13) flips near prefix/suffix boundaries on scratch pair copies
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(pairs, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE pairs={[(a.name,b.name) for a,b in sample]}")
        violations = []; cases = 0
        for ci, (a, b) in enumerate(sample):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; (case_dir/"a").mkdir(parents=True, exist_ok=True); (case_dir/"b").mkdir(parents=True, exist_ok=True)
            pa = case_dir/"a"/a.name; pb = case_dir/"b"/b.name
            pa.write_bytes(a.read_bytes()); pb.write_bytes(b.read_bytes())
            da0, db0 = pa.read_bytes(), pb.read_bytes()
            c0 = common_prefix(da0, db0); s0 = common_suffix(da0, db0); mn0 = min(len(da0), len(db0))
            db2 = bytearray(db0); offs = []
            cand = [max(0, c0-1), c0, c0+1, mn0-s0-1, mn0-s0, mn0-1]
            for _ in range(rng.randint(1,4)):
                o = rng.choice(cand)
                if 0 <= o < len(db2): offs.append(o); db2[o] ^= rng.randint(1,255)
            pb.write_bytes(bytes(db2))
            t1 = time.monotonic()
            try:
                xa, xb = pa.read_bytes(), pb.read_bytes()
                c = common_prefix(xa, xb); s = common_suffix(xa, xb); mn = min(len(xa), len(xb)); ld = last_diff(len(xa), len(xb), s)
                ov = c + s > mn; bad = []
                if not (0 <= c <= mn): bad.append("prefix-bound")
                if not (0 <= s <= mn): bad.append("suffix-bound")
                if not (-1 <= ld <= mn-1): bad.append("lastdiff-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} pair={a.name}/{b.name} flips_at={offs} prefix={c} suffix={s} lastdiff={ld} overlap={ov} bound={mn} dt={dt:.4f}s")
                if bad: violations.append(f"{a.name}/{b.name} {bad}")
            except Exception as e:
                violations.append(f"{a.name}/{b.name} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=joint-top-combo asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 12, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=12)")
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
