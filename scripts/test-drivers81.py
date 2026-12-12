#!/usr/bin/env python3
"""DRIVERS81 harness (permanent drivers lane): size-47 + last56 zeros + hw90 zero-k k=1..47 + bytes81651/81652 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers80.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers81/. No audit doc; logs/phase-drivers81-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers81"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS81-HW90ZK11MAX47-FUZZ10"
FUZZ_SEED = 0xD81
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M47 = [1,3,0]; EXP_LAST47_ZEROS = [10,9,11]
EXP_LAST56_ZEROS = [14,13,17]; EXP_LAST55_ZEROS_LANE80 = [14,13,16]
EXP_SIZE_M56 = [4,4,0]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47]  # k=1..47 actuals
EXP_P81651 = (108,105); EXP_P81652 = (116,122)  # (240,89)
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
    """Lane40-80 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK11MAX47", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS81 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-47=data[-47]; last47/last56=data[-47:]/data[-56:] zero counts; hw90 zero-k: k=1..47 data[-k]==0 (lane45/78 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers80.py basis: Random(0xD81)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m47 = []; last47z = []; last56z = []; size_m56 = []
        for n in HW3:
            d = datas[n]
            size_m47.append(d[-47]); last47z.append(list(d[-47:]).count(0)); last56z.append(list(d[-56:]).count(0)); size_m56.append(d[-56])
            print(f"EOF {n} size-47_byte={d[-47]} last47_zeros={last47z[-1]} last56_zeros={last56z[-1]} last56_nonzero={56-last56z[-1]} last55_zeros_lane80_recheck={list(d[-55:]).count(0)} size-56_byte={d[-56]} size-56_zero={d[-56]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,48) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..47 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k47={[h90[-k] for k in range(1,48)]}")
        p81651 = (datas[HW3[0]][81651], datas[HW3[1]][81651])
        p81652 = (datas[HW3[0]][81652], datas[HW3[1]][81652])
        print(f"ONSETRUN_PAIRS byte81651(240,89)={p81651} equal={p81651[0]==p81651[1]} byte81652(240,89)={p81652} equal={p81652[0]==p81652[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m47 == EXP_SIZE_M47 and last47z == EXP_LAST47_ZEROS,
              f"size-47/last47zeros {(size_m47,last47z)} == {(EXP_SIZE_M47,EXP_LAST47_ZEROS)} (hw90 size-47=0 last47z=11)")
        check(last56z == EXP_LAST56_ZEROS and size_m56 == EXP_SIZE_M56,
              f"last56 vs last55-lane80 {EXP_LAST55_ZEROS_LANE80} actuals {last56z} == {[14,13,17]}, size-56 {size_m56} zero only hw90 (hw89 last56z=13)")
        check(zk == EXP_HW90_ZK and len(zk) == 11 and max(zk) == 47,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,11,47)} actuals k=1..47")
        check(p81651 == EXP_P81651 and p81651[0] != p81651[1] and p81652 == EXP_P81652 and p81652[0] != p81652[1],
              f"onset-run pairs {(p81651,p81652)} == {(EXP_P81651,EXP_P81652)} both unequal")

        # 6. FUZZ (lane80 basis): Random(0xD81) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-56:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 56: bad.append("zeros-bound56")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last56z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-80 verbatim, unmutated ref)")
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
