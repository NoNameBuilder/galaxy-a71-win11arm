#!/usr/bin/env python3
"""DRIVERS32 harness (permanent drivers lane): hw3 carrier-match OFFSET lists pairwise + whole-file common-prefix + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers31.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded offset-list len, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers32/. No audit doc; logs/phase-drivers32-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers32"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS32-OFFSETS157-EQUAL-PFX93-FUZZ10"
FUZZ_SEED = 0xD32
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SIZES = [83120,88920,81588]
EXP_PREFIXES = [93,93,93]  # 240-89,240-90,89-90
EXP_TEST_OFF, EXP_ROW_OFF = 12834, 77791
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def matches(data_bytes):
    """Lane29/30/31 quoted regex finditer whole latin-1: [(startOffset,value)] offset order."""
    return [(m.start(), m.group(1)) for m in re.finditer(r'carrier_name="([^"]*)"', data_bytes.decode('latin-1'))]
def common_prefix(a, b):
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("OFFSETS157-EQUAL", "OFFSETS99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS32 ROOT vendor/drivers (read-only)")
        print('OFFSET_METHOD lane29/31 finditer quoted regex whole latin-1 match-start offsets; PREFIX byte-compare while-equal count capped min(lenA,lenB)')
        print(f"FUZZ reuse test-drivers31.py basis: Random(0xD32)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw3 offsets/prefix/anchors
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        datas = {}; offs = {}; vallists = {}
        for name in HW3:
            d = by_name[name].read_bytes(); datas[name] = d
            ms = matches(d); offs[name] = [o for o, _ in ms]; vallists[name] = [v for _, v in ms]
            print(f"HW {name} size={len(d)} quoted={len(ms)} distinct={len(set(vallists[name]))} first={ms[0]} last={ms[-1]}")
        a, b, c = HW3
        pairs = [(a,b),(a,c),(b,c)]
        eq_info = []
        firstdiff = None
        for x, y in pairs:
            eq = offs[x] == offs[y]; eq_info.append((x, y, eq))
            print(f"OFFSETPAIR {x}&{y} len={len(offs[x])}/{len(offs[y])} list_equal={eq}")
            if not eq and firstdiff is None:
                for i, (ox, oy) in enumerate(zip(offs[x], offs[y])):
                    if ox != oy: firstdiff = (x, y, i, ox, oy); break
        print(f"FIRST_DIFF_OFFSET={firstdiff if firstdiff else 'NONE-all-equal'}")
        sizes = [len(datas[n]) for n in HW3]
        prefixes = [common_prefix(datas[x], datas[y]) for x, y in pairs]
        maxpfx = max(prefixes); maxpairs = [(pairs[i][0], pairs[i][1]) for i, v in enumerate(prefixes) if v == maxpfx]
        print(f"SIZES {sizes} PREFIXES_240-89={prefixes[0]} 240-90={prefixes[1]} 89-90={prefixes[2]} MAX_PREFIX={maxpfx} pairs={maxpairs}")
        anchor = {}
        for val in ('TEST','ROW'):
            anchor[val] = {n: [o for o, v in ms] if False else [o for o, v in matches(datas[n]) if v == val] for n in HW3}
            print(f"ANCHOR {val} offsets_per_file={anchor[val]} all_equal={len(set(tuple(v) for v in anchor[val].values()))==1}")
        check(all(len(offs[n]) == 157 and len(set(vallists[n])) == 111 for n in HW3),
              f"hw3 quoted157/distinct111 {[(len(offs[n]),len(set(vallists[n]))) for n in HW3]} drift headline")
        check(all(eq for _,_,eq in eq_info) and firstdiff is None,
              f"offset list equality {eq_info} firstdiff={firstdiff} == all-equal NONE")
        check(sizes == EXP_SIZES and prefixes == EXP_PREFIXES,
              f"sizes/prefixes {(sizes,prefixes)} == {(EXP_SIZES,EXP_PREFIXES)} maxpair={maxpairs}")
        check(anchor['TEST'] == {n:[EXP_TEST_OFF] for n in HW3} and anchor['ROW'] == {n:[EXP_ROW_OFF] for n in HW3},
              f"anchors TEST/ROW {anchor} == {EXP_TEST_OFF}/{EXP_ROW_OFF} each (match-start quoted-regex method)")

        # 5. FUZZ (lane31 basis): Random(0xD32) flips hw240 whole scratch copies
        rng = random.Random(FUZZ_SEED)
        src = by_name['mcfg_hw.mbn.240'].read_bytes()
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src); offs_f = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, len(buf)); offs_f.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mms = matches(cp_path.read_bytes())
                bad = []
                if len(mms) > 200: bad.append("len-bound200")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs_f)} offset_list_len={len(mms)} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=offset-len157 asserts above")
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
