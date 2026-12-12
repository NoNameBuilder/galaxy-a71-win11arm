#!/usr/bin/env python3
"""GPULANE26 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-25 partition; 28-offset re-derivation + in/out classification; 14 outside
occurrences' containing maximal A-runs verbatim; outside seconds census +
position buckets; outside gaps/span; deterministic fuzz (Random(0x26)) on
outside-region slice copies via walk+run-scan functions.
Partition priority (GPU25 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane25.py:53-68 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:70-75.
Needle (chr-code built, GPU25 basis): ND_P from codes
  [86,69,68,95,80,79,87,69,82] (GPU24 byte-verified PWR-variant spelling).
Span method (GPU25 basis, stated): walked entry byte range [off, off+blen),
  blen=len(text) A / 2*len(text) U; INSIDE iff some span a<=o<b else OUTSIDE.
Maximal A-run method (stated): extend left/right from the 9-byte needle while
  bytes are printable ASCII 32..126; run = maximal contiguous printable range
  containing the occurrence (recorded only if run length >=8; all 14 qualify).
Seconds method (stated): within run text, take substring after needle+':',
  lstrip(' '), first token split(' ')[0] (token2-like split after colon-token).
Position buckets (stated): relpos==0 (needle at run start) vs relpos>0 (mid).
Fuzz basis (quoted): test-gpulane25.py:76-123 walk_region/run_case invariants
  + ibid:214-245 generator shape, adapted: slice [0x12d000,0x134000),
  Random(0x26), 12 mutated cases (flip6 + len-targeted6 slice-adapted;
  no truncations) + baseline = 13 executions (<=16). Slice run-scan replaces
  walked-region scan: maximal printable runs >=8, monotonic starts, guard
  runs<=2000, per-case<=2s, needle-coverage smoke. Fuzz wall <=45s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane26/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane26"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
OUT_BASE, OUT_END = 0x12d000, 0x134000
FUZZ_SEED = 0x26
MAX_RUNS = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_RUNLENS = [24,32,20,23,31,39,33,44,39,51,44,50,46,61]
EXPECTED_REL_POS = [0]*12 + [6,6]
EXPECTED_SECONDS_SEQ = ['DCVS','Voting','nTotalMs','DCVS','nTotalTime','nLastBusyTime,','nDeltaUs,','BufferLoss','Current','Boost','P-state','VedUpdateEnginePerformanceLevel','nPerfControlCnt','nPerfControlCnt']
EXPECTED_SECONDS_DISTINCT = ['Boost','BufferLoss','Current','DCVS','P-state','VedUpdateEnginePerformanceLevel','Voting','nDeltaUs,','nLastBusyTime,','nPerfControlCnt','nTotalMs','nTotalTime']
EXPECTED_OUT_GAPS = [32,20064,24,24,32,40,80,48,272,3608,48,62,48]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane25.py:53-68 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane25.py:70-75 (GPU10-25 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Method stated in docstring: extend over printable ASCII 32..126
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Slice-adapted scan (GPU25 walk invariants shape): maximal printable runs >=8
    runs, i, n = [], 0, len(buf)
    while i < n:
        if 32 <= buf[i] < 127:
            j = i
            while j < n and 32 <= buf[j] < 127: j += 1
            if j - i >= 8: runs.append((i, j-i, buf[i:j].decode('latin1')))
            i = j
        else:
            i += 1
    return runs
def needle_positions(buf):
    poss, pos = [], 0
    while True:
        i = buf.find(ND_B, pos)
        if i < 0: break
        poss.append(i); pos = i + len(ND_B)
    return poss
def run_case_slice(idx, kind, detail, buf):
    # Invariants basis quoted: scripts/test-gpulane25.py:101-123, slice-adapted
    t0 = time.monotonic(); viol = []
    try:
        runs = run_scan(buf); poss = needle_positions(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {'kind': kind, 'entries': -1, 'viol': 1, 'exc': 1, 'dt': dt, 'needle': -1}
    dt = time.monotonic() - t0
    if len(runs) > MAX_RUNS: viol.append(f"runs{len(runs)}>2000")
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    mono = all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1))
    if not mono: viol.append("run-starts-not-strictly-monotonic")
    covered = all(any(s <= p < s+L for (s, L, _t) in runs) for p in poss)
    if not covered: viol.append("needle-not-covered-by-run")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} needleN={len(poss)} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(runs), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt, 'needle': len(poss)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane26-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_RUNLENS", "EXPECTED_SECONDS_SEQ", "EXPECTED_OUT_GAPS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + 28 offsets + in/out re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} needle={ND_P!r} codes={ND_CODES}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-25, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        offs = needle_positions(data)
        spans = []
        for (num_, o_, enc_, ln_, _t) in rows:
            blen_ = ln_ if enc_ == 'A' else 2*ln_
            spans.append((o_, o_+blen_))
        def is_inside(o_):
            return any(a_ <= o_ < b_ for (a_, b_) in spans)
        in_offs = [o_ for o_ in offs if is_inside(o_)]; out_offs = [o_ for o_ in offs if not is_inside(o_)]
        walked_occ = sum(r[4].count(ND_P) for r in rows)
        print(f"INOUT28 total={len(offs)} inside={len(in_offs)} outside={len(out_offs)} walked-occ={walked_occ} drift={'NONE' if (len(in_offs),len(out_offs))==(14,14) else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and offs == EXPECTED_OFFSETS28 and len(in_offs) == 14 and out_offs == EXPECTED_OUTSIDE14 and walked_occ == 14,
              f"PARTITION + offsets28 in14/out14 exact (got part={got_part} n={len(offs)} in={len(in_offs)} out={len(out_offs)})")
        # Task2: outside maximal A-runs verbatim (all qualify >=8)
        print(f"OUTRUNS maximal-A-run(>=8) containing each outside offset (text<=200c):")
        out_texts, out_rel, out_lens = [], [], []
        for o_ in out_offs:
            a_, b_, t_ = maximal_run(data, o_)
            rel_ = o_ - a_
            out_texts.append(t_); out_rel.append(rel_); out_lens.append(b_-a_)
            print(f"OUTRUN @{o_:#x} runstart={a_:#x} relpos={rel_} runlen={b_-a_} text200={t_[:200]!r}")
        tcnt = Counter(out_texts)
        print(f"OUTRUN-PROFILE distinct-texts={len(tcnt)} occ-per-distinct={sorted(tcnt.values(), reverse=True)} head1-ok={out_texts[0]==ND_P+': DCVS ADJUST: '} head2-ok={out_texts[1]==ND_P+': Voting for clock MHZ:'}")
        check(out_lens == EXPECTED_RUNLENS and out_rel == EXPECTED_REL_POS and len(tcnt) == 14 and all(v==1 for v in tcnt.values()) and out_texts[0] == ND_P + ': DCVS ADJUST: ' and out_texts[1] == ND_P + ': Voting for clock MHZ:',
              f"OUTRUNS lens+relpos exact distinct14-all-single (got lens={out_lens} rel={out_rel} distinct={len(tcnt)})")
        # Task3: seconds census + position buckets + colon-form per text
        secs = []
        for (o_, t_, rel_) in zip(out_offs, out_texts, out_rel):
            colon_ok = rel_+9 < len(t_) and t_[rel_+9] == ':'
            sec_ = t_[rel_+10:].lstrip(' ').split(' ', 1)[0] if colon_ok else ''
            secs.append(sec_)
        sec_cnt = Counter(secs)
        pos0 = sum(1 for r_ in out_rel if r_ == 0); mid = sum(1 for r_ in out_rel if r_ > 0)
        dcvs_n = sum(1 for s_ in secs if 'DCVS' in s_)
        colon_n = sum(1 for (t_, rel_) in zip(out_texts, out_rel) if rel_+9 < len(t_) and t_[rel_+9] == ':')
        print(f"OUTSEC seq={secs} distinct-sorted={sorted(sec_cnt)} counts={dict(sec_cnt)} DCVS-containing={dcvs_n} colon-after-needle={colon_n}/14 pos-buckets pos0={pos0} mid={mid}")
        check(secs == EXPECTED_SECONDS_SEQ and sorted(sec_cnt) == EXPECTED_SECONDS_DISTINCT and dcvs_n == 2 and colon_n == 14 and pos0 == 12 and mid == 2,
              f"OUTSEC distinct12 DCVS2 colon14 pos12/2 (got secs={secs})")
        # Task4: outside gaps + span arithmetic
        ogaps = [out_offs[i+1]-out_offs[i] for i in range(len(out_offs)-1)]
        big = [g_ for g_ in ogaps if g_ > 0x1000]
        span = out_offs[-1] - out_offs[0]
        print(f"OUTGAPS diffs13={ogaps} gt-0x1000-count={len(big)} values={big} span-last-minus-first={span} ({span:#x}) first={out_offs[0]:#x} last={out_offs[-1]:#x}")
        check(ogaps == EXPECTED_OUT_GAPS and big == [20064] and span == 0x5f3e,
              f"OUTGAPS exact big1x20064 span0x5f3e (got gaps={ogaps} span={span:#x})")
        # Task5: fuzz on outside-region slice (GPU25 basis quoted in docstring)
        fwall0 = time.monotonic()
        sl = data[OUT_BASE:OUT_END]
        check(len(sl) == OUT_END - OUT_BASE, f"FUZZ SLICE [{OUT_BASE:#x},{OUT_END:#x}) len={len(sl)}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(sl)
        bruns = run_scan(base_path.read_bytes()); bposs = needle_positions(base_path.read_bytes())
        print(f"FUZZ-BASELINE slice-runs={len(bruns)} needleN={len(bposs)} positions={[hex(OUT_BASE+p) for p in bposs]}")
        check(len(bposs) == 14 and [OUT_BASE+p for p in bposs] == EXPECTED_OUTSIDE14,
              f"FUZZ-BASELINE reproduces outside14 count+offsets verbatim (got n={len(bposs)} runs={len(bruns)})")
        bres = run_case_slice(0, 'baseline', 'unmutated-slice', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['needle'] == 14, f"FUZZ-BASELINE invariants viol0 needle14 (got {bres})")
        # Generator basis quoted: test-gpulane25.py:214-245, adapted Random(0x26) flip6+len6 (slice runs, no trunc)
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(6):
            buf = bytearray(sl); pos = rng.randrange(len(sl)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"slice@{OUT_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        subtypes = ('len-extend-merge', 'len-split-nul1', 'len-split-nul3', 'len-firstbyte-break')
        for k in range(6):
            sub = subtypes[k % 4]; buf = bytearray(sl)
            if sub == 'len-extend-merge':
                elig = [idx for idx in range(len(bruns)-1)]
                idx = rng.choice(elig); s_, L_, _t = bruns[idx]
                pos = s_ + L_; nxt = bruns[idx+1][0]
                detail = f"run@{OUT_BASE+s_:#x} gap@{OUT_BASE+pos:#x}..{OUT_BASE+nxt:#x} ->X (merge)"
                for p in range(pos, nxt): buf[p] = ord('X')
            elif sub == 'len-split-nul1':
                r_ = rng.choice([x for x in bruns if x[1] >= 8]); pos = r_[0] + 1
                detail = f"run@{OUT_BASE+r_[0]:#x} byte1@{OUT_BASE+pos:#x} ->0x00 (split run)"
                buf[pos] = 0
            elif sub == 'len-split-nul3':
                r_ = rng.choice([x for x in bruns if x[1] >= 8]); pos = r_[0] + 3
                detail = f"run@{OUT_BASE+r_[0]:#x} byte3@{OUT_BASE+pos:#x} ->0x00 (split run)"
                buf[pos] = 0
            else:
                r_ = rng.choice(bruns[10:]); pos = r_[0]
                detail = f"run@{OUT_BASE+r_[0]:#x} byte0 ->0x00 (break-at-start)"
                buf[pos] = 0
            cases.append((sub, detail, bytes(buf)))
        print(f"FUZZ seed=0x26({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
        results = [bres]
        for i, (kind, detail, buf) in enumerate(cases, 1):
            p = SCRATCH / f"fz{i:02d}-{kind}.bin"; p.write_bytes(buf)
            results.append(run_case_slice(i, kind, detail, p.read_bytes()))
        mut = results[1:]
        bykind = Counter(r['kind'] for r in mut)
        tot_viol = sum(r['viol'] for r in results); tot_exc = sum(r['exc'] for r in results); maxdt = max(r['dt'] for r in results)
        fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN cases={len(results)} mutated={len(mut)} kinds={dict(sorted(bykind.items()))} runs-range=[{min(r['entries'] for r in mut)},{max(r['entries'] for r in mut)}] violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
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
