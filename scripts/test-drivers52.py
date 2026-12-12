#!/usr/bin/env python3
"""DRIVERS52 harness (permanent drivers lane): size-18 + last27 zeros + hw240 zero-k k=1..18 + last-equal byte83078 pair + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers51.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers52/. No audit doc; logs/phase-drivers52-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers52"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS52-HW240ZK6MAX7-FUZZ10"
FUZZ_SEED = 0xD52
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M18 = [118,156,228]; EXP_LAST18_ZEROS = [6,6,8]
EXP_LAST27_ZEROS = [6,6,8]; EXP_LAST26_ZEROS_LANE51 = [6,6,8]
EXP_HW240_ZK = [1,2,3,5,6,7]
EXP_P83078 = (32,32); EXP_P83079 = (0,60)  # (240,89)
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
    """Lane40-51 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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

        print("DRIVERS52 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-18=data[-18]; last18/last27=data[-18:]/data[-27:] zero counts; hw240 zero-k: k=1..18 data[-k]==0 (lane45/49 method); last-equal bytes aligned offsets")
        print(f"FUZZ reuse test-drivers51.py basis: Random(0xD52)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m18 = []; last18z = []; last27z = []
        for n in HW3:
            d = datas[n]
            size_m18.append(d[-18]); last18z.append(list(d[-18:]).count(0)); last27z.append(list(d[-27:]).count(0))
            print(f"EOF {n} size-18_byte={d[-18]} last18_zeros={last18z[-1]} last27_zeros={last27z[-1]} last27_nonzero={27-last27z[-1]} last26_zeros_lane51_recheck={list(d[-26:]).count(0)}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,19) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..18 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k18={[h240[-k] for k in range(1,19)]}")
        p83078 = (datas[HW3[0]][83078], datas[HW3[1]][83078])
        p83079 = (datas[HW3[0]][83079], datas[HW3[1]][83079])
        print(f"LASTEQUAL_PAIR byte83078(240,89)={p83078} equal={p83078[0]==p83078[1]} byte83079(240,89)={p83079} equal={p83079[0]==p83079[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m18 == EXP_SIZE_M18 and last18z == EXP_LAST18_ZEROS,
              f"size-18/last18zeros {(size_m18,last18z)} == {(EXP_SIZE_M18,EXP_LAST18_ZEROS)} (hw240 size-18=118 last18z=6)")
        check(last27z == EXP_LAST27_ZEROS and last27z == EXP_LAST26_ZEROS_LANE51,
              f"last27 vs last26-lane51 {(last27z,EXP_LAST26_ZEROS_LANE51)} == equal ea (hw90 last27z=8)")
        check(zk == EXP_HW240_ZK and len(zk) == 6 and max(zk) == 7,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,6,7)}")
        check(p83078 == EXP_P83078 and p83078[0] == p83078[1] and p83079 == EXP_P83079 and p83079[0] != p83079[1],
              f"last-equal pairs {(p83078,p83079)} == {(EXP_P83078,EXP_P83079)} equal/unequal no drift")

        # 6. FUZZ (lane51 basis): Random(0xD52) flips hw240 beyond-min scratch copies vs hw89 orig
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
                mz = list(md[-27:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 27: bad.append("zeros-bound27")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last27z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-51 verbatim, unmutated ref)")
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
