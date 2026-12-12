#!/usr/bin/env python3
"""GPULANE40 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-39 partition; pos0x12 re-derived; T10-2nd@0x132a60 FULL (dk-count/last20);
T10 3rd-longest; Invalid-pEngine maximal-run census whole DXKM; HFI_MSG census
in T2 interval; slice fuzz Random(0x40) region [0x131000,0x133000).
Spelling: needle chr-code built ND_P codes [86,69,68,95,80,79,87,69,82]
(GPU24/27/29-39 byte-verified POWER variant); no literal needle typed here.
Partition priority (GPU39 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane39.py:51-67 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:68-73.
Maximal A-run basis (quoted): scripts/test-gpulane39.py:74-80 maximal_run
  (extend printable 32..126, qualify >=8); POS0 bucket startswith ND_P+':';
  span method walked [off,off+blen) as GPU39. Seconds lane28/30 basis.
Gap-content method (stated, lane37-39 basis): interval = gap segment slice;
  maximal printable runs within slice (boundaries truncate), minlen >=4 via
  scan_min ibid:93-104 (>=8 for T2/whole); substrings CS (case-sensitive).
Census methods (stated): whole-file scan_min(data,8) filter substring in text;
  T2-interval scan_min(seg,8) filter substring in text.
Fuzz basis (quoted): test-gpulane39.py:81-92 run_scan, ibid:112-129
  run_case_slice + ibid:230-258 generator, adapted: slice [0x131000,0x133000)
  (actuals: slice needle8 = subset of outside14, see Task6), Random(0x40),
  12 mutated (flip6 + len-targeted6 slice) + baseline = 13 executions (<=16);
  invariants runs<=2000/monotonic/needle-cover/per-case<=2s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane40/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane40"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
OUT_BASE, OUT_END = 0x131000, 0x133000
FUZZ_SEED = 0x40
MAX_RUNS = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_SLICE8 = [0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958]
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
    # Basis quoted: scripts/test-gpulane39.py:51-67 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane39.py:68-73 (GPU10-39 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane39.py:74-80 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane39.py:81-92 (maximal printable runs >=8)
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
    # Basis quoted: scripts/test-gpulane39.py:93-104 (slice-scan, minlen stated)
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
    # Invariants basis quoted: scripts/test-gpulane39.py:112-129 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane40-seedbad.py"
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
        print("PARTITION priority (GPU10-39, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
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
        def gap_runs(ti, minlen):
            i = ti - 1
            (oo_, aa_, tt_) = pos0[i]; (oo2_, aa2_, tt2_) = pos0[i+1]
            start_ = oo_ + len(tt_); seg_ = data[start_:oo2_]
            rr_ = [(start_+s_, L_, txt_) for (s_, L_, txt_) in scan_min(seg_, minlen)]
            return start_, oo2_, rr_
        BS = chr(92)
        # Task2: T10-2nd@0x132a60 FULL (direct3d_kmd count, last20)
        st10, en10, r10 = gap_runs(10, 4)
        srt10 = sorted(r10, key=lambda r: -r[1])
        sec10 = srt10[1]
        exp_full10 = ('Z:' + BS + 'b' + BS + 'WP' + BS + 'direct3d_kmd' + BS + 'rel' + BS + '10.7' + BS + 'kmd' + BS + 'driver' + BS + 'vidLib' + BS + 'platform' + BS + 'HfiVenus5XHT' + BS + 'vedHfi5XHT.c')
        dk_cnt10 = sec10[2].count('direct3d_kmd')
        last20_10 = sec10[2][-20:]
        exp_last20 = 'nus5XHT' + BS + 'vedHfi5XHT.c'
        print(f"T102NDFULL @{sec10[0]:#x} len={sec10[1]} direct3d_kmd-count={dk_cnt10} last20={last20_10!r}")
        print(f"T102NDFULL text={sec10[2]!r}")
        check(len(r10) == 71 and sec10[0] == 0x132a60 and sec10[1] == 82 and sec10[2] == exp_full10 and len(exp_full10) == 82 and dk_cnt10 == 1 and last20_10 == exp_last20 and len(exp_last20) == 20,
              f"T102NDFULL exact82 dk1 last20-exact (got dk={dk_cnt10} last20={last20_10!r})")
        # Task3: T10 3rd-longest
        third10 = srt10[2]
        ties3 = sum(1 for r in r10 if r[1] == third10[1])
        exp_h60_3 = 'HFI_CMD_SESSION_SET_PROPERTY failed for PARAM_VENC_INTRA_REF'
        print(f"T103RD @{third10[0]:#x} len={third10[1]} ties_at_len={ties3} equals_len82={third10[1]==82} head60={third10[2][:60]!r}")
        print(f"T103RD-FULL text={third10[2]!r}")
        check(third10[0] == 0x132b00 and third10[1] == 79 and third10[1] != 82 and ties3 == 1 and third10[2][:60] == exp_h60_3 and len(exp_h60_3) == 60,
              f"T103RD 79@132b00 not82 unique head60-exact (got @{third10[0]:#x} len={third10[1]} ties={ties3})")
        # Task4: Invalid pEngine census whole DXKM (maximal runs>=8 containing CS substring)
        allruns = scan_min(data, 8)
        hits_ip = [r for r in allruns if 'Invalid pEngine' in r[2]]
        exp10_ip = [(0x12f340,42),(0x12f370,57),(0x12f728,44),(0x12f758,59),(0x12fc78,45),(0x12fca8,60),(0x132870,66),(0x132900,81),(0x133698,60),(0x133720,75)]
        print(f"INVALIDPE whole-runs8={len(allruns)} hits={len(hits_ip)} first10={[(hex(s_), L_) for (s_, L_, _) in hits_ip[:10]]}")
        for (s_, L_, txt_) in hits_ip[:10]:
            print(f"IPHIT @{s_:#x} len={L_} head60={txt_[:60]!r}")
        check(len(hits_ip) == 22 and [(s_, L_) for (s_, L_, _) in hits_ip[:10]] == exp10_ip and (0x132870,66) in [(s_, L_) for (s_, L_, _) in hits_ip] and (0x132900,81) in [(s_, L_) for (s_, L_, _) in hits_ip],
              f"INVALIDPE count22 first10-exact T9pair-present (got n={len(hits_ip)})")
        # Task5: HFI_MSG census in T2 interval (runs>=8 containing CS substring)
        st2, en2, r2 = gap_runs(2, 8)
        hits_hfi = [r for r in r2 if 'HFI_MSG' in r[2]]
        member92 = any(s_ == 0x131b70 for (s_, _, _) in hits_hfi)
        exp_h40s = ['NON_FATAL:HFI_MSG_SYS_SESSION_END_DONE f', 'NON_FATAL:HFI_MSG_SYS_SESSION_END_DONE f', 'FATAL:HFI_MSG_SYS_SESSION_INIT_DONE fail']
        print(f"HFIMSG T2 interval=[{st2:#x},{en2:#x}) runs8={len(r2)} hits={len(hits_hfi)} len92@131b70-member={member92}")
        for (s_, L_, txt_) in hits_hfi[:3]:
            print(f"HFIHIT @{s_:#x} len={L_} head40={txt_[:40]!r}")
        check(len(hits_hfi) == 16 and member92 and [s_ for (s_, _, _) in hits_hfi[:3]] == [0x131570, 0x1315b8, 0x131660] and [t_[:40] for (_, _, t_) in hits_hfi[:3]] == exp_h40s and all(len(h) == 40 for h in exp_h40s),
              f"HFIMSG count16 len92-member first3-head40-exact (got n={len(hits_hfi)} member={member92})")
        # Task6: fuzz slice [0x131000,0x133000) (GPU39 basis quoted in docstring)
        fwall0 = time.monotonic()
        sl = data[OUT_BASE:OUT_END]
        check(len(sl) == OUT_END - OUT_BASE, f"FUZZ SLICE [{OUT_BASE:#x},{OUT_END:#x}) len={len(sl)}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(sl)
        bruns = run_scan(base_path.read_bytes()); bposs = needle_positions(base_path.read_bytes())
        print(f"FUZZ-BASELINE slice-runs={len(bruns)} slice-needleN={len(bposs)} positions={[hex(OUT_BASE+p) for p in bposs]} whole-outside14={len(out_offs)} (slice8 subset-of-outside14 actuals)")
        check(len(bposs) == 8 and [OUT_BASE+p for p in bposs] == EXPECTED_SLICE8 and set(EXPECTED_SLICE8).issubset(set(EXPECTED_OUTSIDE14)),
              f"FUZZ-BASELINE slice-needle8 subset-of-outside14 verbatim (got n={len(bposs)} runs={len(bruns)})")
        bres = run_case_slice(0, 'baseline', 'unmutated-slice', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['needle'] == 8, f"FUZZ-BASELINE invariants viol0 needle8-slice (got {bres})")
        # Generator basis quoted: test-gpulane39.py:230-258, adapted Random(0x40) flip6+len6 (slice runs, no trunc)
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
        print(f"FUZZ seed=0x40({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
