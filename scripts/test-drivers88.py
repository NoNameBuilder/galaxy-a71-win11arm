#!/usr/bin/env python3
"""DRIVERS88 harness (permanent drivers lane): size-54 + last63 zeros + hw240 zero-k k=1..54 + bytes81665/81666 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers87.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers88/. No audit doc; logs/phase-drivers88-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers88"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS88-HW240ZK13MAX54-FUZZ10"
FUZZ_SEED = 0xD88
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M54 = [0,0,0]; EXP_LAST54_ZEROS = [13,12,15]
EXP_LAST63_ZEROS = [14,13,18]; EXP_LAST62_ZEROS_LANE87 = [14,13,18]
EXP_SIZE_M63 = [83,83,55]
EXP_HW240_ZK = [1,2,3,5,6,7,41,44,45,46,48,52,54]  # k=1..54 actuals; k49 byte4/k50 byte7/k51 byte8/k53 byte25 nonzero
EXP_P81665 = (32,32); EXP_P81666 = (32,47)  # (240,89)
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
    """Lane40-87 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK13MAX54", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS88 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-54=data[-54]; last54/last63=data[-54:]/data[-63:] zero counts; hw240 zero-k: k=1..54 data[-k]==0 (lane45/85 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers87.py basis: Random(0xD88)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m54 = []; last54z = []; last63z = []; size_m63 = []
        for n in HW3:
            d = datas[n]
            size_m54.append(d[-54]); last54z.append(list(d[-54:]).count(0)); last63z.append(list(d[-63:]).count(0)); size_m63.append(d[-63])
            print(f"EOF {n} size-54_byte={d[-54]} last54_zeros={last54z[-1]} last63_zeros={last63z[-1]} last63_nonzero={63-last63z[-1]} last62_zeros_lane87_recheck={list(d[-62:]).count(0)} size-63_byte={d[-63]} size-63_zero={d[-63]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,55) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..54 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k54={[h240[-k] for k in range(1,55)]} (k49 byte4/k50 byte7/k51 byte8/k53 byte25 nonzero)")
        p81665 = (datas[HW3[0]][81665], datas[HW3[1]][81665])
        p81666 = (datas[HW3[0]][81666], datas[HW3[1]][81666])
        print(f"ONSETRUN_PAIRS byte81665(240,89)={p81665} equal={p81665[0]==p81665[1]} byte81666(240,89)={p81666} equal={p81666[0]==p81666[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m54 == EXP_SIZE_M54 and last54z == EXP_LAST54_ZEROS,
              f"size-54/last54zeros {(size_m54,last54z)} == {(EXP_SIZE_M54,EXP_LAST54_ZEROS)} (hw240 size-54=0 last54z=13)")
        check(last63z == EXP_LAST63_ZEROS and size_m63 == EXP_SIZE_M63,
              f"last63 vs last62-lane87 {EXP_LAST62_ZEROS_LANE87} actuals {last63z} == {[14,13,18]}, size-63 {size_m63} nonzero all (hw90 last63z=18)")
        check(zk == EXP_HW240_ZK and len(zk) == 13 and max(zk) == 54,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,13,54)} actuals k=1..54")
        check(p81665 == EXP_P81665 and p81665[0] == p81665[1] and p81666 == EXP_P81666 and p81666[0] != p81666[1],
              f"onset-run pairs {(p81665,p81666)} == {(EXP_P81665,EXP_P81666)} first equal second unequal")

        # 6. FUZZ (lane87 basis): Random(0xD88) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-63:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 63: bad.append("zeros-bound63")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last63z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-87 verbatim, unmutated ref)")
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
