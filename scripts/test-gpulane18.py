#!/usr/bin/env python3
"""GPULANE18 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-17 partition; NON_FATAL102 entry-index gap census + maximal consecutive
clusters; Missingx10 cluster-size classes; class-transition matrix #59->#1333;
NF offset-thirds geography; deterministic fuzz (Random(0x18), walk+gap smoke).
Partition priority (GPU17 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane17.py:53-68 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:70-75.
Gaps (stated): consecutive NF entry# diffs (101 gaps); distinct-gap ranking
  (-count, gap). Clusters (stated): maximal runs of consecutive entry#s
  all-NF. Transitions (stated): consecutive walk-order class pairs (1274).
Offset thirds (stated): region [offset(#59), break-offset), integer third =
  span//3; bounds lo+third, lo+2*third; NF counted by entry offset.
Fuzz basis (quoted): test-gpulane17.py:83-131 walk_region/run_case +
  ibid:229-260 generator shape, adapted: Random(0x18), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds NF gap1-count <= NF gaps total. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane18/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane18"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x18
MAX_ENTRIES = 2000
CLASS_ORDER = ['PIL', 'FATAL', 'NON_FATAL', 'REMAINDER']
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_NF_ENTRIES = [322,323,324,325,326,327,329,330,332,333,334,335,347,348,368,369,370,371,372,373,374,375,376,377,378,379,381,382,383,384,451,452,454,455,458,459,462,463,475,476,478,479,563,564,577,578,675,676,681,682,686,687,688,689,690,691,692,693,930,931,944,945,946,947,967,968,969,970,971,972,974,976,977,978,979,980,982,983,984,985,986,987,990,991,992,993,995,996,998,999,1001,1002,1003,1004,1035,1036,1278,1279,1286,1287,1303,1304]
EXPECTED_GAP_TOP8 = [(1,71),(2,11),(3,3),(12,2),(13,2),(20,2),(4,1),(5,1)]
EXPECTED_MAXGAP = (1036, 1278, 242)
EXPECTED_CLUSTER_COUNTS = {'runs': 31, 'len1': 1, 'len2': 19, 'len3': 0, 'ge4': 11, 'sizedist': {1:1, 2:19, 4:5, 5:1, 6:3, 8:1, 12:1}}
EXPECTED_LARGEST_RUNS = [(368,379,12),(686,693,8),(322,327,6),(967,972,6),(982,987,6),(976,980,5),(332,335,4),(381,384,4),(944,947,4),(990,993,4)]
EXPECTED_MISSING_CLUSTER = {4: 4, 6: 4, 12: 2}
EXPECTED_TRANSITIONS = {
 'PIL': {'PIL': 4, 'FATAL': 2, 'NON_FATAL': 0, 'REMAINDER': 1},
 'FATAL': {'PIL': 3, 'FATAL': 464, 'NON_FATAL': 10, 'REMAINDER': 108},
 'NON_FATAL': {'PIL': 0, 'FATAL': 7, 'NON_FATAL': 71, 'REMAINDER': 24},
 'REMAINDER': {'PIL': 0, 'FATAL': 112, 'NON_FATAL': 21, 'REMAINDER': 447},
}
# (lo, third_span, b1, b2, hi, counts)
EXPECTED_THIRDS = (0x2a3ed8, 23592, 0x2a9b00, 0x2af728, 0x2b5350, (42, 16, 44))
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane17.py:53-68 (slot-start stride from 0x2a3ed8 #59)
    rows, off, num = [], 0x2a3ed8, 59
    while True:
        if off >= len(data) or data[off] == 0 or not (32 <= data[off] < 127): break
        if off+1 < len(data) and data[off+1] == 0 and 32 <= data[off] < 127:
            ch, i = [], off
            while i+1 < len(data) and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            txt, enc, slot = ''.join(ch), 'U', align8(2*len(ch)+2)
        else:
            i = data.find(bytes([0]), off)
            if i < 0: break
            txt, enc, slot = data[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, off)
def classify(s):
    # Basis quoted: scripts/test-gpulane17.py:70-75 (GPU10-17 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def nf_gaps(nf_entries):
    return [(nf_entries[i], nf_entries[i+1], nf_entries[i+1]-nf_entries[i]) for i in range(len(nf_entries)-1)]
def nf_runs(nf_entries):
    runs = []; s = p = nf_entries[0]
    for n in nf_entries[1:]:
        if n == p + 1: p = n
        else: runs.append((s, p, p-s+1)); s = p = n
    runs.append((s, p, p-s+1))
    return runs
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane17.py:83-107 (region-buffer adaptation)
    rows, off, num, iters = [], REL_START, 59, 0
    reason = 'eof-bound'
    while True:
        iters += 1
        if iters > MAX_ENTRIES:
            reason = 'guard2000'; break
        if off >= len(buf):
            reason = 'eof-bound'; break
        if buf[off] == 0 or not (32 <= buf[off] < 127):
            reason = 'zero/nonprintable@start'; break
        if off+1 < len(buf) and buf[off+1] == 0 and 32 <= buf[off] < 127:
            ch, i = [], off
            while i+1 < len(buf) and buf[i+1] == 0 and 32 <= buf[i] < 127:
                ch.append(chr(buf[i])); i += 2
            txt, enc, slot = ''.join(ch), 'U', align8(2*len(ch)+2)
        else:
            i = buf.find(bytes([0]), off)
            if i < 0:
                reason = 'no-nul-eof'; break
            txt, enc, slot = buf[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, REGION_BASE+off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, REGION_BASE+off, reason), iters
def run_case(idx, kind, detail, buf):
    # Invariants basis quoted: scripts/test-gpulane17.py:108-131 + NF-gap smoke
    t0 = time.monotonic(); viol = []
    try:
        rows, brk, iters = walk_region(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {'kind': kind, 'entries': -1, 'viol': 1, 'exc': 1, 'dt': dt}
    dt = time.monotonic() - t0
    if len(rows) > MAX_ENTRIES: viol.append(f"entries{len(rows)}>2000")
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    seq_ok = all(rows[i][0] + 1 == rows[i+1][0] and rows[i][1] < rows[i+1][1] for i in range(len(rows)-1))
    if not seq_ok: viol.append("entry/offset-not-strictly-monotonic")
    if rows and rows[0][0] != 59: viol.append(f"first-entry#{rows[0][0]}!=59")
    counts = Counter(classify(r[4]) for r in rows)
    examined = len(rows) + 1
    if sum(counts.values()) != len(rows) or sum(counts.values()) > examined: viol.append(f"count-sum{sum(counts.values())} entries{len(rows)} examined{examined}")
    if brk[2] not in ('eof-bound','zero/nonprintable@start','no-nul-eof','guard2000'): viol.append(f"break-reason{brk[2]!r}")
    nf_entries = sorted(r[0] for r in rows if classify(r[4]) == 'NON_FATAL')
    gaps = nf_gaps(nf_entries) if len(nf_entries) >= 2 else []
    gap1 = sum(1 for _, _, g in gaps if g == 1)
    if gap1 > len(gaps): viol.append(f"nfGap1{gap1}>gaps{len(gaps)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s NF={len(nf_entries)} nfGaps={len(gaps)} nfGap1={gap1} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane18-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_NF_ENTRIES", "EXPECTED_TRANSITIONS", "EXPECTED_THIRDS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-17, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 (got {got_part})")
        nf_rows = sorted(classes['NON_FATAL'], key=lambda r: r[0])
        nf_entries = [r[0] for r in nf_rows]
        # Task2: NF index gaps
        gaps = nf_gaps(nf_entries)
        gc = Counter(g for _, _, g in gaps)
        granked = sorted(gc.items(), key=lambda kv: (-kv[1], kv[0]))
        maxgap_val = max(g for _, _, g in gaps)
        maxgap_pairs = [(a, b) for a, b, g in gaps if g == maxgap_val]
        print(f"NF-INDEX n={len(nf_entries)} first={nf_entries[0]} last={nf_entries[-1]} gaps={len(gaps)} distinct-gaps={len(gc)} gap1-pairs={gc.get(1,0)} maxgap={maxgap_val} maxpairs={maxgap_pairs}")
        print(f"NF-INDEX-LIST {nf_entries}")
        for i, (g, c) in enumerate(granked[:8], 1):
            print(f"NFGAP rank{i} gap={g} x{c}")
        print(f"NFGAP rank9 (excluded) gap={granked[8][0]} x{granked[8][1]}")
        got_top8 = [(g, c) for g, c in granked[:8]]
        exp_max = (maxgap_pairs[0][0], maxgap_pairs[0][1], maxgap_val) if maxgap_pairs else None
        check(nf_entries == EXPECTED_NF_ENTRIES and len(nf_entries) == 102 and got_top8 == EXPECTED_GAP_TOP8 and gc.get(1, 0) == 71 and exp_max == EXPECTED_MAXGAP and len(maxgap_pairs) == 1,
              f"NF-GAPS exact list102 gap1=71 top8 exact maxgap1036->1278=242 unique (got top8={got_top8} max={exp_max} ties={len(maxgap_pairs)})")
        # Task3: clusters + Missing positions
        runs = nf_runs(nf_entries)
        lc = Counter(l for _, _, l in runs)
        cluster_stats = {'runs': len(runs), 'len1': lc.get(1,0), 'len2': lc.get(2,0), 'len3': lc.get(3,0), 'ge4': sum(v for k, v in lc.items() if k >= 4), 'sizedist': dict(sorted(lc.items()))}
        largest = sorted(runs, key=lambda t: (-t[2], t[0]))[:10]
        print(f"NF-CLUSTERS runs={len(runs)} len1={lc.get(1,0)} len2={lc.get(2,0)} len3={lc.get(3,0)} len>=4={cluster_stats['ge4']} sizedist={dict(sorted(lc.items()))}")
        for i, (a, b, l) in enumerate(largest, 1):
            print(f"NFCLUSTER rank{i} {a}-{b} len={l}")
        miss_entries = [322,323,324,325,332,333,376,377,381,382]
        def run_len_of(n):
            for a, b, l in runs:
                if a <= n <= b: return l
            return None
        miss_cluster = dict(sorted(Counter(run_len_of(m) for m in miss_entries).items()))
        print(f"MISS-CLUSTER Missingx10 per-entry cluster-length={[(m, run_len_of(m)) for m in miss_entries]} countPerSizeClass={miss_cluster}")
        check(cluster_stats == EXPECTED_CLUSTER_COUNTS and largest == EXPECTED_LARGEST_RUNS and miss_cluster == EXPECTED_MISSING_CLUSTER,
              f"NF-CLUSTERS exact runs31 1/19/0/11 largest-head368-379x12 Missing size4x4/6x4/12x2 (got {cluster_stats} miss={miss_cluster})")
        # Task4: class-transition matrix
        seq = [classify(r[4]) for r in rows]
        trans = Counter(zip(seq, seq[1:]))
        got_trans = {a: {b: trans.get((a, b), 0) for b in CLASS_ORDER} for a in CLASS_ORDER}
        print(f"TRANSITIONS total={sum(trans.values())} order={CLASS_ORDER} (rows=from, cols=to):")
        for a in CLASS_ORDER:
            print(f"TRANS from={a} " + " ".join(f"{b}={got_trans[a][b]}" for b in CLASS_ORDER) + f" rowsum={sum(got_trans[a].values())}")
        print(f"TRANS-SELF PIL={got_trans['PIL']['PIL']} FATAL={got_trans['FATAL']['FATAL']} NF={got_trans['NON_FATAL']['NON_FATAL']} R={got_trans['REMAINDER']['REMAINDER']} | F->NF={got_trans['FATAL']['NON_FATAL']} NF->F={got_trans['NON_FATAL']['FATAL']} NF->R={got_trans['NON_FATAL']['REMAINDER']} R->NF={got_trans['REMAINDER']['NON_FATAL']} F->R={got_trans['FATAL']['REMAINDER']} R->F={got_trans['REMAINDER']['FATAL']}")
        check(got_trans == EXPECTED_TRANSITIONS and sum(trans.values()) == 1274,
              f"TRANSITIONS matrix exact self464/71/447/4 (got {got_trans})")
        # Task5: NF offset thirds
        lo = rows[0][1]; hi = brk[1]; span = hi - lo; third = span // 3
        b1 = lo + third; b2 = lo + 2*third
        c_thirds = (sum(1 for r in nf_rows if r[1] < b1), sum(1 for r in nf_rows if b1 <= r[1] < b2), sum(1 for r in nf_rows if r[1] >= b2))
        got_thirds = (lo, third, b1, b2, hi, c_thirds)
        print(f"NF-THIRDS method integer-third span//3 over [{lo:#x},{hi:#x}) span={span} third={third} bounds={b1:#x}/{b2:#x}: counts={c_thirds} sum={sum(c_thirds)} NF-offset-range={min(r[1] for r in nf_rows):#x}..{max(r[1] for r in nf_rows):#x}")
        check(got_thirds == EXPECTED_THIRDS and sum(c_thirds) == 102,
              f"NF-THIRDS 42/16/44bounds0x2a9b00/0x2af728 (got {got_thirds})")
        # Task6: fuzz (GPU17 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bnf_entries = sorted(r[0] for r in brows if classify(r[4]) == 'NON_FATAL')
        b_gaps = nf_gaps(bnf_entries) if len(bnf_entries) >= 2 else []
        b_gap1 = sum(1 for _, _, g in b_gaps if g == 1)
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} NF={len(bnf_entries)} nfGaps={len(b_gaps)} nfGap1={b_gap1}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_gap1 == 71,
              f"FUZZ-BASELINE reproduces partition + NF gap1-count71 verbatim (got part={dict(bpart)} gap1={b_gap1} gaps={len(b_gaps)})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane17.py:229-260, adapted Random(0x18) flip6+len6 (no trunc)
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(6):
            buf = bytearray(region); pos = rng.randrange(REL_START, len(region)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"abs@{REGION_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        a_rows = [r for r in brows if r[2] == 'A']
        subtypes = ('len-extend-nul', 'len-force-utf16', 'len-shorten-nul', 'len-firstbyte-break')
        for k in range(6):
            sub = subtypes[k % 4]; buf = bytearray(region)
            if sub == 'len-extend-nul':
                elig = [x for x in a_rows if x[3] >= 8 and x[0] < brows[-1][0]]
                r = rng.choice(elig); idx = next(i for i, x in enumerate(brows) if x[0] == r[0])
                pos = (r[1] - REGION_BASE) + r[3]; nxt = brows[idx+1][1] - REGION_BASE
                detail = f"entry#{r[0]} nul+pad@{r[1]+r[3]:#x}..{brows[idx+1][1]:#x} 0x00->X"
                for p in range(pos, nxt): buf[p] = ord('X')
            elif sub == 'len-force-utf16':
                r = rng.choice([x for x in a_rows if x[3] >= 2]); pos = (r[1] - REGION_BASE) + 1
                detail = f"entry#{r[0]} byte1@{r[1]+1:#x} ->0x00 (U slot)"
                buf[pos] = 0
            elif sub == 'len-shorten-nul':
                r = rng.choice([x for x in a_rows if x[3] >= 8]); pos = (r[1] - REGION_BASE) + 3
                detail = f"entry#{r[0]} byte3@{r[1]+3:#x} ->0x00 (A slot shrinks)"
                buf[pos] = 0
            else:
                r = rng.choice(brows[10:]); pos = r[1] - REGION_BASE
                detail = f"entry#{r[0]} byte0@{r[1]:#x} ->0x00 (break-at-start)"
                buf[pos] = 0
            cases.append((sub, detail, bytes(buf)))
        print(f"FUZZ seed=0x18({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
        results = [bres]
        for i, (kind, detail, buf) in enumerate(cases, 1):
            p = SCRATCH / f"fz{i:02d}-{kind}.bin"; p.write_bytes(buf)
            results.append(run_case(i, kind, detail, p.read_bytes()))
        mut = results[1:]
        bykind = Counter(r['kind'] for r in mut)
        tot_viol = sum(r['viol'] for r in results); tot_exc = sum(r['exc'] for r in results); maxdt = max(r['dt'] for r in results)
        fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN cases={len(results)} mutated={len(mut)} kinds={dict(sorted(bykind.items()))} entries-range=[{min(r['entries'] for r in mut)},{max(r['entries'] for r in mut)}] violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(cases) == 12 and len(results) == 13, f"FUZZ counts mutated12 total13<=16 (got mutated={len(cases)} total={len(results)})")
        check(tot_viol == 0 and tot_exc == 0, f"FUZZ violations0 exceptions0 hangs0 (got viol={tot_viol} exc={tot_exc})")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
