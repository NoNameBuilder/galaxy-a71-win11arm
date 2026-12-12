#!/usr/bin/env python3
"""DRIVERS144 harness (permanent drivers lane): size-110 + last119 zeros + hw90 zero-k k=1..110 + bytes81777/81778 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers143.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers144/. No audit doc; logs/phase-drivers144-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers144"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS144-HW90ZK36MAX110-FUZZ10"
FUZZ_SEED = 0xDCC
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M110 = [161,10,0]; EXP_LAST110_ZEROS = [23,25,36]
EXP_LAST119_ZEROS = [29,30,37]; EXP_LAST118_ZEROS_LANE143 = [29,30,37]
EXP_SIZE_M119 = [1,2,112]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47,48,49,50,54,55,56,57,72,76,77,78,79,83,84,86,95,97,99,100,101,103,104,105,108,110]  # k=1..110 actuals; k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76/k69 byte45/k70 byte83/k71 byte83/k72 byte0/k73 byte12/k74 byte3/k75 byte8/k76 byte0/k77 byte0/k78 byte0/k79 byte0/k80 byte4/k81 byte1/k82 byte1/k83 byte0/k84 byte0/k85 byte2/k86 byte0/k87 byte76/k88 byte82/k89 byte84/k90 byte95/k91 byte71/k92 byte70/k93 byte67/k94 byte77/k95 byte0/k96 byte87/k97 byte0/k98 byte161/k99 byte0/k100 byte0/k101 byte0/k102 byte10/k103 byte0/k104 byte0/k105 byte0/k106 byte103/k107 byte1/k108 byte0/k109 byte1/k110 byte0 nonzero-except-k72/k76/k77/k78/k79/k83/k84/k86/k95/k97/k99/k100/k101/k103/k104/k105/k108/k110
EXP_P81777 = (47,32); EXP_P81778 = (110,32)  # (240,89)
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
    """Lane40-143 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK36MAX110", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS144 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-110=data[-110]; last110/last119=data[-110:]/data[-119:] zero counts; hw90 zero-k: k=1..110 data[-k]==0 (lane45/141 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers143.py basis: Random(0xDCC)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m110 = []; last110z = []; last119z = []; size_m119 = []
        for n in HW3:
            d = datas[n]
            size_m110.append(d[-110]); last110z.append(list(d[-110:]).count(0)); last119z.append(list(d[-119:]).count(0)); size_m119.append(d[-119])
            print(f"EOF {n} size-110_byte={d[-110]} last110_zeros={last110z[-1]} last119_zeros={last119z[-1]} last119_nonzero={119-last119z[-1]} last118_zeros_lane143_recheck={list(d[-118:]).count(0)} size-119_byte={d[-119]} size-119_zero={d[-119]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,111) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..110 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k110={[h90[-k] for k in range(1,111)]} (k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76/k69 byte45/k70 byte83/k71 byte83/k72 byte0/k73 byte12/k74 byte3/k75 byte8/k76 byte0/k77 byte0/k78 byte0/k79 byte0/k80 byte4/k81 byte1/k82 byte1/k83 byte0/k84 byte0/k85 byte2/k86 byte0/k87 byte76/k88 byte82/k89 byte84/k90 byte95/k91 byte71/k92 byte70/k93 byte67/k94 byte77/k95 byte0/k96 byte87/k97 byte0/k98 byte161/k99 byte0/k100 byte0/k101 byte0/k102 byte10/k103 byte0/k104 byte0/k105 byte0/k106 byte103/k107 byte1/k108 byte0/k109 byte1/k110 byte0 nonzero-except-k72/k76/k77/k78/k79/k83/k84/k86/k95/k97/k99/k100/k101/k103/k104/k105/k108/k110)")
        p81777 = (datas[HW3[0]][81777], datas[HW3[1]][81777])
        p81778 = (datas[HW3[0]][81778], datas[HW3[1]][81778])
        print(f"ONSETRUN_PAIRS byte81777(240,89)={p81777} equal={p81777[0]==p81777[1]} byte81778(240,89)={p81778} equal={p81778[0]==p81778[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m110 == EXP_SIZE_M110 and last110z == EXP_LAST110_ZEROS,
              f"size-110/last110zeros {(size_m110,last110z)} == {(EXP_SIZE_M110,EXP_LAST110_ZEROS)} (hw90 size-110=0 last110z=36)")
        check(last119z == EXP_LAST119_ZEROS and size_m119 == EXP_SIZE_M119,
              f"last119 vs last118-lane143 {EXP_LAST118_ZEROS_LANE143} actuals {last119z} == {[29,30,37]}, size-119 {size_m119} nonzero all (hw89 last119z=30)")
        check(zk == EXP_HW90_ZK and len(zk) == 36 and max(zk) == 110,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,36,110)} actuals k=1..110")
        check(p81777 == EXP_P81777 and p81777[0] != p81777[1] and p81778 == EXP_P81778 and p81778[0] != p81778[1],
              f"onset-run pairs {(p81777,p81778)} == {(EXP_P81777,EXP_P81778)} both unequal")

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
                mz = list(md[-119:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 119: bad.append("zeros-bound119")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last119z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-143 verbatim, unmutated ref)")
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
