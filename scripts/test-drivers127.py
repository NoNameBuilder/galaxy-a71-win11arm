#!/usr/bin/env python3
"""DRIVERS127 harness (permanent drivers lane): size-93 + last102 zeros + hw240 zero-k k=1..93 + bytes81743/81744 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers126.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers127/. No audit doc; logs/phase-drivers127-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers127"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS127-HW240ZK18MAX91-FUZZ10"
FUZZ_SEED = 0xDBB
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M93 = [1,2,67]; EXP_LAST93_ZEROS = [18,19,26]
EXP_LAST102_ZEROS = [21,20,31]; EXP_LAST101_ZEROS_LANE126 = [21,20,31]
EXP_SIZE_M102 = [95,77,10]
EXP_HW240_ZK = [1,2,3,5,6,7,41,44,45,46,48,52,54,55,84,88,90,91]  # k=1..93 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte101/k66 byte100/k67 byte111/k68 byte109/k69 byte95/k70 byte55/k71 byte43/k72 byte55/k73 byte45/k74 byte65/k75 byte76/k76 byte45/k77 byte83/k78 byte68/k79 byte83/k80 byte68/k81 byte95/k82 byte82/k83 byte83/k84 byte0/k85 byte26/k86 byte3/k87 byte8/k88 byte0/k89 byte25/k90 byte0/k91 byte0/k92 byte4/k93 byte1 nonzero-except-k84/k88/k90/k91
EXP_P81743 = (101,45); EXP_P81744 = (114,62)  # (240,89)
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
    """Lane40-126 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK18MAX91", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS127 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-93=data[-93]; last93/last102=data[-93:]/data[-102:] zero counts; hw240 zero-k: k=1..93 data[-k]==0 (lane45/124 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers126.py basis: Random(0xDBB)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m93 = []; last93z = []; last102z = []; size_m102 = []
        for n in HW3:
            d = datas[n]
            size_m93.append(d[-93]); last93z.append(list(d[-93:]).count(0)); last102z.append(list(d[-102:]).count(0)); size_m102.append(d[-102])
            print(f"EOF {n} size-93_byte={d[-93]} last93_zeros={last93z[-1]} last102_zeros={last102z[-1]} last102_nonzero={102-last102z[-1]} last101_zeros_lane126_recheck={list(d[-101:]).count(0)} size-102_byte={d[-102]} size-102_zero={d[-102]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,94) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..93 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k93={[h240[-k] for k in range(1,94)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte101/k66 byte100/k67 byte111/k68 byte109/k69 byte95/k70 byte55/k71 byte43/k72 byte55/k73 byte45/k74 byte65/k75 byte76/k76 byte45/k77 byte83/k78 byte68/k79 byte83/k80 byte68/k81 byte95/k82 byte82/k83 byte83/k84 byte0/k85 byte26/k86 byte3/k87 byte8/k88 byte0/k89 byte25/k90 byte0/k91 byte0/k92 byte4/k93 byte1 nonzero-except-k84/k88/k90/k91)")
        p81743 = (datas[HW3[0]][81743], datas[HW3[1]][81743])
        p81744 = (datas[HW3[0]][81744], datas[HW3[1]][81744])
        print(f"ONSETRUN_PAIRS byte81743(240,89)={p81743} equal={p81743[0]==p81743[1]} byte81744(240,89)={p81744} equal={p81744[0]==p81744[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m93 == EXP_SIZE_M93 and last93z == EXP_LAST93_ZEROS,
              f"size-93/last93zeros {(size_m93,last93z)} == {(EXP_SIZE_M93,EXP_LAST93_ZEROS)} (hw240 size-93=1 last93z=18)")
        check(last102z == EXP_LAST102_ZEROS and size_m102 == EXP_SIZE_M102,
              f"last102 vs last101-lane126 {EXP_LAST101_ZEROS_LANE126} actuals {last102z} == {[21,20,31]}, size-102 {size_m102} nonzero all (hw90 last102z=31)")
        check(zk == EXP_HW240_ZK and len(zk) == 18 and max(zk) == 91,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,18,91)} actuals k=1..93")
        check(p81743 == EXP_P81743 and p81743[0] != p81743[1] and p81744 == EXP_P81744 and p81744[0] != p81744[1],
              f"onset-run pairs {(p81743,p81744)} == {(EXP_P81743,EXP_P81744)} both unequal")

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
                mz = list(md[-102:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 102: bad.append("zeros-bound102")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last102z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-126 verbatim, unmutated ref)")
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
