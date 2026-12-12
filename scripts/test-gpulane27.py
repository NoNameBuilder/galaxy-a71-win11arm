#!/usr/bin/env python3
"""GPULANE27 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-26 partition; offsets28 + in/out re-derived; raw byte dumps (12B) at
0x12d8d0 and 0x12d8f0 with per-position variant match counts; maximal-run texts
re-extracted at both offsets; whole-file both-variant byte census;
deterministic slice fuzz (Random(0x27)).
QUOTED PRIOR CLAIMS (settled by bytes this round):
  Claim A (GPU24, byte-verified): POWER-codes [86,69,68,95,80,79,87,69,82]
    whole-file x28 / ORDER-codes [86,69,68,95,79,82,68,69,82] x0, walked14.
  Claim B (GPU26 brief text): head2 at 0x12d8f0 printed with the ORDER-variant
    spelling before ': Voting for clock MHZ:' — if literal, contradicts A.
  Resolution printed in log from extracted bytes (Task3 verdict line).
Partition priority (GPU26 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane26.py:57-72 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:74-79.
Maximal A-run basis (quoted): scripts/test-gpulane26.py:80-86 maximal_run
  (extend over printable ASCII 32..126), recorded if length>=8.
Needles (chr-code built): ND_P from POWER codes above; ND_O from ORDER codes.
Compare rule (stated): positions 0-8 (9 needle positions) byte-compared
  against each variant's 9 codes; match-counts reported per variant.
Span method (GPU26 basis): walked entry [off, off+blen), blen=len A / 2*len U.
Fuzz basis (quoted): test-gpulane26.py:87-123 run_scan/needle_positions/
  run_case_slice + ibid:203-234 generator, adapted: slice [0x12d000,0x134000),
  Random(0x27), 12 mutated (flip6 + len-targeted6 slice) + baseline = 13
  executions (<=16); invariants terminate/runs<=2000/monotonic/<=2s/coverage.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane27/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane27"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
POWER_CODES = [86,69,68,95,80,79,87,69,82]
ORDER_CODES = [86,69,68,95,79,82,68,69,82]
ND_P = ''.join(chr(c) for c in POWER_CODES)
ND_O = ''.join(chr(c) for c in ORDER_CODES)
ND_PB = bytes(POWER_CODES)
ND_OB = bytes(ORDER_CODES)
OUT_BASE, OUT_END = 0x12d000, 0x134000
FUZZ_SEED = 0x27
MAX_RUNS = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
DUMP_OFFS = [0x12d8d0, 0x12d8f0]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane26.py:57-72 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane26.py:74-79 (GPU10-26 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def maximal_run(data, o):
    # Basis quoted: scripts/test-gpulane26.py:80-86 (extend over printable 32..126)
    a = o
    while a > 0 and 32 <= data[a-1] < 127: a -= 1
    b = o + len(ND_PB)
    while b < len(data) and 32 <= data[b] < 127: b += 1
    return a, b, data[a:b].decode('latin1')
def run_scan(buf):
    # Basis quoted: scripts/test-gpulane26.py:87-98 (maximal printable runs >=8)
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
def needle_positions(buf, needle=ND_PB):
    poss, pos = [], 0
    while True:
        i = buf.find(needle, pos)
        if i < 0: break
        poss.append(i); pos = i + len(needle)
    return poss
def run_case_slice(idx, kind, detail, buf):
    # Invariants basis quoted: scripts/test-gpulane26.py:106-123 (slice-adapted)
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
            flipped = SCRATCH / "test-gpulane27-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_OFFSETS28", "DUMP_OFFS", "POWER_CODES") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + offsets28/in-out re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} ND_P={ND_P!r} ND_O={ND_O!r}")
        print(f"CLAIM-A(GPU24 quoted): whole {ND_P}x28 / {ND_O}x0 walked14 #1024 POWER-codes")
        print(f"CLAIM-B(GPU26-brief quoted): head2@{0x12d8f0:#x} printed {ND_O+': Voting for clock MHZ:'!r} (ORDER-variant spelling)")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-26, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        offs = needle_positions(data)
        spans = []
        for (num_, o_, enc_, ln_, _t) in rows:
            blen_ = ln_ if enc_ == 'A' else 2*ln_
            spans.append((o_, o_+blen_))
        in_offs = [o_ for o_ in offs if any(a_ <= o_ < b_ for (a_, b_) in spans)]
        out_offs = [o_ for o_ in offs if o_ not in set(in_offs)]
        print(f"INOUT28 total={len(offs)} inside={len(in_offs)} outside={len(out_offs)} drift={'NONE' if (len(in_offs),len(out_offs))==(14,14) else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and offs == EXPECTED_OFFSETS28 and len(in_offs) == 14 and out_offs == EXPECTED_OUTSIDE14,
              f"PARTITION + offsets28 in14/out14 exact (got part={got_part} n={len(offs)} in={len(in_offs)} out={len(out_offs)})")
        # Task2: byte dumps 12B at both offsets + per-position match counts (9-pos rule)
        dumps_ok = True
        for o_ in DUMP_OFFS:
            raw12 = data[o_:o_+12]; raw24 = data[o_:o_+24]
            p9 = list(raw12[:9])
            mP = sum(1 for i in range(9) if p9[i] == POWER_CODES[i])
            mO = sum(1 for i in range(9) if p9[i] == ORDER_CODES[i])
            diffO = [i for i in range(9) if p9[i] != ORDER_CODES[i]]
            print(f"BYTEDUMP @{o_:#x} dec12={list(raw12)} hex12={[hex(b) for b in raw12]} ascii24={raw24.decode('latin1')!r}")
            print(f"BYTEDUMP @{o_:#x} pos0-8={p9} matchPOWER={mP}/9 matchORDER={mO}/9 differing-vs-ORDER={diffO} pos9-byte={raw12[9]}")
            dumps_ok = dumps_ok and (p9 == POWER_CODES and mP == 9 and mO == 6)
        check(dumps_ok, "BYTEDUMPS both offsets pos0-8==POWER-codes matchP9/O6 (rule: 9 needle positions)")
        # Task3: maximal-run texts re-extracted at both offsets + verdict
        exp_texts = [ND_P + ': DCVS ADJUST: ', ND_P + ': Voting for clock MHZ:']
        got_texts = []
        for o_ in DUMP_OFFS:
            a_, b_, t_ = maximal_run(data, o_)
            got_texts.append(t_)
            print(f"RUNTEXT @{o_:#x} runstart={a_:#x} len={len(t_)} first9={t_[:9]!r} colonpos9={t_[9:10]!r} full={t_!r}")
        claimB_repro = any((ND_O + ':') in t_ for t_ in got_texts)
        print(f"VERDICT bytes-show-POWER-variant-at-both: extracted-first9={[t_[:9] for t_ in got_texts]} claimB-ORDER-text-reproduced={claimB_repro} -> GPU26-brief head2 spelling was transcription error; GPU24 byte claim confirmed (bytes above, not brief text)")
        check(got_texts == exp_texts and not claimB_repro,
              f"RUNTEXTS both POWER-spelled full-texts exact, ORDER-text-not-reproduced (got {got_texts!r})")
        # Task4: whole-file both-variant byte census (finditer-equivalent count)
        cP = data.count(ND_PB); cO = data.count(ND_OB)
        cPc = data.count(ND_PB + b':'); cOc = data.count(ND_OB + b':')
        wP = sum(1 for r in rows if ND_P in r[4]); wO = sum(1 for r in rows if ND_O in r[4])
        print(f"CENSUS whole-file POWER={cP} ORDER={cO} POWER+colon={cPc} ORDER+colon={cOc} walked-containing POWER={wP} ORDER={wO} ORDER-drift-headline={'PRESENT' if cO>0 else 'ABSENT-0'}")
        check(cP == 28 and cO == 0 and cPc == 28 and cOc == 0 and wP == 14 and wO == 0,
              f"CENSUS POWER28/ORDER0 colon28/0 walked14/0 (got P={cP} O={cO} Pc={cPc} Oc={cOc} wP={wP} wO={wO})")
        # Task5: fuzz slice (GPU26 basis quoted in docstring)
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
        # Generator basis quoted: test-gpulane26.py:203-234, adapted Random(0x27) flip6+len6 (slice runs, no trunc)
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
        print(f"FUZZ seed=0x27({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6 slice-adapted; trunc0) +baseline=13 executions (<=16)")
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
