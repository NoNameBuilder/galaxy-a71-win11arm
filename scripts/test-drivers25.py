#!/usr/bin/env python3
"""DRIVERS25 harness (permanent drivers lane): hw240/89/90 tail printable-run text identity pairwise sets + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers24.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded run-set outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers25/. No audit doc; logs/phase-drivers25-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers25"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS25-HWSETS19TRIPLE19-FUZZ10"
FUZZ_SEED = 0xD25
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_ROWS = [  # (name,size,printable,runs_ge8,distinct_texts)
 ('mcfg_hw.mbn.240',83120,1169,22,19),('mcfg_hw.mbn.89',88920,1169,22,19),('mcfg_hw.mbn.90',81588,1169,22,19),
]
EXP_INTER_PAIRS = [(19,0,0),(19,0,0),(19,0,0)]  # (240∩89,only240,only89),(240∩90,...),(89∩90,...)
EXP_TRIPLE, EXP_UNION = 19, 19
EXP_SEL_TEXTS = ['<SelRecord carrier_name="TEST" country_code="001" iin="iin" imsi_3gpp="3gpp_imsi" mcfg_carrier_index="136" volte="true" vowifi="true" />','<SelRecord carrier_name="tele2-russia" country_code="643" iin="iin" imsi_3gpp="3gpp_imsi" mcfg_carrier_index="170" volte="true" vowifi="true" />']
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def printable_runs(data, start, end):
    """Lane21/22/24 fn: maximal runs bytes 0x20..0x7e in [start,end) [(start,len,bytes)]."""
    out = []; i = start
    while i < end:
        if 0x20 <= data[i] <= 0x7e:
            j = i
            while j < end and 0x20 <= data[j] <= 0x7e: j += 1
            out.append((i, j - i, data[i:j])); i = j
        else: i += 1
    return out
def run_texts(data):
    return [t.decode('ascii', errors='replace') for _, ln, t in printable_runs(data, TAIL0, 13536) if ln >= 8]

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("HWSETS19TRIPLE19", "HWSETS99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS25 ROOT vendor/drivers (read-only)")
        print("RUNSET_METHOD lane21 printable runs>=8 tail[12324,13536) truncated L; text-set CS exact decoded ascii-replace; intersections set ops")
        print(f"FUZZ reuse test-drivers24.py basis: Random(0xD25)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw3 identity census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L} hw3={HW3}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        got_rows = []; sets = {}; lists = {}
        for name in HW3:
            p = by_name[name]; d = p.read_bytes()[:L]
            pr = sum(1 for b in d[TAIL0:L] if 0x20 <= b <= 0x7e)
            texts = run_texts(d); lists[name] = texts; sets[name] = set(texts)
            got_rows.append((name, p.stat().st_size, pr, len(texts), len(sets[name])))
            print(f"HWFILE {name} size={p.stat().st_size} printable={pr}/1212 runs_ge8={len(texts)} distinct_texts={len(sets[name])}")
        a, b, c = HW3
        pairs = [(a,b,sets[a]&sets[b],sets[a]-sets[b],sets[b]-sets[a]),(a,c,sets[a]&sets[c],sets[a]-sets[c],sets[c]-sets[a]),(b,c,sets[b]&sets[c],sets[b]-sets[c],sets[c]-sets[b])]
        pair_sizes = [(len(i_),len(oa),len(ob)) for _,_,i_,oa,ob in pairs]
        triple = sets[a] & sets[b] & sets[c]; union = sets[a] | sets[b] | sets[c]
        print(f"PAIR_INTERSECTIONS 240&89={pair_sizes[0]} 240&90={pair_sizes[1]} 89&90={pair_sizes[2]} triple={len(triple)} union={len(union)}")
        print(f"DIFF_240_MINUS_89 count={len(pairs[0][3])} texts_le5={sorted(pairs[0][3])[:5]} DIFF_89_MINUS_240 count={len(pairs[0][4])} texts_le5={sorted(pairs[0][4])[:5]}")
        print(f"DIFF_240_MINUS_90 count={len(pairs[1][3])} texts_le3={sorted(pairs[1][3])[:3]} DIFF_90_MINUS_240 count={len(pairs[1][4])} texts_le3={sorted(pairs[1][4])[:3]}")
        sel = {n: [t for t in lists[n] if '<SelRecord' in t] for n in HW3}
        sel_equal = {f"{x}&{y}": (sel[x] == sel[y]) for x, y in [(a,b),(a,c),(b,c)]}
        print(f"SELRECORD_RUNS per_file_counts={{n: len(sel[n]) for n in HW3}} pairwise_exact_equal={sel_equal}")
        for n in HW3: print(f"  SEL_TEXTS {n}={sel[n]}")
        check(got_rows == EXP_ROWS, f"hw rows {got_rows} == EXP_ROWS (drift headline runs22/printable1169)")
        check(pair_sizes == EXP_INTER_PAIRS and len(triple) == EXP_TRIPLE and len(union) == EXP_UNION,
              f"pair/triple/union {(pair_sizes,len(triple),len(union))} == {(EXP_INTER_PAIRS,EXP_TRIPLE,EXP_UNION)}")
        check(all(len(x) == 0 for x in (pairs[0][3],pairs[0][4],pairs[1][3],pairs[1][4])),
              f"differing texts 240v89/240v90 all empty == True")
        check(all(sel[n] == EXP_SEL_TEXTS for n in HW3) and all(sel_equal.values()),
              f"SelRecord texts/equality {(sel,sel_equal)} == EXP_SEL_TEXTS pairwise True (no differing pair to detail)")

        # 5. FUZZ (lane24 basis): Random(0xD25) flips hw tail slices on scratch copies (one file per case rotating hw3)
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            sname = HW3[ci % 3]
            sdata = by_name[sname].read_bytes()[:L]
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / sname
            buf = bytearray(sdata[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,2)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                # runset on mutated slice standalone [0,len): count distinct texts, bounded
                mruns = [t for _, ln, t in printable_runs(md, 0, len(md)) if ln >= 8]
                bad = []
                if len(mruns) > 25: bad.append("runs-bound25")
                if len(set(mruns)) > 25: bad.append("distinct-bound25")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} src={sname} flips={len(offs)} runs_ge8={len(mruns)} distinct={len(set(mruns))} dt={dt:.4f}s")
                if bad: violations.append(f"{sname} {bad}")
            except Exception as e:
                violations.append(f"{sname} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=triple-intersection asserts above")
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
