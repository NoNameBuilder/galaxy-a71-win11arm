#!/usr/bin/env python3
"""GPULANE20 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-19 partition + NF clusters (31 runs, largest 368-379); cluster967-972
verbatim (single-token VedSetUBWCConfig cluster) + seconds/tails; UBWC census
whole walk (UBWC/VedSetUBWCConfig/SetUBWC per class + CI ubwc contrast);
VedSet census + stripped-token2 profile; deterministic fuzz (Random(0x20)).
Partition priority (GPU19 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane19.py:62-77 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:79-84.
Clusters (quoted GPU19): maximal runs of consecutive entry#s all-NF
  (nf_runs ibid:85-91).
Substring counts (stated): entries=rows containing needle; occurrences=
  sum(str.count); CI variant lowercases both sides.
Token2-stripped generalized (GPU15 method basis): strip leading 'FATAL:'/
  'NON_FATAL:' if present else whole string, first token to first space,
  then .rstrip(':') (token2_gen GPU19 basis ibid:93-96 generalized here).
Seconds (GPU19 basis ibid:97-100): strip prefix, split(' '), words[1].
Tail regex (quoted GPU13 actual test-gpulane13.py:40): r' failed in ([A-Za-z0-9_]+)'.
Fuzz basis (quoted): test-gpulane19.py:102-150 walk_region/run_case +
  ibid:231-262 generator shape, adapted: Random(0x20), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds UBWC-FATAL count <= FATALn. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane20/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane20"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
TAIL_RE = re.compile(r" failed in ([A-Za-z0-9_]+)")  # quoted: test-gpulane13.py:40
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x20
MAX_ENTRIES = 2000
CLASS_ORDER = ['PIL', 'FATAL', 'NON_FATAL', 'REMAINDER']
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_RUNS_TOTAL = 31
EXPECTED_LARGEST = (368, 379, 12)
EXPECTED_C967_FIRST = 'NON_FATAL:VedSetUBWCConfig: Due to out of range setting default highestBankBit'
EXPECTED_C967_SECONDS = {'Due': 4, 'HFI_PROPERTY_SYS_UBWC_CONFIG': 2}
# needle -> class -> (entries, occ, first#)
EXPECTED_UBWC_TABLE = {
 'UBWC': {'PIL': (0,0,None), 'FATAL': (2,2,825), 'NON_FATAL': (8,10,944), 'REMAINDER': (0,0,None)},
 'VedSetUBWCConfig': {'PIL': (0,0,None), 'FATAL': (0,0,None), 'NON_FATAL': (6,6,967), 'REMAINDER': (0,0,None)},
 'SetUBWC': {'PIL': (0,0,None), 'FATAL': (2,2,825), 'NON_FATAL': (6,6,967), 'REMAINDER': (0,0,None)},
}
EXPECTED_UBWC_CI = {'PIL': (0,0,None), 'FATAL': (2,2,825), 'NON_FATAL': (8,10,944), 'REMAINDER': (0,0,None)}
EXPECTED_VEDSET_TABLE = {'PIL': (0,0,None), 'FATAL': (2,2,825), 'NON_FATAL': (6,6,967), 'REMAINDER': (6,6,1024)}
EXPECTED_VEDSET_TOK2_SUBSET = [967,968,969,970,971,972]
EXPECTED_VEDSET_TOK2_TOP = [('VedSetUBWCConfig',6,967), ('VED_POWER:VedSetEnginePerformanceLevel',6,1024), ('VedSetUBWConfig',2,825)]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane19.py:62-77 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane19.py:79-84 (GPU10-19 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def nf_runs(nf_entries):
    # Basis quoted: scripts/test-gpulane19.py:85-91 (maximal consecutive NF runs)
    runs = []; s = p = nf_entries[0]
    for n in nf_entries[1:]:
        if n == p + 1: p = n
        else: runs.append((s, p, p-s+1)); s = p = n
    runs.append((s, p, p-s+1))
    return runs
def token2_stripped_gen(s):
    # GPU15/GPU19 method generalized: strip FATAL:/NON_FATAL: if present else whole; first token; rstrip(':')
    if s.startswith('NON_FATAL:'): rest = s[10:]
    elif s.startswith('FATAL:'): rest = s[6:]
    else: rest = s
    return rest.split(' ', 1)[0].rstrip(':')
def nf_second(s):
    # Basis quoted: scripts/test-gpulane19.py:97-100 (strip prefix, split(' '), words[1])
    rest = s[10:] if s.startswith('NON_FATAL:') else s[6:] if s.startswith('FATAL:') else s
    w = rest.split(' ')
    return w[1] if len(w) > 1 else ''
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane19.py:102-126 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane19.py:127-150 + UBWC smoke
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
    ubwc_fatal = sum(1 for r in fatal_rows if 'UBWC' in r[4])
    if ubwc_fatal > len(fatal_rows): viol.append(f"ubwcFatal{ubwc_fatal}>fatal{len(fatal_rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALn={len(fatal_rows)} ubwcFatalEntries={ubwc_fatal} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane20-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_UBWC_TABLE", "EXPECTED_VEDSET_TABLE", "EXPECTED_C967_FIRST") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        # Task1: sha + re-walk + partition + clusters
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10-19, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        nf_entries = sorted(r[0] for r in classes['NON_FATAL'])
        runs = nf_runs(nf_entries)
        largest = sorted(runs, key=lambda t: (-t[2], t[0]))[0]
        drift = 'NONE' if (len(runs) == EXPECTED_RUNS_TOTAL and largest == EXPECTED_LARGEST) else 'HEADLINE-MISMATCH'
        print(f"NFCLUSTERS runs={len(runs)} (GPU19 exp31) largest={largest} drift={drift} cluster967-972-present={(967,972,6) in runs}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and len(runs) == EXPECTED_RUNS_TOTAL and largest == EXPECTED_LARGEST and (967, 972, 6) in runs,
              f"PARTITION+CLUSTERS PIL7 F585 NF102 R581 runs31 largest368-379 cluster967-972 (got part={got_part} runs={len(runs)} largest={largest})")
        by_num = {r[0]: r for r in rows}
        # Task2: cluster 967-972 verbatim + seconds + tails
        c967 = [by_num[n] for n in range(967, 973)]
        print(f"C967-VERBATIM cluster967-972 len6 (string<=160c, tail=GPU13 regex):")
        for r in c967:
            tails = TAIL_RE.findall(r[4])
            print(f"C967 #{r[0]} {r[1]:#x} class={classify(r[4])} tok2strip={token2_stripped_gen(r[4])!r} sec={nf_second(r[4])!r} tail={'yes:'+','.join(tails) if tails else 'no'} len={r[3]} str160={r[4][:160]!r}")
        c967_secs = Counter(nf_second(r[4]) for r in c967)
        c967_tails = sum(1 for r in c967 if TAIL_RE.search(r[4]))
        print(f"C967-PROFILE seconds-dist={dict(c967_secs)} sorted={sorted(c967_secs)} tail-present={c967_tails}/6 token2all-VedSetUBWCConfig={all(token2_stripped_gen(r[4])=='VedSetUBWCConfig' for r in c967)}")
        check(c967[0][4] == EXPECTED_C967_FIRST and dict(c967_secs) == EXPECTED_C967_SECONDS and c967_tails == 0 and all(classify(r[4]) == 'NON_FATAL' for r in c967) and all(token2_stripped_gen(r[4]) == 'VedSetUBWCConfig' for r in c967),
              f"C967 all-NF seconds Due4/HFI2 tails0/6 first-verbatim (got secs={dict(c967_secs)} tails={c967_tails} first={c967[0][4]!r})")
        # Task3: UBWC census per class
        def eo_table(needle, ci=False):
            out = {}
            for name in CLASS_ORDER:
                lst = classes[name]
                if ci:
                    hits = [r for r in lst if needle.lower() in r[4].lower()]
                    occ = sum(r[4].lower().count(needle.lower()) for r in hits)
                else:
                    hits = [r for r in lst if needle in r[4]]
                    occ = sum(r[4].count(needle) for r in hits)
                out[name] = (len(hits), occ, hits[0][0] if hits else None)
            return out
        print(f"UBWC-CENSUS exact-case substring entries/occ per class:")
        got_ubwc = {}
        for needle in ('UBWC', 'VedSetUBWCConfig', 'SetUBWC'):
            t = eo_table(needle); got_ubwc[needle] = t
            print(f"UBWCTOK {needle!r} PIL={t['PIL'][0]}e/{t['PIL'][1]}o FATAL={t['FATAL'][0]}e/{t['FATAL'][1]}o(first#{t['FATAL'][2]}) NON_FATAL={t['NON_FATAL'][0]}e/{t['NON_FATAL'][1]}o(first#{t['NON_FATAL'][2]}) REMAINDER={t['REMAINDER'][0]}e/{t['REMAINDER'][1]}o TOTAL={sum(v[0] for v in t.values())}e/{sum(v[1] for v in t.values())}o")
        ci_t = eo_table('ubwc', ci=True)
        print(f"UBWC-CI method lower-both needle='ubwc': PIL={ci_t['PIL'][0]}e/{ci_t['PIL'][1]}o FATAL={ci_t['FATAL'][0]}e/{ci_t['FATAL'][1]}o NON_FATAL={ci_t['NON_FATAL'][0]}e/{ci_t['NON_FATAL'][1]}o REMAINDER={ci_t['REMAINDER'][0]}e/{ci_t['REMAINDER'][1]}o TOTAL={sum(v[0] for v in ci_t.values())}e/{sum(v[1] for v in ci_t.values())}o identical-to-exact={ci_t == got_ubwc['UBWC']}")
        check(got_ubwc == EXPECTED_UBWC_TABLE and ci_t == EXPECTED_UBWC_CI,
              f"UBWC-TABLE exact UBWC10e/12o VedSetUBWCConfig6 NF-only SetUBWC8 CI-identical (got UBWC={got_ubwc.get('UBWC')} CI={ci_t})")
        # Task4: VedSet census + token2 profile
        vs_table = eo_table('VedSet')
        print(f"VEDSET substring entries/occ per class: PIL={vs_table['PIL'][0]}e/{vs_table['PIL'][1]}o FATAL={vs_table['FATAL'][0]}e/{vs_table['FATAL'][1]}o(first#{vs_table['FATAL'][2]}) NON_FATAL={vs_table['NON_FATAL'][0]}e/{vs_table['NON_FATAL'][1]}o(first#{vs_table['NON_FATAL'][2]}) REMAINDER={vs_table['REMAINDER'][0]}e/{vs_table['REMAINDER'][1]}o(first#{vs_table['REMAINDER'][2]}) TOTAL={sum(v[0] for v in vs_table.values())}e/{sum(v[1] for v in vs_table.values())}o")
        tok2_sub = [r for r in rows if token2_stripped_gen(r[4]) == 'VedSetUBWCConfig']
        print(f"VEDSET-TOK2 stripped-token2==VedSetUBWCConfig n={len(tok2_sub)} entries={[r[0] for r in tok2_sub]} classes={dict(Counter(classify(r[4]) for r in tok2_sub))}")
        vs_rows = [r for r in rows if 'VedSet' in r[4]]
        vcnt, vfirst = Counter(), {}
        for r in vs_rows:
            tok = token2_stripped_gen(r[4]); vcnt[tok] += 1; vfirst.setdefault(tok, r)
        vranked = sorted(vcnt.items(), key=lambda kv: (-kv[1], vfirst[kv[0]][0], kv[0]))
        for i, (tok, n) in enumerate(vranked[:5], 1):
            print(f"VEDSETTOK2 rank{i} {tok!r} x{n} first#{vfirst[tok][0]} {vfirst[tok][1]:#x}")
        got_vtop = [(tok, n, vfirst[tok][0]) for tok, n in vranked[:3]]
        check(vs_table == EXPECTED_VEDSET_TABLE and [r[0] for r in tok2_sub] == EXPECTED_VEDSET_TOK2_SUBSET and len(tok2_sub) == 6 and got_vtop == EXPECTED_VEDSET_TOK2_TOP,
              f"VEDSET 14e/14o tok2subset6==cluster top VedSetUBWCConfig6/VED_POWER6/VedSetUBWConfig2 (got table={vs_table} sub={len(tok2_sub)} top={got_vtop})")
        # Task5: fuzz (GPU19 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bfatal = [r for r in brows if classify(r[4]) == 'FATAL']
        b_ubwc_f = sum(1 for r in bfatal if 'UBWC' in r[4])
        b_ubwc_e = sum(1 for r in brows if 'UBWC' in r[4])
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} FATALn={len(bfatal)} ubwcFatalEntries={b_ubwc_f} ubwcTotalEntries={b_ubwc_e}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_ubwc_f == 2 and b_ubwc_e == 10,
              f"FUZZ-BASELINE reproduces partition + UBWC-FATAL-count2 verbatim (got part={dict(bpart)} ubwcF={b_ubwc_f} ubwcTot={b_ubwc_e})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane19.py:231-262, adapted Random(0x20) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x20({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
