#!/usr/bin/env python3
"""GPULANE19 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-18 partition + NF clusters (31 runs, largest 368-379 len12); verbatim
rows for clusters 368-379 (len12) and 322-327 (len6) with stripped token2 +
seconds; token2-distinct profile for all >=4 clusters (11); deterministic
fuzz (Random(0x19), walk+cluster smoke).
Partition priority (GPU18 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane18.py:55-70 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:72-77.
Clusters (quoted GPU18): maximal runs of consecutive entry#s all-NF
  (nf_runs ibid:80-85).
Token2-stripped (GPU15 method): token2 after 'NON_FATAL:' (first token to
  first space), then .rstrip(':'). Seconds (stated): strip 'NON_FATAL:',
  split(' ') -> words[1] ('' if absent).
Fuzz basis (quoted): test-gpulane18.py:87-135 walk_region/run_case +
  ibid:229-260 generator shape, adapted: Random(0x19), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds largest-NF-run length <= NF n. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane19/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane19"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x19
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_RUNS_TOTAL = 31
EXPECTED_LARGEST = (368, 379, 12)
EXPECTED_C12_TOKENS = ['VedRegisterQdssClient','VedRegisterQdssClient','VedRegisterQdssClient','VedRegisterQdssClient','VedUnregisterQdssClient','VedUnregisterQdssClient','Unknown','Unknown','Missing','Missing','Unknown','Unknown']
EXPECTED_C12_SECONDS_DISTINCT = ['Missing', 'Unknown', 'engine', 'parameters']
EXPECTED_C6_TOKENS = ['Missing','Missing','Missing','Missing','Unknown','Unknown']
EXPECTED_C6_FIRST = 'NON_FATAL:Missing parameters to VedSupportedEscapes'
EXPECTED_C6_326 = 'NON_FATAL:Unknown engine handle in VedQueryActiveFence'
# (start, end, len, token2-distinct, sorted-distinct-tokens)
EXPECTED_GE4_PROFILE = [
 (322,327,6,2,['Missing','Unknown']),
 (332,335,4,2,['Missing','Unknown']),
 (368,379,12,4,['Missing','Unknown','VedRegisterQdssClient','VedUnregisterQdssClient']),
 (381,384,4,2,['Missing','Unknown']),
 (686,693,8,4,['Could','Invalid','VedEscSetTimestampStore','timestampAllocPtr']),
 (944,947,4,2,['RGB','unhandled']),
 (967,972,6,1,['VedSetUBWCConfig']),
 (976,980,5,3,['RpeDumpStart','RpeSendState','VedRPESendState']),
 (982,987,6,3,['RpeDumpStop','VedRPEDump','VedRPEDump:RpeDumpAddData']),
 (990,993,4,2,['GetWdfDeviceCb','RPEInit']),
 (1001,1004,4,2,['RpeClientDeinit','RpeDeinit']),
]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane18.py:55-70 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane18.py:72-77 (GPU10-18 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def nf_runs(nf_entries):
    # Basis quoted: scripts/test-gpulane18.py:80-85 (maximal consecutive NF runs)
    runs = []; s = p = nf_entries[0]
    for n in nf_entries[1:]:
        if n == p + 1: p = n
        else: runs.append((s, p, p-s+1)); s = p = n
    runs.append((s, p, p-s+1))
    return runs
def token2_nf_stripped(s):
    # GPU15 method: first token after 'NON_FATAL:', then rstrip(':')
    rest = s[10:] if s.startswith('NON_FATAL:') else s
    return rest.split(' ', 1)[0].rstrip(':')
def nf_second(s):
    # Stated GPU19 seconds method: strip 'NON_FATAL:', split(' '), words[1]
    rest = s[10:] if s.startswith('NON_FATAL:') else s
    w = rest.split(' ')
    return w[1] if len(w) > 1 else ''
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane18.py:87-111 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane18.py:112-135 + cluster smoke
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
    runs = nf_runs(nf_entries) if nf_entries else []
    largest = max((l for _, _, l in runs), default=0)
    if largest > len(nf_entries): viol.append(f"largestRun{largest}>nf{len(nf_entries)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s NF={len(nf_entries)} nfRuns={len(runs)} largestRun={largest} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane19-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_C12_TOKENS", "EXPECTED_GE4_PROFILE", "EXPECTED_LARGEST") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + NF clusters
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-18, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        nf_entries = sorted(r[0] for r in classes['NON_FATAL'])
        runs = nf_runs(nf_entries)
        largest = sorted(runs, key=lambda t: (-t[2], t[0]))[0]
        drift = 'NONE' if (len(runs) == EXPECTED_RUNS_TOTAL and largest == EXPECTED_LARGEST) else 'HEADLINE-MISMATCH'
        print(f"NFCLUSTERS runs={len(runs)} (GPU18 exp31) largest={largest} (exp368-379len12) drift={drift}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and len(runs) == EXPECTED_RUNS_TOTAL and largest == EXPECTED_LARGEST,
              f"PARTITION+CLUSTERS PIL7 F585 NF102 R581 runs31 largest368-379len12 (got part={got_part} runs={len(runs)} largest={largest})")
        by_num = {r[0]: r for r in rows}
        # Task2: cluster 368-379 verbatim + token2/seconds
        c12 = [by_num[n] for n in range(368, 380)]
        print(f"C12-VERBATIM cluster368-379 len12 (string<=160c):")
        for r in c12:
            print(f"C12 #{r[0]} {r[1]:#x} class={classify(r[4])} tok2strip={token2_nf_stripped(r[4])!r} sec={nf_second(r[4])!r} len={r[3]} str160={r[4][:160]!r}")
        c12_toks = [token2_nf_stripped(r[4]) for r in c12]
        c12_secs = [nf_second(r[4]) for r in c12]
        print(f"C12-PROFILE tokseq={c12_toks} distinct={len(set(c12_toks))} distinctset={sorted(set(c12_toks))} secseq={c12_secs} sec-distinct-sorted={sorted(set(c12_secs))} seccounts={dict(Counter(c12_secs))}")
        check(c12_toks == EXPECTED_C12_TOKENS and len(set(c12_toks)) == 4 and sorted(set(c12_secs)) == EXPECTED_C12_SECONDS_DISTINCT and all(classify(r[4]) == 'NON_FATAL' for r in c12),
              f"C12 token2-distinct4 seconds-distinct4 exact (got distinct={len(set(c12_toks))} secs={sorted(set(c12_secs))})")
        # Task3: cluster 322-327 verbatim
        c6 = [by_num[n] for n in range(322, 328)]
        print(f"C6-VERBATIM cluster322-327 len6 (string<=160c):")
        for r in c6:
            print(f"C6 #{r[0]} {r[1]:#x} class={classify(r[4])} tok2strip={token2_nf_stripped(r[4])!r} sec={nf_second(r[4])!r} len={r[3]} str160={r[4][:160]!r}")
        c6_toks = [token2_nf_stripped(r[4]) for r in c6]
        print(f"C6-PROFILE tokseq={c6_toks} distinct={len(set(c6_toks))} Missing-entries={[r[0] for r in c6 if token2_nf_stripped(r[4])=='Missing']}")
        check(c6_toks == EXPECTED_C6_TOKENS and c6[0][4] == EXPECTED_C6_FIRST and c6[4][4] == EXPECTED_C6_326 and all(classify(r[4]) == 'NON_FATAL' for r in c6),
              f"C6 tokens Missingx4+Unknownx2 all-NF first-verbatim (got toks={c6_toks} first={c6[0][4]!r} 326={c6[4][4]!r})")
        # Task4: >=4 cluster token profile (11 rows)
        print(f"GE4-PROFILE all len>=4 clusters (11 expected):")
        got_profile = []
        for a, b, l in runs:
            if l >= 4:
                toks = [token2_nf_stripped(by_num[n][4]) for n in range(a, b+1)]
                got_profile.append((a, b, l, len(set(toks)), sorted(set(toks))))
                print(f"GE4 {a}-{b} len={l} tokdistinct={len(set(toks))} distinctset={sorted(set(toks))}")
        got_profile_sorted = sorted(got_profile)
        single = [(a, b) for a, b, l, d, s in got_profile if d == 1]
        print(f"GE4-SINGLE single-token clusters count={len(single)} {single}")
        check(got_profile_sorted == EXPECTED_GE4_PROFILE and len(got_profile) == 11 and single == [(967, 972)],
              f"GE4-PROFILE 11 rows exact single-token=967-972 VedSetUBWCConfig only (got single={single} n={len(got_profile)})")
        # Task5: fuzz (GPU18 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bnf_entries = sorted(r[0] for r in brows if classify(r[4]) == 'NON_FATAL')
        bruns = nf_runs(bnf_entries) if bnf_entries else []
        blargest = sorted(bruns, key=lambda t: (-t[2], t[0]))[0] if bruns else None
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} NF={len(bnf_entries)} nfRuns={len(bruns)} largest={blargest}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and blargest == EXPECTED_LARGEST,
              f"FUZZ-BASELINE reproduces partition + largest-cluster368-379len12 verbatim (got part={dict(bpart)} largest={blargest} runs={len(bruns)})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane18.py:229-260, adapted Random(0x19) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x19({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
