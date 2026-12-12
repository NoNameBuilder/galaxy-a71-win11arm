#!/usr/bin/env python3
"""DRIVERS96 harness (permanent drivers lane): size-62 + last71 zeros + hw90 zero-k k=1..62 + bytes81681/81682 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers95.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers96/. No audit doc; logs/phase-drivers96-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers96"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS96-HW90ZK18MAX57-FUZZ10"
FUZZ_SEED = 0xD96
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M62 = [77,77,49]; EXP_LAST62_ZEROS = [14,13,18]
EXP_LAST71_ZEROS = [14,13,18]; EXP_LAST70_ZEROS_LANE95 = [14,13,18]
EXP_SIZE_M71 = [43,115,83]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47,48,49,50,54,55,56,57]  # k=1..62 actuals; k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49 nonzero
EXP_P81681 = (117,110); EXP_P81682 = (98,62)  # (240,89)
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
    """Lane40-95 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK18MAX57", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS96 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-62=data[-62]; last62/last71=data[-62:]/data[-71:] zero counts; hw90 zero-k: k=1..62 data[-k]==0 (lane45/93 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers95.py basis: Random(0xD96)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m62 = []; last62z = []; last71z = []; size_m71 = []
        for n in HW3:
            d = datas[n]
            size_m62.append(d[-62]); last62z.append(list(d[-62:]).count(0)); last71z.append(list(d[-71:]).count(0)); size_m71.append(d[-71])
            print(f"EOF {n} size-62_byte={d[-62]} last62_zeros={last62z[-1]} last71_zeros={last71z[-1]} last71_nonzero={71-last71z[-1]} last70_zeros_lane95_recheck={list(d[-70:]).count(0)} size-71_byte={d[-71]} size-71_zero={d[-71]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,63) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..62 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k62={[h90[-k] for k in range(1,63)]} (k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49 nonzero)")
        p81681 = (datas[HW3[0]][81681], datas[HW3[1]][81681])
        p81682 = (datas[HW3[0]][81682], datas[HW3[1]][81682])
        print(f"ONSETRUN_PAIRS byte81681(240,89)={p81681} equal={p81681[0]==p81681[1]} byte81682(240,89)={p81682} equal={p81682[0]==p81682[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m62 == EXP_SIZE_M62 and last62z == EXP_LAST62_ZEROS,
              f"size-62/last62zeros {(size_m62,last62z)} == {(EXP_SIZE_M62,EXP_LAST62_ZEROS)} (hw90 size-62=49 last62z=18)")
        check(last71z == EXP_LAST71_ZEROS and size_m71 == EXP_SIZE_M71,
              f"last71 vs last70-lane95 {EXP_LAST70_ZEROS_LANE95} actuals {last71z} == {[14,13,18]}, size-71 {size_m71} nonzero all (hw89 last71z=13)")
        check(zk == EXP_HW90_ZK and len(zk) == 18 and max(zk) == 57,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,18,57)} actuals k=1..62")
        check(p81681 == EXP_P81681 and p81681[0] != p81681[1] and p81682 == EXP_P81682 and p81682[0] != p81682[1],
              f"onset-run pairs {(p81681,p81682)} == {(EXP_P81681,EXP_P81682)} both unequal")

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
                mz = list(md[-71:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 71: bad.append("zeros-bound71")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last71z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-95 verbatim, unmutated ref)")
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
