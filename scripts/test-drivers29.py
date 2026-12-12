#!/usr/bin/env python3
"""DRIVERS29 harness (permanent drivers lane): all-231 WHOLE-FILE carrier_name census vs lane24 tail-only + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers28.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded census outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers29/. No audit doc; logs/phase-drivers29-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers29"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS29-WHOLEPOS3HW-157EA-FUZZ10"
FUZZ_SEED = 0xD29
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
EXP_POS = [('mcfg_hw.mbn.240',157),('mcfg_hw.mbn.89',157),('mcfg_hw.mbn.90',157)]
EXP_HWSW = (3,0)
EXP_DISTINCT_VALUES = 111
EXP_TOP5 = [('Claro',42),('DT',30),('Orange',21),('H3G',15),('Telefonica',15)]
EXP_TEST_TOTAL, EXP_TELE2_TOTAL = 3, 3
EXP_SEL_POS = EXP_POS  # same files/counts whole-file
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def whole_census(data_bytes):
    """Lane28 method: whole latin-1; quoted regex carrier_name=\"([^\"]*)\"; plain count carrier_name=; SelRecord substring."""
    txt = data_bytes.decode('latin-1')
    return re.findall(r'carrier_name="([^"]*)"', txt), txt.count('carrier_name='), txt.count('<SelRecord')

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("WHOLEPOS3HW", "WHOLEPOS99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS29 ROOT vendor/drivers (read-only)")
        print('WHOLE_METHOD lane28/24: whole-file latin-1 decode; quoted regex carrier_name="([^"]*)"; plain carrier_name= count; SelRecord substring CS; hw/sw by filename prefix mcfg_hw/mcfg_sw')
        print(f"FUZZ reuse test-drivers28.py basis: Random(0xD29)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. all-231 whole census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        hw240_plain = by_name['mcfg_hw.mbn.240'].read_bytes().decode('latin-1').count('carrier_name=')
        print(f"HW240_PLAIN carrier_name= whole={hw240_plain}")
        check(hw240_plain == 157, f"hw240 plain count {hw240_plain} == 157 (lane28 drift headline)")
        pos = []; selpos = []; vals_all = Counter(); carsets = {}; selcounts = {}
        hwvals = set(); swvals = set()
        for p in ver:
            car, plain, sel = whole_census(p.read_bytes())
            if car:
                pos.append((p.name, len(car))); carsets[p.name] = set(car); vals_all.update(car)
                (hwvals if p.name.lower().startswith('mcfg_hw') else swvals).update(car)
            if sel: selpos.append((p.name, sel)); selcounts[p.name] = sel
        hw_n = sum(1 for n, _ in pos if n.lower().startswith('mcfg_hw')); sw_n = sum(1 for n, _ in pos if n.lower().startswith('mcfg_sw'))
        top10 = sorted(pos, key=lambda x: (-x[1], x[0]))[:10]
        top5vals = vals_all.most_common(5)
        only_sw = sorted(swvals - hwvals)
        diff_files = sorted(set(carsets) ^ set(selcounts))
        print(f"WHOLE_CARRIER_POSITIVE files={len(pos)} hw={hw_n} sw={sw_n} list={pos}")
        print(f"WHOLE_TOP10_BY_COUNT={top10}")
        print(f"VALUES distinct={len(vals_all)} top5={top5vals} TEST_total={vals_all.get('TEST',0)} tele2-russia_total={vals_all.get('tele2-russia',0)} only_sw_values_count={len(only_sw)} only_sw_le5={only_sw[:5]}")
        print(f"SELRECORD_WHOLE positives={len(selpos)} table={selpos} hw240={selcounts.get('mcfg_hw.mbn.240')} differing_carrier_vs_sel_count={len(diff_files)} names_le5={diff_files[:5]}")
        check(pos == EXP_POS and (hw_n, sw_n) == EXP_HWSW,
              f"whole positives/split {(pos,(hw_n,sw_n))} == {(EXP_POS,EXP_HWSW)}")
        check(top10 == EXP_POS, f"top10 by count {top10} == {EXP_POS}")
        check(len(vals_all) == EXP_DISTINCT_VALUES and top5vals == EXP_TOP5 and vals_all.get('TEST',0) == EXP_TEST_TOTAL and vals_all.get('tele2-russia',0) == EXP_TELE2_TOTAL and len(only_sw) == 0,
              f"values {(len(vals_all),top5vals,vals_all.get('TEST',0),vals_all.get('tele2-russia',0),only_sw)} == {(EXP_DISTINCT_VALUES,EXP_TOP5,3,3,[])}")
        check(selpos == EXP_SEL_POS and selcounts.get('mcfg_hw.mbn.240') == 157 and len(diff_files) == 0,
              f"SelRecord whole {(selpos,selcounts.get('mcfg_hw.mbn.240'),diff_files)} == {(EXP_SEL_POS,157,[])} drift headline")

        # 5. FUZZ (lane28 basis): Random(0xD29) flips hw240 + sw sample (sw10) slices
        rng = random.Random(FUZZ_SEED)
        samples = [('mcfg_hw.mbn.240', by_name['mcfg_hw.mbn.240'].read_bytes()), ('mcfg_sw.mbn.10', by_name['mcfg_sw.mbn.10'].read_bytes())]
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            sname, sdata = samples[ci % 2]
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / sname
            buf = bytearray(sdata); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, len(buf)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mcar, mplain, msel = whole_census(cp_path.read_bytes())
                bad = []
                if len(mcar) > 10000: bad.append("carriers-bound")
                if mplain > 10000 or msel > 10000: bad.append("plain/sel-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src={sname} flips={len(offs)} quoted={len(mcar)} plain={mplain} SelRecord={msel} dt={dt:.4f}s")
                if bad: violations.append(f"{sname} {bad}")
            except Exception as e:
                violations.append(f"{sname} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=hw240-plain157 asserts above")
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
