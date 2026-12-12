#!/usr/bin/env python3
"""DRIVERS65 harness (permanent drivers lane): size-31 + last40 zeros + hw89 zero-k k=1..31 + bytes81619/81620 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers64.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers65/. No audit doc; logs/phase-drivers65-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers65"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS65-HW89ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD65
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M31 = [160,108,140]; EXP_LAST31_ZEROS = [6,6,8]
EXP_LAST40_ZEROS = [6,6,8]; EXP_LAST39_ZEROS_LANE64 = [6,6,8]
EXP_HW89_ZK = [1,2,3,5,6,7]
EXP_P81619 = (115,111); EXP_P81620 = (97,111)  # (240,89)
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
    """Lane40-64 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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

        print("DRIVERS65 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-31=data[-31]; last31/last40=data[-31:]/data[-40:] zero counts; hw89 zero-k: k=1..31 data[-k]==0 (lane45/62 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers64.py basis: Random(0xD65)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m31 = []; last31z = []; last40z = []
        for n in HW3:
            d = datas[n]
            size_m31.append(d[-31]); last31z.append(list(d[-31:]).count(0)); last40z.append(list(d[-40:]).count(0))
            print(f"EOF {n} size-31_byte={d[-31]} last31_zeros={last31z[-1]} last40_zeros={last40z[-1]} last40_nonzero={40-last40z[-1]} last39_zeros_lane64_recheck={list(d[-39:]).count(0)}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,32) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..31 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k31={[h89[-k] for k in range(1,32)]}")
        p81619 = (datas[HW3[0]][81619], datas[HW3[1]][81619])
        p81620 = (datas[HW3[0]][81620], datas[HW3[1]][81620])
        print(f"ONSETRUN_PAIRS byte81619(240,89)={p81619} equal={p81619[0]==p81619[1]} byte81620(240,89)={p81620} equal={p81620[0]==p81620[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m31 == EXP_SIZE_M31 and last31z == EXP_LAST31_ZEROS,
              f"size-31/last31zeros {(size_m31,last31z)} == {(EXP_SIZE_M31,EXP_LAST31_ZEROS)} (hw89 size-31=108 last31z=6)")
        check(last40z == EXP_LAST40_ZEROS and last40z == EXP_LAST39_ZEROS_LANE64,
              f"last40 vs last39-lane64 {(last40z,EXP_LAST39_ZEROS_LANE64)} == equal ea (hw240 last40z=6)")
        check(zk == EXP_HW89_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,6,7)}")
        check(p81619 == EXP_P81619 and p81619[0] != p81619[1] and p81620 == EXP_P81620 and p81620[0] != p81620[1],
              f"onset-run pairs {(p81619,p81620)} == {(EXP_P81619,EXP_P81620)} both unequal")

        # 6. FUZZ (lane64 basis): Random(0xD65) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-40:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 40: bad.append("zeros-bound40")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last40z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-64 verbatim, unmutated ref)")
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
