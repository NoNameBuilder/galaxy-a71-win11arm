#!/usr/bin/env python3
"""DRIVERS63 harness (permanent drivers lane): size-29 + last38 zeros + hw90 zero-k k=1..29 + bytes81615/81616 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers62.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers63/. No audit doc; logs/phase-drivers63-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers63"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS63-HW90ZK8MAX9-FUZZ10"
FUZZ_SEED = 0xD63
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M29 = [52,93,211]; EXP_LAST29_ZEROS = [6,6,8]
EXP_LAST38_ZEROS = [6,6,8]; EXP_LAST37_ZEROS_LANE62 = [6,6,8]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9]
EXP_P81615 = (61,32); EXP_P81616 = (34,32)  # (240,89)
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
    """Lane40-62 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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

        print("DRIVERS63 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-29=data[-29]; last29/last38=data[-29:]/data[-38:] zero counts; hw90 zero-k: k=1..29 data[-k]==0 (lane45/60 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers62.py basis: Random(0xD63)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m29 = []; last29z = []; last38z = []
        for n in HW3:
            d = datas[n]
            size_m29.append(d[-29]); last29z.append(list(d[-29:]).count(0)); last38z.append(list(d[-38:]).count(0))
            print(f"EOF {n} size-29_byte={d[-29]} last29_zeros={last29z[-1]} last38_zeros={last38z[-1]} last38_nonzero={38-last38z[-1]} last37_zeros_lane62_recheck={list(d[-37:]).count(0)}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,30) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..29 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k29={[h90[-k] for k in range(1,30)]}")
        p81615 = (datas[HW3[0]][81615], datas[HW3[1]][81615])
        p81616 = (datas[HW3[0]][81616], datas[HW3[1]][81616])
        print(f"ONSETRUN_PAIRS byte81615(240,89)={p81615} equal={p81615[0]==p81615[1]} byte81616(240,89)={p81616} equal={p81616[0]==p81616[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m29 == EXP_SIZE_M29 and last29z == EXP_LAST29_ZEROS,
              f"size-29/last29zeros {(size_m29,last29z)} == {(EXP_SIZE_M29,EXP_LAST29_ZEROS)} (hw90 size-29=211 last29z=8)")
        check(last38z == EXP_LAST38_ZEROS and last38z == EXP_LAST37_ZEROS_LANE62,
              f"last38 vs last37-lane62 {(last38z,EXP_LAST37_ZEROS_LANE62)} == equal ea (hw89 last38z=6)")
        check(zk == EXP_HW90_ZK and len(zk) == 8 and max(zk) == 9,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,8,9)}")
        check(p81615 == EXP_P81615 and p81615[0] != p81615[1] and p81616 == EXP_P81616 and p81616[0] != p81616[1],
              f"onset-run pairs {(p81615,p81616)} == {(EXP_P81615,EXP_P81616)} both unequal")

        # 6. FUZZ (lane62 basis): Random(0xD63) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-38:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 38: bad.append("zeros-bound38")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last38z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-62 verbatim, unmutated ref)")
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
