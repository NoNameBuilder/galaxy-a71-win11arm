#!/usr/bin/env python3
"""DRIVERS35 harness (permanent drivers lane): block0 diff lists all pairs + middle[4096,13536) + tail[13536,81588) + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers34.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded diff-offset outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers35/. No audit doc; logs/phase-drivers35-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers35"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS35-BLK0LIST6-MID863-FUZZ10"
FUZZ_SEED = 0xD35
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_BLK0 = [93,97,132,133,136,137]
EXP_24089_VALS = [(93,32,48),(97,32,48),(132,176,88),(133,20,43),(136,176,88),(137,20,43)]
EXP_PAIRS = [  # (A,B,midDiff,low93_4096diff,tailDiff,firstTail)
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.89',863,6,3460,77915),
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.90',866,6,3503,77898),
 ('mcfg_hw.mbn.89','mcfg_hw.mbn.90',866,6,3552,77898),
]
EXP_LANE34_L = {'mcfg_hw.mbn.240-mcfg_hw.mbn.89':869,'mcfg_hw.mbn.240-mcfg_hw.mbn.90':872,'mcfg_hw.mbn.89-mcfg_hw.mbn.90':872}
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def diff_offsets(a, b, lo, hi):
    """Lane34 same-offset aligned compare in [lo,hi) capped min len."""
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
            flipped = VERDICT.replace("BLK0LIST6", "BLK0LIST99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS35 ROOT vendor/drivers (read-only)")
        print("DIFF_METHOD lane34 same-offset aligned compare [lo,hi) capped min len; ranges block0[0,4096) mid[4096,13536) tail[13536,81588)")
        print(f"FUZZ reuse test-drivers34.py basis: Random(0xD35)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        print(f"SIZES {sizes} PREFIX93 {prefixes} BYTE93 {byte93} (240,89,90)")
        got = []; blk_lists = {}
        for x, y in pairs:
            b0 = diff_offsets(datas[x], datas[y], 0, 4096); blk_lists[(x,y)] = b0
            mid = diff_offsets(datas[x], datas[y], 4096, 13536)
            tail = diff_offsets(datas[x], datas[y], 13536, 81588)
            low = [i for i in b0 if i >= 93]
            key = f"{x}-{y}"
            decomp = len(low) + len(mid); agree = (decomp == EXP_LANE34_L[key])
            got.append((x, y, len(mid), len(low), len(tail), tail[0] if tail else None))
            print(f"PAIR {x}-{y} block0_list={b0} mid_diff={len(mid)} decomp_low93+mid={len(low)}+{len(mid)}={decomp} vs_lane34L={EXP_LANE34_L[key]} agree={agree} tail_diff={len(tail)} first_tail={tail[0] if tail else 'NONE'}")
        inter_offsets = sorted(o for o, c in Counter(o for L in blk_lists.values() for o in L).items() if c >= 2)
        vals24089 = [(i, datas[HW3[0]][i], datas[HW3[1]][i]) for i in blk_lists[(HW3[0],HW3[1])]]
        print(f"BLOCK0_INTERSECTION_GE2PAIRS {inter_offsets}")
        print(f"BYTEVALS_240-89_block0diffs {vals24089}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} == {(EXP_SIZES,[93,93,93],EXP_BYTE93)} drift headline")
        check(all(blk_lists[p] == EXP_BLK0 for p in pairs) and inter_offsets == EXP_BLK0,
              f"block0 lists/inter {(blk_lists,inter_offsets)} == {EXP_BLK0} all pairs (lane34 first5+6th137)")
        check(vals24089 == EXP_24089_VALS, f"bytevals240-89 {vals24089} == {EXP_24089_VALS}")
        check(got == EXP_PAIRS, f"mid/tail rows {got} == {EXP_PAIRS} (tail expect0 candidate refuted plainly, actuals stated)")
        check(all(g[3] + g[2] == EXP_LANE34_L[f"{g[0]}-{g[1]}"] for g in got),
              f"decomposition agree all pairs == True")

        # 6. FUZZ (lane34 basis): Random(0xD35) flips hw240 block0 scratch copies vs hw89 orig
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
                mlist = diff_offsets(cp_path.read_bytes(), src89, 0, 4096)
                bad = []
                if len(mlist) > 4096: bad.append("list-bound4096")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} block0_list_len={len(mlist)} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=block0-list asserts above")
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
