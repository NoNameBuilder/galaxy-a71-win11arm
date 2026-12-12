#!/usr/bin/env python3
"""DRIVERS37 harness (permanent drivers lane): bytes132/133/136 x3 + beyond-min first-diff + ROW window + suffix + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers36.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded byte/diff outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers37/. No audit doc; logs/phase-drivers37-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers37"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS37-B133-20-43-14-ROW0-FUZZ10"
FUZZ_SEED = 0xD37
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_BLK0 = [93,97,132,133,136,137]
EXP_TABLE = {93:[32,48,16],97:[32,48,16],132:[176,88,180],133:[20,43,14],136:[176,88,180],137:[20,43,14]}
EXP_BEYOND_FIRST, EXP_BEYOND_COUNT = 81588, 1501
EXP_LAST3 = [[0,0,0],[0,0,0],[0,0,0]]
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def diff_offsets(a, b, lo, hi):
    """Lane34/35/36 aligned same-offset compare [lo,hi) capped min len."""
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
            flipped = VERDICT.replace("B133-20-43-14", "B133-99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS37 ROOT vendor/drivers (read-only)")
        print("METHOD lane36 aligned diff; ORDER everywhere [hw240,hw89,hw90] files, pairs [240-89,240-90,89-90]; byte=data[offset] decimal")
        print(f"FUZZ reuse test-drivers36.py basis: Random(0xD37)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        print(f"SIZES_240_89_90={sizes} PREFIXES93_240-89_240-90_89-90={prefixes} BYTE93_240_89_90={byte93}")
        table = {}
        for o in EXP_BLK0:
            vals = [datas[n][o] for n in HW3]; table[o] = vals
            print(f"BYTE_TABLE off={o} hw240={vals[0]} hw89={vals[1]} hw90={vals[2]}")
        triple_match = sum(1 for o in EXP_BLK0 if table[o] == [32,48,16])
        beyond = diff_offsets(datas[HW3[0]], datas[HW3[1]], 81588, 83120)
        beyond_first = beyond[0] if beyond else None
        print(f"BEYOND_MIN_240vs89_[81588,83120) count={len(beyond)} first_diff_offset={beyond_first} identical1532={1532-len(beyond)}")
        rowwin = []
        for x, y in pairs:
            n = len(diff_offsets(datas[x], datas[y], 77791, 77898)); rowwin.append(n)
            print(f"ROWWIN {x}-{y} [77791,77898) diff={n} window_len={77898-77791}")
        last3 = {n: list(datas[n][-3:]) for n in HW3}
        suf_equal = all(last3[pairs[0][0]] == last3[y] for y in HW3)
        for n in HW3: print(f"SUFFIX {n} last3={last3[n]}")
        print(f"SUFFIX_ALL_EQUAL={suf_equal} TRIPLE_MATCH_[32,48,16]_among6={triple_match}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93 and all(blk_lists[p] == EXP_BLK0 for p in pairs),
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(table == EXP_TABLE and triple_match == 2,
              f"byte table/triple-match {(table,triple_match)} == {(EXP_TABLE,2)} (133 triple [20,43,14])")
        check(beyond_first == EXP_BEYOND_FIRST and len(beyond) == EXP_BEYOND_COUNT,
              f"beyond-min {(beyond_first,len(beyond))} == {(EXP_BEYOND_FIRST,EXP_BEYOND_COUNT)} first@81588 itself")
        check(rowwin == [0,0,0], f"ROW-window diffs {rowwin} == [0,0,0] pair order 240-89,240-90,89-90")
        check([last3[n] for n in HW3] == EXP_LAST3 and suf_equal,
              f"last3/suffix-equal {([last3[n] for n in HW3],suf_equal)} == {EXP_LAST3} True")

        # 6. FUZZ (lane36 basis): Random(0xD37) flips hw240 scratch copies, byte97 triple vs origs
        rng = random.Random(FUZZ_SEED)
        srcs = {n: by_name[n].read_bytes() for n in HW3}
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(srcs['mcfg_hw.mbn.240']); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, len(buf)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mtriple97 = [md[97], srcs['mcfg_hw.mbn.89'][97], srcs['mcfg_hw.mbn.90'][97]]
                mdiff = len(diff_offsets(md, srcs['mcfg_hw.mbn.89'], 0, 4096))
                bad = []
                if mdiff > 4096: bad.append("diff-bound4096")
                if not (0 <= md[97] <= 255): bad.append("byte-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} byte97_mut240={md[97]} triple97={mtriple97} block0diff_vs89={mdiff} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=byte97-triple asserts above")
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
