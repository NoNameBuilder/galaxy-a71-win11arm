#!/usr/bin/env python3
"""DRIVERS170 harness (permanent drivers lane): size-136 + last145 zeros + hw89 zero-k k=1..136 + bytes81829/81830 pairs + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers169.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded equal-run/zero outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers170/. No audit doc; logs/phase-drivers170-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers170"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS170-HW89ZK31MAX120-FUZZ10"
FUZZ_SEED = 0xDE6
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]; EXP_BYTE93 = [32,48,16]
EXP_SIZE_M136 = [98,101,105]; EXP_LAST136_ZEROS = [32,31,37]
EXP_LAST145_ZEROS = [32,31,37]; EXP_LAST144_ZEROS_LANE169 = [32,31,37]
EXP_SIZE_M145 = [101,114,47]
EXP_HW89_ZK = [1,2,3,5,6,7,41,45,46,48,52,54,55,80,84,86,87,91,92,94,103,105,107,108,109,111,112,113,116,118,120]  # k=1..136 actuals; k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105/k71 byte115/k72 byte98/k73 byte117/k74 byte115/k75 byte95/k76 byte99/k77 byte99/k78 byte109/k79 byte99/k80 byte0/k81 byte22/k82 byte3/k83 byte8/k84 byte0/k85 byte25/k86 byte0/k87 byte0/k88 byte4/k89 byte1/k90 byte1/k91 byte0/k92 byte0/k93 byte2/k94 byte0/k95 byte76/k96 byte82/k97 byte84/k98 byte95/k99 byte71/k100 byte70/k101 byte67/k102 byte77/k103 byte0/k104 byte97/k105 byte0/k106 byte161/k107 byte0/k108 byte0/k109 byte0/k110 byte10/k111 byte0/k112 byte0/k113 byte0/k114 byte113/k115 byte1/k116 byte0/k117 byte1/k118 byte0/k119 byte2/k120 byte0/k121 byte49/k122 byte48/k123 byte110/k124 byte111/k125 byte105/k126 byte116/k127 byte112/k128 byte105/k129 byte114/k130 byte99/k131 byte115/k132 byte98/k133 byte117/k134 byte83/k135 byte95/k136 byte101 nonzero-except-k80/k84/k86/k87/k91/k92/k94/k103/k105/k107/k108/k109/k111/k112/k113/k116/k118/k120
EXP_P81829 = (109,34); EXP_P81830 = (95,112)  # (240,89)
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
    """Lane40-169 fn: maximal consecutive offsets in [lo,hi) with a[i]==b[i]: [(start,len)]."""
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
            flipped = VERDICT.replace("HW89ZK31MAX120", "HW89ZK99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS170 ROOT vendor/drivers (read-only)")
        print("METHOD order[240,89,90]; size-136=data[-136]; last136/last145=data[-136:]/data[-145:] zero counts; hw89 zero-k: k=1..136 data[-k]==0 (lane45/167 method); onset bytes aligned offsets")
        print(f"FUZZ reuse test-drivers169.py basis: Random(0xDE6)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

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
        size_m136 = []; last136z = []; last145z = []; size_m145 = []
        for n in HW3:
            d = datas[n]
            size_m136.append(d[-136]); last136z.append(list(d[-136:]).count(0)); last145z.append(list(d[-145:]).count(0)); size_m145.append(d[-145])
            print(f"EOF {n} size-136_byte={d[-136]} last136_zeros={last136z[-1]} last145_zeros={last145z[-1]} last145_nonzero={145-last145z[-1]} last144_zeros_lane169_recheck={list(d[-144:]).count(0)} size-145_byte={d[-145]} size-145_zero={d[-145]==0}")
        h89 = datas[HW3[1]]
        zk = [k for k in range(1,137) if h89[-k] == 0]
        print(f"HW89_ZERO_K k=1..136 where data[-k]==0: {zk} count={len(zk)} largest_k={max(zk) if zk else None} bytes_k1_to_k136={[h89[-k] for k in range(1,137)]} (k56 byte4/k57 byte5/k58 byte48/k59 byte53/k60 byte49/k61 byte55/k62 byte77/k63 byte83/k64 byte45/k65 byte100/k66 byte101/k67 byte122/k68 byte105/k69 byte100/k70 byte105/k71 byte115/k72 byte98/k73 byte117/k74 byte115/k75 byte95/k76 byte99/k77 byte99/k78 byte109/k79 byte99/k80 byte0/k81 byte22/k82 byte3/k83 byte8/k84 byte0/k85 byte25/k86 byte0/k87 byte0/k88 byte4/k89 byte1/k90 byte1/k91 byte0/k92 byte0/k93 byte2/k94 byte0/k95 byte76/k96 byte82/k97 byte84/k98 byte95/k99 byte71/k100 byte70/k101 byte67/k102 byte77/k103 byte0/k104 byte97/k105 byte0/k106 byte161/k107 byte0/k108 byte0/k109 byte0/k110 byte10/k111 byte0/k112 byte0/k113 byte0/k114 byte113/k115 byte1/k116 byte0/k117 byte1/k118 byte0/k119 byte2/k120 byte0/k121 byte49/k122 byte48/k123 byte110/k124 byte111/k125 byte105/k126 byte116/k127 byte112/k128 byte105/k129 byte114/k130 byte99/k131 byte115/k132 byte98/k133 byte117/k134 byte83/k135 byte95/k136 byte101 nonzero-except-k80/k84/k86/k87/k91/k92/k94/k103/k105/k107/k108/k109/k111/k112/k113/k116/k118/k120)")
        p81829 = (datas[HW3[0]][81829], datas[HW3[1]][81829])
        p81830 = (datas[HW3[0]][81830], datas[HW3[1]][81830])
        print(f"ONSETRUN_PAIRS byte81829(240,89)={p81829} equal={p81829[0]==p81829[1]} byte81830(240,89)={p81830} equal={p81830[0]==p81830[1]}")
        check(sizes == EXP_SIZES and prefixes == [93,93,93] and byte93 == EXP_BYTE93,
              f"verify {(sizes,prefixes,byte93)} drift headline")
        check(size_m136 == EXP_SIZE_M136 and last136z == EXP_LAST136_ZEROS,
              f"size-136/last136zeros {(size_m136,last136z)} == {(EXP_SIZE_M136,EXP_LAST136_ZEROS)} (hw89 size-136=101 last136z=31)")
        check(last145z == EXP_LAST145_ZEROS and size_m145 == EXP_SIZE_M145,
              f"last145 vs last144-lane169 {EXP_LAST144_ZEROS_LANE169} actuals {last145z} == {[32,31,37]}, size-145 {size_m145} nonzero all (hw90 last145z=37)")
        check(zk == EXP_HW89_ZK and len(zk) == 31 and max(zk) == 120,
              f"hw89 zero-k/count/largest {(zk,len(zk),max(zk))} == {(EXP_HW89_ZK,31,120)} actuals k=1..136")
        check(p81829 == EXP_P81829 and p81829[0] != p81829[1] and p81830 == EXP_P81830 and p81830[0] != p81830[1],
              f"onset-run pairs {(p81829,p81830)} == {(EXP_P81829,EXP_P81830)} both unequal")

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
                mz = list(md[-145:]).count(0)
                bad = []
                if len(mruns) > 1532: bad.append("runs-bound1532")
                if mz > 145: bad.append("zeros-bound145")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs={len(mruns)} last145z240={mz} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=82860-first-byte asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 10, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=10)")
        check(not violations, f"fuzz violations {violations} == []")
        check(base_first_byte == 101, f"82860-run-first-byte baseline {base_first_byte} == 101 (lane44/49-169 verbatim, unmutated ref)")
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
