#!/usr/bin/env python3
"""DRIVERS84 harness (permanent drivers lane): size-50 + last59 zeros + hw90 zero-k k=1..50 + bytes81657/81658 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers83.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers84/. No audit doc; logs/phase-drivers84-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers84"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS84-HW90ZK14MAX50-FUZZ10"
FUZZ_SEED = 0xD84
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M50 = [7,7,0]; EXP_LAST50_ZEROS = [11,10,14]
EXP_LAST59_ZEROS = [14,13,18]; EXP_LAST58_ZEROS_LANE83 = [14,13,18]
EXP_SIZE_M59 = [53,53,5]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47,48,49,50]  # k=1..50 actuals
EXP_P81657 = (97,101); EXP_P81658 = (116,104)  # (240,89)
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
    """Lane40-83 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK14MAX50", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS84 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-50=data[-50]; last50/last59=data[-50:]/data[-59:] zero counts; hw90 zero-k: k=1..50 data[-k]==0 (lane45/81 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers83.py basis: Random(0xD84)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m50 = []; last50z = []; last59z = []; size_m59 = []
        for n in HW3:
            d = datas[n]
            size_m50.append(d[-50]); last50z.append(list(d[-50:]).count(0)); last59z.append(list(d[-59:]).count(0)); size_m59.append(d[-59])
            print(f"EOF {n} size-50_byte={d[-50]} last50_zeros={last50z[-1]} last59_zeros={last59z[-1]} last59_nonzero={59-last59z[-1]} last58_zeros_lane83_recheck={list(d[-58:]).count(0)} size-59_byte={d[-59]} size-59_zero={d[-59]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,51) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..50 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k50={[h90[-k] for k in range(1,51)]}")
        p81657 = (datas[HW3[0]][81657], datas[HW3[1]][81657])
        p81658 = (datas[HW3[0]][81658], datas[HW3[1]][81658])
        print(f"ONSETRUN_PAIRS byte81657(240,89)={p81657} equal={p81657[0]==p81657[1]} byte81658(240,89)={p81658} equal={p81658[0]==p81658[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m50 == EXP_SIZE_M50 and last50z == EXP_LAST50_ZEROS,
              f"size-50/last50zeros {(size_m50,last50z)} == {(EXP_SIZE_M50,EXP_LAST50_ZEROS)} (hw90 size-50=0 last50z=14)")
        check(last59z == EXP_LAST59_ZEROS and size_m59 == EXP_SIZE_M59,
              f"last59 vs last58-lane83 {EXP_LAST58_ZEROS_LANE83} actuals {last59z} == {[14,13,18]}, size-59 {size_m59} nonzero all (hw89 last59z=13)")
        check(zk == EXP_HW90_ZK and len(zk) == 14 and max(zk) == 50,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,14,50)} actuals k=1..50")
        check(p81657 == EXP_P81657 and p81657[0] != p81657[1] and p81658 == EXP_P81658 and p81658[0] != p81658[1],
              f"onset-run pairs {(p81657,p81658)} == {(EXP_P81657,EXP_P81658)} both unequal")

        # 6. FUZZ (lane83 basis): Random(0xD84) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-59:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 59: bad.append("zeros-bound59")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last59z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-83 verbatim, unmutated ref)")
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
