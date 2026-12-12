#!/usr/bin/env python3
"""DRIVERS40 harness (permanent drivers lane): last-6 bytes per file + longest equal-run [81588,83120) 240v89 + density + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers39.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded byte/equal-run outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers40/. No audit doc; logs/phase-drivers40-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers40"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS40-LAST6Z5-RUN4@81707-FUZZ10"
FUZZ_SEED = 0xD40
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_LAST6 = {'mcfg_hw.mbn.240':[0,0,118,0,0,0],'mcfg_hw.mbn.89':[0,0,114,0,0,0],'mcfg_hw.mbn.90':[0,0,106,0,0,0]}
EXP_LONGEST_RUN = (4,81707)  # (len,start) in [81588,83120) 240v89
EXP_DENSITY = 504/1532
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
    """Maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(len,start)]."""
    runs = []; cur = 0; start = None
    for i in range(lo, min(hi, len(a), len(b))):
        if a[i] == b[i]:
            if cur == 0: start = i
            cur += 1
        else:
            if cur: runs.append((cur, start))
            cur = 0
    if cur: runs.append((cur, start))
    return runs

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("LONGEST", "x") if False else VERDICT.replace("RUN4@81707", "RUN99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS40 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; last6=data[size-6:size]; equal-run maximal a[i]==b[i] consecutive in [81588,83120) 240v89")
        print(f"FUZZ reuse test-drivers39.py basis: Random(0xD40)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        last6 = {}; zero_counts = []
        for n in HW3:
            d = datas[n]; l6 = list(d[-6:]); last6[n] = l6
            zpos = [i for i, v in enumerate(l6) if v == 0]; zero_counts.append(len(zpos))
            print(f"LAST6 {n} values_size-6_to_size-1={l6} zero_count={len(zpos)} zero_rel_positions={zpos} size-6_byte={d[-6]} size-6_is_zero={d[-6]==0}")
        runs = equal_runs(datas[HW3[0]], datas[HW3[1]], 81588, 83120)
        longest = max(runs) if runs else (0, None)
        first_run = runs[0] if runs else None
        print(f"EQUALRUN_240v89_[81588,83120) runs={len(runs)} longest_len_start={longest} first_run_len_start={first_run} top5={sorted(runs, reverse=True)[:5]}")
        seg240 = datas[HW3[0]][81588:83120]; z240 = seg240.count(0); density = z240 / len(seg240)
        print(f"DENSITY_240extra zero={z240}/1532={density:.10f} nonzero_recheck1532-504={1532-z240}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(last6 == EXP_LAST6 and zero_counts == [5,5,5],
              f"last6/zero-counts {(last6,zero_counts)} == {(EXP_LAST6,[5,5,5])} (hw90 last6 {last6[HW3[2]]}; expect4 candidate refuted plainly)")
        check(all(datas[n][-6] == 0 for n in HW3), f"size-6 zero all files == True")
        check(longest == EXP_LONGEST_RUN and first_run == (1,81598),
              f"longest/first equal-run {(longest,first_run)} == {(EXP_LONGEST_RUN,(1,81598))} (longest not at first-equal81598, numbers only)")
        check(z240 == 504 and abs(density - EXP_DENSITY) < 1e-12 and 1532 - z240 == 1028,
              f"density {(z240,density,1532-z240)} == 504/1532 {EXP_DENSITY}/1028")

        # 6. FUZZ (lane39 basis): Random(0xD40) flips hw240 incl tail scratch copies; hw89 size-4 ref read-only
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        hw89_size_m4 = src89[-4]
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src240); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(len(buf)-5000, len(buf)) if ci % 2 else rng.randrange(0, len(buf)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mruns = equal_runs(md, src89, 81588, 83120)
                mlong = max((ln for ln, _ in mruns), default=0)
                bad = []
                if mlong > 1532: bad.append("run-bound1532")
                if len(mruns) > 1532: bad.append("runs-bound1532")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} longest_eq={mlong} runs={len(mruns)} hw89_size-4_ref={hw89_size_m4} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=hw89-size-4 asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(hw89_size_m4 == 114, f"hw89 size-4 baseline {hw89_size_m4} == 114 (lane39 verbatim)")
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
