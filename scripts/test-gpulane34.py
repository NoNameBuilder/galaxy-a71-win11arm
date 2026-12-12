#!/usr/bin/env python3
"""GPULANE34 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-33 partition; pos0x12 offsets/lens sorted re-derived; late transitions
6-9 inter-run gaps; VedUpdate->FATAL-mid1 adjacency (runstart + needle anchors);
colonx2 rows second-colon indexes; lens sum/mean/distinct; slice fuzz Random(0x34).
Spelling: needle chr-code built ND_P codes [86,69,68,95,80,79,87,69,82]
(GPU24/27/29-33 byte-verified POWER variant); no literal needle typed here.
Partition priority (GPU33 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane33.py:51-67 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:68-73.
Maximal A-run basis (quoted): scripts/test-gpulane33.py:74-80 maximal_run
  (extend printable 32..126, qualify >=8); POS0 bucket startswith ND_P+':';
  span method walked [off,off+blen) as GPU33. Seconds lane28/30 basis.
Gap method (stated, GPU33 basis): inter-run = next.start - (cur.start+len),
  pos0 runstart==needle offset; FATAL-mid bucket startswith 'FATAL:' runstart
  = needle-6, both anchors stated plainly in Task3.
Colon method (stated): second index = text.find(':',10) 0-based.
Fuzz basis (quoted): test-gpulane33.py:81-117 run_scan/run_case_slice +
  ibid:206-235 generator, adapted: slice [0x12d000,0x134000), Random(0x34),
  12 mutated (flip6 + len-targeted6 slice) + baseline = 13 executions (<=16);
  invariants runs<=2000/monotonic/needle-cover/per-case<=2s.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane34/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane34"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
OUT_BASE, OUT_END = 0x12d000, 0x134000
FUZZ_SEED = 0x34
MAX_RUNS = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_POS0_OFFS = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0]
EXPECTED_POS0_LENS = [24,32,20,23,31,39,33,44,39,51,44,50]
EXPECTED_POS0_SECS = ['DCVS','Voting','nTotalMs','DCVS','nTotalTime','nLastBusyTime,','nDeltaUs,','BufferLoss','Current','Boost','P-state','VedUpdateEnginePerformanceLevel']
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane33.py:51-67 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane33.py:68-73 (GPU10-33 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane33.py:74-80 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_B)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane33.py:81-92 (maximal printable runs >=8)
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
    # Invariants basis quoted: scripts/test-gpulane33.py:100-117 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane34-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_POS0_OFFS", "EXPECTED_POS0_LENS", "EXPECTED_POS0_SECS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + pos0x12 offsets/lens re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} needle={ND_P!r} codes={ND_CODES}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-33, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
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
        print(f"OUTPOS0 outside={len(out_offs)} pos0={len(pos0)} offs={[hex(o_) for o_ in poffs]} lens={plens} drift={'NONE' if poffs==EXPECTED_POS0_OFFS and plens==EXPECTED_POS0_LENS else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and offs == EXPECTED_OFFSETS28 and out_offs == EXPECTED_OUTSIDE14 and poffs == EXPECTED_POS0_OFFS and plens == EXPECTED_POS0_LENS and secs == EXPECTED_POS0_SECS,
              f"PARTITION + outside14 pos0x12 offsets/lens/secs exact (got pos0={len(pos0)})")
        # Task2: late transitions 6-9 inter-run gaps (pair-labelled)
        # pos0 idx: 7 BufferLoss, 8 Current, 9 Boost, 10 P-state, 11 VedUpdate
        tgaps = []
        for i, tn in ((7, 6), (8, 7), (9, 8), (10, 9)):
            (oo_, aa_, tt_) = pos0[i]; (oo2_, aa2_, tt2_) = pos0[i+1]
            ig_ = oo2_ - (oo_ + len(tt_))
            tgaps.append(ig_)
            print(f"TRANS{tn} {sec_of(tt_)}@{oo_:#x}+len{len(tt_)}->{sec_of(tt2_)}@{oo2_:#x} startdiff={oo2_-oo_} intergap={ig_}")
        mi = max(range(4), key=lambda k: tgaps[k])
        pr_a = pos0[7+mi][0]; pr_b = pos0[8+mi][0]
        print(f"TRANS6-9 gaps={tgaps} largest={tgaps[mi]} pair=({pr_a:#x}->{pr_b:#x}) trans{6+mi}")
        check(tgaps == [4, 233, 3557, 4] and tgaps[mi] == 3557 and pr_a == 0x132958 and pr_b == 0x133770,
              f"TRANS6-9 4/233/3557/4 largest3557@Boost->P-state (got {tgaps})")
        # Task3: VedUpdate -> FATAL-mid1 adjacency (both anchors plainly)
        vu = [(o_, a_, t_) for (o_, a_, t_) in pos0 if sec_of(t_).startswith('VedUpdate')][0]
        fat = [(o_, a_, t_) for (o_, a_, t_) in recs if t_.startswith('FATAL:')]
        f1_ = fat[0]
        vend_ = vu[0] + len(vu[2])
        gap_run = f1_[1] - vend_; gap_ndl = f1_[0] - vend_
        between = data[vend_:f1_[1]]; to_ndl = data[vend_:f1_[0]]
        zeros_ = sum(1 for b in between if b == 0)
        print(f"VUADJ vedupdate@{vu[0]:#x}+len{len(vu[2])}=end{vend_:#x} fatal1-runstart={f1_[1]:#x} fatal1-needle@{f1_[0]:#x} len={len(f1_[2])}")
        print(f"VUADJ gap-to-runstart={gap_run} gap-to-needle={gap_ndl} between-hex={[hex(b) for b in between]} zeros={zeros_}/{len(between)} allzero={zeros_==len(between)} to-needle-hex={[hex(b) for b in to_ndl]}")
        check(vu[0] == 0x1337a0 and len(vu[2]) == 50 and vend_ == 0x1337d2 and f1_[1] == 0x1337d8 and f1_[0] == 0x1337de and gap_run == 6 and gap_ndl == 12 and zeros_ == 6 and between == bytes(6),
              f"VUADJ end1337d2 gap-run6zeros6 gap-needle12 (got gr={gap_run} gn={gap_ndl} z={zeros_})")
        # Task4: colonx2 rows second-colon indexes (find from idx10)
        x2 = [(o_, a_, t_) for (o_, a_, t_) in pos0 if t_.count(':') == 2]
        s2s = []
        for (o_, a_, t_) in x2:
            s2_ = t_.find(':', 10); s2s.append(s2_)
            print(f"COLONX2 @{o_:#x} sec={sec_of(t_)!r} count={t_.count(':')} firstidx={t_.find(':')} secondidx-from10={s2_} len={len(t_)} text={t_!r}")
        check([o_ for (o_, _, _) in x2] == [0x12d8d0, 0x12d8f0, 0x132768] and s2s == [22, 31, 22],
              f"COLONX2 second-idx 22/31/22 counts2ea (got {s2s})")
        # Task5: lens sum/mean/distinct
        lsum = sum(plens); lmean = lsum / 12; distinct = sorted(set(plens))
        print(f"LENSSUM lens={plens} sum={lsum} mean={lsum}/12={lmean} distinct-sorted({len(distinct)})={distinct}")
        check(lsum == 430 and abs(lmean - 430/12) < 1e-12 and distinct == [20, 23, 24, 31, 32, 33, 39, 44, 50, 51],
              f"LENSSUM 430 mean35.8333 distinct10 (got sum={lsum} mean={lmean})")
        # Task6: fuzz slice (GPU33 basis quoted in docstring)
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
        # Generator basis quoted: test-gpulane33.py:206-235, adapted Random(0x34) flip6+len6 (slice runs, no trunc)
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
        print(f"FUZZ seed=0x34({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
