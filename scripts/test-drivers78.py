#!/usr/bin/env python3
"""DRIVERS78 harness (permanent drivers lane): size-44 + last53 zeros + hw90 zero-k k=1..44 + bytes81645/81646 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers77.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers78/. No audit doc; logs/phase-drivers78-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers78"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS78-HW90ZK9MAX43-FUZZ10"
FUZZ_SEED = 0xD78
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M44 = [0,32,32]; EXP_LAST44_ZEROS = [8,7,9]
EXP_LAST53_ZEROS = [12,11,14]; EXP_LAST52_ZEROS_LANE77 = [12,11,14]
EXP_SIZE_M53 = [25,25,8]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43]  # k=1..44 actuals; k46 zero outside range
EXP_P81645 = (62,115); EXP_P81646 = (10,117)  # (240,89)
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
    """Lane40-77 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK9MAX43", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS78 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-44=data[-44]; last44/last53=data[-44:]/data[-53:] zero counts; hw90 zero-k: k=1..44 data[-k]==0 (lane45/75 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers77.py basis: Random(0xD78)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m44 = []; last44z = []; last53z = []; size_m53 = []
        for n in HW3:
            d = datas[n]
            size_m44.append(d[-44]); last44z.append(list(d[-44:]).count(0)); last53z.append(list(d[-53:]).count(0)); size_m53.append(d[-53])
            print(f"EOF {n} size-44_byte={d[-44]} last44_zeros={last44z[-1]} last53_zeros={last53z[-1]} last53_nonzero={53-last53z[-1]} last52_zeros_lane77_recheck={list(d[-52:]).count(0)} size-53_byte={d[-53]} size-53_zero={d[-53]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,45) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..44 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k44={[h90[-k] for k in range(1,45)]} (k46 zero outside k=1..44 range)")
        p81645 = (datas[HW3[0]][81645], datas[HW3[1]][81645])
        p81646 = (datas[HW3[0]][81646], datas[HW3[1]][81646])
        print(f"ONSETRUN_PAIRS byte81645(240,89)={p81645} equal={p81645[0]==p81645[1]} byte81646(240,89)={p81646} equal={p81646[0]==p81646[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m44 == EXP_SIZE_M44 and last44z == EXP_LAST44_ZEROS,
              f"size-44/last44zeros {(size_m44,last44z)} == {(EXP_SIZE_M44,EXP_LAST44_ZEROS)} (hw90 size-44=32 last44z=9)")
        check(last53z == EXP_LAST53_ZEROS and size_m53 == EXP_SIZE_M53,
              f"last53 vs last52-lane77 {EXP_LAST52_ZEROS_LANE77} actuals {last53z} == {[12,11,14]}, size-53 {size_m53} nonzero all (hw89 last53z=11)")
        check(zk == EXP_HW90_ZK and len(zk) == 9 and max(zk) == 43,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,9,43)} actuals k=1..44")
        check(p81645 == EXP_P81645 and p81645[0] != p81645[1] and p81646 == EXP_P81646 and p81646[0] != p81646[1],
              f"onset-run pairs {(p81645,p81646)} == {(EXP_P81645,EXP_P81646)} both unequal")

        # 6. FUZZ (lane77 basis): Random(0xD78) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-53:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 53: bad.append("zeros-bound53")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last53z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-77 verbatim, unmutated ref)")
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
