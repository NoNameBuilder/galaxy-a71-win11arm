#!/usr/bin/env python3
"""DRIVERS26 harness (permanent drivers lane): hw240 tail run-text duplicates 22occ/19distinct + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers25.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded occ outputs, baseline-verbatim asserts, --seed FAIL rc1, scratch absent+verified).
Scratch ONLY tmp/phase-drivers26/. No audit doc; logs/phase-drivers26-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers26"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS26-DUP2TEXTS-OCC3+2-FUZZ10"
FUZZ_SEED = 0xD26
TAIL0 = 12324
EXP_TOTAL, EXP_INF, EXP_VER, EXP_L = 770, 110, 231, 13536
EXP_HW240_SIZE = 83120
# (text, occ, run_indices, offsets, gaps)
EXP_DUPS = [
 ('      <tristate_reset_all return="false" />',3,[9,14,19],[12654,12997,13360],[343,363]),
 ('    </any_of>',2,[11,16],[12799,13134],[335]),
]
EXP_BUCKETS = [17,1,1]  # distinct texts occ==1 / occ==2 / occ>=3
EXP_SEL_OCC = [1,1]  # TEST SelRecord occ, tele2 SelRecord occ in hw240 ordered as EXP
EXP_TEST_SEL = '<SelRecord carrier_name="TEST" country_code="001" iin="iin" imsi_3gpp="3gpp_imsi" mcfg_carrier_index="136" volte="true" vowifi="true" />'
EXP_TELE2_SEL = '<SelRecord carrier_name="tele2-russia" country_code="643" iin="iin" imsi_3gpp="3gpp_imsi" mcfg_carrier_index="170" volte="true" vowifi="true" />'
EXP_FUZZ_CASES = 10

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def printable_runs(data, start, end):
    """Lane21/25 fn: maximal runs bytes 0x20..0x7e in [start,end) [(start,len,bytes)]."""
    out = []; i = start
    while i < end:
        if 0x20 <= data[i] <= 0x7e:
            j = i
            while j < end and 0x20 <= data[j] <= 0x7e: j += 1
            out.append((i, j - i, data[i:j])); i = j
        else: i += 1
    return out
def occ_map(data):
    """text -> [(run_index,offset)] ordered; runs>=8 tail."""
    rr = [(s, ln, t.decode('ascii', errors='replace')) for s, ln, t in printable_runs(data, TAIL0, 13536) if ln >= 8]
    m = defaultdict(list)
    for idx, (s, _, t) in enumerate(rr): m[t].append((idx, s))
    return rr, dict(m)

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("DUP2TEXTS", "DUP99TEXTS")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS26 ROOT vendor/drivers (read-only)")
        print("OCC_METHOD lane25 runs>=8 tail[12324,13536) truncated L; run-index=0-based order in file run list; gaps=nextOffset-prevOffset")
        print(f"FUZZ reuse test-drivers25.py basis: Random(0xD26)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1+2+3+4. hw240 duplicates + hw89/90 index compare + SelRecord occ
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        L = min(p.stat().st_size for p in ver)
        print(f"VERSIONED total={len(ver)} L={L}")
        check(len(ver) == EXP_VER and L == EXP_L, f"versioned/L {(len(ver),L)} == {(EXP_VER,EXP_L)}")
        by_name = {p.name: p for p in ver}
        p240 = by_name['mcfg_hw.mbn.240']; d240 = p240.read_bytes()[:L]
        rr240, m240 = occ_map(d240)
        dups = []
        for text, occs in m240.items():
            if len(occs) >= 2:
                offs = [s for _, s in occs]; gaps = [offs[i+1]-offs[i] for i in range(len(offs)-1)]
                dups.append((text, len(occs), [i for i, _ in occs], offs, gaps))
        dups_sorted = sorted(dups, key=lambda x: -x[1])
        buckets = [sum(1 for v in m240.values() if len(v) == 1), sum(1 for v in m240.values() if len(v) == 2), sum(1 for v in m240.values() if len(v) >= 3)]
        print(f"HW240 size={p240.stat().st_size} runs={len(rr240)} distinct={len(m240)} sum_occ={sum(len(v) for v in m240.values())} expect22")
        for text, occ, idxs, offs, gaps in dups_sorted:
            print(f"DUP occ={occ} run_indices={idxs} offsets={offs} gaps={gaps} text={text!r}")
        print(f"OCC_BUCKETS occ1={buckets[0]} occ2={buckets[1]} occ3plus={buckets[2]} arithmetic17x1+1x2+1x3=22")
        # hw89/hw90 run-index sets per duplicated text
        idx_match = {}
        for other in ('mcfg_hw.mbn.89','mcfg_hw.mbn.90'):
            _, mo = occ_map(by_name[other].read_bytes()[:L])
            for text, occ, idxs, offs, gaps in dups_sorted:
                oidx = [i for i, _ in mo.get(text, [])]
                idx_match[(other, text)] = (oidx == idxs)
                print(f"IDX_COMPARE {other} text={text!r} occ_indices={oidx} equal_hw240={oidx == idxs}")
        test_occ = len(m240.get(EXP_TEST_SEL, [])); tele2_occ = len(m240.get(EXP_TELE2_SEL, []))
        print(f"SELRECORD_OCC hw240 TEST={test_occ} tele2={tele2_occ} (duplicates explained by tristate/any_of, not SelRecord)")
        check((p240.stat().st_size, len(rr240), len(m240), sum(len(v) for v in m240.values())) == (EXP_HW240_SIZE,22,19,22),
              f"hw240 verify {(p240.stat().st_size,len(rr240),len(m240))} == {(EXP_HW240_SIZE,22,19)} drift headline")
        check(dups_sorted == EXP_DUPS and buckets == EXP_BUCKETS,
              f"dups/buckets {(dups_sorted,buckets)} == {(EXP_DUPS,EXP_BUCKETS)}")
        check(all(idx_match.values()) and len(idx_match) == 4,
              f"hw89/hw90 index match all dup texts {idx_match} == all True")
        check([test_occ, tele2_occ] == EXP_SEL_OCC, f"SelRecord occ {[test_occ,tele2_occ]} == {EXP_SEL_OCC}")

        # 5. FUZZ (lane25 basis): Random(0xD26) flips hw240 tail slice scratch copies
        rng = random.Random(FUZZ_SEED)
        violations = []; cases = 0
        for ci in range(EXP_FUZZ_CASES):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; case_dir.mkdir(parents=True, exist_ok=True)
            cp_path = case_dir / 'mcfg_hw.mbn.240'
            buf = bytearray(d240[TAIL0:L]); offs = []
            for _ in range(rng.randint(1,2)):
                o = rng.randrange(0, L - TAIL0); offs.append(TAIL0 + o); buf[o] ^= rng.randint(1,255)
            cp_path.write_bytes(bytes(buf))
            t1 = time.monotonic()
            try:
                md = cp_path.read_bytes()
                mruns = [t for _, ln, t in printable_runs(md, 0, len(md)) if ln >= 8]
                occ_max = max((list(mruns).count(t) for t in set(mruns)), default=0)
                bad = []
                if len(mruns) > 25: bad.append("runs-bound25")
                if occ_max > 25: bad.append("occ-bound25")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} flips={len(offs)} runs_ge8={len(mruns)} distinct={len(set(mruns))} max_occ={occ_max} dt={dt:.4f}s")
                if bad: violations.append(f"case{ci} {bad}")
            except Exception as e:
                violations.append(f"case{ci} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=distinct19 asserts above")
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
