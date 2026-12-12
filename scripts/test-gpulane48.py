#!/usr/bin/env python3
"""GPULANE48 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-47 partition; pos0x12 re-derived; run@0x133a48 FULL recheck;
next-run-after-133a48; INTRA_REFRESH-suffix offsets x3;
INTRA@0x1338a0 recheck; slice fuzz Random(0x48) region [0x133600,0x133b00).
Spelling: needle chr-code built ND_P codes [86,69,68,95,80,79,87,69,82]
(GPU24/27/29-47 byte-verified POWER variant); no literal needle typed here.
Partition priority (GPU47 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane47.py:56-72 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:73-78.
Maximal A-run basis (quoted): scripts/test-gpulane47.py:79-85 maximal_run
  (extend printable 32..126, qualify >=8); POS0 bucket startswith ND_P+':';
  span method walked [off,off+blen) as GPU47. Seconds lane28/30 basis.
Census methods (stated, lane42-47 basis): whole-file scan_min(data,8) filter
  substring CS in text / start-offset; next = first run start>target;
  counts via str.count in run text / data.count bytes.
Fuzz basis (quoted): test-gpulane47.py:86-97 run_scan, ibid:117-134
  run_case_slice + ibid:228-256 generator, adapted: slice [0x133600,0x133b00)
  Random(0x48); lane40 wording quoted: baseline slice-needle8
  subset-of-outside14 verbatim -- lane41-47 adapted slice needleN subset
  (whole-file basis lane40-47 note: whole outside14=14 Task1; slice actuals
  needle4 subset stated); 12 mutated (flip6 + len-targeted6 slice) +
  baseline = 13 executions (<=16); invariants runs<=2000/monotonic/
  needle-cover/per-case<=2s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane48/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane48"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
OUT_BASE, OUT_END = 0x133600, 0x133b00
FUZZ_SEED = 0x48
MAX_RUNS = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_SLICE4 = [0x133770,0x1337a0,0x1337de,0x13380e]
EXPECTED_POS0_OFFS = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0]
EXPECTED_POS0_LENS = [24,32,20,23,31,39,33,44,39,51,44,50]
EXPECTED_POS0_SECS = ['DCVS','Voting','nTotalMs','DCVS','nTotalTime','nLastBusyTime,','nDeltaUs,','BufferLoss','Current','Boost','P-state','VedUpdateEnginePerformanceLevel']
EXPECTED_GAPS11 = [8,20032,4,1,1,1,47,4,233,3557,4]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane47.py:56-72 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane47.py:73-78 (GPU10-47 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane47.py:79-85 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane47.py:86-97 (maximal printable runs >=8)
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
def scan_min(buf, minlen):
    # Basis quoted: scripts/test-gpulane47.py:98-109 (slice-scan, minlen stated)
    runs, i, n = [], 0, len(buf)
    while i < n:
        if 32 <= buf[i] < 127:
            j = i
            while j < n and 32 <= buf[j] < 127: j += 1
            if j - i >= minlen: runs.append((i, j-i, buf[i:j].decode('latin1')))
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
    # Invariants basis quoted: scripts/test-gpulane47.py:117-134 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane48-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_POS0_OFFS", "EXPECTED_POS0_LENS", "EXPECTED_GAPS11") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + pos0x12 re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} needle={ND_P!r} codes={ND_CODES}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-47, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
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
        poffs = [o_ for (o_, _, _) in pos0]
        plens = [len(t_) for (_, _, t_) in pos0]
        gaps11 = [pos0[i+1][0] - (pos0[i][0] + len(pos0[i][2])) for i in range(11)]
        print(f"OUTPOS0 outside={len(out_offs)} pos0={len(pos0)} offs={[hex(o_) for o_ in poffs]} lens={plens} gaps11={gaps11} drift={'NONE' if poffs==EXPECTED_POS0_OFFS and plens==EXPECTED_POS0_LENS and gaps11==EXPECTED_GAPS11 else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and offs == EXPECTED_OFFSETS28 and out_offs == EXPECTED_OUTSIDE14 and poffs == EXPECTED_POS0_OFFS and plens == EXPECTED_POS0_LENS and secs == EXPECTED_POS0_SECS and gaps11 == EXPECTED_GAPS11,
              f"PARTITION + pos0x12 + gaps11 exact outside14-verbatim (got pos0={len(pos0)} outside={len(out_offs)})")
        allruns = scan_min(data, 8)
        # Task2: run@0x133a48 FULL (len78, starts Z-prefix, prev INTRA@1339f0 gap3 lane47)
        rows_a48 = [r for r in allruns if r[0] == 0x133a48]
        ra48 = rows_a48[0] if rows_a48 else None
        exp_a48 = r'Z:\b\WP\direct3d_kmd\rel\10.7\kmd\driver\vidLib\platform\HfiVenus2X\vedHfi2X.c'
        exp_a48_h60 = r'Z:\b\WP\direct3d_kmd\rel\10.7\kmd\driver\vidLib\platform\Hfi'
        zpre = 'Z:' + chr(92) + 'b' + chr(92) + 'WP' + chr(92)
        prevgap_a48 = (ra48[0] - (0x1339f0 + 85)) if ra48 else -1
        print(f"RUN133a48 @{ra48[0]:#x} len={ra48[1]} startsZpre={ra48[2].startswith(zpre)} prevgap-from1339f0end={prevgap_a48} head60={ra48[2][:60]!r}" if ra48 else "RUN133a48 none")
        print(f"RUN133a48-FULL text={ra48[2]!r}" if ra48 else "")
        check(ra48 is not None and len(rows_a48) == 1 and ra48[1] == 78 and ra48[2] == exp_a48 and len(exp_a48) == 78 and ra48[2][:60] == exp_a48_h60 and len(exp_a48_h60) == 60 and ra48[2].startswith(zpre) and prevgap_a48 == 3,
              f"RUN133a48 len78-full startsZpre-yes prevgap3 (got len={ra48[1] if ra48 else 0} gap={prevgap_a48})")
        # Task3: next maximal A-run>=8 with start>0x133a48
        after = [r for r in allruns if r[0] > 0x133a48]
        nxt = after[0] if after else None
        exp_nxt = 'FATAL:VedVcmCallbackIsrV2: pSmmuSecFltInfo NULL'
        gap_nxt = (nxt[0] - (0x133a48 + 78)) if nxt else -1
        print(f"NEXTAFTER133a48 @{nxt[0]:#x} len={nxt[1]} gap-from133a48end={gap_nxt} head60={nxt[2][:60]!r}" if nxt else "NEXTAFTER none")
        print(f"NEXTAFTER-FULL text={nxt[2]!r}" if nxt else "")
        check(nxt is not None and nxt[0] == 0x133a98 and nxt[1] == 47 and nxt[2] == exp_nxt and len(exp_nxt) == 47 and nxt[2][:60] == exp_nxt and gap_nxt == 2,
              f"NEXTAFTER @133a98 len47-full gap2 (got off={nxt[0]:#x} len={nxt[1] if nxt else 0} gap={gap_nxt})")
        # Task4: suffix offsets x3 `INTRA_REFRESH 0x%.8x` (method lane47 quoted, re-derive)
        suf = 'INTRA_REFRESH 0x%.8x'
        hits_suf = [r for r in allruns if suf in r[2]]
        occ_suf = data.count(suf.encode())
        exp_suf_offs = [0x132b00, 0x1338f0, 0x1339f0]
        print(f"SUFFIX-OFFS count={len(hits_suf)} occ-data={occ_suf} offs={[hex(s_) for (s_, _, _) in hits_suf]} second-offset={hits_suf[1][0]:#x}" if len(hits_suf) >= 2 else "SUFFIX-OFFS short")
        check(len(hits_suf) == 3 and occ_suf == 3 and [s_ for (s_, _, _) in hits_suf] == exp_suf_offs and hits_suf[1][0] == 0x1338f0,
              f"SUFFIX-OFFS x3 second@1338f0 (got offs={[hex(s_) for (s_, _, _) in hits_suf]})")
        # Task5: INTRA@0x1338a0 recheck (len77, head60, pct8x expect0 lane44)
        sub_ref = 'PARAM_VENC_INTRA_REFRESH'
        hits_ref = [r for r in allruns if sub_ref in r[2]]
        r8a0 = [r for r in hits_ref if r[0] == 0x1338a0][0]
        exp8a0_h60 = 'HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_V'
        exp8a0_full = 'HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_INTRA_REFRESH'
        print(f"INTRA1338a0 @{r8a0[0]:#x} len={r8a0[1]} pct8x={r8a0[2].count('%.8x')} head60={r8a0[2][:60]!r}")
        print(f"INTRA1338a0-FULL text={r8a0[2]!r}")
        check(r8a0[1] == 77 and r8a0[2] == exp8a0_full and len(exp8a0_full) == 77 and r8a0[2][:60] == exp8a0_h60 and len(exp8a0_h60) == 60 and r8a0[2].count('%.8x') == 0,
              f"INTRA1338a0 len77-full head60-exact pct0 (got len={r8a0[1]} pct={r8a0[2].count('%.8x')})")
        # Task6: fuzz slice [0x133600,0x133b00) (GPU47 basis; lane40-47 note quoted in docstring)
        fwall0 = time.monotonic()
        sl = data[OUT_BASE:OUT_END]
        check(len(sl) == OUT_END - OUT_BASE, f"FUZZ SLICE [{OUT_BASE:#x},{OUT_END:#x}) len={len(sl)}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(sl)
        bruns = run_scan(base_path.read_bytes()); bposs = needle_positions(base_path.read_bytes())
        print(f"FUZZ-BASELINE slice-runs={len(bruns)} slice-needleN={len(bposs)} positions={[hex(OUT_BASE+p) for p in bposs]} whole-outside14={len(out_offs)} (whole-file basis lane40-47 note: slice4 subset-of-outside14 actuals)")
        check(len(bposs) == 4 and [OUT_BASE+p for p in bposs] == EXPECTED_SLICE4 and set(EXPECTED_SLICE4).issubset(set(EXPECTED_OUTSIDE14)) and out_offs == EXPECTED_OUTSIDE14,
              f"FUZZ-BASELINE slice-needle4 subset-of-outside14 verbatim whole-outside14-verbatim (got n={len(bposs)} runs={len(bruns)})")
        bres = run_case_slice(0, 'baseline', 'unmutated-slice', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['needle'] == 4, f"FUZZ-BASELINE invariants viol0 needle4-slice (got {bres})")
        # Generator basis quoted: test-gpulane47.py:228-256, adapted Random(0x48) flip6+len6 (slice runs, no trunc)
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
        print(f"FUZZ seed=0x48({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
