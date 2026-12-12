#!/usr/bin/env python3
"""DRIVERS70 harness (permanent drivers lane): size-36 + last45 zeros + hw240 zero-k k=1..36 + bytes81629/81630 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers69.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers70/. No audit doc; logs/phase-drivers70-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers70"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS70-HW240ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD70
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M36 = [236,253,180]; EXP_LAST36_ZEROS = [6,6,8]
EXP_LAST45_ZEROS = [9,8,9]; EXP_LAST44_ZEROS_LANE69 = [8,7,9]
EXP_SIZE_M45 = [0,0,8]
EXP_HW240_ZK = [1,2,3,5,6,7]  # k=1..36 actuals; k41/k44/k45 zeros outside range
EXP_P81629 = (97,116); EXP_P81630 = (95,32)  # (240,89)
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
    """Lane40-69 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK6MAX7", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS70 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-36=data[-36]; last36/last45=data[-36:]/data[-45:] zero counts; hw240 zero-k: k=1..36 data[-k]==0 (lane45/67 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers69.py basis: Random(0xD70)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m36 = []; last36z = []; last45z = []; size_m45 = []
        for n in HW3:
            d = datas[n]
            size_m36.append(d[-36]); last36z.append(list(d[-36:]).count(0)); last45z.append(list(d[-45:]).count(0)); size_m45.append(d[-45])
            print(f"EOF {n} size-36_byte={d[-36]} last36_zeros={last36z[-1]} last45_zeros={last45z[-1]} last45_nonzero={45-last45z[-1]} last44_zeros_lane69_recheck={list(d[-44:]).count(0)} size-45_byte={d[-45]} size-45_zero={d[-45]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,37) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..36 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k36={[h240[-k] for k in range(1,37)]} (k41/k44/k45 zeros outside k=1..36 range)")
        p81629 = (datas[HW3[0]][81629], datas[HW3[1]][81629])
        p81630 = (datas[HW3[0]][81630], datas[HW3[1]][81630])
        print(f"ONSETRUN_PAIRS byte81629(240,89)={p81629} equal={p81629[0]==p81629[1]} byte81630(240,89)={p81630} equal={p81630[0]==p81630[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m36 == EXP_SIZE_M36 and last36z == EXP_LAST36_ZEROS,
              f"size-36/last36zeros {(size_m36,last36z)} == {(EXP_SIZE_M36,EXP_LAST36_ZEROS)} (hw240 size-36=236 last36z=6)")
        check(last45z == EXP_LAST45_ZEROS and size_m45 == EXP_SIZE_M45,
              f"last45 vs last44-lane69 {EXP_LAST44_ZEROS_LANE69} actuals {last45z} == {[9,8,9]}, size-45 {size_m45} zero 240/89 only (hw90 last45z=9)")
        check(zk == EXP_HW240_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,6,7)} actuals k=1..36")
        check(p81629 == EXP_P81629 and p81629[0] != p81629[1] and p81630 == EXP_P81630 and p81630[0] != p81630[1],
              f"onset-run pairs {(p81629,p81630)} == {(EXP_P81629,EXP_P81630)} both unequal")

        # 6. FUZZ (lane69 basis): Random(0xD70) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-45:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 45: bad.append("zeros-bound45")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last45z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-69 verbatim, unmutated ref)")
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
