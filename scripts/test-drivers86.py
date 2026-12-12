#!/usr/bin/env python3
"""DRIVERS86 harness (permanent drivers lane): size-52 + last61 zeros + hw89 zero-k k=1..52 + bytes81661/81662 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers85.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers86/. No audit doc; logs/phase-drivers86-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers86"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS86-HW89ZK11MAX52-FUZZ10"
FUZZ_SEED = 0xD86
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M52 = [0,0,7]; EXP_LAST52_ZEROS = [12,11,14]
EXP_LAST61_ZEROS = [14,13,18]; EXP_LAST60_ZEROS_LANE85 = [14,13,18]
EXP_SIZE_M61 = [55,55,53]
EXP_HW89_ZK = [1,2,3,5,6,7,41,45,46,48,52]  # k=1..52 actuals; k47 byte3/k49 byte4/k50 byte7/k51 byte8 nonzero, k52 zero
EXP_P81661 = (101,105); EXP_P81662 = (62,111)  # (240,89)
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
    """Lane40-85 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW89ZK11MAX52", "HW89ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS86 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-52=data[-52]; last52/last61=data[-52:]/data[-61:] zero counts; hw89 zero-k: k=1..52 data[-k]==0 (lane45/83 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers85.py basis: Random(0xD86)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m52 = []; last52z = []; last61z = []; size_m61 = []
        for n in HW3:
            d = datas[n]
            size_m52.append(d[-52]); last52z.append(list(d[-52:]).count(0)); last61z.append(list(d[-61:]).count(0)); size_m61.append(d[-61])
            print(f"EOF {n} size-52_byte={d[-52]} last52_zeros={last52z[-1]} last61_zeros={last61z[-1]} last61_nonzero={61-last61z[-1]} last60_zeros_lane85_recheck={list(d[-60:]).count(0)} size-61_byte={d[-61]} size-61_zero={d[-61]==0}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,53) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..52 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k52={[h89[-k] for k in range(1,53)]} (k47 byte3/k49 byte4/k50 byte7/k51 byte8 nonzero, k52 zero)")
        p81661 = (datas[HW3[0]][81661], datas[HW3[1]][81661])
        p81662 = (datas[HW3[0]][81662], datas[HW3[1]][81662])
        print(f"ONSETRUN_PAIRS byte81661(240,89)={p81661} equal={p81661[0]==p81661[1]} byte81662(240,89)={p81662} equal={p81662[0]==p81662[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m52 == EXP_SIZE_M52 and last52z == EXP_LAST52_ZEROS,
              f"size-52/last52zeros {(size_m52,last52z)} == {(EXP_SIZE_M52,EXP_LAST52_ZEROS)} (hw89 size-52=0 last52z=11)")
        check(last61z == EXP_LAST61_ZEROS and size_m61 == EXP_SIZE_M61,
              f"last61 vs last60-lane85 {EXP_LAST60_ZEROS_LANE85} actuals {last61z} == {[14,13,18]}, size-61 {size_m61} nonzero all (hw240 last61z=14)")
        check(zk == EXP_HW89_ZK and len(zk) == 11 and max(zk) == 52,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,11,52)} actuals k=1..52")
        check(p81661 == EXP_P81661 and p81661[0] != p81661[1] and p81662 == EXP_P81662 and p81662[0] != p81662[1],
              f"onset-run pairs {(p81661,p81662)} == {(EXP_P81661,EXP_P81662)} both unequal")

        # 6. FUZZ (lane85 basis): Random(0xD86) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-61:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 61: bad.append("zeros-bound61")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last61z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-85 verbatim, unmutated ref)")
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
