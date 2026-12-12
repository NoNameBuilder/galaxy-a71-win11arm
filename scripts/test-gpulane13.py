#!/usr/bin/env python3
"""GPULANE13 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10/11/12 partition; FATAL/NON_FATAL template grouping (digit/hex normalization);
` failed in <Func>` tail census + GPU8 first-word census of the no-tail remainder;
VedInit85 template view + 8 word-forms per-form template groups; deterministic
fuzz section (Random(0x13), walk+template/tail smoke).
Partition priority (GPU12 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane12.py:69-85 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:86-91.
Template normalization ORDER (stated): 1 hex-ish 0x[0-9a-fA-F]+ -> '0x#' FIRST;
  2 digit-runs [0-9]+ -> '#' SECOND; 3 whitespace collapse ' '.join(s.split()).
  Actual format suffixes are 0x%.8x (not 0x<hexdigits>), so hex_hits=0 is asserted
  as a diagnostic and the digit step yields '#x%.#x'.
  Template ranking: (-count, first entry#, template); templates quoted [:120].
Tail regex (actual): r' failed in ([A-Za-z0-9_]+)' (leading space, findall occ).
Without set: substring ' failed in ' absent (baseline asserted == regex-no-match).
First-word (GPU8 basis quoted): scripts/test-gpulane8.py:64-66 + method :105 --
  rest=s[5:].lstrip(': '), token=rest.split(' ',1)[0] ('' if rest empty).
VedInit forms basis (quoted): scripts/test-gpulane12.py:206-214 maximal word
  tokens [A-Za-z0-9_]+ containing 'VedInit'; per-form entry set here = rows where
  token==form (token-eq). Substring-containing counts printed as diagnostic
  (differs only for VedInitSMMUInterface: substring28 incl. V2 vs token26).
Fuzz basis (quoted): scripts/test-gpulane12.py:97-142 walk_region/run_case +
  ibid:280-310 generator shape, adapted: Random(0x13), 16 mutated cases
  (flip8 + len-targeted8, 2/subtype; no truncations per task wording) + baseline
  = 17 executions (<=20). Region [0x2a39c8,0x2b5400), scratch tmp/phase-gpulane13/.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane13/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane13"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
HEX_RE = re.compile(r"0x[0-9a-fA-F]+")
DIG_RE = re.compile(r"[0-9]+")
TAIL_RE = re.compile(r" failed in ([A-Za-z0-9_]+)")
WORD_RE = re.compile(r"[A-Za-z0-9_]+")
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x13
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_FATAL_STATS = {'n': 585, 'distinct': 583, 'singleton': 581, 'groups2': 2, 'groups3': 0}
EXPECTED_NON_STATS = {'n': 102, 'distinct': 98, 'singleton': 96, 'groups2': 0, 'groups3': 2}
# (count, first entry#, first offset, template[:120]); ranked (-count, first entry#, template)
EXPECTED_FATAL_TOP12 = [(2,934,0x2af830,'FATAL:VedCheckAndEnablePowerPlane: Core# HW power plane Control not enabled'), (2,935,0x2af880,'FATAL:VedCheckAndEnablePowerPlane: Core# HW power plane Control not enabled #x%.#x #x%.#x'), (1,280,0x2a6d48,'FATAL:Missing parameters to VedStartEngine'), (1,283,0x2a6dd0,'FATAL:Missing parameters to VedStartEngine #x%.#x #x%.#x'), (1,284,0x2a6e10,'FATAL:Unknown engine handle in VedStartEngine'), (1,285,0x2a6e40,'FATAL:Unknown engine handle in VedStartEngine #x%.#x #x%.#x'), (1,287,0x2a6e98,'FATAL:vedInitPlatformConfigs failed'), (1,288,0x2a6ec0,'FATAL:vedInitPlatformConfigs failed #x%.#x #x%.#x'), (1,289,0x2a6ef8,'FATAL:Failed to allocate pSessionPropScratchBuf in VedStartEngine'), (1,290,0x2a6f40,'FATAL:Failed to allocate pSessionPropScratchBuf in VedStartEngine #x%.#x #x%.#x'), (1,291,0x2a6f98,'FATAL:Failed to allocate pSysPropScratchBuf in VedStartEngine'), (1,292,0x2a6fd8,'FATAL:Failed to allocate pSysPropScratchBuf in VedStartEngine #x%.#x #x%.#x')]
EXPECTED_FATAL_DUP_MEMBERS = [(934, [934, 938]), (935, [935, 939])]
EXPECTED_NON_TOP5 = [(3,451,0x2a9488,'NON_FATAL:MmMapIoSpace for QTimer # fail'), (3,452,0x2a94b8,'NON_FATAL:MmMapIoSpace for QTimer # fail #x%.#x #x%.#x'), (1,322,0x2a7788,'NON_FATAL:Missing parameters to VedSupportedEscapes'), (1,323,0x2a77c0,'NON_FATAL:Missing parameters to VedSupportedEscapes #x%.#x #x%.#x'), (1,324,0x2a7808,'NON_FATAL:Missing parameters to VedQueryActiveFence')]
EXPECTED_NON_DUP_MEMBERS = [(451, [451, 458, 462]), (452, [452, 459, 463])]
EXPECTED_TAIL_STATS = (160, 160, 30, 0)  # strings, occ, distinct, multi-match strings
EXPECTED_TAIL_TOP12 = [('VedInitVideoCore',32,776,0x2ad6e0), ('VedDeInitVideoCore',24,835,0x2ae340), ('VedStartEngine',10,301,0x2a72a8), ('VedHandleHfiCoverage',8,658,0x2abe68), ('VedHfiSysInit',8,738,0x2acef8), ('VedHfiReset',6,755,0x2ad2d8), ('VedVcmCreate',6,817,0x2adf68), ('VedDeInitHibernation',6,875,0x2aed20), ('VedStopEngine',6,1100,0x2b1f70), ('VedVcmAlloc',6,1111,0x2b2168), ('VedHandlePowerChange',4,351,0x2a7e68), ('set',4,579,0x2aaea0)]
EXPECTED_TAIL_RANK13 = ('VedCreateContext', 4, 806, 0x2adcd0)
EXPECTED_WITHOUT_STATS = (425, 425, 99)  # substring-absent, regex-no-match, distinct GPU8 first-words
EXPECTED_WITHOUT_FW8 = [('Failed',62,289,0x2a6ef8,'FATAL:Failed to allocate pSessionPropScratchBuf in VedStartEngine'), ('Unknown',22,284,0x2a6e10,'FATAL:Unknown engine handle in VedStartEngine'), ('Invalid',22,430,0x2a9128,'FATAL:Invalid register offset in VED_HWIO_OUT'), ('VedInitSMMUInterface:',22,1057,0x2b1578,'FATAL:VedInitSMMUInterface: SMMU guid ptrs not set '), ('Missing',20,280,0x2a6d48,'FATAL:Missing parameters to VedStartEngine'), ('VedVcmReserveMemory:',14,1122,0x2b23d0,'FATAL:VedVcmReserveMemory: Failed to allocate handle in VedReserveMemRegionEx'), ('RegisterInterfaceCb',10,293,0x2a7028,'FATAL:RegisterInterfaceCb failed for hPilInterface in VedStartEngine'), ('ActivateInterfaceCb',10,295,0x2a70c8,'FATAL:ActivateInterfaceCb failed for hPilInterface in VedStartEngine')]
EXPECTED_WITHOUT_FW9 = ('CalcYUVBufferReq', 10, 583, 0x2ab000)
EXPECTED_VI_TMPL_STATS = {'n': 85, 'distinct': 85, 'singleton': 85, 'groups2': 0, 'groups3': 0}
# (form, word-occ, token-eq entries, distinct templates, largest group, singleton templates)
EXPECTED_VI_FORMS_TOKEN = [('VedInitVideoCore',42,42,42,1,42), ('VedInitSMMUInterface',26,26,26,1,26), ('VedInitRPE',5,5,5,1,5), ('VedInitPerfControls',4,4,4,1,4), ('VedInitSCM',2,2,2,1,2), ('VedInitHibernation',2,2,2,1,2), ('VedInitBatchProperty',2,2,2,1,2), ('VedInitSMMUInterfaceV2',2,2,2,1,2)]
EXPECTED_VI_FORMS_SUBSTR_COUNTS = {'VedInitVideoCore': 42, 'VedInitSMMUInterface': 28, 'VedInitRPE': 5, 'VedInitPerfControls': 4, 'VedInitSCM': 2, 'VedInitHibernation': 2, 'VedInitBatchProperty': 2, 'VedInitSMMUInterfaceV2': 2}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane12.py:69-85 (slot-start stride from 0x2a3ed8 #59)
    rows, off, num = [], 0x2a3ed8, 59
    while True:
        if off >= len(data) or data[off] == 0 or not (32 <= data[off] < 127): break
        if off+1 < len(data) and data[off+1] == 0 and 32 <= data[off] < 127:
            ch, i = [], off
            while i+1 < len(data) and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            txt, enc, slot = ''.join(ch), 'U', align8(2*len(ch)+2)
        else:
            i = data.find(b'\x00', off)
            if i < 0: break
            txt, enc, slot = data[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, off)
def classify(s):
    # Basis quoted: scripts/test-gpulane12.py:86-91 (GPU10/11/12 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def first_word_gpu8(s):
    # Basis quoted: scripts/test-gpulane8.py:64-66 (method :105)
    rest = s[5:].lstrip(': ')
    return rest.split(' ', 1)[0] if rest else ''
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def template_of(s):
    # Order stated: hex FIRST, then digit-runs, then whitespace collapse.
    return ' '.join(DIG_RE.sub('#', HEX_RE.sub('0x#', s)).split())
def template_census(subset):
    cnt, first, members = Counter(), {}, {}
    for r in subset:
        t = template_of(r[4]); cnt[t] += 1; first.setdefault(t, r); members.setdefault(t, []).append(r[0])
    sizes = Counter(cnt.values())
    ranked = sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
    return cnt, first, members, sizes, ranked
def template_stats(subset):
    cnt, first, members, sizes, ranked = template_census(subset)
    return {'n': len(subset), 'distinct': len(cnt), 'singleton': sizes.get(1, 0), 'groups2': sizes.get(2, 0), 'groups3': sizes.get(3, 0)}
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane12.py:97-121 (region-buffer adaptation)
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
            i = buf.find(b'\x00', off)
            if i < 0:
                reason = 'no-nul-eof'; break
            txt, enc, slot = buf[off:i].decode('latin1'), 'A', align8(i-off+1)
        rows.append((num, REGION_BASE+off, enc, len(txt), txt))
        off += slot; num += 1
    return rows, (num, REGION_BASE+off, reason), iters
def run_case(idx, kind, detail, buf):
    # Invariants basis quoted: scripts/test-gpulane12.py:122-142 + template/tail smoke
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
    tmpl_distinct = len(set(template_of(r[4]) for r in fatal_rows))
    tail_occ = sum(len(TAIL_RE.findall(r[4])) for r in fatal_rows)
    tail_str = sum(1 for r in fatal_rows if TAIL_RE.search(r[4]))
    without_sub = sum(1 for r in fatal_rows if ' failed in ' not in r[4])
    without_re = sum(1 for r in fatal_rows if not TAIL_RE.search(r[4]))
    if tmpl_distinct > len(fatal_rows): viol.append(f"tmplDistinct{tmpl_distinct}>fatal{len(fatal_rows)}")
    if tail_occ < tail_str: viol.append(f"tailOcc{tail_occ}<tailStrings{tail_str}")
    if without_re < without_sub: viol.append(f"withoutRegex{without_re}<withoutSubstr{without_sub}")
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s FATALn={len(fatal_rows)} tmplDistinct={tmpl_distinct} tailStr={tail_str} tailOcc={tail_occ} withoutSub={without_sub} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane13-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_FATAL_TOP12", "EXPECTED_TAIL_TOP12", "EXPECTED_VI_FORMS_TOKEN") if t not in flipped.read_text(errors="ignore")]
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
        print("PARTITION priority (GPU10/11/12, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} drift={'NONE' if got_part == EXPECTED_PARTITION else 'HEADLINE-MISMATCH'}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 (got {got_part})")
        fat, non = classes['FATAL'], classes['NON_FATAL']
        hex_hits_all = sum(1 for r in rows if HEX_RE.search(r[4]))
        hex_hits_fat = sum(1 for r in fat if HEX_RE.search(r[4]))
        print(f"TMPL-NOTE order hex-FIRST then digits then collapse; hex-hits all1275 x{hex_hits_all} FATAL585 x{hex_hits_fat} (0x%.8x suffixes are not 0x<hexdigits>; digit step -> #x%.#x)")
        # Task2: template grouping FATAL585
        fcnt, ffirst, fmembers, fsizes, franked = template_census(fat)
        fstats = template_stats(fat)
        print(f"FATAL-TMPL n={fstats['n']} distinct={fstats['distinct']} singleton={fstats['singleton']} groupsx2={fstats['groups2']} groupsx3={fstats['groups3']} sizedist={dict(sorted(fsizes.items()))}")
        print("FATAL-TMPL top12 ranked (-count, first entry#, template), template[:120]:")
        for i, (t, n) in enumerate(franked[:12], 1):
            r = ffirst[t]; print(f"FTMPL rank{i} x{n} first#{r[0]} {r[1]:#x} members={fmembers[t]} tmpl={t[:120]!r}")
        print(f"FATAL-TMPL rank13 (excluded) x{franked[12][1]} first#{ffirst[franked[12][0]][0]} {franked[12][0][:120]!r}")
        got_ftop12 = [(n, ffirst[t][0], ffirst[t][1], t[:120]) for t, n in franked[:12]]
        got_fdup = [(ffirst[t][0], fmembers[t]) for t, n in franked if n > 1]
        check(fstats == EXPECTED_FATAL_STATS and got_ftop12 == EXPECTED_FATAL_TOP12 and got_fdup == EXPECTED_FATAL_DUP_MEMBERS,
              f"FATAL templates distinct583 singleton581 groupsx2=2 top12 exact dup-members Core0/1 (got stats={fstats} top1={got_ftop12[:2]})")
        check(hex_hits_all == 0 and hex_hits_fat == 0, f"TMPL hex-step vacuous on actual data hexhits0 (got all={hex_hits_all} fatal={hex_hits_fat})")
        # Task2: NON_FATAL102 same normalization
        ncnt, nfirst, nmembers, nsizes, nranked = template_census(non)
        nstats = template_stats(non)
        print(f"NONFATAL-TMPL n={nstats['n']} distinct={nstats['distinct']} singleton={nstats['singleton']} groupsx2={nstats['groups2']} groupsx3={nstats['groups3']} sizedist={dict(sorted(nsizes.items()))}")
        print("NONFATAL-TMPL top5 ranked (-count, first entry#, template), template[:120]:")
        for i, (t, n) in enumerate(nranked[:5], 1):
            r = nfirst[t]; print(f"NTMPL rank{i} x{n} first#{r[0]} {r[1]:#x} members={nmembers[t]} tmpl={t[:120]!r}")
        print(f"NONFATAL-TMPL rank6 (excluded) x{nranked[5][1]} first#{nfirst[nranked[5][0]][0]} {nranked[5][0][:120]!r}")
        got_ntop5 = [(n, nfirst[t][0], nfirst[t][1], t[:120]) for t, n in nranked[:5]]
        got_ndup = [(nfirst[t][0], nmembers[t]) for t, n in nranked if n > 1]
        check(nstats == EXPECTED_NON_STATS and got_ntop5 == EXPECTED_NON_TOP5 and got_ndup == EXPECTED_NON_DUP_MEMBERS,
              f"NONFATAL templates distinct98 singleton96 groupsx2=0 groupsx3=2 top5 exact (got stats={nstats} top={got_ntop5})")
        # Task3: failed-in tail census on FATAL585
        print(f"TAIL regex actual {TAIL_RE.pattern!r} (findall occurrences over FATAL585)")
        thits = [r for r in fat if TAIL_RE.search(r[4])]
        tocc = sum(len(TAIL_RE.findall(r[4])) for r in fat)
        tcnt, tfirst, tmulti = Counter(), {}, []
        for r in fat:
            ms = TAIL_RE.findall(r[4])
            if len(ms) > 1: tmulti.append(r[0])
            for tok in ms:
                tcnt[tok] += 1; tfirst.setdefault(tok, r)
        tranked = ranked_of(tcnt, tfirst)
        print(f"TAIL FATAL585 strings={len(thits)} occ={tocc} distinct={len(tcnt)} multi={[r[0] for r in fat if len(TAIL_RE.findall(r[4]))>1]}")
        for i, (tok, n) in enumerate(tranked[:12], 1):
            r = tfirst[tok]; print(f"TAIL rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x}")
        print(f"TAIL rank13 (excluded) {tranked[12][0]!r} x{tranked[12][1]} first#{tfirst[tranked[12][0]][0]} {tfirst[tranked[12][0]][1]:#x}; distinct x{len(tcnt)}")
        got_tail12 = [(tok, n, tfirst[tok][0], tfirst[tok][1]) for tok, n in tranked[:12]]
        got_tail13 = (tranked[12][0], tranked[12][1], tfirst[tranked[12][0]][0], tfirst[tranked[12][0]][1])
        check((len(thits), tocc, len(tcnt), len(tmulti)) == EXPECTED_TAIL_STATS and got_tail12 == EXPECTED_TAIL_TOP12 and got_tail13 == EXPECTED_TAIL_RANK13,
              f"TAIL strings160 occ160 distinct30 multi0 top12 exact rank13 VedCreateContext tie-excluded (got {got_tail12})")
        without_sub = [r for r in fat if ' failed in ' not in r[4]]
        without_re = [r for r in fat if not TAIL_RE.search(r[4])]
        wfc, wffirst = Counter(), {}
        for r in without_sub:
            tok = first_word_gpu8(r[4]); wfc[tok] += 1; wffirst.setdefault(tok, r)
        wranked = ranked_of(wfc, wffirst)
        print(f"WITHOUT failed-in substring-absent x{len(without_sub)} regex-no-match x{len(without_re)} (equal asserted); GPU8 first-word distinct x{len(wfc)}")
        print("WITHOUT-FW method (GPU8 quoted): rest=s[5:].lstrip(': '); token=rest.split(' ',1)[0]; ranked (-count, first entry#). Top8:")
        for i, (tok, n) in enumerate(wranked[:8], 1):
            r = wffirst[tok]; print(f"WOFW rank{i} {tok!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:100]!r}")
        print(f"WOFW rank9 (excluded) {wranked[8][0]!r} x{wranked[8][1]} first#{wffirst[wranked[8][0]][0]} {wffirst[wranked[8][0]][1]:#x} {wffirst[wranked[8][0]][4][:100]!r}")
        got_wof8 = [(tok, n, wffirst[tok][0], wffirst[tok][1], wffirst[tok][4][:100]) for tok, n in wranked[:8]]
        got_wof9 = (wranked[8][0], wranked[8][1], wffirst[wranked[8][0]][0], wffirst[wranked[8][0]][1])
        check((len(without_sub), len(without_re), len(wfc)) == EXPECTED_WITHOUT_STATS and got_wof8 == EXPECTED_WITHOUT_FW8 and got_wof9 == EXPECTED_WITHOUT_FW9,
              f"WITHOUT 425/425 FWdistinct99 top8 exact rank9 CalcYUVBufferReq excluded (got {got_wof8[:4]})")
        # Task4: VedInit85 template view + per word-form groups
        vh = [r for r in rows if 'VedInit' in r[4]]
        vcnt, vfirst, vmembers, vsizes, vranked = template_census(vh)
        vstats = template_stats(vh)
        print(f"VEDINIT85-TMPL n={vstats['n']} distinct={vstats['distinct']} singleton={vstats['singleton']} groupsx2={vstats['groups2']} classes={dict(Counter(classify(r[4]) for r in vh))} (expect-low actual: normalization does NOT collapse suffix variants)")
        print(f"VEDINIT85-TMPL head x1 first#{vfirst[vranked[0][0]][0]} {vranked[0][0][:120]!r}; tail-x1 last#{vfirst[vranked[-1][0]][0]} {vranked[-1][0][:120]!r}")
        check(vstats == EXPECTED_VI_TMPL_STATS, f"VEDINIT85 templates distinct85 all-singleton (got {vstats})")
        wcnt, wfirst = Counter(), {}
        for r in vh:
            for tok in WORD_RE.findall(r[4]):
                if 'VedInit' in tok:
                    wcnt[tok] += 1; wfirst.setdefault(tok, r)
        wranked = ranked_of(wcnt, wfirst)
        per_entry_counts = [sum(1 for tok in WORD_RE.findall(r[4]) if 'VedInit' in tok) for r in vh]
        print(f"VEDINIT-FORMS re-derived (GPU12 basis) distinct x{len(wcnt)} occ-sum x{sum(wcnt.values())}; per-form token-eq template groups (+ substring diagnostic):")
        got_vi_forms = []
        got_sub_counts = {}
        for form, wocc in wranked:
            tok_entries = [r for r in rows if form in WORD_RE.findall(r[4])]
            occ_check = sum(WORD_RE.findall(r[4]).count(form) for r in tok_entries)
            cnt_t, first_t, members_t, sizes_t, ranked_t = template_census(tok_entries)
            largest_t = ranked_t[0][1] if ranked_t else 0
            got_vi_forms.append((form, wocc, len(tok_entries), len(cnt_t), largest_t, sizes_t.get(1, 0)))
            sub_entries = [r for r in rows if form in r[4]]
            got_sub_counts[form] = len(sub_entries)
            cnt_s, first_s, members_s, sizes_s, ranked_s = template_census(sub_entries)
            largest_s = ranked_s[0][1] if ranked_s else 0
            print(f"VIFORM {form!r} wordoccx{wocc} (occ-check x{occ_check}) token-entriesx{len(tok_entries)} distinctTx{len(cnt_t)} largestx{largest_t} singletonx{sizes_t.get(1,0)} first#{wfirst[form][0]} | substring-entriesx{len(sub_entries)} distinctTx{len(cnt_s)} largestx{largest_s}")
        check(got_vi_forms == EXPECTED_VI_FORMS_TOKEN and got_sub_counts == EXPECTED_VI_FORMS_SUBSTR_COUNTS and all(c == 1 for c in per_entry_counts) and sum(wcnt.values()) == 85,
              f"VEDINIT per-form token-eq exact (Interface26) + substring diagnostic (Interface28) all-largest1 (got {got_vi_forms})")
        # Task5: fuzz (GPU12 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        bfatal = [r for r in brows if classify(r[4]) == 'FATAL']
        bnon = [r for r in brows if classify(r[4]) == 'NON_FATAL']
        b_fatal_distinct = len(set(template_of(r[4]) for r in bfatal))
        b_non_distinct = len(set(template_of(r[4]) for r in bnon))
        b_tail_str = sum(1 for r in bfatal if TAIL_RE.search(r[4]))
        b_tail_occ = sum(len(TAIL_RE.findall(r[4])) for r in bfatal)
        b_without = sum(1 for r in bfatal if ' failed in ' not in r[4])
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} FATALtmplDistinct={b_fatal_distinct} NONtmplDistinct={b_non_distinct} tailStr={b_tail_str} tailOcc={b_tail_occ} without={b_without}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and b_fatal_distinct == 583 and b_non_distinct == 98 and (b_tail_str, b_tail_occ, b_without) == (160, 160, 425),
              f"FUZZ-BASELINE reproduces partition + FATAL distinct583 verbatim (got part={dict(bpart)} fdistinct={b_fatal_distinct} ndistinct={b_non_distinct} tail={b_tail_str}/{b_tail_occ}/{b_without})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane12.py:280-310, adapted Random(0x13) flip8+len8 (no trunc)
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(8):
            buf = bytearray(region); pos = rng.randrange(REL_START, len(region)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"abs@{REGION_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        a_rows = [r for r in brows if r[2] == 'A']
        subtypes = ('len-extend-nul', 'len-force-utf16', 'len-shorten-nul', 'len-firstbyte-break')
        for k in range(8):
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
        print(f"FUZZ seed=0x13({FUZZ_SEED}) mutated-cases={len(cases)} (flip8 len-targeted8: extend2/force2/shorten2/firstbyte2; trunc0) +baseline=17 executions (<=20)")
        results = [bres]
        for i, (kind, detail, buf) in enumerate(cases, 1):
            p = SCRATCH / f"fz{i:02d}-{kind}.bin"; p.write_bytes(buf)
            results.append(run_case(i, kind, detail, p.read_bytes()))
        mut = results[1:]
        bykind = Counter(r['kind'] for r in mut)
        tot_viol = sum(r['viol'] for r in results); tot_exc = sum(r['exc'] for r in results); maxdt = max(r['dt'] for r in results)
        fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN cases={len(results)} mutated={len(mut)} kinds={dict(sorted(bykind.items()))} entries-range=[{min(r['entries'] for r in mut)},{max(r['entries'] for r in mut)}] violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(cases) == 16 and len(results) == 17, f"FUZZ counts mutated16 total17<=20 (got mutated={len(cases)} total={len(results)})")
        check(tot_viol == 0 and tot_exc == 0, f"FUZZ violations0 exceptions0 hangs0 (got viol={tot_viol} exc={tot_exc})")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
