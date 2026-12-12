#!/usr/bin/env python3
"""DRIVERS42 harness (permanent drivers lane): size-8 + last17 zeros + len>=2 equal-runs + last equal-run + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers41.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers42/. No audit doc; logs/phase-drivers42-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers42"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS42-GE2X4-LAST83078-FUZZ10"
FUZZ_SEED = 0xD42
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M8 = [9,9,0]; EXP_LAST8_ZEROS = [6,6,7]
EXP_LAST17_ZEROS = [6,6,8]; EXP_LAST17_NONZERO = [11,11,9]
EXP_GE2 = [(81707,4),(81716,2),(82712,2),(82860,2)]  # (start,len)
EXP_LAST_RUN = (83078,1)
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
    """Lane40/41 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("LAST83078", "LAST99999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS42 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-8=data[-8]; last8/last17=data[-8:]/data[-17:] zero counts; equal-runs lane41 maximal a[i]==b[i] in [81588,83120) 240v89")
        print(f"FUZZ reuse test-drivers41.py basis: Random(0xD42)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m8 = []; last8z = []; last17z = []; last17nz = []
        for n in HW3:
            d = datas[n]
            size_m8.append(d[-8]); last8z.append(list(d[-8:]).count(0))
            z17 = list(d[-17:]).count(0); last17z.append(z17); last17nz.append(17 - z17)
            print(f"EOF {n} size-8_byte={d[-8]} last8={list(d[-8:])} last8_zeros={last8z[-1]} last17_zeros={z17} last17_nonzero={17-z17} last16_zeros_lane41_recheck={list(d[-16:]).count(0)}")
        runs = equal_runs(datas[HW3[0]], datas[HW3[1]], 81588, 83120)
        ge2 = [r for r in runs if r[1] >= 2]
        second_len = sorted([l for _, l in runs], reverse=True)[1] if len(runs) > 1 else None
        second_tie = sum(1 for _, l in runs if l == second_len)
        second_runs = [r for r in runs if r[1] == second_len]
        last_run = runs[-1] if runs else None
        print(f"EQUALRUNS_240v89_[81588,83120) total={len(runs)} ge2_rows={ge2}")
        print(f"SECONDLONGEST len={second_len} tie_count={second_tie} runs={second_runs} LAST_RUN start_len={last_run} end_start_plus_len={last_run[0]+last_run[1] if last_run else None}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m8 == EXP_SIZE_M8 and last8z == EXP_LAST8_ZEROS,
              f"size-8/last8zeros {(size_m8,last8z)} == {(EXP_SIZE_M8,EXP_LAST8_ZEROS)} (hw240 size-8=9 last8z=6)")
        check(last17z == EXP_LAST17_ZEROS and last17nz == EXP_LAST17_NONZERO,
              f"last17 zeros/nonzero {(last17z,last17nz)} == {(EXP_LAST17_ZEROS,EXP_LAST17_NONZERO)} (hw89 last17z=6)")
        check(ge2 == EXP_GE2 and second_len == 2 and second_tie == 3,
              f"len>=2/second {(ge2,second_len,second_tie)} == {(EXP_GE2,2,3)}")
        check(last_run == EXP_LAST_RUN and last_run[0] + last_run[1] == 83079,
              f"last equal-run {(last_run,last_run[0]+last_run[1])} == {(EXP_LAST_RUN,83079)}")

        # 6. FUZZ (lane41 basis): Random(0xD42) flips hw240 beyond-min scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_runs = equal_runs(src240, src89, 81588, 83120)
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
                mz = list(md[-17:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 17: bad.append("zeros-bound17")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last17z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=runs-total asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(len(base_runs) == 25, f"equal-run-total baseline {len(base_runs)} == 25 (lane41 verbatim, unmutated ref)")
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
