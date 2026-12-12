#!/usr/bin/env python3
"""DRIVERS41 harness (permanent drivers lane): EOF size-7 + zero-counts last16 + equal-run census [81588,83120) 240v89 + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers40.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers41/. No audit doc; logs/phase-drivers41-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers41"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS41-SIZE7Z0-RUNS25-FUZZ10"
FUZZ_SEED = 0xD41
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M7 = [0,0,0]; EXP_LAST7_ZEROS = [6,6,6]
EXP_LAST16_ZEROS = [6,6,8]; EXP_LAST16_NONZERO = [10,10,8]
EXP_RUNS_TOTAL, EXP_RUNS_LEN1, EXP_RUNS_GE2, EXP_RUNS_GE4 = 25, 21, 4, 1
EXP_FIRST5 = [(81598,1),(81610,1),(81653,1),(81665,1),(81692,1)]  # (start,len)
EXP_LONGEST = (81707,4)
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
    """Lane40 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("RUNS25", "RUNS99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS41 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-7=data[-7]; last7/last16=data[-7:]/data[-16:] zero counts; equal-runs lane40 maximal a[i]==b[i] in [81588,83120) 240v89")
        print(f"FUZZ reuse test-drivers40.py basis: Random(0xD41)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m7 = []; last7z = []; last16z = []; last16nz = []
        for n in HW3:
            d = datas[n]
            size_m7.append(d[-7]); last7z.append(list(d[-7:]).count(0))
            z16 = list(d[-16:]).count(0); last16z.append(z16); last16nz.append(16 - z16)
            print(f"EOF {n} size-7_byte={d[-7]} last7={list(d[-7:])} last7_zeros={last7z[-1]} last16={list(d[-16:])} last16_zeros={z16} last16_nonzero={16-z16}")
        runs = equal_runs(datas[HW3[0]], datas[HW3[1]], 81588, 83120)
        census = (len(runs), sum(1 for _, l in runs if l == 1), sum(1 for _, l in runs if l >= 2), sum(1 for _, l in runs if l >= 4))
        longest = max(runs, key=lambda x: x[1]) if runs else None
        print(f"EQUALRUN_CENSUS_240v89_[81588,83120) total={census[0]} len1={census[1]} len_ge2={census[2]} len_ge4={census[3]} longest_start_len={longest}")
        for idx, (st, ln) in enumerate(runs[:5]):
            print(f"FIRSTRUN #{idx+1} start={st} len={ln}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m7 == EXP_SIZE_M7 and last7z == EXP_LAST7_ZEROS,
              f"size-7/last7zeros {(size_m7,last7z)} == {(EXP_SIZE_M7,EXP_LAST7_ZEROS)} (hw240 size-7=0 last7z=6; expect5-if-nonzero candidate refuted plainly)")
        check(last16z == EXP_LAST16_ZEROS and last16nz == EXP_LAST16_NONZERO,
              f"last16 zeros/nonzero {(last16z,last16nz)} == {(EXP_LAST16_ZEROS,EXP_LAST16_NONZERO)} (hw240 last16z=6)")
        check(census == (EXP_RUNS_TOTAL,EXP_RUNS_LEN1,EXP_RUNS_GE2,EXP_RUNS_GE4) and runs[:5] == EXP_FIRST5 and longest == EXP_LONGEST,
              f"run census/first5/longest {(census,runs[:5],longest)} == {((EXP_RUNS_TOTAL,EXP_RUNS_LEN1,EXP_RUNS_GE2,EXP_RUNS_GE4),EXP_FIRST5,EXP_LONGEST)} (run#2={runs[1]})")

        # 6. FUZZ (lane40 basis): Random(0xD41) flips hw240 beyond-min scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_runs = equal_runs(src240, src89, 81588, 83120)
        base_longest = max(base_runs, key=lambda x: x[1])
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
                mruns = equal_runs(cp_path.read_bytes(), src89, 81588, 83120)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mruns and max(l for _, l in mruns) > 1532: bad.append("runlen-bound1532")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=longest-run asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_longest == EXP_LONGEST, f"longest-equal-run baseline {base_longest} == {EXP_LONGEST} (lane40 verbatim, unmutated ref)")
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
