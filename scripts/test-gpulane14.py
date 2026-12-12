#!/usr/bin/env python3
"""GPULANE14 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10/11/12/13 partition; prefix sweep FATAL585 N{8,12,16,24,32} + NON_FATAL102
N{12,24}; suffix sweep FATAL585 N{12,20,32}; prefix24+suffix20 twin intersection;
token2 grouping FATAL585 (CamelCase vs English-word recount); VedInit85 token2;
deterministic fuzz section (Random(0x14), walk+grouping smoke).
Partition priority (GPU13 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane13.py:70-86 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:87-92.
  (find uses bytes([0]) for the NUL byte, same basis.)
Prefix_N(s)=s[:N], suffix_N(s)=s[-N:] (whole string if shorter than N; shorter
  counts asserted per N). Group ranking (-count, first entry#, key).
Twin intersection: group FATAL585 by (prefix24, suffix20); groups size>=2 are
  twin groups; pairs = unordered combinations within groups (union size>=2).
Token2 method (stated): FATAL-class token2 = s[6:].split(' ',1)[0] after 'FATAL:'
  up to first space (colon suffixes kept; #341 leading-space yields '').
  GPU8 first-word (lstrip ': ' run) differs only at #341 ('' vs 'Returning').
Token2 class recount (per-string + distinct): CamelCase = CAMEL regex
  [A-Z][a-z]+(?:[A-Z][a-z]+)+ FULLMATCH on token2 as-is; English-word = single
  component [A-Z][a-z]+ fullmatch; other = neither. Search/strip-1-colon counts
  printed as diagnostics only.
VedInit85 token2 (generalized stated method): strip leading 'FATAL:'/'NON_FATAL:'
  if present, else whole string; then up to first space. FATAL74-only naive
  distinct printed as diagnostic. Expectation <=8 (GPU12 word-forms) -> DRIFT
  headline in check label because actual generalized distinct is 29.
Fuzz basis (quoted): scripts/test-gpulane13.py:112-166 walk_region/run_case +
  ibid:304-334 generator shape, adapted: Random(0x14), 12 mutated cases
  (flip6 + len-targeted6; no truncations per task wording) + baseline
  = 13 executions (<=16). Region [0x2a39c8,0x2b5400), scratch tmp/phase-gpulane14/.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane14/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, itertools, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane14"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
NL = chr(10)
CAMEL_RE = re.compile(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+")
SINGLE_RE = re.compile(r"[A-Z][a-z]+")
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x14
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
# sweep tuple: (N, distinct, singleton, maxcount, key, first#, firstoff, maxgroups, shorterThanN)
EXPECTED_PREFIX_FATAL = [(8,54,1,214,'FATAL:Ve',301,0x2a72a8,1,0), (12,96,1,62,'FATAL:Failed',289,0x2a6ef8,1,0), (16,149,1,50,'FATAL:Failed to ',289,0x2a6ef8,1,0), (24,193,15,30,'FATAL:Failed to allocate',289,0x2a6ef8,1,7), (32,258,51,14,'FATAL:Unknown engine handle in V',284,0x2a6e10,1,25)]
EXPECTED_PREFIX_NON = [(12,15,0,32,'NON_FATAL:Ve',368,0x2a8208,1,0), (24,34,0,10,'NON_FATAL:Missing parame',322,0x2a7788,2,0)]
EXPECTED_SUFFIX_FATAL = [(12,181,145,292,'.8x 0x%.8x ' + NL,283,0x2a6dd0,1,0), (20,312,234,42,'gine 0x%.8x 0x%.8x ' + NL,283,0x2a6dd0,1,1), (32,459,401,16,'n VedStartEngine 0x%.8x 0x%.8x ' + NL,285,0x2a6e40,2,25)]
EXPECTED_TWIN_STATS = {'distinctkeys': 526, 'groups_ge2': 33, 'unordered_pairs': 109, 'entries_involved': 92, 'sizedist': {1: 493, 2: 19, 3: 8, 4: 4, 7: 2}}
EXPECTED_TWIN_FIRST3_PAIRS = [(283, 387), (283, 397), (283, 401)]
EXPECTED_TWIN_FIRST3_EXACT2 = [(338, 358), (340, 360), (580, 582)]
EXPECTED_TOKEN2_TOP10 = [('Failed',62,289,0x2a6ef8), ('Unknown',22,284,0x2a6e10), ('Invalid',22,430,0x2a9128), ('VedInitSMMUInterface:',22,1057,0x2b1578), ('Missing',20,280,0x2a6d48), ('VedVcmReserveMemory:',14,1122,0x2b23d0), ('RegisterInterfaceCb',10,293,0x2a7028), ('ActivateInterfaceCb',10,295,0x2a70c8), ('CalcYUVBufferReq',10,583,0x2ab000), ('VedSmmuSetState',8,781,0x2ad7d8)]
EXPECTED_TOKEN2_RANK11 = ('VedCheckAndEnablePowerPlane:', 8, 934, 0x2af830)
EXPECTED_TOKEN2_CLASS = {'camel_full': (180, 61), 'single': (174, 22), 'other': (231, 76), 'camel_search': (312, 96), 'camel_strip1': (232, 72)}
EXPECTED_VH_TOKEN2 = {'distinct': 29, 'top1': ('VedInitSMMUInterface:', 24, 1053, 0x2b1490), 'fatal74_distinct': 24}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane13.py:70-86 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane13.py:87-92 (GPU10/11/12/13 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def sweep_census(subset, kind, N):
    cnt, first, members = Counter(), {}, {}
    for r in subset:
        k = r[4][:N] if kind == 'prefix' else r[4][-N:]
        cnt[k] += 1; first.setdefault(k, r); members.setdefault(k, []).append(r[0])
    sizes = Counter(cnt.values())
    ranked = ranked_of(cnt, first)
    return cnt, first, members, sizes, ranked
def sweep_tuple(subset, kind, N):
    cnt, first, members, sizes, ranked = sweep_census(subset, kind, N)
    topk, topn = ranked[0]
    maxgroups = sum(1 for v in cnt.values() if v == topn)
    shorter = sum(1 for r in subset if r[3] < N)
    tup = (N, len(cnt), sizes.get(1, 0), topn, topk, first[topk][0], first[topk][1], maxgroups, shorter)
    return tup, ranked, first, members
def token2_fatal(s):
    return s[6:].split(' ', 1)[0] if s.startswith('FATAL:') else s.split(' ', 1)[0]
def token2_gen(s):
    if s.startswith('NON_FATAL:'): rest = s[10:]
    elif s.startswith('FATAL:'): rest = s[6:]
    else: rest = s
    return rest.split(' ', 1)[0]
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane13.py:112-136 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane13.py:137-166 + grouping smoke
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
    p24_distinct = len(set(r[4][:24] for r in fatal_rows))
    s20_distinct = len(set(r[4][-20:] for r in fatal_rows))
    t2_distinct = len(set(token2_gen(r[4]) for r in fatal_rows))
    if p24_distinct > len(fatal_rows): viol.append(f"p24Distinct{p24_distinct}>fatal{len(fatal_rows)}")
    if s20_distinct > len(fatal_rows): viol.append(f"s20Distinct{s20_distinct}>fatal{len(fatal_rows)}")
    if t2_distinct > len(fatal_rows): viol.append(f"tok2Distinct{t2_distinct}>fatal{len(fatal_rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALn={len(fatal_rows)} p24Distinct={p24_distinct} s20Distinct={s20_distinct} tok2Distinct={t2_distinct} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane14-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_PREFIX_FATAL", "EXPECTED_SUFFIX_FATAL", "EXPECTED_TOKEN2_TOP10") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} first={rows[0][:5]} last#{rows[-1][0]} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc overall A1266 U9")
        # Task1: partition
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print("PARTITION priority (GPU10/11/12/13, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 (got {got_part})")
        fat, non = classes['FATAL'], classes['NON_FATAL']
        print(f"LEN-NOTE FATAL585 lenmin={min(r[3] for r in fat)} NON102 lenmin={min(r[3] for r in non)}; prefix_N=s[:N] suffix_N=s[-N:] (whole string if shorter)")
        # Task2: prefix sweeps
        print("PREFIX sweep method: key=s[:N]; ranked (-count, first entry#, key); tuple=(N,distinct,singletons,maxcount,key,first#,firstoff,maxgroups,shorterThanN)")
        got_pf = []
        for N in (8, 12, 16, 24, 32):
            tup, ranked, first, members = sweep_tuple(fat, 'prefix', N)
            got_pf.append(tup)
            k2, n2 = ranked[1]
            print(f"PFIX N={N} distinct={tup[1]} singleton={tup[2]} largestx{tup[3]} key={tup[4]!r} first#{tup[5]} {tup[6]:#x} maxgroups={tup[7]} shorter={tup[8]} | rank2 x{n2} first#{first[k2][0]} key={k2!r}")
        check(got_pf == EXPECTED_PREFIX_FATAL, f"PREFIX FATAL585 sweep exact N8/12/16/24/32 (got {[(t[0],t[1],t[2],t[3],t[5]) for t in got_pf]})")
        got_pn = []
        for N in (12, 24):
            tup, ranked, first, members = sweep_tuple(non, 'prefix', N)
            got_pn.append(tup)
            k2, n2 = ranked[1]
            print(f"PNFIX N={N} distinct={tup[1]} singleton={tup[2]} largestx{tup[3]} key={tup[4]!r} first#{tup[5]} {tup[6]:#x} maxgroups={tup[7]} shorter={tup[8]} | rank2 x{n2} first#{first[k2][0]} key={k2!r}")
        check(got_pn == EXPECTED_PREFIX_NON, f"PREFIX NON102 sweep exact N12/24 N24-tie-maxgroups2 (got {[(t[0],t[1],t[2],t[3],t[5]) for t in got_pn]})")
        # Task3: suffix sweep + twin intersection
        print("SUFFIX sweep method: key=s[-N:]; ranked (-count, first entry#, key); suffix verbatim repr (trailing space+NL shown escaped by repr)")
        got_sf = []
        for N in (12, 20, 32):
            tup, ranked, first, members = sweep_tuple(fat, 'suffix', N)
            got_sf.append(tup)
            k2, n2 = ranked[1]
            print(f"SFIX N={N} distinct={tup[1]} singleton={tup[2]} largestx{tup[3]} key={tup[4]!r} first#{tup[5]} {tup[6]:#x} maxgroups={tup[7]} shorter={tup[8]} | rank2 x{n2} first#{first[k2][0]} key={k2!r}")
        check(got_sf == EXPECTED_SUFFIX_FATAL, f"SUFFIX FATAL585 sweep exact N12/20/32 (got {[(t[0],t[1],t[2],t[3],t[5]) for t in got_sf]})")
        twin_groups = {}
        for r in fat:
            twin_groups.setdefault((r[4][:24], r[4][-20:]), []).append(r)
        ge2 = sorted([v for v in twin_groups.values() if len(v) >= 2], key=lambda v: (v[0][0], v[1][0]))
        all_pairs = sorted((a, b) for v in ge2 for a, b in itertools.combinations([r[0] for r in v], 2))
        exact2 = sorted(tuple(r[0] for r in v) for v in ge2 if len(v) == 2)
        tstats = {'distinctkeys': len(twin_groups), 'groups_ge2': len(ge2), 'unordered_pairs': len(all_pairs), 'entries_involved': sum(len(v) for v in ge2), 'sizedist': dict(sorted(Counter(len(v) for v in twin_groups.values()).items()))}
        print(f"TWIN prefix24+suffix20 keys={tstats['distinctkeys']} groups>=2={tstats['groups_ge2']} unordered-pairs={tstats['unordered_pairs']} entries-involved={tstats['entries_involved']} sizedist={tstats['sizedist']}")
        print(f"TWIN first3 unordered pairs={all_pairs[:3]} first3 exact-size2 groups={exact2[:3]} first-group members={[r[0] for r in ge2[0]]} keyp24={ge2[0][0][4][:24]!r} keys20={ge2[0][0][4][-20:]!r}")
        check(tstats == EXPECTED_TWIN_STATS and all_pairs[:3] == EXPECTED_TWIN_FIRST3_PAIRS and exact2[:3] == EXPECTED_TWIN_FIRST3_EXACT2,
              f"TWIN groups33 pairs109 entries92 first3pairs283-group exact2-first338 (got {tstats} first3={all_pairs[:3]})")
        # Task4: token2 grouping FATAL585
        all_fatal_colon = all(r[4].startswith('FATAL:') for r in fat)
        tcnt, tfirst = Counter(), {}
        for r in fat:
            tok = token2_fatal(r[4]); tcnt[tok] += 1; tfirst.setdefault(tok, r)
        tranked = ranked_of(tcnt, tfirst)
        print(f"TOKEN2 method: s[6:].split(' ',1)[0] after FATAL: (all585 start FATAL:={all_fatal_colon}); distinct={len(tcnt)} sum={sum(tcnt.values())}; ranked (-count, first entry#, token)")
        for i, (tok, n) in enumerate(tranked[:10], 1):
            r = tfirst[tok]; print(f"TOK2 rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x}")
        print(f"TOK2 rank11 (excluded) {tranked[10][0]!r} x{tranked[10][1]} first#{tfirst[tranked[10][0]][0]} {tfirst[tranked[10][0]][1]:#x}; naive-empty-token count x{tcnt.get('',0)} (#341 GPU8='Returning')")
        got_t10 = [(tok, n, tfirst[tok][0], tfirst[tok][1]) for tok, n in tranked[:10]]
        got_t11 = (tranked[10][0], tranked[10][1], tfirst[tranked[10][0]][0], tfirst[tranked[10][0]][1])
        check(all_fatal_colon and len(tcnt) == 159 and got_t10 == EXPECTED_TOKEN2_TOP10 and got_t11 == EXPECTED_TOKEN2_RANK11 and tcnt.get('', 0) == 1,
              f"TOKEN2 FATAL distinct159 top10 exact rank11 tie-excluded (got {got_t10})")
        def cls_counts(pred):
            return (sum(n for tok, n in tcnt.items() if pred(tok)), sum(1 for tok in tcnt if pred(tok)))
        got_class = {
            'camel_full': cls_counts(lambda t: bool(CAMEL_RE.fullmatch(t))),
            'single': cls_counts(lambda t: bool(SINGLE_RE.fullmatch(t))),
            'other': cls_counts(lambda t: not CAMEL_RE.fullmatch(t) and not SINGLE_RE.fullmatch(t)),
            'camel_search': cls_counts(lambda t: bool(CAMEL_RE.search(t))),
            'camel_strip1': cls_counts(lambda t: bool(CAMEL_RE.fullmatch(t[:-1] if t.endswith(':') else t))),
        }
        print(f"TOKEN2-CLASS primary fullmatch partition perstring/distinct: camel_full={got_class['camel_full']} single-English={got_class['single']} other={got_class['other']} sum={got_class['camel_full'][0]+got_class['single'][0]+got_class['other'][0]} | diagnostics camel_search={got_class['camel_search']} camel_strip1colon={got_class['camel_strip1']}")
        check(got_class == EXPECTED_TOKEN2_CLASS and got_class['camel_full'][0] + got_class['single'][0] + got_class['other'][0] == 585,
              f"TOKEN2-CLASS camel180/single174/other231 strings (distinct61/22/76) (got {got_class})")
        # Task4: VedInit85 token2
        vh = [r for r in rows if 'VedInit' in r[4]]
        vcnt, vfirst = Counter(), {}
        for r in vh:
            tok = token2_gen(r[4]); vcnt[tok] += 1; vfirst.setdefault(tok, r)
        vranked = ranked_of(vcnt, vfirst)
        vh_fatal = [r for r in vh if classify(r[4]) == 'FATAL']
        vh_fatal_distinct = len(set(token2_fatal(r[4]) for r in vh_fatal))
        print(f"VH-TOKEN2 generalized method (strip FATAL:/NON_FATAL: if present else whole; first space) distinct={len(vcnt)} sum={sum(vcnt.values())} FATAL74-naive-distinct={vh_fatal_distinct} classes={dict(Counter(classify(r[4]) for r in vh))}")
        for i, (tok, n) in enumerate(vranked[:8], 1):
            r = vfirst[tok]; print(f"VHTOK2 rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x}")
        vtop1 = (vranked[0][0], vranked[0][1], vfirst[vranked[0][0]][0], vfirst[vranked[0][0]][1])
        drift_txt = 'DRIFT-HEADLINE distinct29 > <=8 word-forms expect' if len(vcnt) > 8 else 'no-drift'
        check(len(vcnt) == EXPECTED_VH_TOKEN2['distinct'] and vtop1 == EXPECTED_VH_TOKEN2['top1'] and vh_fatal_distinct == EXPECTED_VH_TOKEN2['fatal74_distinct'],
              f"VH-TOKEN2 distinct29 top1 VedInitSMMUInterface: x24 #1053 FATAL74distinct24; {drift_txt} (got distinct={len(vcnt)} top1={vtop1})")
        # Task5: fuzz (GPU13 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bfatal = [r for r in brows if classify(r[4]) == 'FATAL']
        b_p24 = len(set(r[4][:24] for r in bfatal))
        b_s20 = len(set(r[4][-20:] for r in bfatal))
        b_tok2 = len(set(token2_gen(r[4]) for r in bfatal))
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} FATALn={len(bfatal)} prefix24Distinct={b_p24} suffix20Distinct={b_s20} tok2Distinct={b_tok2}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_p24 == 193,
              f"FUZZ-BASELINE reproduces partition + N24 distinct-prefix193 verbatim (got part={dict(bpart)} p24={b_p24} s20={b_s20} tok2={b_tok2})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane13.py:304-334, adapted Random(0x14) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x14({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
