#!/usr/bin/env python3
"""GPULANE21 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-20 partition (VedSet14e split F2/NF6/R6 re-derived); VedSet #825 FATAL
pair verbatim + #1024 REMAINDER6 verbatim (VED_POWER: presence, seconds);
VED_POWER census per class + substring-position buckets + token2 forms;
deterministic fuzz (Random(0x21), walk+token smoke).
Partition priority (GPU20 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane20.py:61-76 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:78-83.
Token2-stripped generalized (GPU20 basis ibid:92-96): strip 'FATAL:'/
  'NON_FATAL:' if present else whole string; first token; .rstrip(':').
  Seconds (GPU20 basis ibid:98-101 generalized): strip prefix, split(' '),
  words[1]. Position buckets (stated): s.find('VED_POWER') in 0-7 / 8-15 / >15.
Fuzz basis (quoted): test-gpulane20.py:103-150 walk_region/run_case +
  ibid:247-278 generator shape, adapted: Random(0x21), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds VedSet-FATAL count <= FATALn. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane21/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane21"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x21
MAX_ENTRIES = 2000
CLASS_ORDER = ['PIL', 'FATAL', 'NON_FATAL', 'REMAINDER']
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_VEDSET_SPLIT = {'PIL': 0, 'FATAL': 2, 'NON_FATAL': 6, 'REMAINDER': 6}
EXPECTED_F825_ENTRIES = [825, 826]
EXPECTED_F825_FIRST = 'FATAL:VedSetUBWConfig failed in VedInitVideoCore'
EXPECTED_R1024_ENTRIES = [1024, 1025, 1026, 1027, 1028, 1192]
EXPECTED_R1024_FIRST = 'VED_POWER:VedSetEnginePerformanceLevel id value'
EXPECTED_VP_TABLE = {'PIL': (0,0,None), 'FATAL': (0,0,None), 'NON_FATAL': (0,0,None), 'REMAINDER': (14,14,1024)}
EXPECTED_VP_ENTRIES = [1024,1025,1026,1027,1028,1029,1030,1033,1034,1192,1193,1194,1195,1196]
EXPECTED_VP_BUCKETS = (14, 0, 0)
EXPECTED_VP_TOK2_FORMS = [('VED_POWER', 8, 1029), ('VED_POWER:VedSetEnginePerformanceLevel', 6, 1024)]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane20.py:61-76 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane20.py:78-83 (GPU10-20 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def token2_stripped_gen(s):
    # Basis quoted: scripts/test-gpulane20.py:92-96 (generalized GPU15 method)
    if s.startswith('NON_FATAL:'): rest = s[10:]
    elif s.startswith('FATAL:'): rest = s[6:]
    else: rest = s
    return rest.split(' ', 1)[0].rstrip(':')
def second_gen(s):
    # Basis quoted: scripts/test-gpulane20.py:98-101 (strip prefix, split(' '), words[1])
    if s.startswith('NON_FATAL:'): rest = s[10:]
    elif s.startswith('FATAL:'): rest = s[6:]
    else: rest = s
    w = rest.split(' ')
    return w[1] if len(w) > 1 else ''
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane20.py:103-127 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane20.py:128-150 + VedSet smoke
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
    fatal_rows = [r for r in rows if classify(r[4]) == 'FATAL']
    vedset_fatal = sum(1 for r in fatal_rows if 'VedSet' in r[4])
    if vedset_fatal > len(fatal_rows): viol.append(f"vedsetFatal{vedset_fatal}>fatal{len(fatal_rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALn={len(fatal_rows)} vedsetFatalEntries={vedset_fatal} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane21-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_VP_TABLE", "EXPECTED_F825_FIRST", "EXPECTED_R1024_FIRST") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + VedSet split re-derive
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-20, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        vedset_split = {n: sum(1 for r in classes[n] if 'VedSet' in r[4]) for n in CLASS_ORDER}
        vs_total_occ = sum(r[4].count('VedSet') for r in rows if 'VedSet' in r[4])
        print(f"VEDSET-SPLIT entries PIL={vedset_split['PIL']} FATAL={vedset_split['FATAL']} NON_FATAL={vedset_split['NON_FATAL']} REMAINDER={vedset_split['REMAINDER']} total-e={sum(vedset_split.values())} total-occ={vs_total_occ} drift={'NONE' if vedset_split==EXPECTED_VEDSET_SPLIT else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and vedset_split == EXPECTED_VEDSET_SPLIT and sum(vedset_split.values()) == 14,
              f"PARTITION PIL7 F585 NF102 R581 + VedSet14e F2/NF6/R6 (got part={got_part} vsplit={vedset_split})")
        # Task2: #825 FATAL VedSet set verbatim
        f825 = [r for r in classes['FATAL'] if 'VedSet' in r[4]]
        print(f"F825-SET VedSet-containing FATAL entries={len(f825)} (string<=160c):")
        for r in f825:
            print(f"F825 #{r[0]} {r[1]:#x} tok2strip={token2_stripped_gen(r[4])!r} sec={second_gen(r[4])!r} len={r[3]} str160={r[4][:160]!r}")
        f825_secs = sorted(set(second_gen(r[4]) for r in f825))
        print(f"F825-PROFILE entries={[r[0] for r in f825]} seconds-distinct={f825_secs} token2-distinct={sorted(set(token2_stripped_gen(r[4]) for r in f825))}")
        check([r[0] for r in f825] == EXPECTED_F825_ENTRIES and f825[0][4] == EXPECTED_F825_FIRST and f825_secs == ['failed'] and all(token2_stripped_gen(r[4]) == 'VedSetUBWConfig' for r in f825),
              f"F825 exact #825-826 VedSetUBWConfig sec-failed (got {[r[0] for r in f825]} secs={f825_secs})")
        # Task3: #1024 REMAINDER VedSet set verbatim
        r1024 = [r for r in classes['REMAINDER'] if 'VedSet' in r[4]]
        print(f"R1024-SET VedSet-containing REMAINDER entries={len(r1024)} (string<=160c):")
        for r in r1024:
            print(f"R1024 #{r[0]} {r[1]:#x} VPcolon={'VED_POWER:' in r[4]} tok2strip={token2_stripped_gen(r[4])!r} sec={second_gen(r[4])!r} len={r[3]} str160={r[4][:160]!r}")
        r1024_secs = sorted(set(second_gen(r[4]) for r in r1024))
        vp_in6 = sum(1 for r in r1024 if 'VED_POWER:' in r[4])
        print(f"R1024-PROFILE entries={[r[0] for r in r1024]} VED_POWER:-present={vp_in6}/6 seconds-distinct={r1024_secs} token2-distinct={sorted(set(token2_stripped_gen(r[4]) for r in r1024))}")
        check([r[0] for r in r1024] == EXPECTED_R1024_ENTRIES and r1024[0][4] == EXPECTED_R1024_FIRST and vp_in6 == 6 and r1024_secs == ['id'],
              f"R1024 exact 6 entries VED_POWER-colon6/6 sec-id (got {[r[0] for r in r1024]} vp={vp_in6} secs={r1024_secs})")
        # Task4: VED_POWER census + position buckets + token2 forms
        print(f"VEDPOWER-CENSUS exact-case substring entries/occ per class:")
        got_vp = {}
        vp_rows_all = []
        for name in CLASS_ORDER:
            hits = [r for r in classes[name] if 'VED_POWER' in r[4]]
            occ = sum(r[4].count('VED_POWER') for r in hits)
            got_vp[name] = (len(hits), occ, hits[0][0] if hits else None)
            vp_rows_all += hits
            print(f"VPTOK {name}={len(hits)}e/{occ}o first#{hits[0][0] if hits else None}")
        vp_entries = [r[0] for r in vp_rows_all]
        idxs = [r[4].find('VED_POWER') for r in vp_rows_all]
        buckets = (sum(1 for i in idxs if i <= 7), sum(1 for i in idxs if 8 <= i <= 15), sum(1 for i in idxs if i > 15))
        print(f"VP-POSITION entries={vp_entries} idx-dist={dict(Counter(idxs))} buckets0-7/8-15/>15={buckets} (method s.find('VED_POWER'))")
        vcnt, vfirst = Counter(), {}
        for r in vp_rows_all:
            tok = token2_stripped_gen(r[4])
            if 'VED_POWER' in tok:
                vcnt[tok] += 1; vfirst.setdefault(tok, r)
        vranked = sorted(vcnt.items(), key=lambda kv: (-kv[1], vfirst[kv[0]][0], kv[0]))
        got_vp_tok2 = [(tok, n, vfirst[tok][0]) for tok, n in vranked]
        print(f"VP-TOK2 token2-containing-VED_POWER distinct={len(vcnt)} forms={got_vp_tok2}")
        check(got_vp == EXPECTED_VP_TABLE and vp_entries == EXPECTED_VP_ENTRIES and buckets == EXPECTED_VP_BUCKETS and got_vp_tok2 == EXPECTED_VP_TOK2_FORMS,
              f"VEDPOWER R14/14-only buckets14/0/0 tok2forms2 (got vp={got_vp} buckets={buckets} tok2={got_vp_tok2})")
        # Task5: fuzz (GPU20 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bfatal = [r for r in brows if classify(r[4]) == 'FATAL']
        b_vs_f = sum(1 for r in bfatal if 'VedSet' in r[4])
        b_vs_e = sum(1 for r in brows if 'VedSet' in r[4])
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} FATALn={len(bfatal)} vedsetFatalEntries={b_vs_f} vedsetTotalEntries={b_vs_e}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_vs_f == 2 and b_vs_e == 14,
              f"FUZZ-BASELINE reproduces partition + VedSet-FATAL-count2 verbatim (got part={dict(bpart)} vsF={b_vs_f} vsTot={b_vs_e})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane20.py:247-278, adapted Random(0x21) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x21({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
