#!/usr/bin/env python3
"""DRIVERS44 harness (permanent drivers lane): size-10 + last19 zeros + len2-run equal bytes + run81707 neighbors + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers43.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers44/. No audit doc; logs/phase-drivers44-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers44"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS44-R82712-101-100-FUZZ10"
FUZZ_SEED = 0xD44
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M10 = [151,68,9]; EXP_LAST10_ZEROS = [6,6,8]
EXP_LAST19_ZEROS = [6,6,8]; EXP_LAST18_ZEROS_LANE43 = [6,6,8]
EXP_LEN2_RUNS = [(81716,[32,60]),(82712,[101,100]),(82860,[101,95])]  # (start,[byte@start,byte@start+1] equal values)
EXP_NEIGHBOR_81706 = (10,32); EXP_NEIGHBOR_81711 = (60,32)  # (240,89)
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
    """Lane40-43 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("R82712-101-100", "R82712-xxx")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS44 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-10=data[-10]; last10/last19=data[-10:]/data[-19:] zero counts; equal-runs lane43 maximal a[i]==b[i] in [81588,83120) 240v89")
        print(f"FUZZ reuse test-drivers43.py basis: Random(0xD44)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m10 = []; last10z = []; last19z = []
        for n in HW3:
            d = datas[n]
            size_m10.append(d[-10]); last10z.append(list(d[-10:]).count(0)); last19z.append(list(d[-19:]).count(0))
            print(f"EOF {n} size-10_byte={d[-10]} last10_zeros={last10z[-1]} last19_zeros={last19z[-1]} last19_nonzero={19-last19z[-1]} last18_zeros_lane43_recheck={list(d[-18:]).count(0)}")
        len2_vals = []; len2_eq = []
        for start, exp_vals in EXP_LEN2_RUNS:
            vals = []
            for o in (start, start+1):
                v240 = datas[HW3[0]][o]; v89 = datas[HW3[1]][o]
                vals.append(v240); len2_eq.append(v240 == v89)
                print(f"LEN2RUN start={start} off={o} hw240={v240} hw89={v89} equal={v240==v89}")
            len2_vals.append((start, vals))
        n81706 = (datas[HW3[0]][81706], datas[HW3[1]][81706])
        n81711 = (datas[HW3[0]][81711], datas[HW3[1]][81711])
        print(f"NEIGHBORS81707 byte81706(240,89)={n81706} equal={n81706[0]==n81706[1]} byte81711(240,89)={n81711} equal={n81711[0]==n81711[1]} len2_zero_count_among6={sum(v.count(0) for _,v in len2_vals)}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m10 == EXP_SIZE_M10 and last10z == EXP_LAST10_ZEROS,
              f"size-10/last10zeros {(size_m10,last10z)} == {(EXP_SIZE_M10,EXP_LAST10_ZEROS)} (hw240 size-10=151 last10z=6)")
        check(last19z == EXP_LAST19_ZEROS and last19z == EXP_LAST18_ZEROS_LANE43,
              f"last19 vs last18-lane43 {(last19z,EXP_LAST18_ZEROS_LANE43)} == equal ea (hw90 last19z=8)")
        check(len2_vals == EXP_LEN2_RUNS and all(len2_eq) and sum(v.count(0) for _, v in len2_vals) == 0,
              f"len2 bytes/eq/zeros {(len2_vals,len2_eq)} == {(EXP_LEN2_RUNS,[True]*6)} zeros0 (82712 pair [101,100])")
        check(n81706 == EXP_NEIGHBOR_81706 and n81706[0] != n81706[1] and n81711 == EXP_NEIGHBOR_81711 and n81711[0] != n81711[1],
              f"neighbors81707 {(n81706,n81711)} == {(EXP_NEIGHBOR_81706,EXP_NEIGHBOR_81711)} both unequal")

        # 6. FUZZ (lane43 basis): Random(0xD44) flips hw240 beyond-min scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_first_byte = src240[81707]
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
                mz = list(md[-19:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 19: bad.append("zeros-bound19")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last19z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=run81707-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 32, f"run81707-first-byte baseline {base_first_byte} == 32 (lane43 verbatim, unmutated ref)")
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
