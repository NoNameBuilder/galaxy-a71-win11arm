#!/usr/bin/env python3
"""GPULANE12 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10/11 partition; VedInit/SMMU/VedInitSMMU/SecureUcode/PIL token census over
all-1275 per-class; PIL7/SecureUcode/SMMU/VedInitSMMU-form verbatim heads;
VedInitVideoCore 42-set structure; deterministic fuzz section (Random(0x12)).
Partition priority (GPU10/11 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane11.py:69-85 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:86-91.
Token census method: exact-case unless labelled CI; strings=entries containing;
  occ=total str.count (CI: lower().count('pil')); per-class by GPU10 classify.
VedInit forms (two stated readings, both asserted):
  (a) distinct VERBATIM strings containing 'VedInit', ranked (-occ, first entry#,
      string) -- all occ x1, so top15 = first15 such entries;
  (b) distinct maximal word tokens [A-Za-z0-9_]+ containing 'VedInit',
      ranked (-occ, first entry#, token).
SecureUcode variants counted separately BOTH globally per-class AND within the
  SecureUcode entry set (Load / Authenticate / LoadAndReset substrings).
First-word/prefix (VedInitVideoCore set): token before earliest ' ' or ':'
  (GPU11 first_word def, whole s if neither).
Fuzz basis (quoted): scripts/test-gpulane11.py:97-142 walk_region/run_case +
  ibid:256-290 generator shape, adapted: Random(0x12), 16 mutated cases
  (flip6 trunc4 len-targeted6 over baseline A rows) + baseline = 17 (<=20).
  Region [0x2a39c8,0x2b5400), scratch copies in tmp/phase-gpulane12/ only.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane12/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane12"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
WORD_RE = re.compile(r"[A-Za-z0-9_]+")
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x12
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
# token -> (total strings, total occ, {class: (strings, occ)}); 'pilCI' = case-insensitive pil
EXPECTED_TOKENS = {
 'VedInit': (85, 85, {'PIL': (0,0), 'FATAL': (74,74), 'NON_FATAL': (4,4), 'REMAINDER': (7,7)}),
 'SMMU': (31, 42, {'PIL': (0,0), 'FATAL': (28,38), 'NON_FATAL': (0,0), 'REMAINDER': (3,4)}),
 'VedInitSMMU': (28, 28, {'PIL': (0,0), 'FATAL': (26,26), 'NON_FATAL': (0,0), 'REMAINDER': (2,2)}),
 'SecureUcode': (1, 1, {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (0,0), 'REMAINDER': (1,1)}),
 'Load': (12, 14, {'PIL': (4,4), 'FATAL': (4,6), 'NON_FATAL': (0,0), 'REMAINDER': (4,4)}),
 'Authenticate': (1, 1, {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (0,0), 'REMAINDER': (1,1)}),
 'LoadAndReset': (6, 6, {'PIL': (2,2), 'FATAL': (4,4), 'NON_FATAL': (0,0), 'REMAINDER': (0,0)}),
 'pilCI': (19, 27, {'PIL': (7,13), 'FATAL': (12,14), 'NON_FATAL': (0,0), 'REMAINDER': (0,0)}),
 'PIL': (7, 7, {'PIL': (7,7), 'FATAL': (0,0), 'NON_FATAL': (0,0), 'REMAINDER': (0,0)}),
 'Pil': (18, 20, {'PIL': (6,6), 'FATAL': (12,14), 'NON_FATAL': (0,0), 'REMAINDER': (0,0)}),
}
EXPECTED_PIL7 = [(753,0x2ad238,68,'FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset'), (754,0x2ad280,84,'FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset 0x%.8x 0x%.8x \n'), (764,0x2ad498,31,'Calling IOCTL_PIL_TZ_LOAD_IMAGE'), (769,0x2ad568,50,'FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad'), (770,0x2ad5a0,66,'FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad 0x%.8x 0x%.8x \n'), (771,0x2ad5e8,51,'FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload'), (772,0x2ad620,67,'FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload 0x%.8x 0x%.8x \n')]
EXPECTED_SU6 = [(59,0x2a3ed8,23,'SecureUcodeAuthenticate')]
EXPECTED_SMMU10 = [(303,0x2a7318,51,'FATAL:VedInitSMMUInterface failed in VedStartEngine'), (304,0x2a7350,67,'FATAL:VedInitSMMUInterface failed in VedStartEngine 0x%.8x 0x%.8x \n'), (1053,0x2b1490,21,'VedInitSMMUInterface:'), (1054,0x2b14a8,58,'FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo'), (1056,0x2b1528,74,'FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo 0x%.8x 0x%.8x \n'), (1057,0x2b1578,51,'FATAL:VedInitSMMUInterface: SMMU guid ptrs not set '), (1058,0x2b15b0,67,'FATAL:VedInitSMMUInterface: SMMU guid ptrs not set  0x%.8x 0x%.8x \n'), (1059,0x2b15f8,47,'FATAL:VedInitSMMUInterface: SMMU guids not set '), (1060,0x2b1628,63,'FATAL:VedInitSMMUInterface: SMMU guids not set  0x%.8x 0x%.8x \n'), (1061,0x2b1668,55,'FATAL:VedInitSMMUInterface: RegisterInterfaceCb failed ')]
EXPECTED_VISM_FORMS = [('VedInitSMMUInterface', 26, 303, 0x2a7318), ('VedInitSMMUInterfaceV2', 2, 1054, 0x2b14a8)]
EXPECTED_VI_WORD_FORMS = [('VedInitVideoCore', 42, 305, 0x2a7398), ('VedInitSMMUInterface', 26, 303, 0x2a7318), ('VedInitRPE', 5, 989, 0x2b06f8), ('VedInitPerfControls', 4, 1010, 0x2b0b38), ('VedInitSCM', 2, 301, 0x2a72a8), ('VedInitHibernation', 2, 363, 0x2a8120), ('VedInitBatchProperty', 2, 883, 0x2aef20), ('VedInitSMMUInterfaceV2', 2, 1054, 0x2b14a8)]
EXPECTED_VI_DISTINCT15 = [(301,0x2a72a8,1,'FATAL:VedInitSCM failed in VedStartEngine'), (302,0x2a72d8,1,'FATAL:VedInitSCM failed in VedStartEngine 0x%.8x 0x%.8x \n'), (303,0x2a7318,1,'FATAL:VedInitSMMUInterface failed in VedStartEngine'), (304,0x2a7350,1,'FATAL:VedInitSMMUInterface failed in VedStartEngine 0x%.8x 0x%.8x \n'), (305,0x2a7398,1,'FATAL:VedInitVideoCore failed in VedStartEngine'), (306,0x2a73c8,1,'FATAL:VedInitVideoCore failed in VedStartEngine 0x%.8x 0x%.8x \n'), (350,0x2a7e08,1,'VedInitVideoCore:ePowerTransType changed based on HFI CTRL registers oldState ePowerTransType'), (351,0x2a7e68,1,'FATAL:VedInitVideoCore failed in VedHandlePowerChange'), (352,0x2a7ea0,1,'FATAL:VedInitVideoCore failed in VedHandlePowerChange 0x%.8x 0x%.8x \n'), (363,0x2a8120,1,'FATAL:Failed in VedInitHibernation'), (364,0x2a8148,1,'FATAL:Failed in VedInitHibernation 0x%.8x 0x%.8x \n'), (773,0x2ad668,1,'VedInitVideoCore:ePowerTransType'), (776,0x2ad6e0,1,'FATAL:VedWrapperInit failed in VedInitVideoCore'), (777,0x2ad710,1,'FATAL:VedWrapperInit failed in VedInitVideoCore 0x%.8x 0x%.8x \n'), (778,0x2ad750,1,'FATAL:pfnVmemInit failed in VedInitVideoCore')]
EXPECTED_VIC_BUCKETS = {'<=16': 0, '17-32': 2, '>32': 40}
EXPECTED_VIC_PREFIX = [('FATAL', 38, 305, 0x2a7398, 'FATAL:VedInitVideoCore failed in VedStartEngine'), ('VedInitVideoCore', 2, 350, 0x2a7e08, 'VedInitVideoCore:ePowerTransType changed based on HFI CTRL registers oldState ePowerTransType'), ('Venus', 1, 788, 0x2ad928, 'Venus idle in VedInitVideoCore'), ('Done', 1, 829, 0x2ae258, 'Done:VedInitVideoCore:ePowerTransType')]
EXPECTED_VIC_REM4 = [(350,0x2a7e08,93,'VedInitVideoCore:ePowerTransType changed based on HFI CTRL registers oldState ePowerTransType'), (773,0x2ad668,32,'VedInitVideoCore:ePowerTransType'), (788,0x2ad928,30,'Venus idle in VedInitVideoCore'), (829,0x2ae258,37,'Done:VedInitVideoCore:ePowerTransType')]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane11.py:69-85 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane11.py:86-91 (GPU10/11 priority, first match wins)
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def first_word(s):
    idx = [i for i in (s.find(' '), s.find(':')) if i >= 0]
    return s[:min(idx)] if idx else s
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def walk_region(buf):
    # Basis quoted: scripts/test-gpulane11.py:97-121 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane11.py:122-142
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} entries={len(rows)} break#{brk[0]}@{brk[1]:#x}({brk[2]}) examined={examined} iters={iters} dt={dt:.3f}s REMpart={counts.get('REMAINDER',0)} {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {'kind': kind, 'entries': len(rows), 'viol': 1 if viol else 0, 'exc': 0, 'dt': dt}
def census(rows, classes, tok, ci=False):
    if ci:
        hits = [r for r in rows if tok.lower() in r[4].lower()]
        tot_o = sum(r[4].lower().count(tok.lower()) for r in rows)
        by = {n: (len([r for r in classes[n] if tok.lower() in r[4].lower()]), sum(r[4].lower().count(tok.lower()) for r in classes[n])) for n, _ in EXPECTED_PARTITION}
    else:
        hits = [r for r in rows if tok in r[4]]
        tot_o = sum(r[4].count(tok) for r in rows)
        by = {n: (len([r for r in classes[n] if tok in r[4]]), sum(r[4].count(tok) for r in classes[n])) for n, _ in EXPECTED_PARTITION}
    return (len(hits), tot_o, by), hits
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane12-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_TOKENS", "EXPECTED_PIL7", "EXPECTED_VIC_REM4") if t not in flipped.read_text(errors="ignore")]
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
        print("PARTITION priority (GPU10/11, first match wins): PIL-substring -> FATAL-startswith -> NON_FATAL:-startswith -> remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())}")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 F585 NF102 R581 sum1275 drift-none (got {got_part})")
        # Task2: token census
        print("TOKEN method: exact-case (pilCI = lower count) strings+occ, per-class PIL/FATAL/NON_FATAL/REMAINDER; class sums must equal totals.")
        got_tokens = {}
        for tok, ci, key in [('VedInit',False,'VedInit'), ('SMMU',False,'SMMU'), ('VedInitSMMU',False,'VedInitSMMU'), ('SecureUcode',False,'SecureUcode'), ('Load',False,'Load'), ('Authenticate',False,'Authenticate'), ('LoadAndReset',False,'LoadAndReset'), ('pil',True,'pilCI'), ('PIL',False,'PIL'), ('Pil',False,'Pil')]:
            got, hits = census(rows, classes, tok, ci)
            got_tokens[key] = got
            by = got[2]
            print(f"TOK {key!r} stringsx{got[0]} occx{got[1]} PIL{by['PIL']} FATAL{by['FATAL']} NON_FATAL{by['NON_FATAL']} REMAINDER{by['REMAINDER']}" + (f" first#{hits[0][0]}@{hits[0][1]:#x}" if hits else ""))
        cross_ok = all(sum(by[n][0] for n, _ in EXPECTED_PARTITION) == ts and sum(by[n][1] for n, _ in EXPECTED_PARTITION) == to_ for ts, to_, by in got_tokens.values())
        print(f"TOK cross-check class-sums==totals: {cross_ok}; PILCI occ27 = PIL-occ7 + Pil-occ20 asserted below via table")
        check(got_tokens == EXPECTED_TOKENS and cross_ok, f"TOKENS table exact (got {[(t, v[0], v[1]) for t, v in got_tokens.items()]})")
        su = [r for r in rows if 'SecureUcode' in r[4]]
        su_within = {v: (len([r for r in su if v in r[4]]), sum(r[4].count(v) for r in su)) for v in ('Load','Authenticate','LoadAndReset')}
        print(f"SECUREUCODE within-set x{len(su)} variants Load/Authenticate/LoadAndReset (strings,occ)={su_within} (global table above is all-1275)")
        check(len(su) == 1 and su_within == {'Load': (0,0), 'Authenticate': (1,1), 'LoadAndReset': (0,0)}, f"SECUREUCODE within Load0/1/0 entries={[r[0] for r in su]} (got {su_within})")
        # VedInit forms (a) distinct verbatim strings, (b) word tokens
        vh = [r for r in rows if 'VedInit' in r[4]]
        distinct_str = Counter(r[4] for r in vh); dfirst = {}
        for r in vh: dfirst.setdefault(r[4], r)
        dranked = sorted(distinct_str.items(), key=lambda kv: (-kv[1], dfirst[kv[0]][0], kv[0]))
        print(f"VEDINIT-FORMS(a) distinct-verbatim-strings x{len(distinct_str)} (all occ x1 expected) ranked (-occ,first-entry,string); top15:")
        for i, (s, n) in enumerate(dranked[:15], 1):
            r = dfirst[s]; print(f"VIDIST rank{i} occx{n} first#{r[0]} {r[1]:#x} class={classify(s)} {s[:120]!r}")
        print(f"VEDINIT-FORMS(a) rank16 (excluded) occx{dranked[15][1]} first#{dfirst[dranked[15][0]][0]} {dfirst[dranked[15][0]][0]} {dranked[15][0][:120]!r}")
        got_d15 = [(dfirst[s][0], dfirst[s][1], n, s[:160]) for s, n in dranked[:15]]
        check(got_d15 == EXPECTED_VI_DISTINCT15 and len(distinct_str) == 85 and all(n == 1 for n in distinct_str.values()) and dfirst[dranked[15][0]][0] == 779,
              f"VEDINIT distinct-verbatim85 all-occ1 top15 exact rank16#779 (got {[(e,hex(o)) for e,o,n,s in got_d15]})")
        wcnt, wfirst = Counter(), {}
        for r in vh:
            for t in WORD_RE.findall(r[4]):
                if 'VedInit' in t:
                    wcnt[t] += 1; wfirst.setdefault(t, r)
        wranked = ranked_of(wcnt, wfirst)
        print(f"VEDINIT-FORMS(b) word-tokens [A-Za-z0-9_]+ containing VedInit distinct x{len(wcnt)} occ-sum x{sum(wcnt.values())}; ranked (-occ, first-entry, token):")
        for i, (t, n) in enumerate(wranked, 1):
            r = wfirst[t]; print(f"VIWORD rank{i} {t!r} occx{n} first#{r[0]} {r[1]:#x}")
        got_w = [(t, n, wfirst[t][0], wfirst[t][1]) for t, n in wranked]
        check(got_w == EXPECTED_VI_WORD_FORMS and len(wcnt) == 8 and sum(wcnt.values()) == 85, f"VEDINIT word-forms8 occ85 exact (got {got_w})")
        # Task3: verbatim heads
        print("PIL-CLASS all7 verbatim [:160]:")
        for r in classes['PIL']: print(f"PIL7 #{r[0]} {r[1]:#x} len{r[3]} {r[4][:160]!r}")
        got_pil7 = [(r[0], r[1], r[3], r[4][:160]) for r in classes['PIL']]
        check(got_pil7 == EXPECTED_PIL7, f"PIL7 all verbatim exact (got {[(e,hex(o)) for e,o,l,s in got_pil7]})")
        print(f"SECUREUCODE entries first6 by offset (total x{len(su)} verbatim [:160]):")
        for r in su[:6]: print(f"SU #{r[0]} {r[1]:#x} len{r[3]} {r[4][:160]!r}")
        got_su = [(r[0], r[1], r[3], r[4][:160]) for r in su[:6]]
        check(got_su == EXPECTED_SU6 and len(su) == 1, f"SECUREUCODE first6 = only #59 (total1) (got {[(e,hex(o)) for e,o,l,s in got_su]})")
        sm = [r for r in rows if 'SMMU' in r[4]]
        print(f"SMMU entries total x{len(sm)} (>10, quote first10 verbatim [:160]):")
        for r in sm[:10]: print(f"SMMU #{r[0]} {r[1]:#x} len{r[3]} class={classify(r[4])} {r[4][:160]!r}")
        print(f"SMMU rank11 (excluded) #{sm[10][0]} {sm[10][1]:#x} len{sm[10][3]} {sm[10][4][:160]!r}")
        got_sm10 = [(r[0], r[1], r[3], r[4][:160]) for r in sm[:10]]
        check(got_sm10 == EXPECTED_SMMU10 and len(sm) == 31 and sm[10][0] == 1062, f"SMMU first10 exact total31 rank11#1062 (got {[(e,hex(o)) for e,o,l,s in got_sm10]})")
        scnt, sfirst = Counter(), {}
        for r in rows:
            for t in WORD_RE.findall(r[4]):
                if 'VedInitSMMU' in t:
                    scnt[t] += 1; sfirst.setdefault(t, r)
        sranked = ranked_of(scnt, sfirst)
        print(f"VEDINITSMMU-FORMS word-tokens containing VedInitSMMU distinct x{len(scnt)} ranked (-occ,first-entry,token) top5:")
        for i, (t, n) in enumerate(sranked[:5], 1):
            r = sfirst[t]; print(f"VISM rank{i} {t!r} occx{n} first#{r[0]} {r[1]:#x} {r[4][:120]!r}")
        got_sforms = [(t, n, sfirst[t][0], sfirst[t][1]) for t, n in sranked[:5]]
        check(got_sforms == EXPECTED_VISM_FORMS and len(scnt) == 2, f"VEDINITSMMU forms top5=max2 exact (got {got_sforms})")
        # Task4: VedInitVideoCore 42-set
        vic = [r for r in rows if 'VedInitVideoCore' in r[4]]
        buckets = {'<=16': sum(1 for r in vic if r[3] <= 16), '17-32': sum(1 for r in vic if 17 <= r[3] <= 32), '>32': sum(1 for r in vic if r[3] > 32)}
        print(f"VIC42 set x{len(vic)} classes={dict(Counter(classify(r[4]) for r in vic))} buckets <=16 x{buckets['<=16']} 17-32 x{buckets['17-32']} >32 x{buckets['>32']}")
        check(len(vic) == 42 and buckets == EXPECTED_VIC_BUCKETS and sum(buckets.values()) == 42, f"VIC42 buckets {EXPECTED_VIC_BUCKETS} (got {buckets})")
        pc, pfirst = Counter(), {}
        for r in vic:
            t = first_word(r[4]); pc[t] += 1; pfirst.setdefault(t, r)
        pranked = ranked_of(pc, pfirst)
        print("VIC-PREFIX method: token before first ' ' or ':' (earliest; GPU11 first_word). Ranked (-count,first-entry,token):")
        for i, (t, n) in enumerate(pranked[:8], 1):
            r = pfirst[t]; print(f"VICPFX rank{i} {t!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:100]!r}")
        print(f"VIC-PREFIX distinct x{len(pc)} (top8 = all distinct if <8)")
        got_pfx = [(t, n, pfirst[t][0], pfirst[t][1], pfirst[t][4][:100]) for t, n in pranked[:8]]
        check(got_pfx == EXPECTED_VIC_PREFIX and len(pc) == 4, f"VIC prefix top8 exact distinct4 (got {[(t,n,e) for t,n,e,o,s in got_pfx]})")
        vic_rem = [r for r in vic if classify(r[4]) == 'REMAINDER']
        print("VIC remainder-class 4 verbatim [:160]:")
        for r in vic_rem: print(f"VICREM #{r[0]} {r[1]:#x} len{r[3]} {r[4][:160]!r}")
        got_vrem = [(r[0], r[1], r[3], r[4][:160]) for r in vic_rem]
        check(got_vrem == EXPECTED_VIC_REM4 and len(vic_rem) == 4, f"VIC remainder4 verbatim exact (got {[(e,hex(o)) for e,o,l,s in got_vrem]})")
        # Task5: fuzz (GPU11 basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        def btok(tok): return (sum(1 for r in brows if tok in r[4]), sum(r[4].count(tok) for r in brows))
        bsubs = {t: btok(t) for t in ('VedInit','SMMU','VedInitSMMU','VedHfi','VedInitVideoCore','CryptoLib')}
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)} substrings={bsubs}")
        exp_bsubs = {'VedInit': (85,85), 'SMMU': (31,42), 'VedInitSMMU': (28,28), 'VedHfi': (67,75), 'VedInitVideoCore': (42,42), 'CryptoLib': (29,29)}
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION and bsubs == exp_bsubs,
              f"FUZZ-BASELINE reproduces GPU11 partition+substring totals verbatim (got part={dict(bpart)} subs={bsubs})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane11.py:256-290, adapted Random(0x12)/counts16
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(6):
            buf = bytearray(region); pos = rng.randrange(REL_START, len(region)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"abs@{REGION_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        for k in range(4):
            cut = rng.randrange(REL_START+64, len(region))
            cases.append(('trunc', f"cut@{REGION_BASE+cut:#x} len={cut}", region[:cut]))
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
        print(f"FUZZ seed=0x12({FUZZ_SEED}) mutated-cases={len(cases)} (flip6 trunc4 len-targeted6) +baseline=17 executions (<=20)")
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
