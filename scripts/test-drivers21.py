#!/usr/bin/env python3
"""DRIVERS21 harness (permanent drivers lane): tail printable-ASCII run census hw3 vs sw sample (sw10/116/239) + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers20.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded printable-run outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers21/. No audit doc; logs/phase-drivers21-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers21"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS21-HW240RUN22-P1169-FUZZ10"
FUZZ_SEED = 0xD21
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
SAMPLE = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.10','mcfg_sw.mbn.116','mcfg_sw.mbn.239']
# (name,size,zeroTail,printable,runs_ge8,longest_start,longest_len,longest_text<=80c)
EXP_ROWS = [
 ('mcfg_hw.mbn.240',83120,2,1169,22,13158,144,'<SelRecord carrier_name="tele2-russia" country_code="643" iin="iin" imsi_3gpp="3'),
 ('mcfg_hw.mbn.89',88920,2,1169,22,13158,144,'<SelRecord carrier_name="tele2-russia" country_code="643" iin="iin" imsi_3gpp="3'),
 ('mcfg_hw.mbn.90',81588,2,1169,22,13158,144,'<SelRecord carrier_name="tele2-russia" country_code="643" iin="iin" imsi_3gpp="3'),
 ('mcfg_sw.mbn.10',48340,321,727,20,13057,59,'/nv/item_files/modem/data/3gpp/ps/ser_req_throttle_behavior'),
 ('mcfg_sw.mbn.116',54008,1096,91,2,13406,42,'/nv/item_files/ims/qp_ims_qos_precondition'),
 ('mcfg_sw.mbn.239',47852,313,672,16,12910,65,'/nv/item_files/modem/nas/lte_nas_ignore_mt_csfb_during_volte_call'),
]
EXP_HW240_FIRST20 = [(12324,35),(12365,38),(12404,43),(12448,11),(12460,48),(12509,54),(12564,55),(12620,12),(12640,13),(12654,43),(12698,100),(12799,13),(12823,136),(12984,12),(12997,43),(13041,92),(13134,13),(13158,144),(13327,32),(13360,43)]
EXP_HW240_RUNCOUNT = 22
EXP_HW_GROUP_PRINTABLE, EXP_SW10_PRINTABLE = 3507, 727
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def printable_runs(data, start, end):
    """Maximal runs of bytes in 0x20..0x7e within [start,end): [(start,len,bytes)]."""
    out = []; i = start
    while i < end:
        if 0x20 <= data[i] <= 0x7e:
            j = i
            while j < end and 0x20 <= data[j] <= 0x7e: j += 1
            out.append((i, j - i, data[i:j])); i = j
        else: i += 1
    return out

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("HW240RUN22", "HW240RUN99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS21 ROOT vendor/drivers (read-only)")
        print("PRINTABLE_METHOD byte in 0x20..0x7e; maximal runs >=8 within tail [12324,13536) on data truncated to L=minSize; fraction=printable/1212 exact counts")
        print(f"FUZZ reuse test-drivers20.py basis: Random(0xD21)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. sample files census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L} sample_files={SAMPLE}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        check(all(n in by_name for n in SAMPLE), f"sample files present in set {all(n in by_name for n in SAMPLE)} == True")
        got_rows = []; hw_printable_total = 0
        sample_runs = {}
        for name in SAMPLE:
            p = by_name[name]; d = p.read_bytes()[:L]; tail = d[TAIL0:L]
            pr = sum(1 for b in tail if 0x20 <= b <= 0x7e); z = tail.count(b"\x00")
            rr = [r_ for r_ in printable_runs(d, TAIL0, L) if r_[1] >= 8]
            sample_runs[name] = rr
            longest = max(rr, key=lambda r_: r_[1]) if rr else (None, 0, b"")
            ltext = longest[2][:80].decode("ascii", errors="replace")
            got_rows.append((name, p.stat().st_size, z, pr, len(rr), longest[0], longest[1], ltext))
            if name.startswith("mcfg_hw"): hw_printable_total += pr
            print(f"SAMPLE {name} size={p.stat().st_size} zero={z} printable={pr}/1212 runs_ge8={len(rr)} longest_start={longest[0]} longest_len={longest[1]} longest_text80={ltext!r}")
        print(f"PRINTABLE_ORDERING hw_group_total={hw_printable_total} vs sw10={got_rows[3][3]} hw_group_gt_sw10={hw_printable_total > got_rows[3][3]}")
        check(got_rows == EXP_ROWS, f"sample rows {got_rows} == EXP_ROWS (sw116 zero1096/hw240 zero2 spot-check included)")
        check(hw_printable_total == EXP_HW_GROUP_PRINTABLE and got_rows[3][3] == EXP_SW10_PRINTABLE,
              f"hw-group printable {hw_printable_total} vs sw10 {got_rows[3][3]} == {EXP_HW_GROUP_PRINTABLE}/{EXP_SW10_PRINTABLE}")

        # hw240 texts: first20 verbatim (+count), sw116 texts <=5
        hw240_runs = sample_runs['mcfg_hw.mbn.240']
        print(f"HW240_RUNS_GE8 total={len(hw240_runs)} showing_first20_of_22")
        for s_, ln, t in hw240_runs[:20]: print(f"  HW240RUN off={s_} len={ln} text={t.decode('ascii', errors='replace')!r}")
        sw116_runs = sample_runs['mcfg_sw.mbn.116']
        print(f"SW116_RUNS_GE8 total={len(sw116_runs)} texts_le5:")
        for s_, ln, t in sw116_runs[:5]: print(f"  SW116RUN off={s_} len={ln} text={t.decode('ascii', errors='replace')!r}")
        for name in ('mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.10','mcfg_sw.mbn.239'):
            print(f"RUN_COUNT_ONLY {name} runs_ge8={len(sample_runs[name])} (count-only per task; longest row above)")
        check(len(hw240_runs) == EXP_HW240_RUNCOUNT and [(s_, ln) for s_, ln, _ in hw240_runs[:20]] == EXP_HW240_FIRST20,
              f"hw240 run count/first20 {len(hw240_runs)}/[(s,l) for hw240_runs[:20]] == {EXP_HW240_RUNCOUNT}/EXP_HW240_FIRST20")

        # 5. FUZZ (lane20 basis): Random(0xD21) flips in sample tail slices on scratch copies
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            sname = SAMPLE[ci % len(SAMPLE)]
            sdata = by_name[sname].read_bytes()[:L]
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / sname
            buf = bytearray(sdata[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mruns = [r_ for r_ in printable_runs(md, 0, len(md)) if r_[1] >= 8]
                mpr = sum(1 for b in md if 0x20 <= b <= 0x7e)
                bad = []
                if len(mruns) > L - TAIL0: bad.append("runs-bound")
                if any(ln > L - TAIL0 for _, ln, _ in mruns): bad.append("runlen-bound")
                if mpr > L - TAIL0: bad.append("printable-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src={sname} flip_offsets={offs} runs_ge8={len(mruns)} printable={mpr} dt={dt:.4f}s")
                if bad: violations.append(f"{sname} {bad}")
            except Exception as e:
                violations.append(f"{sname} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=hw240-runcount asserts above")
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
