#!/usr/bin/env python3
"""DRIVERS28 harness (permanent drivers lane): hw240 tag/nesting scan whole file beyond L=13536 + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers27.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded depth outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers28/. No audit doc; logs/phase-drivers28-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers28"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS28-WHOLETOK1858-DEPTH0-FUZZ10"
FUZZ_SEED = 0xD28
TAIL0 = 12324; L = 13536
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
EXP_SIZE240 = 83120
EXP_TAIL_TOKENS = 32
EXP_WHOLE_TOKENS, EXP_WHOLE_DISTINCT = 1858, 39
EXP_ANYOF_OPENS, EXP_ANYOF_CLOSES = 153, 153
EXP_DEPTH_MINMAXFINAL = (0,1,0)
EXP_BEYOND_FIRST10 = [(13567,'close',0),(13761,'open',1),(14003,'close',0),(14197,'open',1),(14432,'close',0),(15962,'open',1),(16198,'close',0),(16392,'open',1),(16697,'close',0),(16892,'open',1)]
EXP_BEYOND_OPENS, EXP_BEYOND_CLOSES = 150, 151
EXP_FIRST_DEPTH0_BEYOND = (13567,'close',0)
EXP_SELFCLOSE_ANYOF = 0
EXP_CARRIER_WHOLE, EXP_SELRECORD_WHOLE = 157, 157
EXP_CARRIER_EXTRAS_FIRST5 = [13605,14041,14470,15219,15801]  # offsets beyond tail-slice carriers (12834,13169 in slice)
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def anyof_scan_text(text, base=0):
    """Lane27 scan: <any_of +1, </any_of> -1 over text offset by base. Returns [(absOff,kind,depthAfter)]."""
    depth = 0; seq = []
    for m in re.finditer(r'<(/?)any_of', text):
        closing = m.group(1) == '/'; depth += -1 if closing else 1
        seq.append((base + m.start(), 'close' if closing else 'open', depth))
    return seq
def tag_tokens(text):
    return [(m.group(1), m.group(2)) for m in re.finditer(r'<(/?)([A-Za-z_][A-Za-z0-9_]*)', text)]

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("WHOLETOK1858", "WHOLETOK9999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS28 ROOT vendor/drivers (read-only)")
        print("WHOLE_METHOD lane27 regex/scan over WHOLE hw240 bytes latin-1; self-closing <any_of.../> counted separately (scan treats <any_of as open regardless, stated; actual count below)")
        print(f"FUZZ reuse test-drivers27.py basis: Random(0xD28)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw240 whole vs tail
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        Lmin = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} Lmin={Lmin}")
        check(len(ver) == EXP_VER and Lmin == L, f"versioned/Lmin {(len(ver),Lmin)} == {(EXP_VER,L)}")
        by_name = {p.name: p for p in ver}
        p240 = by_name['mcfg_hw.mbn.240']; data = p240.read_bytes(); whole = data.decode('latin-1')
        tail_txt = data[TAIL0:L].decode('latin-1')
        tail_toks = tag_tokens(tail_txt); whole_toks = tag_tokens(whole)
        whole_distinct = len(set(n for _, n in whole_toks))
        seq = anyof_scan_text(whole, 0)
        opens = sum(1 for _, k, _ in seq if k == 'open'); closes = sum(1 for _, k, _ in seq if k == 'close')
        depths = [d for _, _, d in seq]
        beyond = [e for e in seq if e[0] >= L]
        b_opens = sum(1 for _, k, _ in beyond if k == 'open'); b_closes = sum(1 for _, k, _ in beyond if k == 'close')
        first0 = next((e for e in beyond if e[2] == 0), None)
        selfclose_anyof = len(re.findall(r'<any_of[^>]*/>', whole))
        carrier_offs = [m.start() for m in re.finditer(r'carrier_name=', whole)]
        sel_offs = [m.start() for m in re.finditer(r'<SelRecord', whole)]
        extras = [o for o in carrier_offs if not (TAIL0 <= o < L)][:5]
        print(f"HW240 size={p240.stat().st_size} L={L} tail_tokens={len(tail_toks)} whole_tokens={len(whole_toks)} whole_distinct_names={whole_distinct}")
        print(f"WHOLE_TOP={Counter(n for _,n in whole_toks).most_common(8)}")
        print(f"ANYOF_WHOLE opens={opens} closes={closes} events={len(seq)} depth_min={min(depths)} max={max(depths)} final={depths[-1]} selfclosing_anyof_forms={selfclose_anyof}")
        print(f"BEYOND_L first10={beyond[:10]} opens_beyond={b_opens} closes_beyond={b_closes} first_depth0_beyond={first0}")
        print(f"CARRIER_SEL whole carrier_name={len(carrier_offs)} SelRecord={len(sel_offs)} carrier_extras_beyond_slice_first5={extras} sel_first3={sel_offs[:3]}")
        check(p240.stat().st_size == EXP_SIZE240 and len(tail_toks) == EXP_TAIL_TOKENS,
              f"hw240 size/tail tokens {(p240.stat().st_size,len(tail_toks))} == {(EXP_SIZE240,EXP_TAIL_TOKENS)} drift headline")
        check(len(whole_toks) == EXP_WHOLE_TOKENS and whole_distinct == EXP_WHOLE_DISTINCT,
              f"whole tokens/distinct {(len(whole_toks),whole_distinct)} == {(EXP_WHOLE_TOKENS,EXP_WHOLE_DISTINCT)}")
        check((opens, closes, min(depths), max(depths), depths[-1], selfclose_anyof) == (EXP_ANYOF_OPENS, EXP_ANYOF_CLOSES, EXP_DEPTH_MINMAXFINAL[0], EXP_DEPTH_MINMAXFINAL[1], EXP_DEPTH_MINMAXFINAL[2], EXP_SELFCLOSE_ANYOF),
              f"anyof whole {(opens,closes,min(depths),max(depths),depths[-1],selfclose_anyof)} == {(EXP_ANYOF_OPENS,EXP_ANYOF_CLOSES,0,1,0,0)}")
        check(beyond[:10] == EXP_BEYOND_FIRST10 and b_opens == EXP_BEYOND_OPENS and b_closes == EXP_BEYOND_CLOSES and first0 == EXP_FIRST_DEPTH0_BEYOND,
              f"beyond {(beyond[:10],b_opens,b_closes,first0)} == {(EXP_BEYOND_FIRST10,EXP_BEYOND_OPENS,EXP_BEYOND_CLOSES,EXP_FIRST_DEPTH0_BEYOND)}")
        check(len(carrier_offs) == EXP_CARRIER_WHOLE and len(sel_offs) == EXP_SELRECORD_WHOLE and extras == EXP_CARRIER_EXTRAS_FIRST5,
              f"carrier/SelRecord whole/extras {(len(carrier_offs),len(sel_offs),extras)} == {(EXP_CARRIER_WHOLE,EXP_SELRECORD_WHOLE,EXP_CARRIER_EXTRAS_FIRST5)} (drift headline >2, offsets stated)")

        # 5. FUZZ (lane27 basis): Random(0xD28) flips beyond-L region slice scratch copies
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(data); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(L, len(data)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mtxt = cp_path.read_bytes().decode('latin-1')
                mseq = anyof_scan_text(mtxt, 0); mdepths = [d for _, _, d in mseq]
                sane = all(-5 <= d <= 10 for d in mdepths)
                bad = []
                if not sane: bad.append("depth-insane")
                if len(mseq) > 1000: bad.append("events-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} anyof_events={len(mseq)} opens={sum(1 for _,k,_ in mseq if k=='open')} depth_final={mdepths[-1] if mdepths else 0} sane={sane} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=anyof-open-count asserts above")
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
