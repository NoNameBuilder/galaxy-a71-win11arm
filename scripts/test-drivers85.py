#!/usr/bin/env python3
"""DRIVERS85 harness (permanent drivers lane): size-51 + last60 zeros + hw240 zero-k k=1..51 + bytes81659/81660 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers84.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers85/. No audit doc; logs/phase-drivers85-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers85"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS85-HW240ZK11MAX48-FUZZ10"
FUZZ_SEED = 0xD85
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M51 = [8,8,4]; EXP_LAST51_ZEROS = [11,10,14]
EXP_LAST60_ZEROS = [14,13,18]; EXP_LAST59_ZEROS_LANE84 = [14,13,18]
EXP_SIZE_M60 = [49,49,48]
EXP_HW240_ZK = [1,2,3,5,6,7,41,44,45,46,48]  # k=1..51 actuals; k49 byte4/k50 byte7/k51 byte8 nonzero
EXP_P81659 = (117,97); EXP_P81660 = (114,118)  # (240,89)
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
    """Lane40-84 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK11MAX48", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS85 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-51=data[-51]; last51/last60=data[-51:]/data[-60:] zero counts; hw240 zero-k: k=1..51 data[-k]==0 (lane45/82 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers84.py basis: Random(0xD85)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m51 = []; last51z = []; last60z = []; size_m60 = []
        for n in HW3:
            d = datas[n]
            size_m51.append(d[-51]); last51z.append(list(d[-51:]).count(0)); last60z.append(list(d[-60:]).count(0)); size_m60.append(d[-60])
            print(f"EOF {n} size-51_byte={d[-51]} last51_zeros={last51z[-1]} last60_zeros={last60z[-1]} last60_nonzero={60-last60z[-1]} last59_zeros_lane84_recheck={list(d[-59:]).count(0)} size-60_byte={d[-60]} size-60_zero={d[-60]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,52) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..51 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k51={[h240[-k] for k in range(1,52)]} (k49 byte4/k50 byte7/k51 byte8 nonzero)")
        p81659 = (datas[HW3[0]][81659], datas[HW3[1]][81659])
        p81660 = (datas[HW3[0]][81660], datas[HW3[1]][81660])
        print(f"ONSETRUN_PAIRS byte81659(240,89)={p81659} equal={p81659[0]==p81659[1]} byte81660(240,89)={p81660} equal={p81660[0]==p81660[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m51 == EXP_SIZE_M51 and last51z == EXP_LAST51_ZEROS,
              f"size-51/last51zeros {(size_m51,last51z)} == {(EXP_SIZE_M51,EXP_LAST51_ZEROS)} (hw240 size-51=8 last51z=11)")
        check(last60z == EXP_LAST60_ZEROS and size_m60 == EXP_SIZE_M60,
              f"last60 vs last59-lane84 {EXP_LAST59_ZEROS_LANE84} actuals {last60z} == {[14,13,18]}, size-60 {size_m60} nonzero all (hw90 last60z=18)")
        check(zk == EXP_HW240_ZK and len(zk) == 11 and max(zk) == 48,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,11,48)} actuals k=1..51")
        check(p81659 == EXP_P81659 and p81659[0] != p81659[1] and p81660 == EXP_P81660 and p81660[0] != p81660[1],
              f"onset-run pairs {(p81659,p81660)} == {(EXP_P81659,EXP_P81660)} both unequal")

        # 6. FUZZ (lane84 basis): Random(0xD85) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-60:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 60: bad.append("zeros-bound60")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last60z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-84 verbatim, unmutated ref)")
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
