#!/usr/bin/env python3
"""DRIVERS20 harness (permanent drivers lane): tail zero-run structure sw116 vs hw240 + zero-count distribution + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers19.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded zero-run outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers20/. No audit doc; logs/phase-drivers20-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers20"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS20-SW116RUN16-HW240Z2-FUZZ10"
FUZZ_SEED = 0xD20
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_HW, EXP_SW = 770, 110, 231, 3, 228
EXP_L = 13536
EXP_ZERO_MIN, EXP_ZERO_MAX, EXP_ZERO_SUM, EXP_ZERO_Q, EXP_ZERO_REM = 2, 1096, 95279, 412, 107
EXP_HEAVIEST = (1096,'mcfg_sw.mbn.116'); EXP_LIGHTEST_COUNT = 2
EXP_SW116_RUNS, EXP_SW116_LONGEST, EXP_SW116_NONZERO = 16, (12908,486), 116
EXP_SW116_RUNS100 = [(12376,255),(12643,263),(12908,486)]
EXP_HW240_RUNS = [(12359,1),(12361,1)]
EXP_HW240_DISTINCT = 55
EXP_HW240_TOP5 = [(0x20,135),(0x69,92),(0x65,87),(0x22,72),(0x6e,67)]
EXP_HW240_FIRST32 = '2f6e762f6974656d5f66696c65732f6d6366672f6d6366675f73656c5f64622e'
EXP_BUCKETS = [3,11,173,7,37]  # zero-tail counts 0-9 / 10-99 / 100-511 / 512-1023 / >=1024
EXP_MEDIAN = 313.0
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def zero_runs(data, start, end):
    """Maximal zero-byte runs [(startOffset,len)] within [start,end)."""
    out = []; i = start
    while i < end:
        if data[i] == 0:
            j = i
            while j < end and data[j] == 0: j += 1
            out.append((i, j - i)); i = j
        else: i += 1
    return out
def bucket_idx(x): return 0 if x <= 9 else 1 if x <= 99 else 2 if x <= 511 else 3 if x <= 1023 else 4

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("SW116RUN16", "SW116RUN99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS20 ROOT vendor/drivers (read-only)")
        print("ZERO_RUN_METHOD maximal ==0x00 runs within tail [12324,13536) on data truncated to L; MEDIAN even-n avg middle two sorted")
        print(f"FUZZ reuse test-drivers19.py basis: Random(0xD20)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. verify set+L+zero stats (lane19 tokens drift headline)
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        hw_files = [p for p in ver if p.name.lower().startswith("mcfg_hw")]; sw = [p for p in ver if p.name.lower().startswith("mcfg_sw")]
        L = min(p.stat().st_size for p in ver)
        datas = {p.name: p.read_bytes()[:L] for p in ver}
        zeros = {n: d[TAIL0:].count(b"\x00") for n, d in datas.items()}
        zvals = list(zeros.values()); zsum = sum(zvals); zq, zr = divmod(zsum, len(zvals))
        heavy = max(zeros.items(), key=lambda kv: (kv[1], kv[0])); light_min = min(zvals)
        print(f"VERSIONED total={len(ver)} hw={len(hw_files)} sw={len(sw)} L={L} zero_min={light_min} zero_max={max(zvals)} sum={zsum} q={zq} rem={zr} heaviest={heavy}")
        check((len(ver), len(hw_files), len(sw), L) == (EXP_VER, EXP_HW, EXP_SW, EXP_L),
              f"set/L {(len(ver),len(hw_files),len(sw),L)} == {(EXP_VER,EXP_HW,EXP_SW,EXP_L)}")
        check((light_min, max(zvals), zsum, zq, zr) == (EXP_ZERO_MIN, EXP_ZERO_MAX, EXP_ZERO_SUM, EXP_ZERO_Q, EXP_ZERO_REM)
              and heavy[1] == EXP_HEAVIEST[0] and heavy[0] == EXP_HEAVIEST[1],
              f"zero stats/heaviest {(light_min,max(zvals),zsum,zq,zr,heavy)} == lane19 tokens")

        # 2. sw116 tail zero-runs
        d116 = datas['mcfg_sw.mbn.116']; runs116 = zero_runs(d116, TAIL0, L)
        longest116 = max(runs116, key=lambda r_: r_[1]); runs100 = [r_ for r_ in runs116 if r_[1] >= 100]
        nonzero116 = (L - TAIL0) - d116[TAIL0:].count(b"\x00")
        print(f"SW116_TAIL size_L={L} zero={zeros['mcfg_sw.mbn.116']} nonzero={nonzero116} expect1212-1096={1212-zeros['mcfg_sw.mbn.116']}")
        print(f"SW116_RUNS count={len(runs116)} longest={longest116} runs_ge100_count={len(runs100)} runs_ge100={runs100[:10]} all_runs={runs116}")
        check(len(runs116) == EXP_SW116_RUNS and longest116 == EXP_SW116_LONGEST and runs100 == EXP_SW116_RUNS100 and nonzero116 == EXP_SW116_NONZERO,
              f"sw116 runs/longest/ge100/nonzero {(len(runs116),longest116,runs100,nonzero116)} == {(EXP_SW116_RUNS,EXP_SW116_LONGEST,EXP_SW116_RUNS100,EXP_SW116_NONZERO)}")

        # 3. hw240 tail detail
        d240 = datas['mcfg_hw.mbn.240']; runs240 = zero_runs(d240, TAIL0, L)
        tail240 = d240[TAIL0:L]; distinct240 = len(set(tail240)); top5_240 = Counter(tail240).most_common(5)
        print(f"HW240_RUNS count={len(runs240)} runs={runs240} zero_total={zeros['mcfg_hw.mbn.240']} (isolated singles, offsets stated)")
        print(f"HW240_DISTINCT count={distinct240} top5={[(hex(v),c) for v,c in top5_240]} first32_hex={tail240[:32].hex()}")
        check(runs240 == EXP_HW240_RUNS and distinct240 == EXP_HW240_DISTINCT and top5_240 == EXP_HW240_TOP5 and tail240[:32].hex() == EXP_HW240_FIRST32,
              f"hw240 {(runs240,distinct240,top5_240,tail240[:32].hex())} == {(EXP_HW240_RUNS,EXP_HW240_DISTINCT,EXP_HW240_TOP5,EXP_HW240_FIRST32)}")

        # 4. distribution buckets + median + hw placement
        buckets = [0,0,0,0,0]
        for z in zvals: buckets[bucket_idx(z)] += 1
        sz = sorted(zvals); zn = len(sz); median = (sz[zn//2 - 1] + sz[zn//2]) / 2 if zn % 2 == 0 else sz[zn//2]
        hw_zeros = [zeros[p_.name] for p_ in hw_files]
        hw_in_0_9 = sum(1 for z in hw_zeros if bucket_idx(z) == 0)
        print(f"ZERO_BUCKETS 0-9={buckets[0]} 10-99={buckets[1]} 100-511={buckets[2]} 512-1023={buckets[3]} ge1024={buckets[4]} median={median} middle=({sz[zn//2-1]},{sz[zn//2]})")
        print(f"HW_PLACEMENT hw_zero_counts={hw_zeros} hw_in_bucket0-9={hw_in_0_9}/3 bucket0_total={buckets[0]}")
        check(buckets == EXP_BUCKETS and median == EXP_MEDIAN,
              f"buckets/median {(buckets,median)} == {(EXP_BUCKETS,EXP_MEDIAN)}")
        check(hw_in_0_9 == 3 and buckets[0] == 3, f"hw placement {hw_in_0_9}/3 in bucket0, bucket0 total {buckets[0]} == 3 (all hw, stated)")

        # 5. FUZZ (lane19 basis): Random(0xD20) flips on scratch tail-slice copies of sw116/hw240
        rng = random.Random(FUZZ_SEED)
        srcs = [('mcfg_sw.mbn.116', datas['mcfg_sw.mbn.116']), ('mcfg_hw.mbn.240', datas['mcfg_hw.mbn.240'])]
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            sname, sdata = srcs[ci % 2]
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / sname
            buf = bytearray(sdata[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mruns = zero_runs(md, 0, len(md)); mlong = max((ln for _, ln in mruns), default=0); mz = md.count(b"\x00")
                bad = []
                if len(mruns) > L - TAIL0: bad.append("runs-bound")
                if mlong > L - TAIL0: bad.append("longest-bound")
                if mz > L - TAIL0: bad.append("zero-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src={sname} flip_offsets={offs} runs={len(mruns)} longest={mlong} zero={mz} dt={dt:.4f}s")
                if bad: violations.append(f"{sname} {bad}")
            except Exception as e:
                violations.append(f"{sname} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=sw116-longest-run asserts above")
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
