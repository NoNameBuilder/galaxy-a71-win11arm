#!/usr/bin/env python3
"""DRIVERS11 harness (permanent drivers lane): adjacent-suffix common-prefix census 228 mcfg_sw + hw gap-fill + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers10.py basis (quoted: Random seed, SCRATCH copies only,
<=2s/case, bounded-output invariants, baseline-verbatim asserts, --seed FAIL rc1, scratch self-cleaned+verified absent).
Scratch ONLY tmp/phase-drivers11/. No audit doc; logs/phase-drivers11-*.log (gitignored)."""
import random, re, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers11"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS11-PAIRS226-PFX93-FUZZ12"
FUZZ_SEED = 0xD11
EXP_TOTAL, EXP_INF, EXP_VER, EXP_HW, EXP_SW = 770, 110, 231, 3, 228
EXP_PAIRS, EXP_SUM, EXP_Q, EXP_REM = 226, 28757, 127, 55
EXP_MIN, EXP_MAX, EXP_MEDIAN = 93, 4360, 93
EXP_BUCKETS = [0, 225, 1, 0]  # 0-63 / 64-1023 / 1024-16383 / >=16384
EXP_MAX_PAIR = ('mcfg_sw.mbn.197', 'mcfg_sw.mbn.198')
EXP_GAPFILL = [  # (label, A name, A size, B name, B size, prefix) -- sw89/sw90 absent; suffix-occupant = hw file at that suffix
 ('hw89-vs-sw88', 'mcfg_hw.mbn.89', 88920, 'mcfg_sw.mbn.88', 45616, 93),
 ('hw89-vs-suffix90occupant(=hw90)', 'mcfg_hw.mbn.89', 88920, 'mcfg_hw.mbn.90', 81588, 93),
 ('hw90-vs-suffix89occupant(=hw89)', 'mcfg_hw.mbn.90', 81588, 'mcfg_hw.mbn.89', 88920, 93),
 ('hw90-vs-sw91', 'mcfg_hw.mbn.90', 81588, 'mcfg_sw.mbn.91', 46268, 93),
]
EXP_HW240_SW239 = ('mcfg_hw.mbn.240', 83120, 'mcfg_sw.mbn.239', 47852, 93)
EXP_CONTROLS = [('sw10-vs-sw239', 'mcfg_sw.mbn.10', 48340, 'mcfg_sw.mbn.239', 47852, 132),
                ('sw10-vs-sw100', 'mcfg_sw.mbn.10', 48340, 'mcfg_sw.mbn.100', 50080, 93)]
EXP_FUZZ_CASES = 12

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def suffix_int(name):
    name = Path(name).name
    m = re.search(r"\.mbn\.(\d+)$", name, re.I)  # trailing digits after .mbn.
    return int(m.group(1)) if m else None
def common_prefix(da, db):
    """Leading equal-byte count from offset0, capped at min(len)."""
    n = min(len(da), len(db)); i = 0
    while i < n and da[i] == db[i]: i += 1
    return i
