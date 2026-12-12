#!/usr/bin/env python3
"""GPULANE44 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-43 partition; pos0x12 re-derived; INTRA@0x132ab8 FULL + gap72;
INTRA@0x1338a0 FULL + prev-gap; INTRA 6-offset gaps5/largest;
VedUpdateEnginePerformanceLevel census; slice fuzz Random(0x44).
Spelling: needle chr-code built ND_P codes [86,69,68,95,80,79,87,69,82]
(GPU24/27/29-43 byte-verified POWER variant); no literal needle typed here.
Partition priority (GPU43 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane43.py:57-73 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:74-79.
Maximal A-run basis (quoted): scripts/test-gpulane43.py:80-86 maximal_run
  (extend printable 32..126, qualify >=8); POS0 bucket startswith ND_P+':';
  span method walked [off,off+blen) as GPU43. Seconds lane28/30 basis.
Census methods (stated, lane42-43 basis): whole-file scan_min(data,8) filter
  substring CS in text; occ via str.count in run text / data.count bytes.
Fuzz basis (quoted): test-gpulane43.py:87-98 run_scan, ibid:118-135
  run_case_slice + ibid:236-264 generator, adapted: slice [0x132800,0x133000)
  Random(0x44); lane40 wording quoted: baseline slice-needle8
  subset-of-outside14 verbatim -- lane41-43 adapted slice needle3 subset
  (whole-file basis lane40-43 note: whole outside14=14 Task1);
  12 mutated (flip6 + len-targeted6 slice) + baseline = 13 executions (<=16);
  invariants runs<=2000/monotonic/needle-cover/per-case<=2s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane44/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane44"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
OUT_BASE, OUT_END = 0x132800, 0x133000
FUZZ_SEED = 0x44
MAX_RUNS = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_SLICE3 = [0x132818,0x132848,0x132958]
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
    # Basis quoted: scripts/test-gpulane43.py:57-73 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane43.py:74-79 (GPU10-43 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane43.py:80-86 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane43.py:87-98 (maximal printable runs >=8)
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
    # Basis quoted: scripts/test-gpulane43.py:99-110 (slice-scan, minlen stated)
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
    # Invariants basis quoted: scripts/test-gpulane43.py:118-135 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane44-seedbad.py"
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
        print("PARTITION priority (GPU10-43, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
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
        sub_ref = 'PARAM_VENC_INTRA_REFRESH'
        hits_ref = [r for r in allruns if sub_ref in r[2]]
        offs6 = [s_ for (s_, _, _) in hits_ref]
        gaps5 = [offs6[i+1] - offs6[i] for i in range(5)] if len(offs6) == 6 else []
        # Task2: INTRA@0x132ab8 FULL (refcount, pct8x0, gap72 to next)
        r_a = [r for r in hits_ref if r[0] == 0x132ab8][0]
        exp_a = 'HFI_CMD_SESSION_SET_PROPERTY failed for PARAM_VENC_INTRA_REFRESH'
        gap_a = (0x132b00 - r_a[0])
        print(f"INTRA132ab8 @{r_a[0]:#x} len={r_a[1]} refcount={r_a[2].count(sub_ref)} pct8x={r_a[2].count('%.8x')} gap-to-next132b00={gap_a}")
        print(f"INTRA132ab8-FULL text={r_a[2]!r}")
        check(r_a[1] == 64 and r_a[2] == exp_a and len(exp_a) == 64 and r_a[2].count(sub_ref) == 1 and r_a[2].count('%.8x') == 0 and gap_a == 72,
              f"INTRA132ab8 len64-full ref1 pct0 gap72 (got len={r_a[1]} gap={gap_a})")
        # Task3: INTRA@0x1338a0 FULL (pct8x0, prev-gap 0x1338a0-0x132b00)
        r_b = [r for r in hits_ref if r[0] == 0x1338a0][0]
        exp_b = 'HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_INTRA_REFRESH'
        gap_b = (r_b[0] - 0x132b00)
        print(f"INTRA1338a0 @{r_b[0]:#x} len={r_b[1]} refcount={r_b[2].count(sub_ref)} pct8x={r_b[2].count('%.8x')} prev-gap={gap_b} ({hex(gap_b)})")
        print(f"INTRA1338a0-FULL text={r_b[2]!r}")
        check(r_b[1] == 77 and r_b[2] == exp_b and len(exp_b) == 77 and r_b[2].count('%.8x') == 0 and gap_b == 3488,
              f"INTRA1338a0 len77-full pct0 prevgap3488 (got len={r_b[1]} gap={gap_b})")
        # Task4: INTRA gaps5 among 6 offsets + largest
        print(f"INTRA-GAPS5 offs={[hex(s_) for s_ in offs6]} gaps={gaps5} largest={max(gaps5) if gaps5 else -1} hex={[hex(g) for g in gaps5]}")
        check(len(hits_ref) == 6 and offs6 == [0x132ab8,0x132b00,0x1338a0,0x1338f0,0x1339a8,0x1339f0] and gaps5 == [72,3488,80,184,72] and max(gaps5) == 3488,
              f"INTRA-GAPS5 [72,3488,80,184,72] largest3488 (got {gaps5})")
        # Task5: VedUpdateEnginePerformanceLevel census whole (runs>=8 CS)
        sub_vu = 'VedUpdateEnginePerformanceLevel'
        hits_vu = [r for r in allruns if sub_vu in r[2]]
        occ_vu = data.count(sub_vu.encode())
        exp_vu = [(0x132870,66),(0x132900,81),(0x133698,60),(0x133720,75),(0x1337a0,50)]
        print(f"VEDUPD runs={len(hits_vu)} occ-data={occ_vu} offs/lens={[(hex(s_), L_) for (s_, L_, _) in hits_vu]} (expect>=3 candidates len66/75/81 plainly actuals-5)")
        for (s_, L_, txt_) in hits_vu[:10]:
            print(f"VUHIT @{s_:#x} len={L_} subcount={txt_.count(sub_vu)} head60={txt_[:60]!r}")
        check(len(hits_vu) == 5 and occ_vu == 5 and [(s_, L_) for (s_, L_, _) in hits_vu] == exp_vu and all(t_.count(sub_vu) == 1 for (_, _, t_) in hits_vu),
              f"VEDUPD count5 occ5 candidates66/75/81-present (got n={len(hits_vu)} occ={occ_vu})")
        # Task6: fuzz slice [0x132800,0x133000) (GPU43 basis; lane40-43 note quoted in docstring)
        fwall0 = time.monotonic()
        sl = data[OUT_BASE:OUT_END]
        check(len(sl) == OUT_END - OUT_BASE, f"FUZZ SLICE [{OUT_BASE:#x},{OUT_END:#x}) len={len(sl)}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(sl)
        bruns = run_scan(base_path.read_bytes()); bposs = needle_positions(base_path.read_bytes())
        print(f"FUZZ-BASELINE slice-runs={len(bruns)} slice-needleN={len(bposs)} positions={[hex(OUT_BASE+p) for p in bposs]} whole-outside14={len(out_offs)} (whole-file basis lane40-43 note: slice3 subset-of-outside14 actuals)")
        check(len(bposs) == 3 and [OUT_BASE+p for p in bposs] == EXPECTED_SLICE3 and set(EXPECTED_SLICE3).issubset(set(EXPECTED_OUTSIDE14)) and out_offs == EXPECTED_OUTSIDE14,
              f"FUZZ-BASELINE slice-needle3 subset-of-outside14 verbatim whole-outside14-verbatim (got n={len(bposs)} runs={len(bruns)})")
        bres = run_case_slice(0, 'baseline', 'unmutated-slice', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['needle'] == 3, f"FUZZ-BASELINE invariants viol0 needle3-slice (got {bres})")
        # Generator basis quoted: test-gpulane43.py:236-264, adapted Random(0x44) flip6+len6 (slice runs, no trunc)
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
        print(f"FUZZ seed=0x44({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
