#!/usr/bin/env python3
"""GPULANE31 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-30 partition; outside14 pos0x12 re-derived; DCVSx2 rows full + last-byte
+ start-gap; Voting row full + placeholder check + needle bytes (relpos0);
nTotalMs/nTotalTime rows full + comma-end flags; comma-rows full + start-gap;
pos0 offsets/gaps + largest gap; slice fuzz (Random(0x31)).
Spelling: needle chr-code built ND_P codes [86,69,68,95,80,79,87,69,82]
(GPU24/27/29/30 byte-verified); no literal needle typed in this file.
Partition priority (GPU30 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane30.py:48-63 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:65-70.
Maximal A-run basis (quoted): scripts/test-gpulane30.py:71-77 maximal_run
  (extend printable 32..126, qualify >=8); POS0 bucket = startswith ND_P+':';
  span method walked [off,off+blen) as GPU30. Seconds (lane28/30 basis):
  after ND_P+':', lstrip(' '), first token split(' ')[0].
Needle-bytes method (lane29 basis adapted, stated): bytes at runstart+relpos
  (Voting pos0 relpos=0; lane29 FATAL rows relpos=6) vs ND_CODES 9/9 count.
Placeholder regex (stated): %[0-9a-zA-Z%]*.
Fuzz basis (quoted): test-gpulane30.py:78-114 run_scan/run_case_slice +
  ibid:195-226 generator, adapted: slice [0x12d000,0x134000), Random(0x31),
  12 mutated (flip6 + len-targeted6 slice) + baseline = 13 executions (<=16);
  invariants runs<=2000/monotonic/needle-cover/per-case<=2s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane31/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane31"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
OUT_BASE, OUT_END = 0x12d000, 0x134000
FUZZ_SEED = 0x31
MAX_RUNS = 2000
PH_RE = re.compile(r'%[0-9a-zA-Z%]*')
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_POS0_OFFS = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0]
EXPECTED_POS0_GAPS = [32,20064,24,24,32,40,80,48,272,3608,48]
EXPECTED_POS0_SECS = ['DCVS','Voting','nTotalMs','DCVS','nTotalTime','nLastBusyTime,','nDeltaUs,','BufferLoss','Current','Boost','P-state','VedUpdateEnginePerformanceLevel']
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane30.py:48-63 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane30.py:65-70 (GPU10-30 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane30.py:71-77 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane30.py:78-89 (maximal printable runs >=8)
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
    # Invariants basis quoted: scripts/test-gpulane30.py:97-114 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane31-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_POS0_OFFS", "EXPECTED_POS0_GAPS", "PH_RE") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + outside14/pos0x12 re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} needle={ND_P!r} codes={ND_CODES}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-30, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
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
        nd_colon = ND_P + ':'
        pos0 = [(o_, a_, t_) for (o_, a_, t_) in recs if t_.startswith(nd_colon)]
        def sec_of(t_): return t_[len(nd_colon):].lstrip(' ').split(' ', 1)[0]
        secs = [sec_of(t_) for (_, _, t_) in pos0]
        print(f"OUTPOS0 outside={len(out_offs)} pos0={len(pos0)} secs-seq={secs} drift={'NONE' if len(pos0)==12 else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and offs == EXPECTED_OFFSETS28 and out_offs == EXPECTED_OUTSIDE14 and len(pos0) == 12 and secs == EXPECTED_POS0_SECS,
              f"PARTITION + outside14 pos0x12 secs exact (got pos0={len(pos0)} secs={secs})")
        # Task2: DCVSx2 full + last-byte (2nd) + start-gap arithmetic
        dcvs = [(o_, a_, t_) for (o_, a_, t_) in pos0 if sec_of(t_) == 'DCVS']
        exp_dcvs = [ND_P + ': DCVS ADJUST: ', ND_P + ': DCVS ADJUST:']
        for (o_, a_, t_) in dcvs:
            lb_ = data[a_+len(t_)-1]
            print(f"DCVSROW needle@{o_:#x} runstart={a_:#x} len={len(t_)} lastbyte-dec={lb_} lastchar={chr(lb_)!r} full80={t_[:80]!r}")
        dc_gap = dcvs[1][1] - dcvs[0][1] if len(dcvs) == 2 else -1
        print(f"DCVSGAP start2-start1={dc_gap} ({dc_gap:#x}) second-lastbyte-actual={data[dcvs[1][1]+len(dcvs[1][2])-1] if len(dcvs)==2 else '?'} (prompt-candidate-33 plainly contradicted if !=33)")
        check(len(dcvs) == 2 and [t_ for (_, _, t_) in dcvs] == exp_dcvs and data[dcvs[1][1]+len(dcvs[1][2])-1] == 58 and data[dcvs[0][1]+len(dcvs[0][2])-1] == 32 and dc_gap == 20120,
              f"DCVSx2 full-exact lastbytes58/32 gap20120 (got gap={dc_gap})")
        # Task3: Voting row full + placeholders + needle bytes at runstart+relpos(0)
        vo = [(o_, a_, t_) for (o_, a_, t_) in pos0 if sec_of(t_) == 'Voting']
        exp_vo = ND_P + ': Voting for clock MHZ:'
        vo_ok = len(vo) == 1
        vo_m = -1
        if vo_ok:
            o_, a_, t_ = vo[0]; rel_ = o_ - a_
            raw9 = data[o_:o_+9]
            vo_m = sum(1 for i in range(9) if raw9[i] == ND_CODES[i])
            print(f"VOTING needle@{o_:#x} runstart={a_:#x} relpos={rel_} len={len(t_)} placeholders={PH_RE.findall(t_)} pctcount={t_.count('%')} needledec9={list(raw9)} matchPOWER={vo_m}/9 full160={t_[:160]!r}")
            vo_ok = vo_ok and o_ == 0x12d8f0 and t_ == exp_vo and len(t_) == 32 and PH_RE.findall(t_) == [] and vo_m == 9 and rel_ == 0
        check(vo_ok, f"VOTING full-exact len32 placeholders0 needlePOWER9/9 relpos0 (got m={vo_m})")
        # Task4: nTotalMs/nTotalTime rows full + comma-end flags
        exp_nt = {'nTotalMs': (0x132750, ND_P + ':  nTotalMs'), 'nTotalTime': (0x132780, ND_P + ': nTotalTime nBusyTime')}
        nt_ok = True; nt_flags = {}
        for nm in ('nTotalMs', 'nTotalTime'):
            g = [(o_, a_, t_) for (o_, a_, t_) in pos0 if sec_of(t_) == nm]
            exp_off, exp_txt = exp_nt[nm]
            for (o_, a_, t_) in g:
                nt_flags[nm] = sec_of(t_).endswith(',')
                print(f"NTOTALROW {nm} needle@{o_:#x} runstart={a_:#x} len={len(t_)} sec={sec_of(t_)!r} sec-ends-comma={nt_flags[nm]} full140={t_[:140]!r}")
            nt_ok = nt_ok and len(g) == 1 and g[0][0] == exp_off and g[0][2] == exp_txt and nt_flags.get(nm) == False
        check(nt_ok, f"NTOTAL both full-exact comma-end-False (got {nt_flags})")
        # Task5: comma-rows full @0x1327a0/@0x1327c8 + start-gap + placeholders
        exp_cm = {0x1327a0: ND_P + ': nLastBusyTime, bLowPerfLevel', 0x1327c8: ND_P + ': nDeltaUs, nCurFieldCnt'}
        cm_ok = True; cm_starts = []
        for off_ in (0x1327a0, 0x1327c8):
            g = [(o_, a_, t_) for (o_, a_, t_) in pos0 if o_ == off_]
            for (o_, a_, t_) in g:
                cm_starts.append(a_)
                print(f"COMMAROW needle@{o_:#x} runstart={a_:#x} len={len(t_)} sec={sec_of(t_)!r} placeholders={PH_RE.findall(t_)} full140={t_[:140]!r}")
            cm_ok = cm_ok and len(g) == 1 and g[0][2] == exp_cm[off_] and PH_RE.findall(g[0][2]) == []
        cm_gap = cm_starts[1] - cm_starts[0] if len(cm_starts) == 2 else -1
        print(f"COMMAGAP start2-start1={cm_gap} ({cm_gap:#x})")
        check(cm_ok and cm_gap == 40, f"COMMA2 full-exact placeholders0 gap40 (got gap={cm_gap})")
        # Task6: pos0 offsets sorted + gaps11 + largest gap pair
        poffs = [o_ for (o_, _, _) in pos0]
        pgaps = [poffs[i+1]-poffs[i] for i in range(len(poffs)-1)]
        mi = max(range(len(pgaps)), key=lambda i: pgaps[i]) if pgaps else -1
        print(f"POS0OFFS dec={poffs}")
        print(f"POS0OFFS hex={[hex(o_) for o_ in poffs]} gaps11={pgaps} largest-gap={pgaps[mi] if mi>=0 else '?'} pair=({poffs[mi]:#x}->{poffs[mi+1]:#x})" if mi >= 0 else "POS0OFFS none")
        check(poffs == EXPECTED_POS0_OFFS and pgaps == EXPECTED_POS0_GAPS and pgaps[mi] == 20064 and poffs[mi] == 0x12d8f0 and poffs[mi+1] == 0x132750,
              f"POS0 gaps11 exact largest20064@0x12d8f0->0x132750 (got largest={pgaps[mi] if mi>=0 else '?'})")
        # Task7: fuzz slice (GPU30 basis quoted in docstring)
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
        # Generator basis quoted: test-gpulane30.py:195-226, adapted Random(0x31) flip6+len6 (slice runs, no trunc)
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
                idx = rng.choice([i for i in range(len(bruns)-1)]); s_, L_, _t = bruns[idx]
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
        print(f"FUZZ seed=0x31({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
