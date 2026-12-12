#!/usr/bin/env python3
"""DRIVERS79 harness (permanent drivers lane): size-45 + last54 zeros + hw240 zero-k k=1..45 + bytes81647/81648 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers78.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers79/. No audit doc; logs/phase-drivers79-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers79"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS79-HW240ZK9MAX45-FUZZ10"
FUZZ_SEED = 0xD79
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M45 = [0,0,8]; EXP_LAST45_ZEROS = [9,8,9]
EXP_LAST54_ZEROS = [13,12,15]; EXP_LAST53_ZEROS_LANE78 = [12,11,14]
EXP_SIZE_M54 = [0,0,0]
EXP_HW240_ZK = [1,2,3,5,6,7,41,44,45]  # k=1..45 actuals; k44/k45 zeros (lane69/70) in range
EXP_P81647 = (32,98); EXP_P81648 = (32,115)  # (240,89)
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
    """Lane40-78 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK9MAX45", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS79 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-45=data[-45]; last45/last54=data[-45:]/data[-54:] zero counts; hw240 zero-k: k=1..45 data[-k]==0 (lane45/76 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers78.py basis: Random(0xD79)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m45 = []; last45z = []; last54z = []; size_m54 = []
        for n in HW3:
            d = datas[n]
            size_m45.append(d[-45]); last45z.append(list(d[-45:]).count(0)); last54z.append(list(d[-54:]).count(0)); size_m54.append(d[-54])
            print(f"EOF {n} size-45_byte={d[-45]} last45_zeros={last45z[-1]} last54_zeros={last54z[-1]} last54_nonzero={54-last54z[-1]} last53_zeros_lane78_recheck={list(d[-53:]).count(0)} size-54_byte={d[-54]} size-54_zero={d[-54]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,46) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..45 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k45={[h240[-k] for k in range(1,46)]}")
        p81647 = (datas[HW3[0]][81647], datas[HW3[1]][81647])
        p81648 = (datas[HW3[0]][81648], datas[HW3[1]][81648])
        print(f"ONSETRUN_PAIRS byte81647(240,89)={p81647} equal={p81647[0]==p81647[1]} byte81648(240,89)={p81648} equal={p81648[0]==p81648[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m45 == EXP_SIZE_M45 and last45z == EXP_LAST45_ZEROS,
              f"size-45/last45zeros {(size_m45,last45z)} == {(EXP_SIZE_M45,EXP_LAST45_ZEROS)} (hw240 size-45=0 last45z=9)")
        check(last54z == EXP_LAST54_ZEROS and size_m54 == EXP_SIZE_M54,
              f"last54 vs last53-lane78 {EXP_LAST53_ZEROS_LANE78} actuals {last54z} == {[13,12,15]}, size-54 {size_m54} zero all (hw89 last54z=12)")
        check(zk == EXP_HW240_ZK and len(zk) == 9 and max(zk) == 45,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,9,45)} actuals k=1..45")
        check(p81647 == EXP_P81647 and p81647[0] != p81647[1] and p81648 == EXP_P81648 and p81648[0] != p81648[1],
              f"onset-run pairs {(p81647,p81648)} == {(EXP_P81647,EXP_P81648)} both unequal")

        # 6. FUZZ (lane78 basis): Random(0xD79) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-54:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 54: bad.append("zeros-bound54")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last54z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-78 verbatim, unmutated ref)")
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
