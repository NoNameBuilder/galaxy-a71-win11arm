#!/usr/bin/env python3
"""DRIVERS23 harness (permanent drivers lane): sw10 tail item_files runs x8 texts + path distinct vs hw path + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers22.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded run/path outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers23/. No audit doc; logs/phase-drivers23-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers23"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS23-SW10ITEM8-DIST7-FUZZ10"
FUZZ_SEED = 0xD23
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
HW_PATH = '/nv/item_files/mcfg/mcfg_sel_db.xml'
EXP_SW10_RUNS = [  # (offset,len,text) all 8 verbatim order
 (12324,51,'/nv/item_files/data/wlan_config/wlan_offload_config'),
 (12393,56,'/nv/item_files/modem/data/3gpp/ps/modem_def_prof_support'),
 (12800,55,'/nv/item_files/modem/data/3gpp/dsmgr/emergency_apn_type'),
 (12873,43,'/nv/item_files/data/3gpp/rpm_suppported_sim'),
 (12994,35,'/nv/item_files/data/3gpp/rpm_params'),
 (13057,59,'/nv/item_files/modem/data/3gpp/ps/ser_req_throttle_behavior'),
 (13138,51,'/nv/item_files/data/wlan_config/wlan_offload_config'),
 (13208,55,'/nv/item_files/modem/data/epc/pdn_throttling_config.txt'),
]
EXP_DISTINCT = 7
EXP_LAST_DISTINCT = ['emergency_apn_type','modem_def_prof_support','pdn_throttling_config.txt','rpm_params','rpm_suppported_sim','ser_req_throttle_behavior','wlan_offload_config']
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def printable_runs(data, start, end):
    """Lane21/22 fn: maximal runs bytes 0x20..0x7e in [start,end) [(start,len,bytes)]."""
    out = []; i = start
    while i < end:
        if 0x20 <= data[i] <= 0x7e:
            j = i
            while j < end and 0x20 <= data[j] <= 0x7e: j += 1
            out.append((i, j - i, data[i:j])); i = j
        else: i += 1
    return out
def item_runs(data, start, end):
    return [(s, ln, t.decode('ascii', errors='replace')) for s, ln, t in printable_runs(data, start, end) if ln >= 8 and b"item_files" in t]

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("SW10ITEM8", "SW10ITEM99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS23 ROOT vendor/drivers (read-only)")
        print("RUN_METHOD lane21: maximal printable 0x20..0x7e runs >=8 in tail[12324,13536) truncated to L containing item_files; LASTFIELD=text.split('/')[-1]")
        print(f"FUZZ reuse test-drivers22.py basis: Random(0xD23)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. sw10 + hw240 census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        d10 = by_name['mcfg_sw.mbn.10'].read_bytes()[:L]; d240 = by_name['mcfg_hw.mbn.240'].read_bytes()[:L]
        runs10 = item_runs(d10, TAIL0, L); runs240 = item_runs(d240, TAIL0, L)
        texts10 = [t for _, _, t in runs10]
        lasts10 = [t.split('/')[-1] for t in texts10]
        sel_runs = [t for t in texts10 if 'mcfg_sel_db' in t]
        hw_exact = HW_PATH in set(texts10); hw_substr = sum(1 for t in texts10 if HW_PATH in t)
        print(f"SW10_ITEM_RUNS count={len(runs10)}")
        for s_, ln, t in runs10: print(f"  RUN off={s_} len={ln} text={t!r}")
        print(f"SW10_DISTINCT texts={len(set(texts10))} last_fields_all={lasts10} last_distinct_sorted={sorted(set(lasts10))}")
        print(f"SW10_MCFG_SEL_DB count={len(sel_runs)} texts={sel_runs[:3]}")
        print(f"HW240_ITEM_RUNS count={len(runs240)} texts={[t for _,_,t in runs240]}")
        print(f"HWPATH_IN_SW10 exact_run_present={hw_exact} substring_count={hw_substr} hw_path={HW_PATH}")
        check(len(runs10) == 8 and runs10 == EXP_SW10_RUNS and runs240 == [(12324,35,HW_PATH)],
              f"sw10/hw240 item runs {(runs10,runs240)} == EXP (drift headline runs8/hwpath)")
        check(len(set(texts10)) == EXP_DISTINCT and sorted(set(lasts10)) == EXP_LAST_DISTINCT,
              f"distinct/last-distinct {(len(set(texts10)),sorted(set(lasts10)))} == {(EXP_DISTINCT,EXP_LAST_DISTINCT)}")
        check(len(sel_runs) == 0 and hw_exact is False and hw_substr == 0,
              f"mcfg_sel_db/hwpath {(len(sel_runs),hw_exact,hw_substr)} == (0,False,0)")

        # 5. FUZZ (lane22 basis): Random(0xD23) flips sw10 tail slice scratch copies
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_sw.mbn.10'
            buf = bytearray(d10[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mruns = item_runs(md, 0, len(md)); mtexts = [t for _, _, t in mruns]
                bad = []
                if len(mruns) > L - TAIL0: bad.append("runs-bound")
                if any(ln > L - TAIL0 for _, ln, _ in mruns): bad.append("runlen-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src=mcfg_sw.mbn.10 flip_offsets={offs} item_runs={len(mruns)} distinct={len(set(mtexts))} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=sw10-runs8 asserts above")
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
