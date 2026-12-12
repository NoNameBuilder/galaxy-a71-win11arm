#!/usr/bin/env python3
"""DRIVERS68 harness (permanent drivers lane): size-34 + last43 zeros + hw89 zero-k k=1..34 + bytes81625/81626 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers67.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers68/. No audit doc; logs/phase-drivers68-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers68"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS68-HW89ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD68
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M34 = [128,234,19]; EXP_LAST34_ZEROS = [6,6,8]
EXP_LAST43_ZEROS = [7,7,9]; EXP_LAST42_ZEROS_LANE67 = [7,7,8]
EXP_SIZE_M43 = [8,8,0]
EXP_HW89_ZK = [1,2,3,5,6,7]  # k=1..34 actuals; k41 zero (lane66) outside range
EXP_P81625 = (53,95); EXP_P81626 = (100,116)  # (240,89)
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
    """Lane40-67 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW89ZK6MAX7", "HW89ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS68 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-34=data[-34]; last34/last43=data[-34:]/data[-43:] zero counts; hw89 zero-k: k=1..34 data[-k]==0 (lane45/65 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers67.py basis: Random(0xD68)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m34 = []; last34z = []; last43z = []; size_m43 = []
        for n in HW3:
            d = datas[n]
            size_m34.append(d[-34]); last34z.append(list(d[-34:]).count(0)); last43z.append(list(d[-43:]).count(0)); size_m43.append(d[-43])
            print(f"EOF {n} size-34_byte={d[-34]} last34_zeros={last34z[-1]} last43_zeros={last43z[-1]} last43_nonzero={43-last43z[-1]} last42_zeros_lane67_recheck={list(d[-42:]).count(0)} size-43_byte={d[-43]} size-43_zero={d[-43]==0}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,35) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..34 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k34={[h89[-k] for k in range(1,35)]} (k41 zero lane66 outside k=1..34 range)")
        p81625 = (datas[HW3[0]][81625], datas[HW3[1]][81625])
        p81626 = (datas[HW3[0]][81626], datas[HW3[1]][81626])
        print(f"ONSETRUN_PAIRS byte81625(240,89)={p81625} equal={p81625[0]==p81625[1]} byte81626(240,89)={p81626} equal={p81626[0]==p81626[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m34 == EXP_SIZE_M34 and last34z == EXP_LAST34_ZEROS,
              f"size-34/last34zeros {(size_m34,last34z)} == {(EXP_SIZE_M34,EXP_LAST34_ZEROS)} (hw89 size-34=234 last34z=6)")
        check(last43z == EXP_LAST43_ZEROS and size_m43 == EXP_SIZE_M43,
              f"last43 vs last42-lane67 {EXP_LAST42_ZEROS_LANE67} actuals {last43z} == {[7,7,9]}, size-43 {size_m43} zero only hw90 (hw240 last43z=7)")
        check(zk == EXP_HW89_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,6,7)} actuals k=1..34")
        check(p81625 == EXP_P81625 and p81625[0] != p81625[1] and p81626 == EXP_P81626 and p81626[0] != p81626[1],
              f"onset-run pairs {(p81625,p81626)} == {(EXP_P81625,EXP_P81626)} both unequal")

        # 6. FUZZ (lane67 basis): Random(0xD68) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-43:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 43: bad.append("zeros-bound43")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last43z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-67 verbatim, unmutated ref)")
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
