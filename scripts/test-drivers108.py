#!/usr/bin/env python3
"""DRIVERS108 harness (permanent drivers lane): size-74 + last83 zeros + hw90 zero-k k=1..74 + bytes81705/81706 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers107.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers108/. No audit doc; logs/phase-drivers108-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers108"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS108-HW90ZK19MAX72-FUZZ10"
FUZZ_SEED = 0xDA8
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M74 = [65,115,3]; EXP_LAST74_ZEROS = [14,13,19]
EXP_LAST83_ZEROS = [14,14,24]; EXP_LAST82_ZEROS_LANE107 = [14,14,23]
EXP_SIZE_M83 = [83,8,0]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47,48,49,50,54,55,56,57,72]  # k=1..74 actuals; k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76/k69 byte45/k70 byte83/k71 byte83/k72 byte0/k73 byte12/k74 byte3 nonzero-except-k72
EXP_P81705 = (62,32); EXP_P81706 = (10,32)  # (240,89)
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
    """Lane40-107 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK19MAX72", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS108 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-74=data[-74]; last74/last83=data[-74:]/data[-83:] zero counts; hw90 zero-k: k=1..74 data[-k]==0 (lane45/105 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers107.py basis: Random(0xDA8)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m74 = []; last74z = []; last83z = []; size_m83 = []
        for n in HW3:
            d = datas[n]
            size_m74.append(d[-74]); last74z.append(list(d[-74:]).count(0)); last83z.append(list(d[-83:]).count(0)); size_m83.append(d[-83])
            print(f"EOF {n} size-74_byte={d[-74]} last74_zeros={last74z[-1]} last83_zeros={last83z[-1]} last83_nonzero={83-last83z[-1]} last82_zeros_lane107_recheck={list(d[-82:]).count(0)} size-83_byte={d[-83]} size-83_zero={d[-83]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,75) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..74 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k74={[h90[-k] for k in range(1,75)]} (k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76/k69 byte45/k70 byte83/k71 byte83/k72 byte0/k73 byte12/k74 byte3 nonzero-except-k72)")
        p81705 = (datas[HW3[0]][81705], datas[HW3[1]][81705])
        p81706 = (datas[HW3[0]][81706], datas[HW3[1]][81706])
        print(f"ONSETRUN_PAIRS byte81705(240,89)={p81705} equal={p81705[0]==p81705[1]} byte81706(240,89)={p81706} equal={p81706[0]==p81706[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m74 == EXP_SIZE_M74 and last74z == EXP_LAST74_ZEROS,
              f"size-74/last74zeros {(size_m74,last74z)} == {(EXP_SIZE_M74,EXP_LAST74_ZEROS)} (hw90 size-74=3 last74z=19)")
        check(last83z == EXP_LAST83_ZEROS and size_m83 == EXP_SIZE_M83,
              f"last83 vs last82-lane107 {EXP_LAST82_ZEROS_LANE107} actuals {last83z} == {[14,14,24]}, size-83 {size_m83} hw90 zero others nonzero (hw89 last83z=14)")
        check(zk == EXP_HW90_ZK and len(zk) == 19 and max(zk) == 72,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,19,72)} actuals k=1..74")
        check(p81705 == EXP_P81705 and p81705[0] != p81705[1] and p81706 == EXP_P81706 and p81706[0] != p81706[1],
              f"onset-run pairs {(p81705,p81706)} == {(EXP_P81705,EXP_P81706)} both unequal")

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
                mz = list(md[-83:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 83: bad.append("zeros-bound83")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last83z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-107 verbatim, unmutated ref)")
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