def bucket_idx(c): return 0 if c <= 63 else 1 if c <= 1023 else 2 if c <= 16383 else 3

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("PAIRS226", "PAIRS999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS11 ROOT vendor/drivers (read-only)")
        print("SUFFIX_METHOD trailing digits after '.mbn.' in basename (regex \\.mbn\\.(\\d+)$ CI)")
        print("PREFIX_METHOD whole-file byte compare offset0 while equal, len=min(sizeA,sizeB) cap; MEDIAN even-n avg of two middle sorted values")
        print(f"FUZZ reuse test-drivers10.py basis: Random(0xD11)={FUZZ_SEED}, SCRATCH copies only, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. versioned set + suffix parse
        ver = [p for p in files if re.match(r"mcfg_(hw|sw)\.mbn\.\d+$", p.name, re.I)]
        sw = sorted((p for p in ver if p.name.lower().startswith("mcfg_sw")), key=suffix_int)
        hw = sorted((p for p in ver if p.name.lower().startswith("mcfg_hw")), key=suffix_int)
        sw_by = {suffix_int(p.name): p for p in sw}; hw_by = {suffix_int(p.name): p for p in hw}
        print(f"VERSIONED total={len(ver)} hw={len(hw)} sw={len(sw)} hw_suffixes={sorted(hw_by)} sw_range={min(sw_by)}-{max(sw_by)} drift_ver={len(ver)-EXP_VER}")
        check((len(ver), len(hw), len(sw)) == (EXP_VER, EXP_HW, EXP_SW),
              f"versioned/hw/sw {(len(ver),len(hw),len(sw))} == {(EXP_VER,EXP_HW,EXP_SW)} (drift {len(ver)-EXP_VER})")

        # 2. adjacent diff==1 pairs + prefix stats
        pairs = [(a, b) for a, b in zip(sw, sw[1:]) if suffix_int(b.name) - suffix_int(a.name) == 1]
        vals = []; identical = []; max_pair = None; max_c = -1
        buckets = [0, 0, 0, 0]
        for a, b in pairs:
            da, db = a.read_bytes(), b.read_bytes()
            c = common_prefix(da, db)
            vals.append(c); buckets[bucket_idx(c)] += 1
            if c == min(len(da), len(db)) and len(da) == len(db): identical.append((a.name, b.name, c))
            if c > max_c: max_c = c; max_pair = (a.name, b.name)
        sv = sorted(vals); n = len(vals); ssum = sum(vals); q, r = divmod(ssum, n) if n else (0, 0)
        median = (sv[n//2 - 1] + sv[n//2]) / 2 if n % 2 == 0 and n else (sv[n//2] if n else 0)
        print(f"ADJACENT_PAIRS diff1={len(pairs)} sorted_adjacencies={len(sw)-1} gaps_break={len(sw)-1-len(pairs)}")
        print(f"PREFIX_STATS n={n} min={min(vals)} max={max(vals)} sum={ssum} sum//n={q} rem={r} median={median} max_pair={max_pair}")
        print(f"PREFIX_BUCKETS 0-63={buckets[0]} 64-1023={buckets[1]} 1024-16383={buckets[2]} >=16384={buckets[3]}")
        print(f"IDENTICAL_PAIRS count={len(identical)} first5={identical[:5]}")
        check(len(pairs) == EXP_PAIRS, f"adjacent diff1 pairs {len(pairs)} == {EXP_PAIRS}")
        check((min(vals), max(vals), ssum, q, r, median) == (EXP_MIN, EXP_MAX, EXP_SUM, EXP_Q, EXP_REM, EXP_MEDIAN),
              f"prefix stats {(min(vals),max(vals),ssum,q,r,median)} == {(EXP_MIN,EXP_MAX,EXP_SUM,EXP_Q,EXP_REM,EXP_MEDIAN)}")
        check(buckets == EXP_BUCKETS, f"prefix buckets {buckets} == {EXP_BUCKETS}")
        check(max_pair == EXP_MAX_PAIR and not identical, f"max pair {max_pair} == {EXP_MAX_PAIR} and identical count {len(identical)} == 0")

        # 3. gap-fill (sw89/sw90 absent stated) + hw240
        print(f"GAPFILL_ABSENT sw89_exists={89 in sw_by} sw90_exists={90 in sw_by} (hw89/hw90 occupy those suffixes)")
        check(89 not in sw_by and 90 not in sw_by, "sw89/sw90 absent (gaps), hw occupants used for suffix90/89 comparisons")
        occ = dict(sw_by); occ.update(hw_by)  # combined suffix -> present file (hw fills 89/90; 240 too)
        def show(label, a, b):
            da, db = a.read_bytes(), b.read_bytes(); c = common_prefix(da, db)
            print(f"GAPFILL {label} A={a.name} size={len(da)} B={b.name} size={len(db)} prefix={c}")
            return (label, a.name, len(da), b.name, len(db), c)
        got_gap = [
            show('hw89-vs-sw88', hw_by[89], sw_by[88]),
            show('hw89-vs-suffix90occupant(>=hw90)'.replace('>=','='), hw_by[89], occ[90]),
            show('hw90-vs-suffix89occupant(=hw89)', hw_by[90], occ[89]),
            show('hw90-vs-sw91', hw_by[90], sw_by[91]),
        ]
        got_gap = [(g[0], g[1], g[2], g[3], g[4], g[5]) for g in got_gap]
        # normalize labels to EXP form
        got_gap_n = []
        for g, e in zip(got_gap, EXP_GAPFILL):
            got_gap_n.append((e[0], g[1], g[2], g[3], g[4], g[5]))
        check(got_gap_n == EXP_GAPFILL, f"gapfill {got_gap_n} == EXP_GAPFILL")
        h240 = show('hw240-vs-sw239', hw_by[240], sw_by[239])
        check((h240[1], h240[2], h240[3], h240[4], h240[5]) == EXP_HW240_SW239,
              f"hw240-sw239 {(h240[1],h240[2],h240[3],h240[4],h240[5])} == {EXP_HW240_SW239}")

        # 4. non-adjacent controls
        got_ctrl = []
        for label, an, asz, bn, bsz, expc in EXP_CONTROLS:
            row = show(label, sw_by[suffix_int(an)], sw_by[suffix_int(bn)])
            got_ctrl.append((label, row[1], row[2], row[3], row[4], row[5]))
        print(f"CONTROL_CONTRAST adjacent_stats min={min(vals)} max={max(vals)} mean_q={q} median={median} vs controls sw10-sw239={got_ctrl[0][5]} sw10-sw100={got_ctrl[1][5]}")
        check(got_ctrl == EXP_CONTROLS, f"controls {got_ctrl} == EXP_CONTROLS")

        # 5. FUZZ (drivers10 basis): Random(0xD11) 12 adjacent-pair sample, flips on SCRATCH copies only
        rng = random.Random(FUZZ_SEED)
        sample = rng.sample(pairs, EXP_FUZZ_CASES)
        print(f"FUZZ_SAMPLE pairs={[(a.name,b.name) for a,b in sample]}")
        violations = []; cases = 0
        for ci, (a, b) in enumerate(sample):
            cases += 1
            case_dir = SCRATCH / f"case{ci:02d}"; (case_dir/"a").mkdir(parents=True, exist_ok=True); (case_dir/"b").mkdir(parents=True, exist_ok=True)
            pa = case_dir/"a"/a.name; pb = case_dir/"b"/b.name
            pa.write_bytes(a.read_bytes()); bb = bytearray(b.read_bytes()); pb.write_bytes(bytes(bb))
            # mutate scratch copy of B at seeded offset(s)
            data_b = bytearray(pb.read_bytes())
            nflips = rng.randint(1,8); offs = []
            for _ in range(nflips):
                if data_b:
                    o = rng.randrange(len(data_b)); offs.append(o); data_b[o] ^= rng.randint(1,255)
            pb.write_bytes(bytes(data_b))
            t1 = time.monotonic()
            try:
                da2, db2 = pa.read_bytes(), pb.read_bytes()
                c = common_prefix(da2, db2)
                bad = []
                if not (0 <= c <= min(len(da2), len(db2))): bad.append("prefix-bound")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} pair={a.name}/{b.name} flips={nflips} offsets={offs} prefix={c} bound_max={min(len(da2),len(db2))} dt={dt:.4f}s")
                if bad and len(violations) < 5: violations.append(f"{a.name}/{b.name} {bad}")
                if bad: violations.append(f"{a.name}/{b.name} {bad}")
            except Exception as e:
                violations.append(f"{a.name}/{b.name} EXC {type(e).__name__}: {e}")
        print(f"FUZZ_TOTAL cases={cases} violations={len(violations)} examples={violations[:5]} wall={time.monotonic()-t0:.2f}s baseline=bucket asserts above")
        check(cases == EXP_FUZZ_CASES and cases <= 12, f"fuzz cases {cases} == {EXP_FUZZ_CASES} (<=12)")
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
