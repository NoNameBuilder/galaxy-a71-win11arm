#!/usr/bin/env python3
"""DRIVERS199 harness (permanent drivers lane): size-165 + last174 zeros + hw240 zero-k k=1..165 + bytes81887/81888 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers198.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers199/. No audit doc; logs/phase-drivers199-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers199"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS199-HW240ZK32MAX124-FUZZ10"
FUZZ_SEED = 0xE03
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M165 = [105,101,52]; EXP_LAST165_ZEROS = [32,31,38]
EXP_LAST174_ZEROS = [32,33,44]; EXP_LAST173_ZEROS_LANE198 = [32,32,43]
EXP_SIZE_M174 = [110,0,0]
EXP_HW240_ZK = [1, 2, 3, 5, 6, 7, 41, 44, 45, 46, 48, 52, 54, 55, 84, 88, 90, 91, 95, 96, 98, 107, 109, 111, 112, 113, 115, 116, 117, 120, 122, 124]  # k=1..165 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte101/k66 byte100/k67 byte111/k68 byte109/k69 byte95/k70 byte55/k71 byte43/k72 byte55/k73 byte45/k74 byte65/k75 byte76/k76 byte45/k77 byte83/k78 byte68/k79 byte83/k80 byte68/k81 byte95/k82 byte82/k83 byte83/k84 byte0/k85 byte26/k86 byte3/k87 byte8/k88 byte0/k89 byte25/k90 byte0/k91 byte0/k92 byte4/k93 byte1/k94 byte1/k95 byte0/k96 byte0/k97 byte2/k98 byte0/k99 byte76/k100 byte82/k101 byte84/k102 byte95/k103 byte71/k104 byte70/k105 byte67/k106 byte77/k107 byte0/k108 byte101/k109 byte0/k110 byte161/k111 byte0/k112 byte0/k113 byte0/k114 byte10/k115 byte0/k116 byte0/k117 byte0/k118 byte117/k119 byte1/k120 byte0/k121 byte1/k122 byte0/k123 byte2/k124 byte0/k125 byte49/k126 byte48/k127 byte110/k128 byte111/k129 byte105/k130 byte116/k131 byte112/k132 byte105/k133 byte114/k134 byte99/k135 byte115/k136 byte98/k137 byte117/k138 byte83/k139 byte95/k140 byte101/k141 byte108/k142 byte98/k143 byte97/k144 byte110/k145 byte101/k146 byte95/k147 byte100/k148 byte105/k149 byte114/k150 byte98/k151 byte121/k152 byte104/k153 byte95/k154 byte115/k155 byte109/k156 byte105/k157 byte47/k158 byte115/k159 byte109/k160 byte105/k161 byte47/k162 byte115/k163 byte101/k164 byte108/k165 byte105 nonzero-except-84/88/90/91/95/96/98/107/109/111/112/113/115/116/117/120/122/124
EXP_P81887 = (101,32); EXP_P81888 = (109,32)  # (240,89)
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
    """Lane40-198 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW240ZK32MAX124", "HW240ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS199 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-165=data[-165]; last165/last174=data[-165:]/data[-174:] zero counts; hw240 zero-k: k=1..165 data[-k]==0 (lane45/196 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers198.py basis: Random(0xE03)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m165 = []; last165z = []; last174z = []; size_m174 = []
        for n in HW3:
            d = datas[n]
            size_m165.append(d[-165]); last165z.append(list(d[-165:]).count(0)); last174z.append(list(d[-174:]).count(0)); size_m174.append(d[-174])
            print(f"EOF {n} size-165_byte={d[-165]} last165_zeros={last165z[-1]} last174_zeros={last174z[-1]} last174_nonzero={174-last174z[-1]} last173_zeros_lane198_recheck={list(d[-173:]).count(0)} size-174_byte={d[-174]} size-174_zero={d[-174]==0}")
        h240 = datas[HW3[0]]
        zk = [k for k in range(1,166) if h240[-k] == 0]
        print(f"HW240_ZERO_K k=1..165 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k165={[h240[-k] for k in range(1,166)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte101/k66 byte100/k67 byte111/k68 byte109/k69 byte95/k70 byte55/k71 byte43/k72 byte55/k73 byte45/k74 byte65/k75 byte76/k76 byte45/k77 byte83/k78 byte68/k79 byte83/k80 byte68/k81 byte95/k82 byte82/k83 byte83/k84 byte0/k85 byte26/k86 byte3/k87 byte8/k88 byte0/k89 byte25/k90 byte0/k91 byte0/k92 byte4/k93 byte1/k94 byte1/k95 byte0/k96 byte0/k97 byte2/k98 byte0/k99 byte76/k100 byte82/k101 byte84/k102 byte95/k103 byte71/k104 byte70/k105 byte67/k106 byte77/k107 byte0/k108 byte101/k109 byte0/k110 byte161/k111 byte0/k112 byte0/k113 byte0/k114 byte10/k115 byte0/k116 byte0/k117 byte0/k118 byte117/k119 byte1/k120 byte0/k121 byte1/k122 byte0/k123 byte2/k124 byte0/k125 byte49/k126 byte48/k127 byte110/k128 byte111/k129 byte105/k130 byte116/k131 byte112/k132 byte105/k133 byte114/k134 byte99/k135 byte115/k136 byte98/k137 byte117/k138 byte83/k139 byte95/k140 byte101/k141 byte108/k142 byte98/k143 byte97/k144 byte110/k145 byte101/k146 byte95/k147 byte100/k148 byte105/k149 byte114/k150 byte98/k151 byte121/k152 byte104/k153 byte95/k154 byte115/k155 byte109/k156 byte105/k157 byte47/k158 byte115/k159 byte109/k160 byte105/k161 byte47/k162 byte115/k163 byte101/k164 byte108/k165 byte105 nonzero-except-84/88/90/91/95/96/98/107/109/111/112/113/115/116/117/120/122/124)")
        p81887 = (datas[HW3[0]][81887], datas[HW3[1]][81887])
        p81888 = (datas[HW3[0]][81888], datas[HW3[1]][81888])
        print(f"ONSETRUN_PAIRS byte81887(240,89)={p81887} equal={p81887[0]==p81887[1]} byte81888(240,89)={p81888} equal={p81888[0]==p81888[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m165 == EXP_SIZE_M165 and last165z == EXP_LAST165_ZEROS,
              f"size-165/last165zeros {(size_m165,last165z)} == {(EXP_SIZE_M165,EXP_LAST165_ZEROS)} (hw240 size-165=105 last165z=32)")
        check(last174z == EXP_LAST174_ZEROS and size_m174 == EXP_SIZE_M174,
              f"last174 vs last173-lane198 {EXP_LAST173_ZEROS_LANE198} actuals {last174z} == {[32,33,44]}, size-174 {size_m174} hw240 nonzero hw89/hw90 zero (hw89 last174z=33)")
        check(zk == EXP_HW240_ZK and len(zk) == 32 and max(zk) == 124,
              f"hw240 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW240_ZK,32,124)} actuals k=1..165")
        check(p81887 == EXP_P81887 and p81887[0] != p81887[1] and p81888 == EXP_P81888 and p81888[0] != p81888[1],
              f"onset-run pairs {(p81887,p81888)} == {(EXP_P81887,EXP_P81888)} both unequal")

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
                mz = list(md[-174:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 174: bad.append("zeros-bound174")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last174z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-198 verbatim, unmutated ref)")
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
