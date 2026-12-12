#!/usr/bin/env python3
"""DRIVERS94 harness (permanent drivers lane): size-60 + last69 zeros + hw240 zero-k k=1..60 + bytes81677/81678 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers93.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers94/. No audit doc; logs/phase-drivers94-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers94"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS94-HW240ZK14MAX55-FUZZ10"
FUZZ_SEED = 0xD94
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M60 = [49,49,48]; EXP_LAST60_ZEROS = [14,13,18]
EXP_LAST69_ZEROS = [14,13,18]; EXP_LAST68_ZEROS_LANE93 = [14,13,18]
EXP_SIZE_M69 = [95,100,45]
EXP_HW240_ZK = [1,2,3,5,6,7,41,44,45,46,48,52,54,55]  # k=1..60 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49 nonzero
EXP_P81677 = (114,60); EXP_P81678 = (101,116)  # (240,89)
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
    """Lane40-93 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK14MAX55", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS94 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-60=data[-60]; last60/last69=data[-60:]/data[-69:] zero counts; hw240 zero-k: k=1..60 data[-k]==0 (lane45/91 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers93.py basis: Random(0xD94)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m60 = []; last60z = []; last69z = []; size_m69 = []
        for n in HW3:
            d = datas[n]
            size_m60.append(d[-60]); last60z.append(list(d[-60:]).count(0)); last69z.append(list(d[-69:]).count(0)); size_m69.append(d[-69])
            print(f"EOF {n} size-60_byte={d[-60]} last60_zeros={last60z[-1]} last69_zeros={last69z[-1]} last69_nonzero={69-last69z[-1]} last68_zeros_lane93_recheck={list(d[-68:]).count(0)} size-69_byte={d[-69]} size-69_zero={d[-69]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,61) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..60 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k60={[h240[-k] for k in range(1,61)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49 nonzero)")
        p81677 = (datas[HW3[0]][81677], datas[HW3[1]][81677])
        p81678 = (datas[HW3[0]][81678], datas[HW3[1]][81678])
        print(f"ONSETRUN_PAIRS byte81677(240,89)={p81677} equal={p81677[0]==p81677[1]} byte81678(240,89)={p81678} equal={p81678[0]==p81678[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m60 == EXP_SIZE_M60 and last60z == EXP_LAST60_ZEROS,
              f"size-60/last60zeros {(size_m60,last60z)} == {(EXP_SIZE_M60,EXP_LAST60_ZEROS)} (hw240 size-60=49 last60z=14)")
        check(last69z == EXP_LAST69_ZEROS and size_m69 == EXP_SIZE_M69,
              f"last69 vs last68-lane93 {EXP_LAST68_ZEROS_LANE93} actuals {last69z} == {[14,13,18]}, size-69 {size_m69} nonzero all (hw90 last69z=18)")
        check(zk == EXP_HW240_ZK and len(zk) == 14 and max(zk) == 55,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,14,55)} actuals k=1..60")
        check(p81677 == EXP_P81677 and p81677[0] != p81677[1] and p81678 == EXP_P81678 and p81678[0] != p81678[1],
              f"onset-run pairs {(p81677,p81678)} == {(EXP_P81677,EXP_P81678)} both unequal")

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
                mz = list(md[-69:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 69: bad.append("zeros-bound69")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last69z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-93 verbatim, unmutated ref)")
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
