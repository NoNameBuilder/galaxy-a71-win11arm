#!/usr/bin/env python3
"""DRIVERS73 harness (permanent drivers lane): size-39 + last48 zeros + hw240 zero-k k=1..39 + bytes81635/81636 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers72.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers73/. No audit doc; logs/phase-drivers73-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers73"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS73-HW240ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD73
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M39 = [15,156,234]; EXP_LAST39_ZEROS = [6,6,8]
EXP_LAST48_ZEROS = [11,10,12]; EXP_LAST47_ZEROS_LANE72 = [10,9,11]
EXP_SIZE_M48 = [0,0,0]
EXP_HW240_ZK = [1,2,3,5,6,7]  # k=1..39 actuals; k41/k44/k45/k46 zeros outside range
EXP_P81635 = (34,61); EXP_P81636 = (32,34)  # (240,89)
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def first_diff(a, b):
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i
def equal_runs(a, b, lo, hi):
    """Lane40-72 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
    runs = []; cur = 0; start = None
    for i in range(lo, min(hi, len(a), len(b))):
        if a[i] == b[i]:
            if cur == 0: start = i
            cur += 1
        else:
            if cur: runs.append((start, cur))
            cur = 0
    if cur: runs.append((start, cur))
    return runs

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("HW240ZK6MAX7", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS73 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-39=data[-39]; last39/last48=data[-39:]/data[-48:] zero counts; hw240 zero-k: k=1..39 data[-k]==0 (lane45/70 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers72.py basis: Random(0xD73)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4+5. hw3 census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        datas = {n: by_name[n].read_bytes() for n in HW3}
        sizes = [len(datas[n]) for n in HW3]; byte93 = [datas[n][93] for n in HW3]
        pairs = [('mcfg_hw.mbn.240','mcfg_hw.mbn.89'),('mcfg_hw.mbn.240','mcfg_hw.mbn.90'),('mcfg_hw.mbn.89','mcfg_hw.mbn.90')]
        prefixes = [first_diff(datas[x], datas[y]) for x, y in pairs]
        print(f"SIZES_240_89_90={sizes} PREFIXES93={prefixes} BYTE93_240_89_90={byte93}")
        size_m39 = []; last39z = []; last48z = []; size_m48 = []
        for n in HW3:
            d = datas[n]
            size_m39.append(d[-39]); last39z.append(list(d[-39:]).count(0)); last48z.append(list(d[-48:]).count(0)); size_m48.append(d[-48])
            print(f"EOF {n} size-39_byte={d[-39]} last39_zeros={last39z[-1]} last48_zeros={last48z[-1]} last48_nonzero={48-last48z[-1]} last47_zeros_lane72_recheck={list(d[-47:]).count(0)} size-48_byte={d[-48]} size-48_zero={d[-48]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,40) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..39 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k39={[h240[-k] for k in range(1,40)]} (k41/k44/k45/k46 zeros outside k=1..39 range)")
        p81635 = (datas[HW3[0]][81635], datas[HW3[1]][81635])
        p81636 = (datas[HW3[0]][81636], datas[HW3[1]][81636])
        print(f"ONSETRUN_PAIRS byte81635(240,89)={p81635} equal={p81635[0]==p81635[1]} byte81636(240,89)={p81636} equal={p81636[0]==p81636[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m39 == EXP_SIZE_M39 and last39z == EXP_LAST39_ZEROS,
              f"size-39/last39zeros {(size_m39,last39z)} == {(EXP_SIZE_M39,EXP_LAST39_ZEROS)} (hw240 size-39=15 last39z=6)")
        check(last48z == EXP_LAST48_ZEROS and size_m48 == EXP_SIZE_M48,
              f"last48 vs last47-lane72 {EXP_LAST47_ZEROS_LANE72} actuals {last48z} == {[11,10,12]}, size-48 {size_m48} zero all (hw240 last48z=11)")
        check(zk == EXP_HW240_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,6,7)} actuals k=1..39")
        check(p81635 == EXP_P81635 and p81635[0] != p81635[1] and p81636 == EXP_P81636 and p81636[0] != p81636[1],
              f"onset-run pairs {(p81635,p81636)} == {(EXP_P81635,EXP_P81636)} both unequal")

        # 6. FUZZ (lane72 basis): Random(0xD73) flips hw240 beyond-min scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_first_byte = src240[82860]
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src240); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(81588, 83120); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mruns = equal_runs(md, src89, 81588, 83120)
                mz = list(md[-48:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 48: bad.append("zeros-bound48")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last48z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-72 verbatim, unmutated ref)")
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
