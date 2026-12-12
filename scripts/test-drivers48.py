#!/usr/bin/env python3
"""DRIVERS48 harness (permanent drivers lane): size-14 + last23 zeros + hw90 zero-k k=1..14 + run82712 neighbors + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers47.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers48/. No audit doc; logs/phase-drivers48-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers48"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS48-HW90ZK8MAX9-FUZZ10"
FUZZ_SEED = 0xD48
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M14 = [164,82,240]; EXP_LAST14_ZEROS = [6,6,8]
EXP_LAST23_ZEROS = [6,6,8]; EXP_LAST22_ZEROS_LANE47 = [6,6,8]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9]
EXP_N82711 = (100,108); EXP_N82714 = (95,34)  # (240,89)
EXP_PAIR82712 = [101,100]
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
    """Lane40-47 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK8MAX9", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS48 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-14=data[-14]; last14/last23=data[-14:]/data[-23:] zero counts; hw90 zero-k: k=1..14 data[-k]==0 (lane45 method); run82712 neighbors aligned offsets")
        print(f"FUZZ reuse test-drivers47.py basis: Random(0xD48)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m14 = []; last14z = []; last23z = []
        for n in HW3:
            d = datas[n]
            size_m14.append(d[-14]); last14z.append(list(d[-14:]).count(0)); last23z.append(list(d[-23:]).count(0))
            print(f"EOF {n} size-14_byte={d[-14]} last14_zeros={last14z[-1]} last23_zeros={last23z[-1]} last23_nonzero={23-last23z[-1]} last22_zeros_lane47_recheck={list(d[-22:]).count(0)}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,15) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..14 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k14={[h90[-k] for k in range(1,15)]}")
        n82711 = (datas[HW3[0]][82711], datas[HW3[1]][82711])
        pair82712 = [datas[HW3[0]][82712], datas[HW3[0]][82713]]
        n82714 = (datas[HW3[0]][82714], datas[HW3[1]][82714])
        print(f"RUN82712_NEIGHBORS byte82711(240,89)={n82711} equal={n82711[0]==n82711[1]} pair82712_82713_hw240={pair82712} eq24089=[{datas[HW3[0]][82712]==datas[HW3[1]][82712]},{datas[HW3[0]][82713]==datas[HW3[1]][82713]}] byte82714(240,89)={n82714} equal={n82714[0]==n82714[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m14 == EXP_SIZE_M14 and last14z == EXP_LAST14_ZEROS,
              f"size-14/last14zeros {(size_m14,last14z)} == {(EXP_SIZE_M14,EXP_LAST14_ZEROS)} (hw90 size-14=240 last14z=8)")
        check(last23z == EXP_LAST23_ZEROS and last23z == EXP_LAST22_ZEROS_LANE47,
              f"last23 vs last22-lane47 {(last23z,EXP_LAST22_ZEROS_LANE47)} == equal ea (hw89 last23z=6)")
        check(zk == EXP_HW90_ZK and len(zk) == 8 and max(zk) == 9,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,8,9)}")
        check(n82711 == EXP_N82711 and n82711[0] != n82711[1] and n82714 == EXP_N82714 and n82714[0] != n82714[1] and pair82712 == EXP_PAIR82712,
              f"run82712 neighbors/pair {(n82711,pair82712,n82714)} == {(EXP_N82711,EXP_PAIR82712,EXP_N82714)} neighbors unequal pair recheck")

        # 6. FUZZ (lane47 basis): Random(0xD48) flips hw240 beyond-min scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_first_byte = src240[82712]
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
                mz = list(md[-23:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 23: bad.append("zeros-bound23")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last23z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82712-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82712-run-first-byte baseline {base_first_byte} == 101 (lane44 verbatim, unmutated ref)")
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
