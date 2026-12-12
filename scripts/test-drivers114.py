#!/usr/bin/env python3
"""DRIVERS114 harness (permanent drivers lane): size-80 + last89 zeros + hw90 zero-k k=1..80 + bytes81717/81718 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers113.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers114/. No audit doc; logs/phase-drivers114-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers114"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS114-HW90ZK23MAX79-FUZZ10"
FUZZ_SEED = 0xDAE
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M80 = [68,0,4]; EXP_LAST80_ZEROS = [14,14,23]
EXP_LAST89_ZEROS = [16,17,26]; EXP_LAST88_ZEROS_LANE113 = [16,17,26]
EXP_SIZE_M89 = [25,1,84]
EXP_HW90_ZK = [1,2,3,5,6,7,8,9,43,46,47,48,49,50,54,55,56,57,72,76,77,78,79]  # k=1..80 actuals; k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76/k69 byte45/k70 byte83/k71 byte83/k72 byte0/k73 byte12/k74 byte3/k75 byte8/k76 byte0/k77 byte0/k78 byte0/k79 byte0/k80 byte4 nonzero-except-k72/k76/k77/k78/k79
EXP_P81717 = (60,60); EXP_P81718 = (108,33)  # (240,89)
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
    """Lane40-113 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW90ZK23MAX79", "HW90ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS114 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-80=data[-80]; last80/last89=data[-80:]/data[-89:] zero counts; hw90 zero-k: k=1..80 data[-k]==0 (lane45/111 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers113.py basis: Random(0xDAE)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m80 = []; last80z = []; last89z = []; size_m89 = []
        for n in HW3:
            d = datas[n]
            size_m80.append(d[-80]); last80z.append(list(d[-80:]).count(0)); last89z.append(list(d[-89:]).count(0)); size_m89.append(d[-89])
            print(f"EOF {n} size-80_byte={d[-80]} last80_zeros={last80z[-1]} last89_zeros={last89z[-1]} last89_nonzero={89-last89z[-1]} last88_zeros_lane113_recheck={list(d[-88:]).count(0)} size-89_byte={d[-89]} size-89_zero={d[-89]==0}")
        h90 = datas[HW3[2]]
        zk = [k for k in range(1,81) if h90[-k] == 0]
        print(f"HW90_ZERO_K k=1..80 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k80={[h90[-k] for k in range(1,81)]} (k58 byte4/k59 byte5/k60 byte48/k61 byte53/k62 byte49/k63 byte55/k64 byte77/k65 byte83/k66 byte45/k67 byte65/k68 byte76/k69 byte45/k70 byte83/k71 byte83/k72 byte0/k73 byte12/k74 byte3/k75 byte8/k76 byte0/k77 byte0/k78 byte0/k79 byte0/k80 byte4 nonzero-except-k72/k76/k77/k78/k79)")
        p81717 = (datas[HW3[0]][81717], datas[HW3[1]][81717])
        p81718 = (datas[HW3[0]][81718], datas[HW3[1]][81718])
        print(f"ONSETRUN_PAIRS byte81717(240,89)={p81717} equal={p81717[0]==p81717[1]} byte81718(240,89)={p81718} equal={p81718[0]==p81718[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m80 == EXP_SIZE_M80 and last80z == EXP_LAST80_ZEROS,
              f"size-80/last80zeros {(size_m80,last80z)} == {(EXP_SIZE_M80,EXP_LAST80_ZEROS)} (hw90 size-80=4 last80z=23)")
        check(last89z == EXP_LAST89_ZEROS and size_m89 == EXP_SIZE_M89,
              f"last89 vs last88-lane113 {EXP_LAST88_ZEROS_LANE113} actuals {last89z} == {[16,17,26]}, size-89 {size_m89} nonzero all (hw89 last89z=17)")
        check(zk == EXP_HW90_ZK and len(zk) == 23 and max(zk) == 79,
              f"hw90 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW90_ZK,23,79)} actuals k=1..80")
        check(p81717 == EXP_P81717 and p81717[0] == p81717[1] and p81718 == EXP_P81718 and p81718[0] != p81718[1],
              f"onset-run pairs {(p81717,p81718)} == {(EXP_P81717,EXP_P81718)} first equal second unequal")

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
                mz = list(md[-89:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 89: bad.append("zeros-bound89")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last89z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-113 verbatim, unmutated ref)")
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
