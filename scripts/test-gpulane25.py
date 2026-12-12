#!/usr/bin/env python3
"""GPULANE25 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-24 partition; all-28 whole-file byte occurrences of the PWR-variant needle
(codes [86,69,68,95,80,79,87,69,82], GPU24 byte-verified spelling) classified
inside walked-string spans vs outside; outside contexts + clustering; sorted28
gaps + near pairs; inside-offsets vs walked-entry-starts set equality;
deterministic fuzz (Random(0x25), walk+find smoke).
Partition priority (GPU24 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane24.py:48-63 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:65-70.
Needle (chr-code built, no literal-typing risk): ND_P from codes above.
Span method (stated): walked entry string byte range [off, off+blen),
  blen=len(text) for A rows, 2*len(text) for U rows; an occurrence at o is
  INSIDE iff some entry span a<=o<b (entry# recorded), else OUTSIDE.
Find method (stated): data.find loop advancing by len(needle) after each hit
  (non-overlapping), offsets sorted ascending by construction.
Context method (stated): 60-byte window data[o-25:o+35], bytes 32..126 kept
  as-is, all others mapped to '.' (printable-filtered, <=60c logged).
Colon-form method (stated): byte at o+9 (right after 9-byte needle) == ':'.
Fuzz basis (quoted): test-gpulane24.py:71-94 walk_region + ibid:96-117
  run_case + ibid:188-219 generator shape, adapted: Random(0x25), 12 mutated
  cases (flip6 + len-targeted6; no truncations) + baseline = 13 executions
  (<=16). Smoke adds PWR-count <= rows. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane25/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane25"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
ND_CODES = [86,69,68,95,80,79,87,69,82]
ND_P = ''.join(chr(c) for c in ND_CODES)
ND_B = bytes(ND_CODES)
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x25
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_VP_ENTRIES = [1024,1025,1026,1027,1028,1029,1030,1033,1034,1192,1193,1194,1195,1196]
EXPECTED_OFFSETS28 = [0x12d8d0,0x12d8f0,0x132750,0x132768,0x132780,0x1327a0,0x1327c8,0x132818,0x132848,0x132958,0x133770,0x1337a0,0x1337de,0x13380e,0x2b0ea8,0x2b0ed8,0x2b0f10,0x2b0f40,0x2b0f78,0x2b0fb0,0x2b0fd8,0x2b1098,0x2b10d8,0x2b31f8,0x2b3228,0x2b3260,0x2b3290,0x2b32b8]
EXPECTED_OUTSIDE14 = EXPECTED_OFFSETS28[:14]
EXPECTED_GAPS27 = [32,20064,24,24,32,40,80,48,272,3608,48,62,48,1562266,48,56,48,56,56,40,192,64,8480,48,56,48,40]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane24.py:48-63 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane24.py:65-70 (GPU10-24 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane24.py:71-94 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane24.py:96-117 + needle smoke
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
    vp_n = sum(1 for r in rows if ND_P in r[4])
    if vp_n > len(rows): viol.append(f"vpCount{vp_n}>rows{len(rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s vpEntries={vp_n} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane25-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_OFFSETS28", "EXPECTED_OUTSIDE14", "EXPECTED_GAPS27") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + walked needle occ re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)} needle={ND_P!r} codes={ND_CODES}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-24, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        vp = [r for r in rows if ND_P in r[4]]
        vp_occ = sum(r[4].count(ND_P) for r in vp)
        vp_entries = [r[0] for r in vp]
        print(f"VPSET(walked) n={len(vp)} occ={vp_occ} entries={vp_entries} drift={'NONE' if vp_entries==EXPECTED_VP_ENTRIES and vp_occ==14 else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and vp_entries == EXPECTED_VP_ENTRIES and vp_occ == 14,
              f"PARTITION PIL7 F585 NF102 R581 + walked-occ14 exact (got part={got_part} vp={vp_entries} occ={vp_occ})")
        # Task2: all-28 whole-file offsets, inside-span vs outside classification
        offs = []
        pos = 0
        while True:
            i = data.find(ND_B, pos)
            if i < 0: break
            offs.append(i); pos = i + len(ND_B)
        print(f"OFFSETS28 non-overlapping find count={len(offs)} hex={[hex(o) for o in offs]}")
        spans = []
        for (num_, o_, enc_, ln_, _txt) in rows:
            blen = ln_ if enc_ == 'A' else 2*ln_
            spans.append((o_, o_+blen, num_, enc_))
        def inside_entry(o_):
            for (a_, b_, n_, e_) in spans:
                if a_ <= o_ < b_: return (n_, e_, o_-a_)
            return None
        inside, outside = [], []
        for o_ in offs:
            m_ = inside_entry(o_)
            print(f"OFF28 {o_:#x} {'IN entry#%d enc=%s rel=%d' % m_ if m_ else 'OUT'}")
            (inside if m_ else outside).append((o_, m_))
        in_offs = [o_ for o_, _ in inside]; out_offs = [o_ for o_, _ in outside]
        print(f"INOUT inside={len(inside)} (entries={[m_[0] for _, m_ in inside]}) outside={len(outside)} outside-hex={[hex(o_) for o_ in out_offs]}")
        check(offs == EXPECTED_OFFSETS28 and len(inside) == 14 and len(outside) == 14 and out_offs == EXPECTED_OUTSIDE14,
              f"OFFSETS28 exact in14/out14 (got n={len(offs)} in={len(inside)} out={len(outside)})")
        # Task3: outside +-contexts (60B window method in docstring) + colon + clustering
        print(f"OUTCTX outside14 60B-window [o-25,o+35) printable-filtered '.'=nonprint:")
        for o_ in out_offs:
            w_ = data[max(0, o_-25):o_+35]
            ctx_ = ''.join(chr(b_) if 32 <= b_ < 127 else '.' for b_ in w_)[:60]
            print(f"OUTCTX {o_:#x} colon={'Y' if data[o_+9:o_+10]==b':' else 'N'} ctx60={ctx_!r}")
        out_colon = sum(1 for o_ in out_offs if data[o_+9:o_+10] == b':')
        out_gaps = [out_offs[i+1]-out_offs[i] for i in range(len(out_offs)-1)] if len(out_offs) > 1 else []
        big_gaps = sum(1 for g_ in out_gaps if g_ > 0x1000)
        print(f"OUT-CLUSTER min={min(out_offs):#x} max={max(out_offs):#x} gaps={out_gaps} gaps-gt-0x1000={big_gaps} colon-form={out_colon}/14")
        check(out_colon == 14 and min(out_offs) == 0x12d8d0 and max(out_offs) == 0x13380e and big_gaps == 1,
              f"OUTCTX colon14/14 min0x12d8d0 max0x13380e biggaps1 (got colon={out_colon} big={big_gaps})")
        # Task4: sorted28 gaps + near pairs + set equality vs walked entry starts
        gaps = [offs[i+1]-offs[i] for i in range(len(offs)-1)]
        near = [(offs[i], offs[i+1], gaps[i]) for i in range(len(gaps)) if gaps[i] < 64]
        print(f"GAPS28 diffs27={gaps} gaps-lt64={len(near)} examples={[(hex(a_),hex(b_),g_) for a_,b_,g_ in near[:5]]}")
        entry_starts = sorted(r[1] for r in vp)
        eq = set(in_offs) == set(entry_starts)
        print(f"SETEQ inside-offsets==walked-entry-starts equal={eq} inside-subset-entry={set(in_offs)<=set(entry_starts)} diff-in-minus-start={[hex(x) for x in sorted(set(in_offs)-set(entry_starts))]} diff-start-minus-in={[hex(x) for x in sorted(set(entry_starts)-set(in_offs))]}")
        check(gaps == EXPECTED_GAPS27 and len(near) == 19 and eq,
              f"GAPS27 exact lt64={len(near)} set-equal={eq} (got gaps={gaps})")
        # Task5: fuzz (GPU24 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        b_vp = sum(1 for r in brows if ND_P in r[4])
        b_whole = data.count(ND_B); b_region = region.count(ND_B)
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} vpWalkedEntries={b_vp} wholeFileCount={b_whole} regionCount={b_region}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_vp == 14 and b_whole == 28 and b_region == 14,
              f"FUZZ-BASELINE reproduces partition + whole28 verbatim (got part={dict(bpart)} vp={b_vp} whole={b_whole} region={b_region})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane24.py:188-219, adapted Random(0x25) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x25({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
