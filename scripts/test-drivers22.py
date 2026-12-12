#!/usr/bin/env python3
"""DRIVERS22 harness (permanent drivers lane): carrier_name values hw3 tail + sw10 control + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers21.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded extractor outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers22/. No audit doc; logs/phase-drivers22-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers22"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS22-HWCARRIER2X3-SW10ZERO-FUZZ10"
FUZZ_SEED = 0xD22
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
SAMPLE = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90','mcfg_sw.mbn.10']
EXP_ROWS = [  # (name,size,printable,runs_ge8,selrecord,carriers_list,item_runs_count)
 ('mcfg_hw.mbn.240',83120,1169,22,2,['TEST','tele2-russia'],1),
 ('mcfg_hw.mbn.89',88920,1169,22,2,['TEST','tele2-russia'],1),
 ('mcfg_hw.mbn.90',81588,1169,22,2,['TEST','tele2-russia'],1),
 ('mcfg_sw.mbn.10',48340,727,20,0,[],8),
]
EXP_HW240_ITEM_TEXTS = ['/nv/item_files/mcfg/mcfg_sel_db.xml']
EXP_HW3_UNION = 1
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def printable_runs(data, start, end):
    """Lane21 fn: maximal runs bytes 0x20..0x7e in [start,end) [(start,len,bytes)]."""
    out = []; i = start
    while i < end:
        if 0x20 <= data[i] <= 0x7e:
            j = i
            while j < end and 0x20 <= data[j] <= 0x7e: j += 1
            out.append((i, j - i, data[i:j])); i = j
        else: i += 1
    return out
def carriers(tail_bytes):
    """Regex carrier_name=\"([^\"]*)\" over tail decoded latin-1, order preserved."""
    return re.findall(r'carrier_name="([^"]*)"', tail_bytes.decode('latin-1'))

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("HWCARRIER2X3", "HWCARRIER99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS22 ROOT vendor/drivers (read-only)")
        print('CARRIER_METHOD regex carrier_name="([^"]*)" over tail[data truncated to L][12324:13536] decoded latin-1; SELRECORD byte-substring CS <SelRecord; ITEM runs>=8 containing item_files')
        print(f"FUZZ reuse test-drivers21.py basis: Random(0xD22)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. sample census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L} sample_files={SAMPLE}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        check(all(n in by_name for n in SAMPLE), f"sample files present {all(n in by_name for n in SAMPLE)} == True")
        got_rows = []; carrier_sets = {}; item_text_sets = {}
        hw240_item_texts = []
        for name in SAMPLE:
            p = by_name[name]; d = p.read_bytes()[:L]; tail = d[TAIL0:L]
            pr = sum(1 for b in tail if 0x20 <= b <= 0x7e)
            rr = [r_ for r_ in printable_runs(d, TAIL0, L) if r_[1] >= 8]
            item = [r_ for r_ in rr if b"item_files" in r_[2]]
            car = carriers(tail); carrier_sets[name] = set(car)
            item_text_sets[name] = {t.decode('ascii', errors='replace') for _, _, t in item}
            if name == 'mcfg_hw.mbn.240':
                hw240_item_texts = [t.decode('ascii', errors='replace') for _, _, t in item]
            sel = tail.count(b"<SelRecord")
            got_rows.append((name, p.stat().st_size, pr, len(rr), sel, car, len(item)))
            print(f"SAMPLE {name} size={p.stat().st_size} printable={pr}/1212 runs_ge8={len(rr)} SelRecord={sel} carriers_all={car} distinct={len(set(car))} item_runs={len(item)}")
        hw_union = set().union(*(item_text_sets[n] for n in SAMPLE[:3]))
        inter_240_89 = sorted(carrier_sets[SAMPLE[0]] & carrier_sets[SAMPLE[1]])
        inter_240_90 = sorted(carrier_sets[SAMPLE[0]] & carrier_sets[SAMPLE[2]])
        inter_89_90 = sorted(carrier_sets[SAMPLE[1]] & carrier_sets[SAMPLE[2]])
        inter_sw10_240 = sorted(carrier_sets[SAMPLE[3]] & carrier_sets[SAMPLE[0]])
        print(f"INTERSECTIONS hw240&hw89={inter_240_89} hw240&hw90={inter_240_90} hw89&hw90={inter_89_90} sw10&hw240={inter_sw10_240}")
        print(f"HW240_ITEM_TEXTS_le8={hw240_item_texts[:8]} HW3_UNION_ITEM_RUN_TEXTS count={len(hw_union)} union={sorted(hw_union)}")
        check(got_rows == EXP_ROWS, f"sample rows {got_rows} == EXP_ROWS (drift headline hw240 runs22/printable1169 included)")
        check(inter_240_89 == ['TEST','tele2-russia'] and inter_240_90 == ['TEST','tele2-russia'] and inter_89_90 == ['TEST','tele2-russia'] and inter_sw10_240 == [],
              f"intersections {(inter_240_89,inter_240_90,inter_89_90,inter_sw10_240)} == hw-pairs TEST+tele2, sw10 empty")
        check(hw240_item_texts == EXP_HW240_ITEM_TEXTS and len(hw_union) == EXP_HW3_UNION,
              f"hw240 item texts/hw3 union {hw240_item_texts}/{len(hw_union)} == {EXP_HW240_ITEM_TEXTS}/{EXP_HW3_UNION}")

        # 5. FUZZ (lane21 basis): Random(0xD22) flips hw240 tail slice scratch copies
        rng = random.Random(FUZZ_SEED)
        src = by_name['mcfg_hw.mbn.240'].read_bytes()[:L]
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mcar = carriers(md); msel = md.count(b"<SelRecord")
                bad = []
                if len(mcar) > L - TAIL0: bad.append("carriers-bound")
                if msel > len(md): bad.append("sel-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src=mcfg_hw.mbn.240 flip_offsets={offs} carriers={mcar} distinct={len(set(mcar))} SelRecord={msel} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=hw240-carrier-distinct asserts above")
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
