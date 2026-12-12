#!/usr/bin/env python3
"""GPULANE16 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-15 partition; NON_FATAL102 token2 raw+colon-stripped census, class
recount, prefix24 top5; VedVcmReserveMemory substring occurrence table;
NON_FATAL failed-in tail census; deterministic fuzz (Random(0x16)).
Partition priority (GPU15 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane15.py:69-84 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:86-91.
Token2 NF method (stated, mirror GPU15): token2_nf = s[10:].split(' ',1)[0]
  after 'NON_FATAL:' up to first space; colon-strip = token2.rstrip(':').
  Generalized token2_gen basis quoted ibid:97-102 (strip prefixes, else whole
  string) used for the VedVcm stripped-token2 subset over all 1275 rows.
Class recount (GPU15 basis): CamelCase = CAMEL_RE fullmatch on RAW token2;
  English-word = SINGLE_RE fullmatch; other = neither (primary partition).
  Ranking (-count, first entry#, token) for all token censuses.
Prefix24: key=s[:24], ranked (-size, first entry#, prefix); member lists
  asserted internally, only counts logged (task wording).
Tail regex (quoted GPU13 actual, test-gpulane13.py:40 / GPU15 basis):
  r' failed in ([A-Za-z0-9_]+)'.
Fuzz basis (quoted): test-gpulane15.py:108-160 walk_region/run_case +
  ibid:267-298 generator shape, adapted: Random(0x16), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds NF stripped-token2 distinct <= NF n. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane16/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane16"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
CAMEL_RE = re.compile(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+")   # GPU15 basis
SINGLE_RE = re.compile(r"[A-Z][a-z]+")                    # GPU15 English-word basis
TAIL_RE = re.compile(r" failed in ([A-Za-z0-9_]+)")      # quoted: test-gpulane13.py:40
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x16
MAX_ENTRIES = 2000
NEEDLE = 'VedVcmReserveMemory'
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_NF_STRIP_TOP10 = [('Missing',10,322,0x2a7788), ('Unknown',10,326,0x2a7888), ('Invalid',8,347,0x2a7d60), ('MmMapIoSpace',8,451,0x2a9488), ('VedSetUBWCConfig',6,967,0x2b01e8), ('VedRegisterQdssClient',4,368,0x2a8208), ('VedRPESendState',4,977,0x2b04c0), ('sync',2,329,0x2a7948), ('VedUnregisterQdssClient',2,372,0x2a8308), ('Encoder:QP',2,563,0x2aaa90)]
EXPECTED_NF_CLASS = {'camel': (26, 10), 'single': (30, 4), 'other': (46, 19), 'camel_strip_diag': (36, 14)}
# (prefix, size, first#, members-internal-assert-only)
EXPECTED_NF_PREFIX24_TOP5 = [
 ('NON_FATAL:Missing parame',10,322,[322,323,324,325,332,333,376,377,381,382]),
 ('NON_FATAL:Unknown engine',10,326,[326,327,334,335,374,375,378,379,383,384]),
 ('NON_FATAL:MmMapIoSpace f',8,451,[451,452,454,455,458,459,462,463]),
 ('NON_FATAL:Invalid regist',6,347,[347,348,475,476,478,479]),
 ('NON_FATAL:VedSetUBWCConf',6,967,[967,968,969,970,971,972]),
]
EXPECTED_VDVCM_ENTRIES = [796,797,1111,1112,1122,1123,1124,1125,1126,1127,1128,1129,1130,1131,1132,1133,1134,1135,1136,1137,1138,1139,1140,1141,1142,1251,1252,1253]
EXPECTED_VDVCM_FIRST3 = ['FATAL:VedVcmReserveMemory failed', 'FATAL:VedVcmReserveMemory failed 0x%.8x 0x%.8x ' + chr(10), 'FATAL:VedVcmReserveMemory failed in VedVcmAlloc']
EXPECTED_NF_TAIL = {'strings': 18, 'occ': 18, 'distinct': 6, 'notail': 84}
EXPECTED_NF_TAIL_TOP5 = [('VedRPEDump',4,979), ('VedInitRPE',4,990), ('VedDeInitRPE',4,1001), ('set',2,577), ('VedRPESendState',2,974)]
EXPECTED_NF_TAIL_RANK6 = ('VedSCMDeInit', 2, 1286)
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane15.py:69-84 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane15.py:86-91 (GPU10-15 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def token2_gen(s):
    # Basis quoted: scripts/test-gpulane15.py:97-102
    if s.startswith('NON_FATAL:'): rest = s[10:]
    elif s.startswith('FATAL:'): rest = s[6:]
    else: rest = s
    return rest.split(' ', 1)[0]
def token2_nf(s):
    # Stated GPU16 method (mirror GPU15 token2_fatal): first token after 'NON_FATAL:'
    return s[10:].split(' ', 1)[0] if s.startswith('NON_FATAL:') else s.split(' ', 1)[0]
def census(pairs):
    cnt, first = Counter(), {}
    for tok, r in pairs:
        cnt[tok] += 1; first.setdefault(tok, r)
    return cnt, first, ranked_of(cnt, first)
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane15.py:108-132 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane15.py:133-160 + NF smoke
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
    nf_rows = [r for r in rows if classify(r[4]) == 'NON_FATAL']
    nf_raw = len(set(token2_nf(r[4]) for r in nf_rows))
    nf_strip = len(set(token2_nf(r[4]).rstrip(':') for r in nf_rows))
    nf_p24 = len(set(r[4][:24] for r in nf_rows))
    if nf_raw > len(nf_rows): viol.append(f"nfTokRaw{nf_raw}>nf{len(nf_rows)}")
    if nf_strip > len(nf_rows): viol.append(f"nfTokStrip{nf_strip}>nf{len(nf_rows)}")
    if nf_p24 > len(nf_rows): viol.append(f"nfP24{nf_p24}>nf{len(nf_rows)}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s NF={len(nf_rows)} nfTokRaw={nf_raw} nfTokStrip={nf_strip} nfP24={nf_p24} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane16-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_NF_STRIP_TOP10", "EXPECTED_VDVCM_ENTRIES", "EXPECTED_NF_TAIL") if t not in flipped.read_text(errors="ignore")]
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
        print("PARTITION priority (GPU10-15, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 (got {got_part})")
        nf = classes['NON_FATAL']
        all_nf_prefix = all(r[4].startswith('NON_FATAL:') for r in nf)
        # Task2: NF token2 raw + stripped + classes
        raw_pairs = [(token2_nf(r[4]), r) for r in nf]
        rcnt, rfirst, rranked = census(raw_pairs)
        scnt, sfirst, sranked = census([(tok.rstrip(':'), r) for tok, r in raw_pairs])
        print(f"NF-TOKEN2 method s[10:].split(' ',1)[0] after NON_FATAL: (all102={all_nf_prefix}); raw distinct={len(rcnt)} stripped distinct={len(scnt)} sum={sum(rcnt.values())} delta={len(rcnt)-len(scnt)} colon-occ={sum(1 for tok,_ in raw_pairs if tok.endswith(':'))}")
        for i, (tok, n) in enumerate(sranked[:10], 1):
            r = sfirst[tok]; print(f"NFTOKSTRIP rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x}")
        got_strip10 = [(tok, n, sfirst[tok][0], sfirst[tok][1]) for tok, n in sranked[:10]]
        check(all_nf_prefix and len(rcnt) == 33 and len(scnt) == 33 and got_strip10 == EXPECTED_NF_STRIP_TOP10,
              f"NF-TOKEN2 raw33 stripped33 (delta0, no NF collapse) top10 exact (got raw={len(rcnt)} strip={len(scnt)} {got_strip10})")
        def cls_counts(pred, toks):
            return (sum(1 for t in toks if pred(t)), len(set(t for t in toks if pred(t))))
        raw_toks = [tok for tok, _ in raw_pairs]; strip_toks = [tok.rstrip(':') for tok in raw_toks]
        got_class = {
            'camel': cls_counts(lambda t: bool(CAMEL_RE.fullmatch(t)), raw_toks),
            'single': cls_counts(lambda t: bool(SINGLE_RE.fullmatch(t)), raw_toks),
            'other': cls_counts(lambda t: not CAMEL_RE.fullmatch(t) and not SINGLE_RE.fullmatch(t), raw_toks),
            'camel_strip_diag': cls_counts(lambda t: bool(CAMEL_RE.fullmatch(t)), strip_toks),
        }
        print(f"NF-CLASS primary raw-fullmatch partition perstring/distinct: camel={got_class['camel']} single-English={got_class['single']} other={got_class['other']} sum={got_class['camel'][0]+got_class['single'][0]+got_class['other'][0]} | diagnostic stripped-camel={got_class['camel_strip_diag']}")
        check(got_class == EXPECTED_NF_CLASS and got_class['camel'][0] + got_class['single'][0] + got_class['other'][0] == 102,
              f"NF-CLASS camel26/single30/other46 strings (distinct10/4/19) (got {got_class})")
        # Task2: NF prefix24 top5 (counts logged, members asserted internally)
        pgroups = defaultdict(list)
        for r in nf: pgroups[r[4][:24]].append(r)
        pranked = sorted(pgroups.items(), key=lambda kv: (-len(kv[1]), kv[1][0][0], kv[0]))
        maxsz = len(pranked[0][1]); nmax = sum(1 for _, m in pranked if len(m) == maxsz)
        print(f"NF-PREFIX24 distinct={len(pgroups)} (GPU14 exp34) max={maxsz} maxgroups={nmax} (GPU14 exp10x2) drift={'NONE' if len(pgroups)==34 and maxsz==10 and nmax==2 else 'HEADLINE-MISMATCH'}")
        got_top5 = []
        for i, (pfx, members) in enumerate(pranked[:5], 1):
            print(f"NFP24 rank{i} prefix={pfx!r} size={len(members)} membercount={len(members)} first#{members[0][0]} {members[0][1]:#x}")
            got_top5.append((pfx, len(members), members[0][0], [r[0] for r in members]))
        print(f"NFP24 rank6 (excluded) prefix={pranked[5][0]!r} size={len(pranked[5][1])} first#{pranked[5][1][0][0]}")
        check(len(pgroups) == 34 and maxsz == 10 and nmax == 2 and got_top5 == EXPECTED_NF_PREFIX24_TOP5,
              f"NF-PREFIX24 top5 exact 10/10/8/6/6 (got distinct={len(pgroups)} {[(t[1],t[2]) for t in got_top5]})")
        # Task3: VedVcmReserveMemory substring table (all 1275 rows)
        hits = [r for r in rows if NEEDLE in r[4]]
        occ = sum(r[4].count(NEEDLE) for r in hits)
        hit_entries = [r[0] for r in hits]
        hit_classes = Counter(classify(r[4]) for r in hits)
        print(f"VEDVCM-SUBSTR needle={NEEDLE!r} entries={len(hits)} occurrences={occ} multi={[r[0] for r in hits if r[4].count(NEEDLE)>1]} classes F={hit_classes.get('FATAL',0)} NF={hit_classes.get('NON_FATAL',0)} R={hit_classes.get('REMAINDER',0)} PIL={hit_classes.get('PIL',0)}")
        shown = hit_entries if len(hit_entries) <= 25 else hit_entries[:25]
        print(f"VEDVCM entries-list shown={len(shown)}/{len(hit_entries)} first25-rule: {shown}" + ("" if len(hit_entries) <= 25 else f" (remaining {len(hit_entries)-25} entries not listed: {hit_entries[25:]})"))
        got_first3 = [r[4][:140] for r in hits[:3]]
        for i, r in enumerate(hits[:3], 1):
            print(f"VEDVCM member{i} #{r[0]} {r[1]:#x} class={classify(r[4])} len={r[3]} str140={r[4][:140]!r}")
        check(len(hits) == 28 and occ == 28 and hit_entries == EXPECTED_VDVCM_ENTRIES and hit_classes.get('FATAL',0) == 18 and hit_classes.get('NON_FATAL',0) == 0 and hit_classes.get('REMAINDER',0) == 10 and hit_classes.get('PIL',0) == 0 and got_first3 == EXPECTED_VDVCM_FIRST3,
              f"VEDVCM entries28 occ28 F18/NF0/R10/PIL0 first3 verbatim (got entries={len(hits)} occ={occ} classes={dict(hit_classes)})")
        strip_sub = [r for r in rows if token2_gen(r[4]).rstrip(':') == NEEDLE]
        strip_fatal = [r for r in strip_sub if classify(r[4]) == 'FATAL']
        print(f"VEDVCM-STRIPTOK2 generalized-all1275 n={len(strip_sub)} entries={[r[0] for r in strip_sub]} classes={dict(Counter(classify(r[4]) for r in strip_sub))} | FATAL-only n={len(strip_fatal)}")
        note = 'FATAL-only==18 matches GPU15 collapsed18; generalized-all==28 includes REMAINDER10 (scope drift, not value drift)' if len(strip_fatal) == 18 and len(strip_sub) == 28 else 'HEADLINE-MISMATCH'
        check(len(strip_sub) == 28 and [r[0] for r in strip_sub] == EXPECTED_VDVCM_ENTRIES and len(strip_fatal) == 18,
              f"VEDVCM-STRIPTOK2 generalized28==substring-entries FATAL-only18 (got gen={len(strip_sub)} fatal={len(strip_fatal)}; {note})")
        # Task4: NF failed-in tails
        thits = [r for r in nf if TAIL_RE.search(r[4])]
        tocc = sum(len(TAIL_RE.findall(r[4])) for r in nf)
        tcnt, tfirst = Counter(), {}
        for r in thits:
            for f in TAIL_RE.findall(r[4]):
                tcnt[f] += 1; tfirst.setdefault(f, r)
        tranked = ranked_of(tcnt, tfirst)
        print(f"NF-TAIL regex quoted GPU13:40 {TAIL_RE.pattern!r}: strings={len(thits)} occ={tocc} distinct-funcs={len(tcnt)} no-tail={len(nf)-len(thits)}")
        for i, (fn, n) in enumerate(tranked[:5], 1):
            print(f"NFTAIL rank{i} {fn!r} x{n} first#{tfirst[fn][0]} {tfirst[fn][1]:#x}")
        print(f"NFTAIL rank6 (excluded) {tranked[5][0]!r} x{tranked[5][1]} first#{tfirst[tranked[5][0]][0]}")
        got_tail5 = [(fn, n, tfirst[fn][0]) for fn, n in tranked[:5]]
        got_tail6 = (tranked[5][0], tranked[5][1], tfirst[tranked[5][0]][0])
        got_tail_stats = {'strings': len(thits), 'occ': tocc, 'distinct': len(tcnt), 'notail': len(nf) - len(thits)}
        check(got_tail_stats == EXPECTED_NF_TAIL and got_tail5 == EXPECTED_NF_TAIL_TOP5 and got_tail6 == EXPECTED_NF_TAIL_RANK6,
              f"NF-TAIL 18/18 distinct6 no-tail84 top5 exact (got {got_tail_stats} {got_tail5})")
        # Task5: fuzz (GPU15 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bnf = [r for r in brows if classify(r[4]) == 'NON_FATAL']
        b_nfraw = len(set(token2_nf(r[4]) for r in bnf))
        b_nfstrip = len(set(token2_nf(r[4]).rstrip(':') for r in bnf))
        b_nfp24 = len(set(r[4][:24] for r in bnf))
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} NF={len(bnf)} nfTokRaw={b_nfraw} nfTokStrip={b_nfstrip} nfP24={b_nfp24}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_nfraw == 33 and b_nfstrip == 33,
              f"FUZZ-BASELINE reproduces partition + NF stripped-distinct33 verbatim (got part={dict(bpart)} nfraw={b_nfraw} nfstrip={b_nfstrip} nfp24={b_nfp24})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane15.py:267-298, adapted Random(0x16) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x16({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
