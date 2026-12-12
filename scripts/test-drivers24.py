#!/usr/bin/env python3
"""DRIVERS24 harness (permanent drivers lane): all-231 tail carrier_name/SelRecord census + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers23.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded census outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers24/. No audit doc; logs/phase-drivers24-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers24"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS24-CARRIERPOS3HW-SEL3-FUZZ10"
FUZZ_SEED = 0xD24
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
EXP_POS = [('mcfg_hw.mbn.240',['TEST','tele2-russia']),('mcfg_hw.mbn.89',['TEST','tele2-russia']),('mcfg_hw.mbn.90',['TEST','tele2-russia'])]
EXP_SEL_POS = [('mcfg_hw.mbn.240',2),('mcfg_hw.mbn.89',2),('mcfg_hw.mbn.90',2)]
EXP_TEST_FILES = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def tail_census(tail_bytes):
    """Lane22/23 fn: carrier regex over tail latin-1; SelRecord byte-substring count CS. Returns (carriers_list,sel_count)."""
    return re.findall(r'carrier_name="([^"]*)"', tail_bytes.decode('latin-1')), tail_bytes.count(b"<SelRecord")

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("CARRIERPOS3HW", "CARRIERPOS99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS24 ROOT vendor/drivers (read-only)")
        print('CENSUS_METHOD tail[12324:13536] on data truncated to L=minSize13536 all231; carriers regex carrier_name="([^"]*)" latin-1; SelRecord bytes.count(b"<SelRecord") CS')
        print(f"FUZZ reuse test-drivers23.py basis: Random(0xD24)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. all-231 census (values per positive file <=3 logged)
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        spot240 = tail_census(by_name['mcfg_hw.mbn.240'].read_bytes()[:L][TAIL0:L])[0]
        spot10 = tail_census(by_name['mcfg_sw.mbn.10'].read_bytes()[:L][TAIL0:L])[0]
        pos = []; selpos = []; sel_nocar = []; testf = []; tele2f = []; both = []
        for p in ver:
            car, sel = tail_census(p.read_bytes()[:L][TAIL0:L])
            if car: pos.append((p.name, car[:3]))
            if sel: selpos.append((p.name, sel))
            if sel and not car: sel_nocar.append(p.name)
            if 'TEST' in car: testf.append(p.name)
            if 'tele2-russia' in car: tele2f.append(p.name)
            if 'TEST' in car and 'tele2-russia' in car: both.append(p.name)
            if car or sel:
                print(f"POSITIVE {p.name} carriers={car[:3]} SelRecord={sel}")
        print(f"CARRIER_POSITIVE count={len(pos)} files={pos}")
        print(f"SELRECORD_POSITIVE count={len(selpos)} table={selpos} selrecord_no_carrier_count={len(sel_nocar)} names={sel_nocar[:5]}")
        print(f"TEST_FILES count={len(testf)} names_le10={testf[:10]}")
        print(f"TELE2_FILES count={len(tele2f)} names_le10={tele2f[:10]} BOTH_count={len(both)} names_le10={both[:10]}")
        print(f"SPOT hw240_carriers={spot240} sw10_carriers={spot10}")
        check(set(spot240) == {'TEST','tele2-russia'} and spot10 == [],
              f"spot hw240/sw10 {(spot240,spot10)} == TEST+tele2 / [] (drift headline)")
        check(pos == EXP_POS and selpos == EXP_SEL_POS and len(sel_nocar) == 0,
              f"positives/selpos/noCarrier {(pos,selpos,len(sel_nocar))} == {(EXP_POS,EXP_SEL_POS,0)}")
        check(testf == EXP_TEST_FILES and tele2f == EXP_TEST_FILES and both == EXP_TEST_FILES,
              f"TEST/tele2/both {(testf,tele2f,both)} == hw3 each")

        # 5. FUZZ (lane23 basis): Random(0xD24) flips across positive/negative sample tail copies
        rng = random.Random(FUZZ_SEED)
        sample_names = ['mcfg_hw.mbn.240','mcfg_sw.mbn.10','mcfg_hw.mbn.89','mcfg_sw.mbn.116','mcfg_hw.mbn.90','mcfg_sw.mbn.239']
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            sname = sample_names[ci % len(sample_names)]
            sdata = by_name[sname].read_bytes()[:L]
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / sname
            buf = bytearray(sdata[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mcar, msel = tail_census(cp_path.read_bytes())
                bad = []
                if len(mcar) > L - TAIL0: bad.append("carriers-bound")
                if msel > L - TAIL0: bad.append("sel-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src={sname} flip_offsets={offs} carriers={mcar} SelRecord={msel} dt={dt:.4f}s")
                if bad: violations.append(f"{sname} {bad}")
            except Exception as e:
                violations.append(f"{sname} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=carrier-positive-count asserts above")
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
