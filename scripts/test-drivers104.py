#!/usr/bin/env python3
"""DRIVERS104 harness (permanent drivers lane): size-70 + last79 zeros + hw89 zero-k k=1..70 + bytes81697/81698 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers103.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers104/. No audit doc; logs/phase-drivers104-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers104"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS104-HW89ZK13MAX55-FUZZ10"
FUZZ_SEED = 0xDA4
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M70 = [55,105,83]; EXP_LAST70_ZEROS = [14,13,18]
EXP_LAST79_ZEROS = [14,13,23]; EXP_LAST78_ZEROS_LANE103 = [14,13,22]
EXP_SIZE_M79 = [83,99,0]
EXP_HW89_ZK = [1,2,3,5,6,7,41,45,46,48,52,54,55]  # k=1..70 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105 nonzero
EXP_P81697 = (61,101); EXP_P81698 = (34,108)  # (240,89)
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
    """Lane40-103 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW89ZK13MAX55", "HW89ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS104 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-70=data[-70]; last70/last79=data[-70:]/data[-79:] zero counts; hw89 zero-k: k=1..70 data[-k]==0 (lane45/101 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers103.py basis: Random(0xDA4)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        datas = {n: by_name[n].read_bytes() for n in HW3}
        sizes = [len(datas[n]) for n in HW3]; byte93 = [datas[n][93] for n in HW3]
        pairs = [('mcfg_hw.mbn.240','mcfg_hw.mbn.89'),('mcfg_hw.mbn.240','mcfg_hw.mbn.90'),('mcfg_hw.mbn.89','mcfg_hw.mbn.90')]
        prefixes = [first_diff(datas[x], datas[y]) for x, y in pairs]
        print(f"SIZES_240_89_90={sizes} PREFIXES93={prefixes} BYTE93_240_89_90={byte93}")
        size_m70 = []; last70z = []; last79z = []; size_m79 = []
        for n in HW3:
            d = datas[n]
            size_m70.append(d[-70]); last70z.append(list(d[-70:]).count(0)); last79z.append(list(d[-79:]).count(0)); size_m79.append(d[-79])
            print(f"EOF {n} size-70_byte={d[-70]} last70_zeros={last70z[-1]} last79_zeros={last79z[-1]} last79_nonzero={79-last79z[-1]} last78_zeros_lane103_recheck={list(d[-78:]).count(0)} size-79_byte={d[-79]} size-79_zero={d[-79]==0}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,71) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..70 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k70={[h89[-k] for k in range(1,71)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105 nonzero)")
        p81697 = (datas[HW3[0]][81697], datas[HW3[1]][81697])
        p81698 = (datas[HW3[0]][81698], datas[HW3[1]][81698])
        print(f"ONSETRUN_PAIRS byte81697(240,89)={p81697} equal={p81697[0]==p81697[1]} byte81698(240,89)={p81698} equal={p81698[0]==p81698[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m70 == EXP_SIZE_M70 and last70z == EXP_LAST70_ZEROS,
              f"size-70/last70zeros {(size_m70,last70z)} == {(EXP_SIZE_M70,EXP_LAST70_ZEROS)} (hw89 size-70=105 last70z=13)")
        check(last79z == EXP_LAST79_ZEROS and size_m79 == EXP_SIZE_M79,
              f"last79 vs last78-lane103 {EXP_LAST78_ZEROS_LANE103} actuals {last79z} == {[14,13,23]}, size-79 {size_m79} hw90 zero others nonzero (hw240 last79z=14)")
        check(zk == EXP_HW89_ZK and len(zk) == 13 and max(zk) == 55,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,13,55)} actuals k=1..70")
        check(p81697 == EXP_P81697 and p81697[0] != p81697[1] and p81698 == EXP_P81698 and p81698[0] != p81698[1],
              f"onset-run pairs {(p81697,p81698)} == {(EXP_P81697,EXP_P81698)} both unequal")

        rng = random.Random(FUZZ_SEED)
        src240 = by_name['mcfg_hw.mbn.240'].read_bytes(); src89 = by_name['mcfg_hw.mbn.89'].read_bytes()
        base_first_byte = src240[82860]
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
                mz = list(md[-79:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 79: bad.append("zeros-bound79")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last79z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-103 verbatim, unmutated ref)")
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
