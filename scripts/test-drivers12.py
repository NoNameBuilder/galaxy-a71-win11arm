#!/usr/bin/env python3
"""DRIVERS12 harness (permanent drivers lane): first-diff offset distribution + common-suffix census, adjacent mcfg_sw pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers11.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded prefix/suffix outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch self-cleaned+verified absent).
Scratch ONLY tmp/phase-drivers12/. No audit doc; logs/phase-drivers12-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers12"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS12-OFF93X136-SUFMAX9-FUZZ12"
FUZZ_SEED = 0xD12
EXP_TOTAL, EXP_INF, EXP_VER, EXP_SW = 770, 110, 231, 228
EXP_PAIRS = 226
EXP_OFF_TABLE = [(93,136),(132,88),(133,1),(4360,1)]  # sorted by offset value
EXP_OFF93, EXP_OFF_DISTINCT = 136, 4
EXP_BUCKETS = [0,0,136,89,1]  # <52 / 52-92 / 93 / 94-1023 / >=1024 (plain numbers vs 52)
EXP_SUFFIX0, EXP_SUFFIX_MAX = 0, 9
EXP_SUFFIX_DISTINCT = [(2,3),(3,214),(7,3),(8,2),(9,4)]  # sorted by suffix len
EXP_SUFFIX_FIRST10 = [('mcfg_sw.mbn.10','mcfg_sw.mbn.11',2),('mcfg_sw.mbn.11','mcfg_sw.mbn.12',3),('mcfg_sw.mbn.12','mcfg_sw.mbn.13',3),('mcfg_sw.mbn.13','mcfg_sw.mbn.14',3),('mcfg_sw.mbn.14','mcfg_sw.mbn.15',3),('mcfg_sw.mbn.15','mcfg_sw.mbn.16',3),('mcfg_sw.mbn.16','mcfg_sw.mbn.17',2),('mcfg_sw.mbn.17','mcfg_sw.mbn.18',2),('mcfg_sw.mbn.18','mcfg_sw.mbn.19',3),('mcfg_sw.mbn.19','mcfg_sw.mbn.20',3)]
EXP_BYTE_TOP5 = [(144,41),(160,35),(128,15),(176,9),(112,8)]  # same counts A and B (offset==93 pairs, Counter.most_common order)
EXP_BYTE_PAIR_TOP5 = [((144,160),24),((160,144),23),((128,144),7),((144,128),7),((160,128),5)]
EXP_BYTE_DISTINCT = 12
EXP_SAMPLE_HEX = '00000090000000'  # bytes 90..96 both sw10 and sw11
EXP_FUZZ_CASES = 12

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    m = re.search(r"\.mbn\.(\d+)$", Path(name).name, re.I)  # lane11 basis: trailing digits after .mbn.
    return int(m.group(1)) if m else None
def common_prefix(da, db):
    n = min(len(da), len(db)); i = 0
    while i < n and da[i] == db[i]: i += 1
    return i
def common_suffix(da, db):
    """Trailing equal-byte count from ends, capped at min(len)."""
    n = min(len(da), len(db)); i = 0
    while i < n and da[-1-i] == db[-1-i]: i += 1
    return i
def bucket_idx(c):
    return 0 if c < 52 else 1 if c <= 92 else 2 if c == 93 else 3 if c <= 1023 else 4

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("OFF93X136", "OFF93X999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS12 ROOT vendor/drivers (read-only)")
        print("OFFSET_METHOD first-diff offset = common-prefix length (lane11 basis), whole-file compare offset0")
        print("SUFFIX_METHOD trailing equal bytes from file ends, cap=min(sizeA,sizeB); BUCKETS plain numbers <52/52-92/93/94-1023/>=1024 vs 52, no format claim")
        print(f"FUZZ reuse test-drivers11.py basis: Random(0xD12)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. set re-derive (lane11 basis quoted)
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suffix_int)
        pairs = [(a, b) for a, b in zip(sw, sw[1:]) if suffix_int(b.name) - suffix_int(a.name) == 1]
        print(f"VERSIONED total={len(ver)} sw={len(sw)} adjacent_diff1_pairs={len(pairs)} drift_pairs={len(pairs)-EXP_PAIRS}")
        check((len(ver), len(sw), len(pairs)) == (EXP_VER, EXP_SW, EXP_PAIRS),
              f"versioned/sw/pairs {(len(ver),len(sw),len(pairs))} == {(EXP_VER,EXP_SW,EXP_PAIRS)} (drift {len(pairs)-EXP_PAIRS})")
        sw_by = {suffix_int(p.name): p for p in sw}

        # 2+3+4. census in one pass
        off_counter = Counter(); buckets = [0]*5
        suf_rows = []; suf_counter = Counter()
        byteA = Counter(); byteB = Counter(); bytePair = Counter()
        for a, b in pairs:
            da, db = a.read_bytes(), b.read_bytes()
            c = common_prefix(da, db); s = common_suffix(da, db)
            off_counter[c] += 1; buckets[bucket_idx(c)] += 1
            suf_counter[s] += 1; suf_rows.append((a.name, b.name, s))
            if c == 93 and len(da) > 93 and len(db) > 93:
                byteA[da[93]] += 1; byteB[db[93]] += 1; bytePair[(da[93], db[93])] += 1
        off_table = sorted(off_counter.items())
        suf_table = sorted(suf_counter.items())
        suf0 = suf_counter.get(0, 0); suf_max = max(suf_counter) if suf_counter else 0
        suf_pos = [r for r in suf_rows if r[2] > 0]
        print(f"OFFSET_TABLE distinct={len(off_table)} sorted_value_count={off_table}")
        print(f"OFFSET_BUCKETS lt52={buckets[0]} 52-92={buckets[1]} eq93={buckets[2]} 94-1023={buckets[3]} ge1024={buckets[4]}")
        print(f"SUFFIX_TABLE distinct={len(suf_table)} sorted_len_count={suf_table} suffix0={suf0} suffix_gt0={len(suf_pos)} max={suf_max}")
        print(f"SUFFIX_GT0_FIRST10={suf_pos[:10]}")
        check(off_table == EXP_OFF_TABLE, f"offset table {off_table} == {EXP_OFF_TABLE}")
        check((off_counter.get(93,0), len(off_table), buckets) == (EXP_OFF93, EXP_OFF_DISTINCT, EXP_BUCKETS),
              f"offset93/distinct/buckets {(off_counter.get(93,0),len(off_table),buckets)} == {(EXP_OFF93,EXP_OFF_DISTINCT,EXP_BUCKETS)}")
        check(suf0 == EXP_SUFFIX0 and suf_max == EXP_SUFFIX_MAX and suf_table == EXP_SUFFIX_DISTINCT and suf_pos[:10] == EXP_SUFFIX_FIRST10,
              f"suffix {(suf0,suf_max,suf_table,suf_pos[:10])} == {(EXP_SUFFIX0,EXP_SUFFIX_MAX,EXP_SUFFIX_DISTINCT,EXP_SUFFIX_FIRST10)}")
        topA = byteA.most_common(5); topB = byteB.most_common(5); topPair = bytePair.most_common(5)
        print(f"BYTE93 offset93_pairs={sum(byteA.values())} distinctA={len(byteA)} distinctB={len(byteB)} sortedA={sorted(byteA)} sortedB={sorted(byteB)}")
        print(f"BYTE93_TOP5 A={topA} B={topB} PAIRS={topPair}")
        check(topA == EXP_BYTE_TOP5 and topB == EXP_BYTE_TOP5 and topPair == EXP_BYTE_PAIR_TOP5 and len(byteA) == EXP_BYTE_DISTINCT and len(byteB) == EXP_BYTE_DISTINCT,
              f"byte93 tops {(topA,topB,topPair,len(byteA),len(byteB))} == EXP_BYTE_TOP5/PAIR_TOP5/distinct{EXP_BYTE_DISTINCT}")
        for label, k in (("sw10",10),("sw11",11)):
            p = sw_by[k]; d = p.read_bytes()
            print(f"SAMPLE {label} {p.name} size={len(d)} bytes90-96_hex={d[90:97].hex()} bytes90-96_dec={list(d[90:97])}")
        check(sw_by[10].read_bytes()[90:97].hex() == EXP_SAMPLE_HEX and sw_by[11].read_bytes()[90:97].hex() == EXP_SAMPLE_HEX,
              f"sample sw10/sw11 bytes90-96 hex == {EXP_SAMPLE_HEX} both")

        # 5. FUZZ (lane11 basis): Random(0xD12) flips at/near offset93 on scratch paired copies
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(pairs, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE pairs={[(a.name,b.name) for a,b in sample]}")
        violations = []; cases = 0
        for ci, (a, b) in enumerate(sample):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; (case_dir/"a").mkdir(parents=True, exist_ok=True); (case_dir/"b").mkdir(parents=True, exist_ok=True)
            pa = case_dir/"a"/a.name; pb = case_dir/"b"/b.name
            pa.write_bytes(a.read_bytes()); pb.write_bytes(b.read_bytes())
            da2 = bytearray(pa.read_bytes()); db2 = bytearray(pb.read_bytes())
            offs = []
            for _ in range(rng.randint(1,4)):
                o = rng.randint(90, 96)
                if o < len(db2): offs.append(o); db2[o] ^= rng.randint(1,255)
                if o < len(da2) and rng.random() < 0.5: da2[o] ^= rng.randint(1,255)
            pa.write_bytes(bytes(da2)); pb.write_bytes(bytes(db2))
            t1 = time.monotonic()
            try:
                xa, xb = pa.read_bytes(), pb.read_bytes()
                c = common_prefix(xa, xb); s = common_suffix(xa, xb)
                bound = min(len(xa), len(xb)); bad = []
                if not (0 <= c <= bound): bad.append("prefix-bound")
                if not (0 <= s <= bound): bad.append("suffix-bound")
                if c + s > bound + 0 and bound > 200: bad.append("overlap")  # large files: prefix near 93, suffix small -> no overlap expected
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} pair={a.name}/{b.name} flip_offsets={offs} prefix={c} suffix={s} bound={bound} dt={dt:.4f}s")
                if bad: violations.append(f"{a.name}/{b.name} {bad}")
            except Exception as e:
                violations.append(f"{a.name}/{b.name} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=offset93-count asserts above")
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
