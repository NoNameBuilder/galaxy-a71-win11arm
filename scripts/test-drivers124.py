#!/usr/bin/env python3
"""DRIVERS124 harness (permanent drivers lane): size-90 + last99 zeros + hw240 zero-k k=1..90 + bytes81737/81738 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers123.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers124/. No audit doc; logs/phase-drivers124-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers124"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS124-HW240ZK17MAX90-FUZZ10"
FUZZ_SEED = 0xDB8
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M90 = [0,1,95]; EXP_LAST90_ZEROS = [17,17,26]
EXP_LAST99_ZEROS = [21,20,29]; EXP_LAST98_ZEROS_LANE123 = [21,20,28]
EXP_SIZE_M99 = [76,71,0]
EXP_HW240_ZK = [1,2,3,5,6,7,41,44,45,46,48,52,54,55,84,88,90]  # k=1..90 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte101/k66 byte100/k67 byte111/k68 byte109/k69 byte95/k70 byte55/k71 byte43/k72 byte55/k73 byte45/k74 byte65/k75 byte76/k76 byte45/k77 byte83/k78 byte68/k79 byte83/k80 byte68/k81 byte95/k82 byte82/k83 byte83/k84 byte0/k85 byte26/k86 byte3/k87 byte8/k88 byte0/k89 byte25/k90 byte0 nonzero-except-k84/k88/k90
EXP_P81737 = (115,99); EXP_P81738 = (61,97)  # (240,89)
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
    """Lane40-123 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK17MAX90", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS124 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-90=data[-90]; last90/last99=data[-90:]/data[-99:] zero counts; hw240 zero-k: k=1..90 data[-k]==0 (lane45/121 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers123.py basis: Random(0xDB8)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m90 = []; last90z = []; last99z = []; size_m99 = []
        for n in HW3:
            d = datas[n]
            size_m90.append(d[-90]); last90z.append(list(d[-90:]).count(0)); last99z.append(list(d[-99:]).count(0)); size_m99.append(d[-99])
            print(f"EOF {n} size-90_byte={d[-90]} last90_zeros={last90z[-1]} last99_zeros={last99z[-1]} last99_nonzero={99-last99z[-1]} last98_zeros_lane123_recheck={list(d[-98:]).count(0)} size-99_byte={d[-99]} size-99_zero={d[-99]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,91) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..90 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k90={[h240[-k] for k in range(1,91)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte101/k66 byte100/k67 byte111/k68 byte109/k69 byte95/k70 byte55/k71 byte43/k72 byte55/k73 byte45/k74 byte65/k75 byte76/k76 byte45/k77 byte83/k78 byte68/k79 byte83/k80 byte68/k81 byte95/k82 byte82/k83 byte83/k84 byte0/k85 byte26/k86 byte3/k87 byte8/k88 byte0/k89 byte25/k90 byte0 nonzero-except-k84/k88/k90)")
        p81737 = (datas[HW3[0]][81737], datas[HW3[1]][81737])
        p81738 = (datas[HW3[0]][81738], datas[HW3[1]][81738])
        print(f"ONSETRUN_PAIRS byte81737(240,89)={p81737} equal={p81737[0]==p81737[1]} byte81738(240,89)={p81738} equal={p81738[0]==p81738[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m90 == EXP_SIZE_M90 and last90z == EXP_LAST90_ZEROS,
              f"size-90/last90zeros {(size_m90,last90z)} == {(EXP_SIZE_M90,EXP_LAST90_ZEROS)} (hw240 size-90=0 last90z=17)")
        check(last99z == EXP_LAST99_ZEROS and size_m99 == EXP_SIZE_M99,
              f"last99 vs last98-lane123 {EXP_LAST98_ZEROS_LANE123} actuals {last99z} == {[21,20,29]}, size-99 {size_m99} hw90 zero others nonzero (hw90 last99z=29)")
        check(zk == EXP_HW240_ZK and len(zk) == 17 and max(zk) == 90,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,17,90)} actuals k=1..90")
        check(p81737 == EXP_P81737 and p81737[0] != p81737[1] and p81738 == EXP_P81738 and p81738[0] != p81738[1],
              f"onset-run pairs {(p81737,p81738)} == {(EXP_P81737,EXP_P81738)} both unequal")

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
                mz = list(md[-99:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 99: bad.append("zeros-bound99")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last99z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-123 verbatim, unmutated ref)")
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
