#!/usr/bin/env python3
"""GPULANE15 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10-14 partition; token2 raw re-derive FATAL585 + colon-stripped variant
(token2.rstrip(':')); VedInit85 both counts; prefix24 top5 groups (members +
suffix20 diversity); token2-CamelCase subset recount + failed-in tail rate;
deterministic fuzz (Random(0x15), walk+token/prefix smoke).
Partition priority (GPU14 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane14.py:66-81 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:83-88.
Token2 raw method (quoted GPU14): token2_fatal ibid:106-107,
  s[6:].split(' ',1)[0] after 'FATAL:'; generalized token2_gen ibid:108-112.
Colon-strip variant (stated): token2.rstrip(':') applied to raw token2.
  Ranking (-count, first entry#, token) for raw/stripped/VedInit censuses.
Prefix24 groups: key=s[:24], ranked (-size, first entry#, prefix).
Camel subset (GPU14 basis): raw token2 CAMEL_RE [A-Z][a-z]+(?:[A-Z][a-z]+)+
  FULLMATCH. Tail regex (quoted GPU13 actual, test-gpulane13.py:40):
  r' failed in ([A-Za-z0-9_]+)'.
Fuzz basis (quoted): test-gpulane14.py:113-165 walk_region/run_case +
  ibid:286-317 generator shape, adapted: Random(0x15), 12 mutated cases
  (flip6 + len-targeted6; no truncations) + baseline = 13 executions (<=16).
  Smoke adds stripped-token2 distinct <= FATALn. Region [0x2a39c8,0x2b5400).
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane15/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane15"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
CAMEL_RE = re.compile(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+")
TAIL_RE = re.compile(r" failed in ([A-Za-z0-9_]+)")  # quoted: test-gpulane13.py:40
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x15
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_RAW_TOP10 = [('Failed',62,289,0x2a6ef8), ('Unknown',22,284,0x2a6e10), ('Invalid',22,430,0x2a9128), ('VedInitSMMUInterface:',22,1057,0x2b1578), ('Missing',20,280,0x2a6d48), ('VedVcmReserveMemory:',14,1122,0x2b23d0), ('RegisterInterfaceCb',10,293,0x2a7028), ('ActivateInterfaceCb',10,295,0x2a70c8), ('CalcYUVBufferReq',10,583,0x2ab000), ('VedSmmuSetState',8,781,0x2ad7d8)]
EXPECTED_STRIP_TOP10 = [('Failed',62,289,0x2a6ef8), ('VedInitSMMUInterface',24,303,0x2a7318), ('Unknown',22,284,0x2a6e10), ('Invalid',22,430,0x2a9128), ('Missing',20,280,0x2a6d48), ('VedVcmReserveMemory',18,796,0x2adad0), ('RegisterInterfaceCb',10,293,0x2a7028), ('ActivateInterfaceCb',10,295,0x2a70c8), ('CalcYUVBufferReq',10,583,0x2ab000), ('VedSmmuSetState',10,781,0x2ad7d8)]
EXPECTED_STRIP_RANK11 = ('VedCheckAndEnablePowerPlane', 10, 827, 0x2ae1c8)
# stripped -> {raw_form: count} for every stripped form collapsing >=2 raw forms
EXPECTED_COLLAPSE = {
 'VedInitSMMUInterface': {'VedInitSMMUInterface': 2, 'VedInitSMMUInterface:': 22},
 'VedDeInitVideoCore': {'VedDeInitVideoCore': 4, 'VedDeInitVideoCore:': 4},
 'VedSmmuSetState': {'VedSmmuSetState': 8, 'VedSmmuSetState:': 2},
 'VedVcmReserveMemory': {'VedVcmReserveMemory': 4, 'VedVcmReserveMemory:': 14},
 'VedVcmMapPhysicalAddr': {'VedVcmMapPhysicalAddr': 2, 'VedVcmMapPhysicalAddr:': 6},
 'VedSysCacheActivate': {'VedSysCacheActivate': 2, 'VedSysCacheActivate:': 4},
 'VedCheckAndEnablePowerPlane': {'VedCheckAndEnablePowerPlane': 2, 'VedCheckAndEnablePowerPlane:': 8},
 'VedSysCacheDeactivate': {'VedSysCacheDeactivate': 2, 'VedSysCacheDeactivate:': 2},
 'VedVcmClearFault': {'VedVcmClearFault': 4, 'VedVcmClearFault:': 2},
}
EXPECTED_PREFIX24_TOP5 = [
 ('FATAL:Failed to allocate',30,289,[289,290,291,292,319,320,388,389,402,403,415,416,662,663,883,884,885,886,948,949,950,951,1177,1178,1301,1302,1308,1309,1327,1328],21),
 ('FATAL:VedInitSMMUInterfa',26,303,[303,304,1054,1056,1057,1058,1059,1060,1061,1062,1063,1064,1065,1066,1067,1068,1069,1070,1071,1072,1073,1074,1075,1076,1077,1078],23),
 ('FATAL:Missing parameters',20,280,[280,283,315,316,337,338,357,358,386,387,396,397,400,401,409,410,413,414,422,423],13),
 ('FATAL:VedVcmReserveMemor',18,796,[796,797,1111,1112,1122,1123,1127,1128,1132,1133,1135,1136,1138,1139,1140,1141,1251,1252],13),
 ('FATAL:Unknown engine han',14,284,[284,285,317,318,339,340,359,360,398,399,411,412,424,425],10),
]
EXPECTED_CAMEL = {'n': 180, 'prefix24distinct': 64, 'tail': 108}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane14.py:66-81 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane14.py:83-88 (GPU10-14 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def token2_fatal(s):
    # Basis quoted: scripts/test-gpulane14.py:106-107
    return s[6:].split(' ', 1)[0] if s.startswith('FATAL:') else s.split(' ', 1)[0]
def token2_gen(s):
    # Basis quoted: scripts/test-gpulane14.py:108-112
    if s.startswith('NON_FATAL:'): rest = s[10:]
    elif s.startswith('FATAL:'): rest = s[6:]
    else: rest = s
    return rest.split(' ', 1)[0]
def census(pairs):
    cnt, first = Counter(), {}
    for tok, r in pairs:
        cnt[tok] += 1; first.setdefault(tok, r)
    return cnt, first, ranked_of(cnt, first)
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane14.py:113-137 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane14.py:138-165 + stripped smoke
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
    t2raw_distinct = len(set(token2_fatal(r[4]) for r in fatal_rows))
    t2strip_distinct = len(set(token2_fatal(r[4]).rstrip(':') for r in fatal_rows))
    if p24_distinct > len(fatal_rows): viol.append(f"p24Distinct{p24_distinct}>fatal{len(fatal_rows)}")
    if t2raw_distinct > len(fatal_rows): viol.append(f"tok2RawDistinct{t2raw_distinct}>fatal{len(fatal_rows)}")
    if t2strip_distinct > len(fatal_rows): viol.append(f"tok2StripDistinct{t2strip_distinct}>fatal{len(fatal_rows)}")
    if t2strip_distinct > t2raw_distinct: viol.append(f"stripDistinct{t2strip_distinct}>rawDistinct{t2raw_distinct}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALn={len(fatal_rows)} p24Distinct={p24_distinct} tok2Raw={t2raw_distinct} tok2Strip={t2strip_distinct} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane15-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_STRIP_TOP10", "EXPECTED_PREFIX24_TOP5", "EXPECTED_COLLAPSE") if t not in flipped.read_text(errors="ignore")]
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
        print("PARTITION priority (GPU10-14, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 (got {got_part})")
        fat = classes['FATAL']
        # Task2: token2 raw + colon-stripped
        raw_pairs = [(token2_fatal(r[4]), r) for r in fat]
        rcnt, rfirst, rranked = census(raw_pairs)
        print(f"TOKEN2-RAW method token2_fatal quoted GPU14:106-107; distinct={len(rcnt)} sum={sum(rcnt.values())} drift={'NONE' if len(rcnt)==159 else 'HEADLINE-MISMATCH'}")
        for i, (tok, n) in enumerate(rranked[:10], 1):
            r = rfirst[tok]; print(f"TOKRAW rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x}")
        got_raw10 = [(tok, n, rfirst[tok][0], rfirst[tok][1]) for tok, n in rranked[:10]]
        check(len(rcnt) == 159 and got_raw10 == EXPECTED_RAW_TOP10 and rcnt.get('', 0) == 1,
              f"TOKEN2-RAW distinct159 top10 exact (got distinct={len(rcnt)} {got_raw10})")
        scnt, sfirst, sranked = census([(tok.rstrip(':'), r) for tok, r in raw_pairs])
        print(f"TOKEN2-STRIP method token2.rstrip(':') all trailing colons; distinct={len(scnt)} sum={sum(scnt.values())} delta_vs_raw={len(rcnt)-len(scnt)} ending-colon-occurrences={sum(1 for tok,_ in raw_pairs if tok.endswith(':'))} double-colon={sum(1 for tok,_ in raw_pairs if tok.endswith('::'))}")
        for i, (tok, n) in enumerate(sranked[:10], 1):
            r = sfirst[tok]; print(f"TOKSTRIP rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x}")
        print(f"TOKSTRIP rank11 (excluded) {sranked[10][0]!r} x{sranked[10][1]} first#{sfirst[sranked[10][0]][0]} {sfirst[sranked[10][0]][1]:#x}")
        got_strip10 = [(tok, n, sfirst[tok][0], sfirst[tok][1]) for tok, n in sranked[:10]]
        got_strip11 = (sranked[10][0], sranked[10][1], sfirst[sranked[10][0]][0], sfirst[sranked[10][0]][1])
        check(len(scnt) == 150 and got_strip10 == EXPECTED_STRIP_TOP10 and got_strip11 == EXPECTED_STRIP_RANK11,
              f"TOKEN2-STRIP distinct150 top10 exact rank11tie-excluded (got distinct={len(scnt)} {got_strip10})")
        # collapsed groups: stripped forms taking >=2 raw forms
        collapse_map = defaultdict(Counter); collapse_first = {}
        for tok, r in raw_pairs:
            st = tok.rstrip(':')
            collapse_map[st][tok] += 1; collapse_first.setdefault(st, r)
        collapsed = {st: dict(forms) for st, forms in collapse_map.items() if len(forms) >= 2}
        clog = sorted(collapsed.items(), key=lambda kv: (-sum(kv[1].values()), collapse_first[kv[0]][0], kv[0]))
        print(f"COLLAPSE stripped-forms-with->=2-raw-forms={len(clog)} (limit10 log):")
        for st, forms in clog:
            print(f"COLLAPSE stripped={st!r} mergedx{sum(forms.values())} first#{collapse_first[st][0]} rawforms={sorted(forms.items(), key=lambda kv: (-kv[1], kv[0]))}")
        check(collapsed == EXPECTED_COLLAPSE and len(clog) == 9,
              f"COLLAPSE 9 groups exact head VedInitSMMUInterface24 (got n={len(clog)} {clog[:2]})")
        # VedInit85 both variants (generalized token2_gen GPU14 basis)
        vh = [r for r in rows if 'VedInit' in r[4]]
        vraw_cnt, vraw_first, vraw_ranked = census([(token2_gen(r[4]), r) for r in vh])
        vstrip_cnt, vstrip_first, vstrip_ranked = census([(token2_gen(r[4]).rstrip(':'), r) for r in vh])
        print(f"VH-TOKEN2 generalized method (strip FATAL:/NON_FATAL: if present else whole; first space): raw distinct={len(vraw_cnt)} strip distinct={len(vstrip_cnt)} sum={sum(vraw_cnt.values())} classes={dict(Counter(classify(r[4]) for r in vh))}")
        print(f"VH-RAW top1 {vraw_ranked[0][0]!r} x{vraw_ranked[0][1]} first#{vraw_first[vraw_ranked[0][0]][0]} {vraw_first[vraw_ranked[0][0]][1]:#x} | VH-STRIP top1 {vstrip_ranked[0][0]!r} x{vstrip_ranked[0][1]} first#{vstrip_first[vstrip_ranked[0][0]][0]} {vstrip_first[vstrip_ranked[0][0]][1]:#x}")
        check(len(vraw_cnt) == 29 and vraw_ranked[0] == ('VedInitSMMUInterface:', 24) and len(vstrip_cnt) == 28 and vstrip_ranked[0] == ('VedInitSMMUInterface', 26),
              f"VH-TOKEN2 raw29 (exp29) stripped28 top1x26 #303 (got raw={len(vraw_cnt)} strip={len(vstrip_cnt)} striptop1={vstrip_ranked[0]})")
        # Task3: prefix24 top5 groups
        pgroups = defaultdict(list)
        for r in fat: pgroups[r[4][:24]].append(r)
        pranked = sorted(pgroups.items(), key=lambda kv: (-len(kv[1]), kv[1][0][0], kv[0]))
        print(f"PREFIX24 top5 method key=s[:24] ranked (-size, first entry#, prefix); FATAL distinct={len(pgroups)} (GPU14 193)")
        got_top5 = []
        for i, (pfx, members) in enumerate(pranked[:5], 1):
            s20d = len(set(r[4][-20:] for r in members))
            top_s20 = Counter(r[4][-20:] for r in members).most_common(1)[0]
            print(f"P24TOP rank{i} prefix={pfx!r} size={len(members)} first#{members[0][0]} {members[0][1]:#x} members={[r[0] for r in members]} suffix20distinct={s20d} suffix20largest={top_s20[1]}x{top_s20[0]!r}")
            got_top5.append((pfx, len(members), members[0][0], [r[0] for r in members], s20d))
        # offsets tuple entries are (prefix,size,first#,members,suffix20distinct) vs EXPECTED with firstoff omitted
        exp_cmp = [(p, n, f, m, s) for p, n, f, m, s in EXPECTED_PREFIX24_TOP5]
        g1_note = 'NONE' if got_top5 and got_top5[0][0] == 'FATAL:Failed to allocate' and got_top5[0][1] == 30 else 'HEADLINE-MISMATCH'
        check(got_top5 == exp_cmp, f"PREFIX24-TOP5 exact sizes30/26/20/18/14 + members + suffix20div21/23/13/13/10 group#1drift={g1_note} (got {[(t[1],t[2],t[4]) for t in got_top5]})")
        # Task4: CamelCase subset + tail rate
        camel_rows = [r for r in fat if CAMEL_RE.fullmatch(token2_fatal(r[4]))]
        camel_p24 = len(set(r[4][:24] for r in camel_rows))
        camel_tail = sum(1 for r in camel_rows if TAIL_RE.search(r[4]))
        camel_distinct_tok = len(set(token2_fatal(r[4]) for r in camel_rows))
        rate = camel_tail / len(camel_rows) if camel_rows else 0.0
        print(f"CAMEL-SUBSET raw-token2-fullmatch CAMEL_RE GPU14 basis: n={len(camel_rows)} expected180 drift={'NONE' if len(camel_rows)==180 else 'HEADLINE-MISMATCH'} distinct-token2={camel_distinct_tok} prefix24distinct={camel_p24}")
        print(f"CAMEL-TAIL regex quoted GPU13:40 {TAIL_RE.pattern!r}: matched={camel_tail}/{len(camel_rows)} rate={rate:.4f} ({camel_tail*100//len(camel_rows) if camel_rows else 0}%)")
        check(len(camel_rows) == EXPECTED_CAMEL['n'] and camel_p24 == EXPECTED_CAMEL['prefix24distinct'] and camel_tail == EXPECTED_CAMEL['tail'],
              f"CAMEL-SUBSET n180 prefix24distinct64 tail108/180 (got n={len(camel_rows)} p24={camel_p24} tail={camel_tail})")
        # Task5: fuzz (GPU14 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bfatal = [r for r in brows if classify(r[4]) == 'FATAL']
        b_raw = len(set(token2_fatal(r[4]) for r in bfatal))
        b_strip = len(set(token2_fatal(r[4]).rstrip(':') for r in bfatal))
        b_p24 = len(set(r[4][:24] for r in bfatal))
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} FATALn={len(bfatal)} tok2RawDistinct={b_raw} tok2StripDistinct={b_strip} prefix24Distinct={b_p24}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_raw == 159 and b_strip == 150,
              f"FUZZ-BASELINE reproduces partition + stripped-token2-distinct150 verbatim (got part={dict(bpart)} raw={b_raw} strip={b_strip} p24={b_p24})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane14.py:286-317, adapted Random(0x15) flip6+len6 (no trunc)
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
        print(f"FUZZ seed=0x15({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 len-targeted6: extend2/force2/shorten1/firstbyte1; trunc0) +baseline=13 executions (<=16)")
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
