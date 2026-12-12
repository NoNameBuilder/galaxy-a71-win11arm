#!/usr/bin/env python3
"""DRIVERS30 harness (permanent drivers lane): hw240/89/90 whole carrier VALUE sets pairwise + first/last order + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers29.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded set sizes, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers30/. No audit doc; logs/phase-drivers30-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers30"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS30-HWVALSETS111-EQUAL-FUZZ10"
FUZZ_SEED = 0xD30
EXP_TOTAL, EXP_INF, EXP_VER = 770, 110, 231
HW3 = ['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']
EXP_ROWS = [  # (name,plain,quoted,distinct,TEST,tele2,first,last,firstOff,lastOff)
 ('mcfg_hw.mbn.240',157,157,111,1,1,'TEST','ROW',12834,77791),
 ('mcfg_hw.mbn.89',157,157,111,1,1,'TEST','ROW',12834,77791),
 ('mcfg_hw.mbn.90',157,157,111,1,1,'TEST','ROW',12834,77791),
]
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def carrier_matches(txt):
    """Lane29 quoted regex matches with offsets, file order."""
    return [(m.start(), m.group(1)) for m in re.finditer(r'carrier_name="([^"]*)"', txt)]

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("HWVALSETS111", "HWVALSETS99")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS30 ROOT vendor/drivers (read-only)")
        print('VALUE_METHOD lane29: whole-file latin-1 quoted regex carrier_name="([^"]*)" in offset order; plain=count carrier_name=; set=distinct values CS')
        print(f"FUZZ reuse test-drivers29.py basis: Random(0xD30)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw3 values census
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        print(f"VERSIONED total={len(ver)} hw3={HW3}")
        check(len(ver) == EXP_VER, f"versioned {len(ver)} == {EXP_VER}")
        by_name = {p.name: p for p in ver}
        got_rows = []; sets = {}; firsts = {}; lasts = {}
        for name in HW3:
            txt = by_name[name].read_bytes().decode('latin-1')
            ms = carrier_matches(txt); vals = [v for _, v in ms]
            plain = txt.count('carrier_name=')
            row = (name, plain, len(vals), len(set(vals)), vals.count('TEST'), vals.count('tele2-russia'), vals[0] if vals else None, vals[-1] if vals else None, ms[0][0] if ms else None, ms[-1][0] if ms else None)
            got_rows.append(row); sets[name] = set(vals); firsts[name] = vals[0] if vals else None; lasts[name] = vals[-1] if vals else None
            print(f"HWVAL {name} plain={plain} quoted={len(vals)} distinct={len(set(vals))} TEST={vals.count('TEST')} tele2={vals.count('tele2-russia')} first={vals[0]!r}@{ms[0][0]} last={vals[-1]!r}@{ms[-1][0]}")
        a, b, c = HW3
        pairs = [(a,b),(a,c),(b,c)]
        pair_info = []
        for x, y in pairs:
            inter = sets[x] & sets[y]; onlyx = sorted(sets[x]-sets[y]); onlyy = sorted(sets[y]-sets[x])
            pair_info.append((len(inter), onlyx, onlyy, sets[x] == sets[y]))
            print(f"PAIR {x}&{y} inter={len(inter)} only_first_count={len(onlyx)} only_first_le5={onlyx[:5]} only_second_count={len(onlyy)} only_second_le5={onlyy[:5]} set_equal={sets[x]==sets[y]}")
        triple = sets[a] & sets[b] & sets[c]
        print(f"TRIPLE_INTER={len(triple)} FIRST_ALL_EQUAL={len(set(firsts.values()))==1} values={firsts} LAST_ALL_EQUAL={len(set(lasts.values()))==1} values={lasts}")
        check(got_rows == EXP_ROWS, f"hw rows {got_rows} == EXP_ROWS (drift headline 157ea)")
        check(all(p[0] == 111 and p[1] == [] and p[2] == [] and p[3] for p in pair_info) and len(triple) == 111,
              f"pairwise/triple {(pair_info,len(triple))} == inter111 diffs-empty set-equal triple111")
        check(len(set(firsts.values())) == 1 and firsts[a] == 'TEST' and len(set(lasts.values())) == 1 and lasts[a] == 'ROW',
              f"first/last all-equal {(firsts,lasts)} == TEST/ROW yes")

        # 5. FUZZ (lane29 basis): Random(0xD30) flips hw240 whole scratch copies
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
                mvals = [v for _, v in carrier_matches(cp_path.read_bytes().decode('latin-1'))]
                bad = []
                if len(set(mvals)) > 200: bad.append("distinct-bound200")
                if len(mvals) > 10000: bad.append("matches-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} quoted={len(mvals)} distinct={len(set(mvals))} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=hw240-distinct111 asserts above")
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
