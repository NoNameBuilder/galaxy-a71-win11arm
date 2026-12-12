#!/usr/bin/env python3
"""DRIVERS36 harness (permanent drivers lane): byte values at 6 block0 offsets x3 hw + tail onset regions + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers35.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded diff outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers36/. No audit doc; logs/phase-drivers36-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers36"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS36-BLK0BYTES6X3-PRE0-FUZZ10"
FUZZ_SEED = 0xD36
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_BLK0 = [93,97,132,133,136,137]
EXP_TABLE = {93:[32,48,16],97:[32,48,16],132:[176,88,180],133:[20,43,14],136:[176,88,180],137:[20,43,14]}  # per offset [240,89,90]
EXP_PAIRS = [  # (A,B,pre13536-77898,active77898-81588,first>=13536)
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.89',0,3460,77915),
 ('mcfg_hw.mbn.240','mcfg_hw.mbn.90',0,3503,77898),
 ('mcfg_hw.mbn.89','mcfg_hw.mbn.90',0,3552,77898),
]
EXP_BEYOND_24089 = 1501
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def diff_offsets(a, b, lo, hi):
    """Lane34/35 same-offset aligned compare [lo,hi) capped min len."""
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
            flipped = VERDICT.replace("PRE0", "PRE99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS36 ROOT vendor/drivers (read-only)")
        print("DIFF_METHOD lane34/35 aligned same-offset [lo,hi) capped min-size(81588 global min for tail ranges); PAIR LABELS explicit [240-89,240-90,89-90] order")
        print(f"FUZZ reuse test-drivers35.py basis: Random(0xD36)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        blk_lists = {p: diff_offsets(datas[p[0]], datas[p[1]], 0, 4096) for p in pairs}
        print(f"SIZES240_89_90={sizes} PREFIXES93={prefixes} BYTE93_240_89_90={byte93}")
        table = {}
        distinct_all = 0
        for o in EXP_BLK0:
            vals = [datas[n][o] for n in HW3]; table[o] = vals
            is_distinct = len(set(vals)) == 3; distinct_all += 1 if is_distinct else 0
            print(f"BYTE_TABLE off={o} hw240={vals[0]} hw89={vals[1]} hw90={vals[2]} pairwise_distinct={is_distinct}")
        got = []
        for x, y in pairs:
            pre = diff_offsets(datas[x], datas[y], 13536, 77898)
            act = diff_offsets(datas[x], datas[y], 77898, 81588)
            tail = diff_offsets(datas[x], datas[y], 13536, 81588)
            first_tail = tail[0] if tail else None
            got.append((x, y, len(pre), len(act), first_tail))
            print(f"PAIR {x}-{y} pre13536-77898_diff={len(pre)} active77898-81588_diff={len(act)} identical3690={3690-len(act)} first_ge13536={first_tail} onset_minus_ROW77791={first_tail-77791 if first_tail else None}")
        beyond = len(diff_offsets(datas[HW3[0]], datas[HW3[1]], 81588, 83120))
        print(f"BEYOND_MIN_240vs89_[81588,83120)_diff={beyond} extras 88920-83120={88920-83120} 83120-81588={83120-81588}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93 and all(blk_lists[p] == EXP_BLK0 for p in pairs),
              f"verify {(sizes,prefixes,byte93,blk_lists)} drift headline")
        check(table == EXP_TABLE and distinct_all == 6,
              f"byte table/distinct-all {(table,distinct_all)} == {(EXP_TABLE,6)} (97:[32,48,16] 137:[20,43,14])")
        check(got == EXP_PAIRS, f"pre/active/first rows {got} == {EXP_PAIRS} (pre expect0 confirmed; onset drift headline vs lane35)")
        check(beyond == EXP_BEYOND_24089, f"beyond-min 240v89 {beyond} == {EXP_BEYOND_24089}")

        # 6. FUZZ (lane35 basis): Random(0xD36) flips hw240 block0 scratch copies vs hw89 orig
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
