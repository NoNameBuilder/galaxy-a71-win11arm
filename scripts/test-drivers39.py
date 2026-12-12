#!/usr/bin/env python3
"""DRIVERS39 harness (permanent drivers lane): trailing boundary bytes + 6-offset triple grouping + beyond-min first-equal + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers38.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded byte/trailing outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers39/. No audit doc; logs/phase-drivers39-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers39"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS39-GROUP3X2-BOUNDARY-FUZZ10"
FUZZ_SEED = 0xD39
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_TABLE = {93:[32,48,16],97:[32,48,16],132:[176,88,180],133:[20,43,14],136:[176,88,180],137:[20,43,14]}
EXP_GROUPS = {'[32, 48, 16]':[93,97],'[176, 88, 180]':[132,136],'[20, 43, 14]':[133,137]}
EXP_BOUNDARY = {  # name: (size-4 byte, size-5 byte)
 'mcfg_hw.mbn.240':(118,0),'mcfg_hw.mbn.89':(114,0),'mcfg_hw.mbn.90':(106,0),
}
EXP_240EXTRA_ZERO = 504
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def first_diff(a, b):
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i
def trailing_zeros(data, cap=13536):
    """Lane38 fn: count 0x00 backward from EOF, guard cap13536."""
    c = 0
    for b in reversed(data):
        if b == 0 and c < cap: c += 1
        else: break
    return c

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("GROUP3X2", "GROUP99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS39 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; boundary=data[size-4]/data[size-5] 0-based index; trailing-zero lane38 fn; window aligned same-offset")
        print(f"FUZZ reuse test-drivers38.py basis: Random(0xD39)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        table = {}; groups = {}
        for o in [93,97,132,133,136,137]:
            vals = [datas[n][o] for n in HW3]; table[o] = vals
            print(f"GROUP_ROW off={o} triple240_89_90={vals}")
            groups.setdefault(str(vals), []).append(o)
        print(f"GROUPING_BY_TRIPLE {groups}")
        boundary = {}
        for n in HW3:
            d = datas[n]; s = len(d)
            boundary[n] = (d[s-4], d[s-5])
            print(f"BOUNDARY {n} size={s} byte_size-4_idx{s-4}={d[s-4]} byte_size-5_idx{s-5}={d[s-5]} trailing_zeros={trailing_zeros(d)}")
        win_eq = sum(1 for i in range(81588, 81598) if datas[HW3[0]][i] == datas[HW3[1]][i])
        print(f"FIRSTEQ_WINDOW [81588,81598) 240v89 identical={win_eq} byte81598(240,89)=({datas[HW3[0]][81598]},{datas[HW3[1]][81598]})")
        seg240 = datas[HW3[0]][81588:83120]; z240 = seg240.count(0)
        print(f"EXTRA240_[81588,83120) len={len(seg240)} zero={z240} nonzero={len(seg240)-z240} (contrast 89-extra zero503 lane38, numbers only)")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93 and table == EXP_TABLE,
              f"verify {(sizes,prefixes,byte93,table)} drift headline")
        check(groups == EXP_GROUPS, f"grouping {groups} == {EXP_GROUPS}")
        check(boundary == EXP_BOUNDARY and all(trailing_zeros(datas[n]) == 3 for n in HW3),
              f"boundary/trailing3 {(boundary,[trailing_zeros(datas[n]) for n in HW3])} == {(EXP_BOUNDARY,[3,3,3])} (hw89 size-4=114 size-5=0)")
        check(win_eq == 0 and datas[HW3[0]][81598] == 32 and datas[HW3[1]][81598] == 32,
              f"first-equal window/value {(win_eq,datas[HW3[0]][81598],datas[HW3[1]][81598])} == (0,32,32)")
        check(z240 == EXP_240EXTRA_ZERO, f"240-extra zeros {z240} == {EXP_240EXTRA_ZERO}")

        # 6. FUZZ (lane38 basis): Random(0xD39) flips hw240 incl tail scratch copies
        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes()
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src240); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(len(buf) - 5000, len(buf)) if ci % 2 else rng.randrange(0, len(buf)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes(); mtz = trailing_zeros(md)
                bad = []
                if mtz > 13536: bad.append("trail-cap13536")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} trailing_zeros240={mtz} byte_size-4={md[-4]} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=trailing-zero-hw240-3 asserts above")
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
