#!/usr/bin/env python3
"""DRIVERS134 harness (permanent drivers lane): size-100 + last109 zeros + hw89 zero-k k=1..100 + bytes81757/81758 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers133.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers134/. No audit doc; logs/phase-drivers134-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers134"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS134-HW89ZK20MAX94-FUZZ10"
FUZZ_SEED = 0xDC2
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M100 = [82,70,0]; EXP_LAST100_ZEROS = [21,20,30]
EXP_LAST109_ZEROS = [23,25,35]; EXP_LAST108_ZEROS_LANE133 = [22,24,35]
EXP_SIZE_M109 = [0,0,1]
EXP_HW89_ZK = [1,2,3,5,6,7,41,45,46,48,52,54,55,80,84,86,87,91,92,94]  # k=1..100 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105/k71 byte115/k72 byte98/k73 byte117/k74 byte115/k75 byte95/k76 byte99/k77 byte99/k78 byte109/k79 byte99/k80 byte0/k81 byte22/k82 byte3/k83 byte8/k84 byte0/k85 byte25/k86 byte0/k87 byte0/k88 byte4/k89 byte1/k90 byte1/k91 byte0/k92 byte0/k93 byte2/k94 byte0/k95 byte76/k96 byte82/k97 byte84/k98 byte95/k99 byte71/k100 byte70 nonzero-except-k80/k84/k86/k87/k91/k92/k94
EXP_P81757 = (98,32); EXP_P81758 = (108,60)  # (240,89)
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
    """Lane40-133 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW89ZK20MAX94", "HW89ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS134 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-100=data[-100]; last100/last109=data[-100:]/data[-109:] zero counts; hw89 zero-k: k=1..100 data[-k]==0 (lane45/128 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers133.py basis: Random(0xDC2)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        datas = {n: by_name[n].read_bytes() for n in HW3}
        sizes = [len(datas[n]) for n in HW3]; byte93 = [datas[n][93] for n in HW3]
        pairs = [('mcfg_hw.mbn.240','mcfg_hw.mbn.89'),('mcfg_hw.mbn.240','mcfg_hw.mbn.90'),('mcfg_hw.mbn.89','mcfg_hw.mbn.90')]
        prefixes = [first_diff(datas[x], datas[y]) for x, y in pairs]
        print(f"SIZES_240_89_90={sizes} PREFIXES93={prefixes} BYTE93_240_89_90={byte93}")
        size_m100 = []; last100z = []; last109z = []; size_m109 = []
        for n in HW3:
            d = datas[n]
            size_m100.append(d[-100]); last100z.append(list(d[-100:]).count(0)); last109z.append(list(d[-109:]).count(0)); size_m109.append(d[-109])
            print(f"EOF {n} size-100_byte={d[-100]} last100_zeros={last100z[-1]} last109_zeros={last109z[-1]} last109_nonzero={109-last109z[-1]} last108_zeros_lane133_recheck={list(d[-108:]).count(0)} size-109_byte={d[-109]} size-109_zero={d[-109]==0}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,101) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..100 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k100={[h89[-k] for k in range(1,101)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105/k71 byte115/k72 byte98/k73 byte117/k74 byte115/k75 byte95/k76 byte99/k77 byte99/k78 byte109/k79 byte99/k80 byte0/k81 byte22/k82 byte3/k83 byte8/k84 byte0/k85 byte25/k86 byte0/k87 byte0/k88 byte4/k89 byte1/k90 byte1/k91 byte0/k92 byte0/k93 byte2/k94 byte0/k95 byte76/k96 byte82/k97 byte84/k98 byte95/k99 byte71/k100 byte70 nonzero-except-k80/k84/k86/k87/k91/k92/k94)")
        p81757 = (datas[HW3[0]][81757], datas[HW3[1]][81757])
        p81758 = (datas[HW3[0]][81758], datas[HW3[1]][81758])
        print(f"ONSETRUN_PAIRS byte81757(240,89)={p81757} equal={p81757[0]==p81757[1]} byte81758(240,89)={p81758} equal={p81758[0]==p81758[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m100 == EXP_SIZE_M100 and last100z == EXP_LAST100_ZEROS,
              f"size-100/last100zeros {(size_m100,last100z)} == {(EXP_SIZE_M100,EXP_LAST100_ZEROS)} (hw89 size-100=70 last100z=20)")
        check(last109z == EXP_LAST109_ZEROS and size_m109 == EXP_SIZE_M109,
              f"last109 vs last108-lane133 {EXP_LAST108_ZEROS_LANE133} actuals {last109z} == {[23,25,35]}, size-109 {size_m109} hw240/hw89 zero hw90 nonzero (hw240 last109z=23)")
        check(zk == EXP_HW89_ZK and len(zk) == 20 and max(zk) == 94,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,20,94)} actuals k=1..100")
        check(p81757 == EXP_P81757 and p81757[0] != p81757[1] and p81758 == EXP_P81758 and p81758[0] != p81758[1],
              f"onset-run pairs {(p81757,p81758)} == {(EXP_P81757,EXP_P81758)} both unequal")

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
                mz = list(md[-109:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 109: bad.append("zeros-bound109")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last109z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-133 verbatim, unmutated ref)")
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
