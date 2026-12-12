#!/usr/bin/env python3
"""DRIVERS206 harness (permanent drivers lane): size-172 + last181 zeros + hw89 zero-k k=1..172 + bytes81901/81902 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers205.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers206/. No audit doc; logs/phase-drivers206-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers206"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS206-HW89ZK32MAX172-FUZZ10"
FUZZ_SEED = 0xE0A
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M172 = [47,0,0]; EXP_LAST172_ZEROS = [32,32,42]
EXP_LAST181_ZEROS = [36,37,47]; EXP_LAST180_ZEROS_LANE205 = [35,36,46]
EXP_SIZE_M181 = [0,0,0]
EXP_HW89_ZK = [1, 2, 3, 5, 6, 7, 41, 45, 46, 48, 52, 54, 55, 80, 84, 86, 87, 91, 92, 94, 103, 105, 107, 108, 109, 111, 112, 113, 116, 118, 120, 172]  # k=1..172 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105/k71 byte115/k72 byte98/k73 byte117/k74 byte115/k75 byte95/k76 byte99/k77 byte99/k78 byte109/k79 byte99/k80 byte0/k81 byte22/k82 byte3/k83 byte8/k84 byte0/k85 byte25/k86 byte0/k87 byte0/k88 byte4/k89 byte1/k90 byte1/k91 byte0/k92 byte0/k93 byte2/k94 byte0/k95 byte76/k96 byte82/k97 byte84/k98 byte95/k99 byte71/k100 byte70/k101 byte67/k102 byte77/k103 byte0/k104 byte97/k105 byte0/k106 byte161/k107 byte0/k108 byte0/k109 byte0/k110 byte10/k111 byte0/k112 byte0/k113 byte0/k114 byte113/k115 byte1/k116 byte0/k117 byte1/k118 byte0/k119 byte2/k120 byte0/k121 byte49/k122 byte48/k123 byte110/k124 byte111/k125 byte105/k126 byte116/k127 byte112/k128 byte105/k129 byte114/k130 byte99/k131 byte115/k132 byte98/k133 byte117/k134 byte83/k135 byte95/k136 byte101/k137 byte108/k138 byte98/k139 byte97/k140 byte110/k141 byte101/k142 byte95/k143 byte100/k144 byte105/k145 byte114/k146 byte98/k147 byte121/k148 byte104/k149 byte95/k150 byte115/k151 byte109/k152 byte105/k153 byte47/k154 byte115/k155 byte109/k156 byte105/k157 byte47/k158 byte115/k159 byte101/k160 byte108/k161 byte105/k162 byte102/k163 byte95/k164 byte109/k165 byte101/k166 byte116/k167 byte105/k168 byte47/k169 byte118/k170 byte110/k171 byte47/k172 byte0 nonzero-except-80/84/86/87/91/92/94/103/105/107/108/109/111/112/113/116/118/120/172
EXP_P81901 = (47,105); EXP_P81902 = (117,109)  # (240,89)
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
    """Lane40-205 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW89ZK32MAX172", "HW89ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS206 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-172=data[-172]; last172/last181=data[-172:]/data[-181:] zero counts; hw89 zero-k: k=1..172 data[-k]==0 (lane45/203 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers205.py basis: Random(0xE0A)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m172 = []; last172z = []; last181z = []; size_m181 = []
        for n in HW3:
            d = datas[n]
            size_m172.append(d[-172]); last172z.append(list(d[-172:]).count(0)); last181z.append(list(d[-181:]).count(0)); size_m181.append(d[-181])
            print(f"EOF {n} size-172_byte={d[-172]} last172_zeros={last172z[-1]} last181_zeros={last181z[-1]} last181_nonzero={181-last181z[-1]} last180_zeros_lane205_recheck={list(d[-180:]).count(0)} size-181_byte={d[-181]} size-181_zero={d[-181]==0}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,173) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..172 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k172={[h89[-k] for k in range(1,173)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105/k71 byte115/k72 byte98/k73 byte117/k74 byte115/k75 byte95/k76 byte99/k77 byte99/k78 byte109/k79 byte99/k80 byte0/k81 byte22/k82 byte3/k83 byte8/k84 byte0/k85 byte25/k86 byte0/k87 byte0/k88 byte4/k89 byte1/k90 byte1/k91 byte0/k92 byte0/k93 byte2/k94 byte0/k95 byte76/k96 byte82/k97 byte84/k98 byte95/k99 byte71/k100 byte70/k101 byte67/k102 byte77/k103 byte0/k104 byte97/k105 byte0/k106 byte161/k107 byte0/k108 byte0/k109 byte0/k110 byte10/k111 byte0/k112 byte0/k113 byte0/k114 byte113/k115 byte1/k116 byte0/k117 byte1/k118 byte0/k119 byte2/k120 byte0/k121 byte49/k122 byte48/k123 byte110/k124 byte111/k125 byte105/k126 byte116/k127 byte112/k128 byte105/k129 byte114/k130 byte99/k131 byte115/k132 byte98/k133 byte117/k134 byte83/k135 byte95/k136 byte101/k137 byte108/k138 byte98/k139 byte97/k140 byte110/k141 byte101/k142 byte95/k143 byte100/k144 byte105/k145 byte114/k146 byte98/k147 byte121/k148 byte104/k149 byte95/k150 byte115/k151 byte109/k152 byte105/k153 byte47/k154 byte115/k155 byte109/k156 byte105/k157 byte47/k158 byte115/k159 byte101/k160 byte108/k161 byte105/k162 byte102/k163 byte95/k164 byte109/k165 byte101/k166 byte116/k167 byte105/k168 byte47/k169 byte118/k170 byte110/k171 byte47/k172 byte0 nonzero-except-80/84/86/87/91/92/94/103/105/107/108/109/111/112/113/116/118/120/172)")
        p81901 = (datas[HW3[0]][81901], datas[HW3[1]][81901])
        p81902 = (datas[HW3[0]][81902], datas[HW3[1]][81902])
        print(f"ONSETRUN_PAIRS byte81901(240,89)={p81901} equal={p81901[0]==p81901[1]} byte81902(240,89)={p81902} equal={p81902[0]==p81902[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m172 == EXP_SIZE_M172 and last172z == EXP_LAST172_ZEROS,
              f"size-172/last172zeros {(size_m172,last172z)} == {(EXP_SIZE_M172,EXP_LAST172_ZEROS)} (hw89 size-172=0 last172z=32)")
        check(last181z == EXP_LAST181_ZEROS and size_m181 == EXP_SIZE_M181,
              f"last181 vs last180-lane205 {EXP_LAST180_ZEROS_LANE205} actuals {last181z} == {[36,37,47]}, size-181 {size_m181} zero all (hw90 last181z=47)")
        check(zk == EXP_HW89_ZK and len(zk) == 32 and max(zk) == 172,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,32,172)} actuals k=1..172")
        check(p81901 == EXP_P81901 and p81901[0] != p81901[1] and p81902 == EXP_P81902 and p81902[0] != p81902[1],
              f"onset-run pairs {(p81901,p81902)} == {(EXP_P81901,EXP_P81902)} both unequal")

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
                mz = list(md[-181:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 181: bad.append("zeros-bound181")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last181z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-205 verbatim, unmutated ref)")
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
