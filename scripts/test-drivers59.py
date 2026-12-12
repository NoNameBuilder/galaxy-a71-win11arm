#!/usr/bin/env python3
"""DRIVERS59 harness (permanent drivers lane): size-25 + last34 zeros + hw89 zero-k k=1..25 + bytes81607/81608 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers58.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers59/. No audit doc; logs/phase-drivers59-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers59"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS59-HW89ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD59
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M25 = [157,32,210]; EXP_LAST25_ZEROS = [6,6,8]
EXP_LAST34_ZEROS = [6,6,8]; EXP_LAST33_ZEROS_LANE58 = [6,6,8]
EXP_HW89_ZK = [1,2,3,5,6,7]
EXP_P81607 = (105,62); EXP_P81608 = (115,10)  # (240,89)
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
    """Lane40-58 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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

        print("DRIVERS59 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-25=data[-25]; last25/last34=data[-25:]/data[-34:] zero counts; hw89 zero-k: k=1..25 data[-k]==0 (lane45/56 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers58.py basis: Random(0xD59)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m25 = []; last25z = []; last34z = []
        for n in HW3:
            d = datas[n]
            size_m25.append(d[-25]); last25z.append(list(d[-25:]).count(0)); last34z.append(list(d[-34:]).count(0))
            print(f"EOF {n} size-25_byte={d[-25]} last25_zeros={last25z[-1]} last34_zeros={last34z[-1]} last34_nonzero={34-last34z[-1]} last33_zeros_lane58_recheck={list(d[-33:]).count(0)}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,26) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..25 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k25={[h89[-k] for k in range(1,26)]}")
        p81607 = (datas[HW3[0]][81607], datas[HW3[1]][81607])
        p81608 = (datas[HW3[0]][81608], datas[HW3[1]][81608])
        print(f"ONSETRUN_PAIRS byte81607(240,89)={p81607} equal={p81607[0]==p81607[1]} byte81608(240,89)={p81608} equal={p81608[0]==p81608[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m25 == EXP_SIZE_M25 and last25z == EXP_LAST25_ZEROS,
              f"size-25/last25zeros {(size_m25,last25z)} == {(EXP_SIZE_M25,EXP_LAST25_ZEROS)} (hw89 size-25=32 last25z=6)")
        check(last34z == EXP_LAST34_ZEROS and last34z == EXP_LAST33_ZEROS_LANE58,
              f"last34 vs last33-lane58 {(last34z,EXP_LAST33_ZEROS_LANE58)} == equal ea (hw240 last34z=6)")
        check(zk == EXP_HW89_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,6,7)}")
        check(p81607 == EXP_P81607 and p81607[0] != p81607[1] and p81608 == EXP_P81608 and p81608[0] != p81608[1],
              f"onset-run pairs {(p81607,p81608)} == {(EXP_P81607,EXP_P81608)} both unequal")

        # 6. FUZZ (lane58 basis): Random(0xD59) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-34:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 34: bad.append("zeros-bound34")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last34z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-58 verbatim, unmutated ref)")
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
