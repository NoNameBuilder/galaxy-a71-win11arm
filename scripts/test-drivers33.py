#!/usr/bin/env python3
"""DRIVERS33 harness (permanent drivers lane): hw3 pairwise first-diff byte offset + common-suffix lengths + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers32.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded prefix outputs <=5000, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers33/. No audit doc; logs/phase-drivers33-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers33"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS33-FIRST93-SUF3-FUZZ10"
FUZZ_SEED = 0xD33
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]
EXP_PAIRS = [  # (A,B,firstdiff,Abyte,Bbyte,suffix)
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.89',93,32,48,3),
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.90',93,32,16,3),
 ('mcfg_hw.mbn.89','mcfg_hw.mbn.90',93,48,16,3),
]
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def first_diff(a, b):
    """Lane32 prefix fn: first index a[i]!=b[i] within min len (==common-prefix length if differ)."""
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i
def common_suffix(a, b):
    """Longest common suffix aligned-to-end: count equal bytes backward from EOF, capped min len."""
    n = min(len(a), len(b)); i = 0
    while i < n and a[len(a)-1-i] == b[len(b)-1-i]: i += 1
    return i

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("FIRST93", "FIRST999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS33 ROOT vendor/drivers (read-only)")
        print("DIFF_METHOD first-diff=first i a[i]!=b[i] in min-len; suffix=equal bytes backward from EOF aligned-to-end capped min-len; prefix+suffix vs minSize overlap check")
        print(f"FUZZ reuse test-drivers32.py basis: Random(0xD33)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw3 pairwise census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        datas = {n: by_name[n].read_bytes() for n in HW3}
        sizes = [len(datas[n]) for n in HW3]
        print(f"SIZES {sizes} (240,89,90 order)")
        pairs = [('mcfg_hw.mbn.240','mcfg_hw.mbn.89'),('mcfg_hw.mbn.240','mcfg_hw.mbn.90'),('mcfg_hw.mbn.89','mcfg_hw.mbn.90')]
        got = []
        for x, y in pairs:
            fd = first_diff(datas[x], datas[y]); sf = common_suffix(datas[x], datas[y])
            got.append((x, y, fd, datas[x][fd] if fd < len(datas[x]) else None, datas[y][fd] if fd < len(datas[y]) else None, sf))
            mn = min(len(datas[x]), len(datas[y]))
            rel = '<' if fd < 12834 else '==' if fd == 12834 else '>'
            print(f"PAIR {x}-{y} firstdiff={fd} Abyte={datas[x][fd]} Bbyte={datas[y][fd]} suffix={sf} prefix+suffix={fd+sf} minSize={mn} overlap={fd+sf>mn} firstdiff_vs_firstCarrier12834={rel}")
        print(f"RELATION firstdiff93 < firstCarrier12834 all pairs (carrier offset lists equal lane32 despite byte diffs at93, numbers only)")
        check(sizes == EXP_SIZES and all(g[2] == 93 for g in got),
              f"sizes/prefix93ea {(sizes,got)} == {(EXP_SIZES,EXP_PAIRS)} drift headline")
        check(got == EXP_PAIRS, f"pair rows {got} == {EXP_PAIRS}")
        check(all(g[2] < 12834 for g in got) and all(g[2] + g[5] < min(len(datas[g[0]]),len(datas[g[1]])) for g in got),
              f"carrier-relation/overlap-arith all firstdiff<12834 no-overlap == True")

        # 5. FUZZ (lane32 basis): Random(0xD33) flips hw240 whole scratch copies vs hw89 orig
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src240); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, min(len(buf), 5000)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mfd = first_diff(cp_path.read_bytes(), src89)
                bad = []
                if mfd > 5000: bad.append("prefix-bound5000")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} firstdiff_vs89={mfd} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=prefix93 asserts above")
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
