#!/usr/bin/env python3
"""DRIVERS31 harness (permanent drivers lane): hw3 carrier value SEQUENCES order equality + count vectors + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers30.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded sequence len, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers31/. No audit doc; logs/phase-drivers31-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers31"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS31-SEQ157-ALLeQUAL-FUZZ10"
FUZZ_SEED = 0xD31
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_SAMPLE_COUNTS = {'Claro':[14,14,14],'ROW':[1,1,1],'DT':[10,10,10]}  # per-file in HW3 order
EXP_FIRST10 = ['TEST','tele2-russia','DCM','KDDI','Rakuten','Reliance','Reliance','SBM','CMCC','CT']
EXP_LAST = 'ROW'
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def seq_of(data_bytes):
    """Lane29/30 quoted regex values in match-offset order over whole latin-1."""
    return re.findall(r'carrier_name="([^"]*)"', data_bytes.decode('latin-1'))

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("SEQ157-ALLeQUAL", "SEQ99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS31 ROOT vendor/drivers (read-only)")
        print('SEQ_METHOD lane29/30 quoted regex carrier_name="([^"]*)" whole latin-1 match-offset order; count-vector=Counter per value')
        print(f"FUZZ reuse test-drivers30.py basis: Random(0xD31)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw3 sequence/count census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        seqs = {}; counters = {}
        for name in HW3:
            s = seq_of(by_name[name].read_bytes()); seqs[name] = s; counters[name] = Counter(s)
            print(f"SEQ {name} len={len(s)} distinct={len(set(s))} first10={s[:10]} last={s[-1]!r}")
        a, b, c = HW3
        eq_pairs = [(a,b,seqs[a]==seqs[b]),(a,c,seqs[a]==seqs[c]),(b,c,seqs[b]==seqs[c])]
        sorted_pairs = [(a,b,sorted(seqs[a])==sorted(seqs[b])),(a,c,sorted(seqs[a])==sorted(seqs[c])),(b,c,sorted(seqs[b])==sorted(seqs[c]))]
        print(f"SEQ_EQUALITY pairs={eq_pairs} triple_equal={seqs[a]==seqs[b]==seqs[c]}")
        print(f"SORTED_EQUALITY pairs={sorted_pairs}")
        # first-diff for first differing pair if any (else all-equal statement)
        firstdiff = None
        for x, y, eq in eq_pairs:
            if not eq:
                for i, (vx, vy) in enumerate(zip(seqs[x], seqs[y])):
                    if vx != vy: firstdiff = (x, y, i, vx, vy); break
                break
        print(f"FIRST_DIFF={firstdiff if firstdiff else 'NONE-all-equal'}")
        all_vals = set().union(*(set(counters[n]) for n in HW3))
        diff_rows = sorted((v, counters[a][v], counters[b][v], counters[c][v]) for v in all_vals if len({counters[a][v], counters[b][v], counters[c][v]}) > 1)
        print(f"COUNT_VECTOR differing_values={len(diff_rows)} rows_le5={diff_rows[:5]}")
        for v in ('Claro','ROW','DT'):
            print(f"COUNT_SAMPLE {v} per_file={[counters[n][v] for n in HW3]} exp={EXP_SAMPLE_COUNTS[v]}")
        subtotals = [counters[n]['Claro'] + counters[n]['DT'] + counters[n]['ROW'] for n in HW3]
        sums = [sum(counters[n].values()) for n in HW3]
        print(f"SUBTOTALS Claro+DT+ROW per_file={subtotals} sums_per_file={sums} arithmetic14+10+1=25-per-file")
        check(all(len(seqs[n]) == 157 and len(set(seqs[n])) == 111 for n in HW3),
              f"hw3 quoted157/distinct111 {[(len(seqs[n]),len(set(seqs[n]))) for n in HW3]} drift headline")
        check(seqs[a][:10] == EXP_FIRST10 and seqs[a][-1] == EXP_LAST,
              f"hw240 first10/last {(seqs[a][:10],seqs[a][-1])} == {(EXP_FIRST10,EXP_LAST)}")
        check(all(eq for _,_,eq in eq_pairs) and firstdiff is None,
              f"sequence equality {eq_pairs} firstdiff={firstdiff} == all-equal NONE")
        check(len(diff_rows) == 0 and all([counters[n][v] for n in HW3] == EXP_SAMPLE_COUNTS[v] for v in EXP_SAMPLE_COUNTS),
              f"count vectors diffs/samples {(diff_rows,EXP_SAMPLE_COUNTS)} == 0-diff")
        check(all(eq for _,_,eq in sorted_pairs) and subtotals == [25,25,25] and sums == [157,157,157],
              f"sorted-equal/subtotals/sums {(sorted_pairs,subtotals,sums)} == all-True/[25,25,25]/[157,157,157]")

        # 5. FUZZ (lane30 basis): Random(0xD31) flips hw240 whole scratch copies
        rng = random.Random(FUZZ_SEED)
        src = by_name['mcfg_hw.mbn.240'].read_bytes()
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(src); offs = []
            for _ in range(rng.randint(1,8)):
                o = rng.randrange(0, len(buf)); offs.append(o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                mseq = seq_of(cp_path.read_bytes())
                bad = []
                if len(mseq) > 200: bad.append("len-bound200")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} seq_len={len(mseq)} distinct={len(set(mseq))} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=seq-len157 asserts above")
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
