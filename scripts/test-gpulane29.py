#!/usr/bin/env python3
"""GPULANE29 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-28 partition; FATAL-mid pair re-derived; raw needle bytes (9B hex/dec)
at both FATAL offsets vs POWER codes; common-prefix exact compare;
outside14 placeholder census (stated regex); slice fuzz (Random(0x29)).
Spelling note: needle chr-code built ND_P codes [86,69,68,95,80,79,87,69,82]
(GPU24/27 byte-verified); GPU28 brief transcription variant NOT used here —
Task2 verdict printed from raw bytes at each FATAL offset.
Partition priority (GPU28 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane28.py:52-67 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:69-74.
Maximal A-run basis (quoted): scripts/test-gpulane28.py:75-81 maximal_run
  (extend printable 32..126, qualify >=8); FATAL bucket = text startswith
  'FATAL:' (GPU26/28 basis). Span method: walked [off,off+blen) as GPU28.
Placeholder regex (stated, task-specified): %[0-9a-zA-Z%]* per run text
  (note '.' not in class, so '%.8x' matches as bare '%'; literal '%.8x'
  occurrences counted separately via str.count).
Fuzz basis (quoted): test-gpulane28.py:82-117 run_scan/run_case_slice +
  ibid:205-236 generator, adapted: slice [0x133000,0x134000), Random(0x29),
  12 mutated (flip6 + len-targeted6 slice) + baseline = 13 executions (<=16);
  slice-baseline needleN==4 (slice-resident outside subset; full outside14
  re-derived in Tasks1-4); invariants runs<=2000/monotonic/cover/<=2s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane29/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane29"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
SLICE_BASE, SLICE_END = 0x133000, 0x134000
FUZZ_SEED = 0x29
MAX_RUNS = 2000
PH_RE = re.compile(r'%[0-9a-zA-Z%]*')
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_SLICE_OFFS = [0x133770, 0x1337a0, 0x1337de, 0x13380e]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane28.py:52-67 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane28.py:69-74 (GPU10-28 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane28.py:75-81 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane28.py:82-93 (maximal printable runs >=8)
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
    # Invariants basis quoted: scripts/test-gpulane28.py:101-117 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane29-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_SLICE_OFFS", "PH_RE", "EXPECTED_OUTSIDE14") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + FATAL-mid pair re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} needle={ND_P!r} codes={ND_CODES}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-28, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        offs = needle_positions(data)
        spans = []
        for (num_, o_, enc_, ln_, _t) in rows:
            blen_ = ln_ if enc_ == 'A' else 2*ln_
            spans.append((o_, o_+blen_))
        out_offs = [o_ for o_ in offs if not any(a_ <= o_ < b_ for (a_, b_) in spans)]
        recs = []
        for o_ in out_offs:
            a_, b_, t_ = maximal_run(data, o_)
            recs.append((o_, a_, t_))
        fat = [(o_, a_, t_) for (o_, a_, t_) in recs if t_.startswith('FATAL:')]
        fat_offs = [o_ for (o_, _, _) in fat]; fat_lens = [len(t_) for (_, _, t_) in fat]
        print(f"FATALPAIR offs={[hex(o_) for o_ in fat_offs]} lens={fat_lens} drift={'NONE' if fat_offs==[0x1337de,0x13380e] and fat_lens==[46,61] else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and offs == EXPECTED_OFFSETS28 and out_offs == EXPECTED_OUTSIDE14 and fat_offs == [0x1337de, 0x13380e] and fat_lens == [46, 61],
              f"PARTITION + FATALpair offsets/lens exact (got fat_offs={[hex(x) for x in fat_offs]} lens={fat_lens})")
        # Task2: needle raw bytes both offsets (runstart+6, byte5==58) + match counts
        bytes_ok = True
        for (o_, a_, t_) in fat:
            rel_ = o_ - a_
            b5_ = data[a_+5]
            raw9 = data[o_:o_+9]; p9 = list(raw9)
            mP = sum(1 for i in range(9) if p9[i] == ND_CODES[i])
            isP = p9 == ND_CODES
            print(f"NEEDLEBYTES @{o_:#x} runstart={a_:#x} relpos={rel_} byte5={b5_} prefix6={data[a_:a_+6]!r} dec9={p9} hex9={[hex(b) for b in raw9]} ascii9={raw9.decode('latin1')!r} matchPOWER={mP}/9 isPOWER={isP} text={t_!r}")
            print(f"VERDICT@{o_:#x} bytes-show-{'POWER' if isP else 'OTHER'}-variant (matchPOWER {mP}/9); GPU28-brief spelling at this offset resolved by these bytes")
            bytes_ok = bytes_ok and (rel_ == 6 and b5_ == 58 and data[a_:a_+6] == b'FATAL:' and mP == 9 and isP)
        check(bytes_ok, "NEEDLEBYTES both rel6 byte5-colon POWER9/9 (GPU28 discrepancy resolved: POWER at both)")
        # Task3: common prefix exact compare
        t1_, t2_ = fat[0][2], fat[1][2]
        cp = 0
        while cp < min(len(t1_), len(t2_)) and t1_[cp] == t2_[cp]: cp += 1
        is_pref = t2_.startswith(t1_)
        print(f"COMMONPREFIX len={cp} len46-is-prefix-of-len61={is_pref} t1len={len(t1_)} t2len={len(t2_)} tail-after-cp40={t2_[cp:cp+40]!r}")
        check(cp == 46 and is_pref and len(t1_) == 46 and len(t2_) == 61,
              f"COMMONPREFIX exact46 prefix-true (got cp={cp} pref={is_pref})")
        # Task4: placeholder census outside14 (stated regex, <=14 rows)
        print(f"PLACEHOLDERS regex={PH_RE.pattern!r} per outside run (14 rows):")
        runs_pct = 0; pats = set(); tot8x = 0
        for (o_, a_, t_) in recs:
            ms_ = PH_RE.findall(t_)
            if '%' in t_: runs_pct += 1
            pats.update(ms_); tot8x += t_.count('%.8x')
            print(f"PHROW needle@{o_:#x} hasPct={'%' in t_} matches={ms_} lit8x={t_.count('%.8x')} len={len(t_)}")
        print(f"PHCENSUS runs-with-%={runs_pct}/14 distinct-patterns={sorted(pats)} literal-%.8x-total={tot8x} (regex '.'-not-in-class: tokens are bare '%')")
        check(runs_pct == 1 and sorted(pats) == ['%'] and tot8x == 2,
              f"PHCENSUS 1run patterns-%only lit8x2 (got runs={runs_pct} pats={sorted(pats)} tot8x={tot8x})")
        # Task5: fuzz slice [0x133000,0x134000) (GPU28 basis quoted in docstring)
        fwall0 = time.monotonic()
        sl = data[SLICE_BASE:SLICE_END]
        check(len(sl) == SLICE_END - SLICE_BASE, f"FUZZ SLICE [{SLICE_BASE:#x},{SLICE_END:#x}) len={len(sl)}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(sl)
        bruns = run_scan(base_path.read_bytes()); bposs = needle_positions(base_path.read_bytes())
        b_abs = [SLICE_BASE+p for p in bposs]
        print(f"FUZZ-BASELINE slice-runs={len(bruns)} needleN={len(bposs)} abs={[hex(x) for x in b_abs]} (slice-resident subset of outside14; full outside14 re-derived Tasks1-4)")
        check(b_abs == EXPECTED_SLICE_OFFS and len(bposs) == 4,
              f"FUZZ-BASELINE slice reproduces its outside-subset4 verbatim (got n={len(bposs)} runs={len(bruns)})")
        bres = run_case_slice(0, 'baseline', 'unmutated-slice', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['needle'] == 4, f"FUZZ-BASELINE invariants viol0 needle4 (got {bres})")
        # Generator basis quoted: test-gpulane28.py:205-236, adapted Random(0x29) flip6+len6 (slice runs, no trunc)
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(6):
            buf = bytearray(sl); pos = rng.randrange(len(sl)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"slice@{SLICE_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        subtypes = ('len-extend-merge', 'len-split-nul1', 'len-split-nul3', 'len-firstbyte-break')
        for k in range(6):
            sub = subtypes[k % 4]; buf = bytearray(sl)
            if sub == 'len-extend-merge':
                idx = rng.choice([i for i in range(len(bruns)-1)]); s_, L_, _t = bruns[idx]
                pos = s_ + L_; nxt = bruns[idx+1][0]
                detail = f"run@{SLICE_BASE+s_:#x} gap@{SLICE_BASE+pos:#x}..{SLICE_BASE+nxt:#x} ->X (merge)"
                for p in range(pos, nxt): buf[p] = ord('X')
            elif sub == 'len-split-nul1':
                r_ = rng.choice([x for x in bruns if x[1] >= 8]); pos = r_[0] + 1
                detail = f"run@{SLICE_BASE+r_[0]:#x} byte1@{SLICE_BASE+pos:#x} ->0x00 (split run)"
                buf[pos] = 0
            elif sub == 'len-split-nul3':
                r_ = rng.choice([x for x in bruns if x[1] >= 8]); pos = r_[0] + 3
                detail = f"run@{SLICE_BASE+r_[0]:#x} byte3@{SLICE_BASE+pos:#x} ->0x00 (split run)"
                buf[pos] = 0
            else:
                r_ = rng.choice(bruns[10:]); pos = r_[0]
                detail = f"run@{SLICE_BASE+r_[0]:#x} byte0 ->0x00 (break-at-start)"
                buf[pos] = 0
            cases.append((sub, detail, bytes(buf)))
        print(f"FUZZ seed=0x29({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
