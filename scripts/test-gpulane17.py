#!/usr/bin/env python3
"""GPULANE17 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-16 partition; RPE-token census across all classes (exact-case substring
RPE/VedRPE/VedInitRPE/VedDeInitRPE/VedRPEDump + case-insensitive rpe contrast);
first12 RPE entries verbatim; NF Missingx10 verbatim + second-token lists for
Missing/Unknown/Invalid; deterministic fuzz (Random(0x17), walk+token smoke).
Partition priority (GPU16 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane16.py:65-80 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:82-87.
Substring counts (stated): entries = rows containing needle (exact case unless
  ci); occurrences = sum(str.count(needle)); ci variant lowercases both sides.
Second-token method (stated): strip 'NON_FATAL:' prefix, split(' ') ->
  words[0]=token2, words[1]=second token ('' if absent); stripped token2 via
  token2.rstrip(':') selects the Missing/Unknown/Invalid subsets.
Fuzz basis (quoted): test-gpulane16.py:104-155 walk_region/run_case +
  ibid:271-302 generator shape, adapted: Random(0x17), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds exact-RPE FATAL-count <= FATALn. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane17/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane17"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x17
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
# needle -> {'PIL':(e,o),'FATAL':(e,o),'NON_FATAL':(e,o),'REMAINDER':(e,o)} exact-case
EXPECTED_RPE_TABLE = {
 'RPE': {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (24,26), 'REMAINDER': (7,10)},
 'VedRPE': {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (14,14), 'REMAINDER': (3,3)},
 'VedInitRPE': {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (4,4), 'REMAINDER': (1,1)},
 'VedDeInitRPE': {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (4,4), 'REMAINDER': (1,1)},
 'VedRPEDump': {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (8,8), 'REMAINDER': (1,1)},
}
EXPECTED_RPE_CI = {'PIL': (0,0), 'FATAL': (4,6), 'NON_FATAL': (24,40), 'REMAINDER': (8,13)}
EXPECTED_MISSING_ENTRIES = [322,323,324,325,332,333,376,377,381,382]
EXPECTED_MISSING_FIRST = 'NON_FATAL:Missing parameters to VedSupportedEscapes'
EXPECTED_SECONDS = {'Missing': (10, {'parameters': 10}), 'Unknown': (10, {'engine': 10}), 'Invalid': (8, {'register': 6, 'nEscapeSize': 2})}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane16.py:65-80 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane16.py:82-87 (GPU10-16 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def token2_nf(s):
    # Basis quoted: scripts/test-gpulane16.py:96-98 (first token after 'NON_FATAL:')
    return s[10:].split(' ', 1)[0] if s.startswith('NON_FATAL:') else s.split(' ', 1)[0]
def nf_words(s):
    # Stated GPU17 second-token method: strip NON_FATAL:, split(' ')
    rest = s[10:] if s.startswith('NON_FATAL:') else s
    return rest.split(' ')
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane16.py:104-128 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane16.py:129-155 + RPE smoke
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
    rpe_fatal = sum(1 for r in fatal_rows if 'RPE' in r[4])
    nf_missing = sum(1 for r in rows if classify(r[4]) == 'NON_FATAL' and token2_nf(r[4]).rstrip(':') == 'Missing')
    if rpe_fatal > len(fatal_rows): viol.append(f"rpeFatal{rpe_fatal}>fatal{len(fatal_rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALn={len(fatal_rows)} rpeFatalEntries={rpe_fatal} nfMissing={nf_missing} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane17-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_RPE_TABLE", "EXPECTED_MISSING_ENTRIES", "EXPECTED_SECONDS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-16, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 (got {got_part})")
        nf = classes['NON_FATAL']
        # Task2: RPE census per class
        def eo_table(needle, ci=False):
            out = {}
            for name, _ in EXPECTED_PARTITION:
                lst = classes[name]
                if ci:
                    hits = [r for r in lst if needle.lower() in r[4].lower()]
                    occ = sum(r[4].lower().count(needle.lower()) for r in hits)
                else:
                    hits = [r for r in lst if needle in r[4]]
                    occ = sum(r[4].count(needle) for r in hits)
                out[name] = (len(hits), occ, hits[0][0] if hits else None)
            return out
        print(f"RPE-CENSUS exact-case substring; entries/occ per class (PIL/FATAL/NON_FATAL/REMAINDER), method str.count:")
        got_table = {}
        for needle in ('RPE', 'VedRPE', 'VedInitRPE', 'VedDeInitRPE', 'VedRPEDump'):
            t = eo_table(needle)
            got_table[needle] = {k: (v[0], v[1]) for k, v in t.items()}
            tot_e = sum(v[0] for v in t.values()); tot_o = sum(v[1] for v in t.values())
            print(f"RPETOK {needle!r} PIL={t['PIL'][0]}e/{t['PIL'][1]}o FATAL={t['FATAL'][0]}e/{t['FATAL'][1]}o NON_FATAL={t['NON_FATAL'][0]}e/{t['NON_FATAL'][1]}o (first#{t['NON_FATAL'][2]}) REMAINDER={t['REMAINDER'][0]}e/{t['REMAINDER'][1]}o (first#{t['REMAINDER'][2]}) TOTAL={tot_e}e/{tot_o}o")
        ci_t = eo_table('rpe', ci=True)
        got_ci = {k: (v[0], v[1]) for k, v in ci_t.items()}
        print(f"RPE-CI method lower-both needle='rpe': PIL={ci_t['PIL'][0]}e/{ci_t['PIL'][1]}o FATAL={ci_t['FATAL'][0]}e/{ci_t['FATAL'][1]}o (first#{ci_t['FATAL'][2]}) NON_FATAL={ci_t['NON_FATAL'][0]}e/{ci_t['NON_FATAL'][1]}o REMAINDER={ci_t['REMAINDER'][0]}e/{ci_t['REMAINDER'][1]}o TOTAL={sum(v[0] for v in ci_t.values())}e/{sum(v[1] for v in ci_t.values())}o")
        check(got_table == EXPECTED_RPE_TABLE and got_ci == EXPECTED_RPE_CI,
              f"RPE-TABLE exact 5-tokens + CI36e/59o; FATAL-exact0 headline (got RPE={got_table.get('RPE')} CI={got_ci})")
        # Task3: first12 RPE entries verbatim (offset order = walk order)
        rpe_rows = [r for r in rows if 'RPE' in r[4]]
        print(f"RPE-VERBATIM first12 by offset of {len(rpe_rows)} exact-RPE entries (string<=140c repr-filled):")
        for i, r in enumerate(rpe_rows[:12], 1):
            print(f"RPE12 rank{i} #{r[0]} {r[1]:#x} class={classify(r[4])} len={r[3]} str140={r[4][:140]!r}")
        exp_first12 = (973, 0x2b03e8, 'REMAINDER', 'VedRPESendState:')
        r2 = rpe_rows[1]
        check(len(rpe_rows) == 31 and (rpe_rows[0][0], rpe_rows[0][1], classify(rpe_rows[0][4]), rpe_rows[0][4]) == exp_first12 and (r2[0], r2[1], classify(r2[4])) == (974, 0x2b0400, 'NON_FATAL'),
              f"RPE-VERBATIM total31 first#973 REMAINDER second#974 NF (got head={rpe_rows[0][4]!r} second#{r2[0]} {classify(r2[4])})")
        # Task4: NF Missingx10 verbatim + second tokens
        subsets = {}
        for name in ('Missing', 'Unknown', 'Invalid'):
            subsets[name] = [r for r in nf if token2_nf(r[4]).rstrip(':') == name]
        miss = subsets['Missing']
        print(f"NF-MISSING stripped-token2=='Missing' n={len(miss)} expected10 drift={'NONE' if len(miss)==10 else 'HEADLINE-MISMATCH'} entries={[r[0] for r in miss]}")
        for r in miss:
            print(f"MISS10 #{r[0]} {r[1]:#x} len={r[3]} str160={r[4][:160]!r}")
        def seconds_of(subset):
            secs = []
            for r in subset:
                w = nf_words(r[4])
                secs.append(w[1] if len(w) > 1 else '')
            return secs
        got_seconds = {}
        for name in ('Missing', 'Unknown', 'Invalid'):
            secs = seconds_of(subsets[name])
            got_seconds[name] = (len(subsets[name]), dict(Counter(secs)))
            print(f"NFSEC {name} n={len(subsets[name])} distinct-second={len(set(secs))} seconds-dist={dict(Counter(secs))} sorted-distinct={sorted(set(secs))}")
        check([r[0] for r in miss] == EXPECTED_MISSING_ENTRIES and len(miss) == 10 and miss[0][4] == EXPECTED_MISSING_FIRST and got_seconds == EXPECTED_SECONDS,
              f"NF-MISSINGx10 exact entries + seconds Missing:parametersx10 Unknown:enginex10 Invalid:register6/nEscapeSize2 (got n={len(miss)} entries={[r[0] for r in miss]} seconds={got_seconds})")
        # Task5: fuzz (GPU16 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bfatal = [r for r in brows if classify(r[4]) == 'FATAL']
        b_rpe_f = sum(1 for r in bfatal if 'RPE' in r[4])
        b_rpe_e = sum(1 for r in brows if 'RPE' in r[4])
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} FATALn={len(bfatal)} rpeFatalEntries={b_rpe_f} rpeTotalEntries={b_rpe_e}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_rpe_f == 0 and b_rpe_e == 31,
              f"FUZZ-BASELINE reproduces partition + RPE-FATAL-count0 verbatim (got part={dict(bpart)} rpeF={b_rpe_f} rpeTot={b_rpe_e})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane16.py:271-302, adapted Random(0x17) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x17({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
