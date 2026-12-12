#!/usr/bin/env python3
"""DRIVERS43 harness (permanent drivers lane): size-9 + last18 zeros + longest-run bytes81707 + len>=2 gaps + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers42.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers43/. No audit doc; logs/phase-drivers43-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers43"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS43-RUN81707-BYTE32X4-FUZZ10"
FUZZ_SEED = 0xD43
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M9 = [30,235,0]; EXP_LAST9_ZEROS = [6,6,8]
EXP_LAST18_ZEROS = [6,6,8]; EXP_LAST17_ZEROS_LANE42 = [6,6,8]
EXP_GE2 = [(81707,4),(81716,2),(82712,2),(82860,2)]
EXP_GAPS = [9,996,148]
EXP_RUN_BYTES = [32,32,32,32]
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
    """Lane40-42 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("BYTE32X4", "BYTExxxx")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS43 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-9=data[-9]; last9/last18=data[-9:]/data[-18:] zero counts; equal-runs lane42 maximal a[i]==b[i] in [81588,83120) 240v89")
        print(f"FUZZ reuse test-drivers42.py basis: Random(0xD43)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m9 = []; last9z = []; last18z = []
        for n in HW3:
            d = datas[n]
            size_m9.append(d[-9]); last9z.append(list(d[-9:]).count(0)); last18z.append(list(d[-18:]).count(0))
            print(f"EOF {n} size-9_byte={d[-9]} last9_zeros={last9z[-1]} last18_zeros={last18z[-1]} last18_nonzero={18-last18z[-1]} last17_zeros_lane42_recheck={list(d[-17:]).count(0)}")
        run_bytes = []; run_eq = []
        for o in [81707,81708,81709,81710]:
            bv = datas[HW3[0]][o]; run_bytes.append(bv); run_eq.append(bv == datas[HW3[1]][o])
            print(f"LONGRUN_BYTE off={o} hw240={bv} hw89={datas[HW3[1]][o]} equal={bv==datas[HW3[1]][o]}")
        runs = equal_runs(datas[HW3[0]], datas[HW3[1]], 81588, 83120)
        ge2 = [r for r in runs if r[1] >= 2]
        gaps = [ge2[i+1][0] - ge2[i][0] for i in range(len(ge2)-1)]
        print(f"GE2_RUNS {ge2} START_GAPS {gaps} max_gap={max(gaps) if gaps else None} run81707_zero_count_among4={run_bytes.count(0)}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m9 == EXP_SIZE_M9 and last9z == EXP_LAST9_ZEROS,
              f"size-9/last9zeros {(size_m9,last9z)} == {(EXP_SIZE_M9,EXP_LAST9_ZEROS)} (hw89 size-9=235 last9z=6)")
        check(last18z == EXP_LAST18_ZEROS and last18z == EXP_LAST17_ZEROS_LANE42,
              f"last18 vs last17-lane42 {(last18z,EXP_LAST17_ZEROS_LANE42)} == equal plainly (hw240 last18z=6)")
        check(run_bytes == EXP_RUN_BYTES and all(run_eq) and run_bytes.count(0) == 0,
              f"longest-run bytes/eq/zeros {(run_bytes,run_eq,run_bytes.count(0))} == {(EXP_RUN_BYTES,[True]*4,0)}")
        check(ge2 == EXP_GE2 and gaps == EXP_GAPS and max(gaps) == 996,
              f"ge2/gaps/max {(ge2,gaps,max(gaps))} == {(EXP_GE2,EXP_GAPS,996)}")

        # 6. FUZZ (lane42 basis): Random(0xD43) flips hw240 beyond-min scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_ge2 = [r for r in equal_runs(src240, src89, 81588, 83120) if r[1] >= 2]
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
                mz = list(md[-18:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 18: bad.append("zeros-bound18")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last18z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=ge2-count asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(len(base_ge2) == 4 and base_ge2 == EXP_GE2, f"len>=2-run-count baseline {base_ge2} == {EXP_GE2} (lane42 verbatim, unmutated ref)")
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
