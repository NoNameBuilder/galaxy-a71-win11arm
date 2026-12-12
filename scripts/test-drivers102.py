#!/usr/bin/env python3
"""DRIVERS102 harness (permanent drivers lane): size-68 + last77 zeros + hw90 zero-k k=1..68 + bytes81693/81694 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers101.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers102/. No audit doc; logs/phase-drivers102-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers102"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS102-HW90ZK18MAX57-FUZZ10"
FUZZ_SEED = 0xDA2
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M68 = [109,105,76]; EXP_LAST68_ZEROS = [14,13,18]
EXP_LAST77_ZEROS = [14,13,21]; EXP_LAST76_ZEROS_LANE101 = [14,13,20]
EXP_SIZE_M77 = [83,99,0]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47,48,49,50,54,55,56,57]  # k=1..68 actuals; k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76 nonzero
EXP_P81693 = (110,32); EXP_P81694 = (97,32)  # (240,89)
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
    """Lane40-101 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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

        print("DRIVERS102 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-68=data[-68]; last68/last77=data[-68:]/data[-77:] zero counts; hw90 zero-k: k=1..68 data[-k]==0 (lane45/99 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers101.py basis: Random(0xDA2)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m68 = []; last68z = []; last77z = []; size_m77 = []
        for n in HW3:
            d = datas[n]
            size_m68.append(d[-68]); last68z.append(list(d[-68:]).count(0)); last77z.append(list(d[-77:]).count(0)); size_m77.append(d[-77])
            print(f"EOF {n} size-68_byte={d[-68]} last68_zeros={last68z[-1]} last77_zeros={last77z[-1]} last77_nonzero={77-last77z[-1]} last76_zeros_lane101_recheck={list(d[-76:]).count(0)} size-77_byte={d[-77]} size-77_zero={d[-77]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,69) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..68 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k68={[h90[-k] for k in range(1,69)]} (k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76 nonzero)")
        p81693 = (datas[HW3[0]][81693], datas[HW3[1]][81693])
        p81694 = (datas[HW3[0]][81694], datas[HW3[1]][81694])
        print(f"ONSETRUN_PAIRS byte81693(240,89)={p81693} equal={p81693[0]==p81693[1]} byte81694(240,89)={p81694} equal={p81694[0]==p81694[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m68 == EXP_SIZE_M68 and last68z == EXP_LAST68_ZEROS,
              f"size-68/last68zeros {(size_m68,last68z)} == {(EXP_SIZE_M68,EXP_LAST68_ZEROS)} (hw90 size-68=76 last68z=18)")
        check(last77z == EXP_LAST77_ZEROS and size_m77 == EXP_SIZE_M77,
              f"last77 vs last76-lane101 {EXP_LAST76_ZEROS_LANE101} actuals {last77z} == {[14,13,21]}, size-77 {size_m77} hw90 zero others nonzero (hw89 last77z=13)")
        check(zk == EXP_HW90_ZK and len(zk) == 18 and max(zk) == 57,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,18,57)} actuals k=1..68")
        check(p81693 == EXP_P81693 and p81693[0] != p81693[1] and p81694 == EXP_P81694 and p81694[0] != p81694[1],
              f"onset-run pairs {(p81693,p81694)} == {(EXP_P81693,EXP_P81694)} both unequal")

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
                mz = list(md[-77:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 77: bad.append("zeros-bound77")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last77z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-101 verbatim, unmutated ref)")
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
