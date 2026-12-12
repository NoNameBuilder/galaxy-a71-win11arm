#!/usr/bin/env python3
"""DRIVERS34 harness (permanent drivers lane): hw3 byte93 values + pairwise differing counts [0,4096)/[93,13536) + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers33.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded diff counts <=4096, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers34/. No audit doc; logs/phase-drivers34-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers34"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS34-BYTE93-32-48-16-BLK0DIFF6-FUZZ10"
FUZZ_SEED = 0xD34
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]
EXP_BYTE93 = [32,48,16]
EXP_PAIRS = [  # (A,B,block0diff,LregionDiff,beyondDiff)
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.89',6,869,0),
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.90',6,872,0),
 ('mcfg_hw.mbn.89','mcfg_hw.mbn.90',6,872,0),
]
EXP_FIRST5_24089 = [93,97,132,133,136]
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def diff_offsets(a, b, lo, hi):
    """Same-offset compare in [lo,hi) capped min len (lane33 aligned method)."""
    return [i for i in range(lo, min(hi, len(a), len(b))) if a[i] != b[i]]
def first_diff(a, b):
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("BLK0DIFF6", "BLK0DIFF99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS34 ROOT vendor/drivers (read-only)")
        print("DIFF_METHOD same-offset aligned compare in stated [lo,hi) ranges capped min len; byte93=data[93] decimal")
        print(f"FUZZ reuse test-drivers33.py basis: Random(0xD34)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw3 byte93/divergence census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        datas = {n: by_name[n].read_bytes() for n in HW3}
        sizes = [len(datas[n]) for n in HW3]; byte93 = [datas[n][93] for n in HW3]
        pairs = [('mcfg_hw.mbn.240','mcfg_hw.mbn.89'),('mcfg_hw.mbn.240','mcfg_hw.mbn.90'),('mcfg_hw.mbn.89','mcfg_hw.mbn.90')]
        eq93 = sum(1 for x, y in pairs if datas[x][93] == datas[y][93])
        prefixes = [first_diff(datas[x], datas[y]) for x, y in pairs]
        print(f"SIZES {sizes} PREFIXES {prefixes} BYTE93 per_file={byte93} (240,89,90) pairwise_equal_pairs={eq93}")
        got = []; first5 = None
        for x, y in pairs:
            b0 = diff_offsets(datas[x], datas[y], 0, 4096)
            lr = diff_offsets(datas[x], datas[y], 93, 13536)
            by = diff_offsets(datas[x], datas[y], 13536, 40960)
            got.append((x, y, len(b0), len(lr), len(by)))
            if x.endswith('240') and y.endswith('89'): first5 = b0[:5]
            print(f"PAIR {x}-{y} block0_diff={len(b0)} block0_identical={4096-len(b0)} Lregion93-13536_diff={len(lr)} identical={13443-len(lr)}/13443 frac={(13443-len(lr))/13443:.4f} beyond13536-40960_diff={len(by)} first5_block0={b0[:5]}")
        maxlr = max(g[3] for g in got); maxpairs = [(g[0],g[1]) for g in got if g[3] == maxlr]
        print(f"MAX_LREGION_DIFF={maxlr} pairs={maxpairs}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93 and eq93 == 0,
              f"sizes/prefix/byte93/equal-pairs {(sizes,prefixes,byte93,eq93)} == {(EXP_SIZES,[93,93,93],EXP_BYTE93,0)} drift headline")
        check(got == EXP_PAIRS and first5 == EXP_FIRST5_24089,
              f"pair diffs/first5 {(got,first5)} == {(EXP_PAIRS,EXP_FIRST5_24089)}")

        # 5. FUZZ (lane33 basis): Random(0xD34) flips hw240 block0 scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src240); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, 4096); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mdiff = len(diff_offsets(cp_path.read_bytes(), src89, 0, 4096))
                bad = []
                if mdiff > 4096: bad.append("diff-bound4096")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} block0_diff_vs89={mdiff} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=block0-diff6 asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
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
