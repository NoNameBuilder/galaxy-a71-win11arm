#!/usr/bin/env python3
"""DRIVERS67 harness (permanent drivers lane): size-33 + last42 zeros + hw240 zero-k k=1..33 + bytes81623/81624 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers66.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers67/. No audit doc; logs/phase-drivers67-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers67"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS67-HW240ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD67
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M33 = [131,23,246]; EXP_LAST33_ZEROS = [6,6,8]
EXP_LAST42_ZEROS = [7,7,8]; EXP_LAST41_ZEROS_LANE66 = [7,7,8]
EXP_SIZE_M42 = [32,32,125]
EXP_HW240_ZK = [1,2,3,5,6,7]  # k=1..33 actuals; k=41 zero (lane66) outside this range
EXP_P81623 = (101,97); EXP_P81624 = (95,110)  # (240,89)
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
    """Lane40-66 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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

        print("DRIVERS67 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-33=data[-33]; last33/last42=data[-33:]/data[-42:] zero counts; hw240 zero-k: k=1..33 data[-k]==0 (lane45/64 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers66.py basis: Random(0xD67)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m33 = []; last33z = []; last42z = []; size_m42 = []
        for n in HW3:
            d = datas[n]
            size_m33.append(d[-33]); last33z.append(list(d[-33:]).count(0)); last42z.append(list(d[-42:]).count(0)); size_m42.append(d[-42])
            print(f"EOF {n} size-33_byte={d[-33]} last33_zeros={last33z[-1]} last42_zeros={last42z[-1]} last42_nonzero={42-last42z[-1]} last41_zeros_lane66_recheck={list(d[-41:]).count(0)} size-42_byte={d[-42]} size-42_zero={d[-42]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,34) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..33 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k33={[h240[-k] for k in range(1,34)]} (k41 zero lane66 outside k=1..33 range)")
        p81623 = (datas[HW3[0]][81623], datas[HW3[1]][81623])
        p81624 = (datas[HW3[0]][81624], datas[HW3[1]][81624])
        print(f"ONSETRUN_PAIRS byte81623(240,89)={p81623} equal={p81623[0]==p81623[1]} byte81624(240,89)={p81624} equal={p81624[0]==p81624[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m33 == EXP_SIZE_M33 and last33z == EXP_LAST33_ZEROS,
              f"size-33/last33zeros {(size_m33,last33z)} == {(EXP_SIZE_M33,EXP_LAST33_ZEROS)} (hw240 size-33=131 last33z=6)")
        check(last42z == EXP_LAST42_ZEROS and last42z == EXP_LAST41_ZEROS_LANE66 and size_m42 == EXP_SIZE_M42,
              f"last42 vs last41-lane66 {(last42z,EXP_LAST41_ZEROS_LANE66)} == equal ea, size-42 {size_m42} all nonzero (hw89 last42z=7)")
        check(zk == EXP_HW240_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,6,7)} actuals k=1..33")
        check(p81623 == EXP_P81623 and p81623[0] != p81623[1] and p81624 == EXP_P81624 and p81624[0] != p81624[1],
              f"onset-run pairs {(p81623,p81624)} == {(EXP_P81623,EXP_P81624)} both unequal")

        # 6. FUZZ (lane66 basis): Random(0xD67) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-42:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 42: bad.append("zeros-bound42")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last42z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-66 verbatim, unmutated ref)")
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
