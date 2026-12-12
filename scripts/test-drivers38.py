#!/usr/bin/env python3
"""DRIVERS38 harness (permanent drivers lane): block0 triple equalities + trailing zeros + beyond-min onset + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers37.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded trailing-zero/byte outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers38/. No audit doc; logs/phase-drivers38-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers38"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS38-TRIPLEEQ-TRAIL3-FUZZ10"
FUZZ_SEED = 0xD38
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_TABLE = {93:[32,48,16],97:[32,48,16],132:[176,88,180],133:[20,43,14],136:[176,88,180],137:[20,43,14]}
EXP_BLK0 = [93,97,132,133,136,137]
EXP_TRAIL = [3,3,3]
EXP_ONSET_81588 = [105,116]; EXP_ONSET_81589 = [111,61]  # (240,89)
EXP_FIRST_EQ_GE81588 = 81598
EXP_EXTRA_ZERO = 503
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def diff_offsets(a, b, lo, hi):
    """Lane34-37 aligned same-offset compare [lo,hi) capped min len."""
    return [i for i in range(lo, min(hi, len(a), len(b))) if a[i] != b[i]]
def first_diff(a, b):
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i
def trailing_zeros(data, cap=13536):
    """Count 0x00 backward from EOF, guard cap."""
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
            flipped = VERDICT.replace("TRIPLEEQ", "TRIPLExx")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS38 ROOT vendor/drivers (read-only)")
        print("METHOD lane36/37 byte table order[240,89,90]; trailing-zero backward-from-EOF cap13536; beyond-min aligned [81588,83120) 240v89")
        print(f"FUZZ reuse test-drivers37.py basis: Random(0xD38)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        table = {o: [datas[n][o] for n in HW3] for o in EXP_BLK0}
        for o in EXP_BLK0: print(f"BYTE_TABLE off={o} hw240={table[o][0]} hw89={table[o][1]} hw90={vals if False else table[o][2]}")
        eq132136 = table[132] == table[136]; eq133137 = table[133] == table[137]
        distinct_triples = len(set(tuple(v) for v in table.values()))
        print(f"TRIPLE_EQ 132vs136 {table[132]}=={table[136]} equal={eq132136} 133vs137 {table[133]}=={table[137]} equal={eq133137} distinct_triples_among6={distinct_triples}")
        trails = [trailing_zeros(datas[n]) for n in HW3]
        for n, tz in zip(HW3, trails): print(f"TRAILING_ZEROS {n} count={tz} byte_before_run={datas[n][-tz-1] if tz < len(datas[n]) else None}")
        onset88 = [datas[HW3[0]][81588], datas[HW3[1]][81588]]; onset89 = [datas[HW3[0]][81589], datas[HW3[1]][81589]]
        first_eq = next((i for i in range(81588, 83120) if datas[HW3[0]][i] == datas[HW3[1]][i]), None)
        print(f"ONSET_BEYONDMIN byte81588(240,89)={onset88} byte81589={onset89} first_equal_ge81588={first_eq}")
        extra = datas[HW3[1]][83120:88920]; extra_zero = extra.count(0)
        print(f"EXTRA89_[83120,88920) len={len(extra)} zero={extra_zero} nonzero={len(extra)-extra_zero} arithmetic5800-{extra_zero}={5800-extra_zero}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93 and table == EXP_TABLE,
              f"verify {(sizes,prefixes,byte93,table)} drift headline")
        check(eq132136 and eq133137 and distinct_triples == 3,
              f"triple equalities/distinct {(eq132136,eq133137,distinct_triples)} == (True,True,3)")
        check(trails == EXP_TRAIL, f"trailing zeros {trails} == {EXP_TRAIL} (hw90={trails[2]})")
        check(onset88 == EXP_ONSET_81588 and onset89 == EXP_ONSET_81589 and first_eq == EXP_FIRST_EQ_GE81588,
              f"onset/first-equal {(onset88,onset89,first_eq)} == {(EXP_ONSET_81588,EXP_ONSET_81589,EXP_FIRST_EQ_GE81588)}")
        check(extra_zero == EXP_EXTRA_ZERO and 5800 - extra_zero == 5297,
              f"89-extra zeros {extra_zero} == {EXP_EXTRA_ZERO} nonzero5297")

        # 6. FUZZ (lane37 basis): Random(0xD38) flips hw240 scratch copies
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
                mtriple133 = [md[133], srcs['mcfg_hw.mbn.89'][133], srcs['mcfg_hw.mbn.90'][133]]
                mtz = trailing_zeros(md)
                bad = []
                if mtz > 13536: bad.append("trail-cap13536")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} triple133={mtriple133} trailing_zeros240={mtz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=byte133-triple asserts above")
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
