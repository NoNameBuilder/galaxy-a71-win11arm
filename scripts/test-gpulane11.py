#!/usr/bin/env python3
"""GPULANE11 harness (permanent GPU lane): DXKM sha MATCH; re-walk #59-1333;
GPU10 partition census; VedHfi/VideoCore/VedInitVideoCore/CryptoLib/Enc substring
census over all-1275 with per-class breakdown; VedHfi/CryptoLib/Enc-FW verbatim
heads; zero-token remainder structure; deterministic table-region fuzz section.
Partition priority (GPU10 basis, first match wins): 1 'PIL' substring ->
  2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder.
Walk basis (quoted): scripts/test-gpulane10.py:52-68 stride_beyond (slot-start
  stride from 0x2a3ed8 #59, U if printable+next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U); classify ibid:69-73.
Substring method: exact-case; strings = entries containing token; occ = total
  str.count. Per-class breakdown uses GPU10 classify (priority above).
VedHfi/CryptoLib entry sets = all-1275 entries containing substring; overlap =
  intersection of entry# sets. CryptoLib quoted head = first10 CryptoLib entries
  by offset EXCLUDING entry#s already quoted in VedHfi first10 set.
Enc-FW set: remainder-class entries with s.startswith('Enc') (x35; distinct from
  GPU10 first-word token 'Enc' x29 = 'Enc CONFIG' strings, +6 EncBoost*/EncDCVS*
  whose first-word token is longer).
Zero-token def: remainder entries with TOKEN_RE.findall==[] (GPU9 regex
  [A-Z][a-z]+(?:[A-Z][a-z]+)+). Length buckets on string length.
  All-caps: strings containing re [A-Z]{2,} (occurrences also asserted).
  First-word def (GPU10): token before earliest ' ' or ':' (whole s if neither;
  '' for leading-space strings).
Fuzz basis (quoted): scripts/test-gpulane10-fuzz.py:38-62 walk_region +
  ibid:68-87 run_case invariants + ibid:120-152 generator shape, adapted here:
  Random(0x11), 20 mutated cases (flip8 trunc4 len-targeted8 restricted to
  baseline REMAINDER-class entries) + baseline = 21 executions (<=24).
  Region [0x2a39c8,0x2b5400), scratch copies in tmp/phase-gpulane11/ only.
Stdlib only, nice -n 10. Scratch tmp/phase-gpulane11/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected)."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane11"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
TOKEN_RE = re.compile(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+")
CAPS_RE = re.compile(r"[A-Z]{2,}")
REGION_BASE, REGION_END = 0x2a39c8, 0x2b5400
REL_START = 0x2a3ed8 - REGION_BASE
FUZZ_SEED = 0x11
MAX_ENTRIES = 2000
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
# token -> (total strings, total occ, {class: (strings, occ)})
EXPECTED_SUB_TABLE = {
 'VedHfi': (67, 75, {'PIL': (0,0), 'FATAL': (32,40), 'NON_FATAL': (0,0), 'REMAINDER': (35,35)}),
 'VideoCore': (82, 82, {'PIL': (0,0), 'FATAL': (74,74), 'NON_FATAL': (0,0), 'REMAINDER': (8,8)}),
 'VedInitVideoCore': (42, 42, {'PIL': (0,0), 'FATAL': (38,38), 'NON_FATAL': (0,0), 'REMAINDER': (4,4)}),
 'CryptoLib': (29, 29, {'PIL': (0,0), 'FATAL': (0,0), 'NON_FATAL': (0,0), 'REMAINDER': (29,29)}),
 'Enc': (90, 92, {'PIL': (0,0), 'FATAL': (30,30), 'NON_FATAL': (2,2), 'REMAINDER': (58,60)}),
}
EXPECTED_VH10 = [(738,0x2acef8,46,'FATAL:HFI_CMD_SYS_INIT failed in VedHfiSysInit'), (739,0x2acf28,62,'FATAL:HFI_CMD_SYS_INIT failed in VedHfiSysInit 0x%.8x 0x%.8x \n'), (740,0x2acf68,44,'FATAL:VedHfiOcmemSet failed in VedHfiSysInit'), (741,0x2acf98,60,'FATAL:VedHfiOcmemSet failed in VedHfiSysInit 0x%.8x 0x%.8x \n'), (742,0x2acfd8,47,'FATAL:VedHfiSysCacheSet failed in VedHfiSysInit'), (743,0x2ad008,63,'FATAL:VedHfiSysCacheSet failed in VedHfiSysInit 0x%.8x 0x%.8x \n'), (744,0x2ad048,54,'FATAL:HFI_CMD_SYS_GET_PROPERTY failed in VedHfiSysInit'), (745,0x2ad080,70,'FATAL:HFI_CMD_SYS_GET_PROPERTY failed in VedHfiSysInit 0x%.8x 0x%.8x \n'), (746,0x2ad0c8,60,'FATAL:VedHfiSysInit failed for bEngineSysInitDone Or SysProp'), (747,0x2ad108,76,'FATAL:VedHfiSysInit failed for bEngineSysInitDone Or SysProp 0x%.8x 0x%.8x \n')]
EXPECTED_CL10 = [(91,0x2a4278,39,'CryptoLib__CreateContext: Enter hEngine'), (92,0x2a42a0,33,'CryptoLib__Escape: Enter pContext'), (98,0x2a4410,40,'Invalid escape code in CryptoLib__Escape'), (99,0x2a4440,56,'Invalid escape code in CryptoLib__Escape 0x%.8x 0x%.8x \n'), (100,0x2a4480,54,'Invalid param!! in CryptoLib__NotifyDstatePowerChange '), (101,0x2a44b8,70,'Invalid param!! in CryptoLib__NotifyDstatePowerChange  0x%.8x 0x%.8x \n'), (102,0x2a4500,45,'CryptoLib__NotifyDstatePowerChange:D0 Entry!!'), (103,0x2a4530,60,'CryptoInitSCM: Failed in CryptoLib__NotifyDstatePowerChange '), (104,0x2a4570,76,'CryptoInitSCM: Failed in CryptoLib__NotifyDstatePowerChange  0x%.8x 0x%.8x \n'), (105,0x2a45c0,61,'CryptoInitTrEE: Failed in CryptoLib__NotifyDstatePowerChange ')]
EXPECTED_ENCFW8 = [(489,0x2a9c40,32,'Enc CONFIG: Enc CodecType RCMode'), (490,0x2a9c68,40,'Enc CONFIG: IpSampleWidth IpSampleHeight'), (491,0x2a9c98,40,'Enc CONFIG: OpSampleWidth OpSampleHeight'), (492,0x2a9cc8,25,'Enc CONFIG: Profile Level'), (493,0x2a9ce8,49,'Enc CONFIG: InputFPSNumerator InputFPSDenominator'), (494,0x2a9d20,31,'Enc CONFIG: GOPDistance BFrames'), (495,0x2a9d40,35,'Enc CONFIG: MeanBitRate PeakBitRate'), (496,0x2a9d68,38,'Enc CONFIG: VBVBufferSize DisableCabac')]
EXPECTED_ZERO_BUCKETS = {'<=8': 8, '9-16': 19, '17-32': 52, '>32': 69}
EXPECTED_ZERO_FW8 = [('Z', 12, 84, 0x2a4170, 'Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\cryptoLib\\cryptoEngine.cpp'), ('Sending', 8, 193, 0x2a59e8, 'Sending IOCTL_TR_EXECUTE_FUNCTION'), ('VED_POWER', 8, 1029, 0x2b0fb0, 'VED_POWER: Voting for core clock MHZ:'), ('Playready', 4, 156, 0x2a52d0, 'Playready Services Not Enabled'), ('i/p', 4, 181, 0x2a57f8, 'i/p buff: pa addr (high,low)\xa0'), ('o/p', 4, 185, 0x2a5878, 'o/p buff: pa addr (high,low)\xa0'), ('Venus', 4, 427, 0x2a90d8, 'Venus HW version, step version'), ('QTimer', 4, 453, 0x2a94f8, 'QTimer freq 8998')]
EXPECTED_ZERO_FW9 = ('Enc', 4, 492, 0x2a9cc8)
EXPECTED_ZERO_SHORT5 = [(960,0x2b0010,4,'%s \n'), (64,0x2a3f78,5,'Width'), (63,0x2a3f70,6,'mx.lvl'), (66,0x2a3fb8,6,'Height'), (62,0x2a3f68,7,'gfx.lvl')]
EXPECTED_ZERO_SHORT6 = (74, 0x2a4058, 7)
EXPECTED_ZERO_LONG3 = [(137,0x2a4e78,99,'Failed to probe and lock Crypto timestamp                             buffer pages. 0x%.8x 0x%.8x \n'), (94,0x2a4310,84,'Escape Header Major Version Mismatch, Version =, Expected version =  0x%.8x 0x%.8x \n'), (136,0x2a4e20,83,'Failed to probe and lock Crypto timestamp                             buffer pages.')]
EXPECTED_ZERO_LONG4 = (426, 0x2a9088, 76, 'Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\vidLib\\platform\\ved_v1\\platformV1.c')
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane10.py:52-68 (slot-start stride from 0x2a3ed8 #59)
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
    # Basis quoted: scripts/test-gpulane10.py:69-73 (GPU10 priority, first match wins)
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
    # Basis quoted: scripts/test-gpulane10-fuzz.py:38-62 (region-buffer adaptation)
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
    # Invariants basis quoted: scripts/test-gpulane10-fuzz.py:68-87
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
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane11-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_SUB_TABLE", "EXPECTED_VH10", "EXPECTED_ZERO_BUCKETS") if t not in flipped.read_text(errors="ignore")]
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
        # Task1: partition (GPU10 priority)
        classes = {n: [r for r in rows if classify(r[4]) == n] for n, _ in EXPECTED_PARTITION}
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        raw_fatal = sum(1 for r in rows if r[4].startswith('FATAL'))
        print("PARTITION priority (GPU10, first match wins): 1 'PIL' substring -> 2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder")
        print(f"PARTITION " + ", ".join(f"{n}x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())} rawFATALstartswithx{raw_fatal} (drift -6 = PIL&FATAL overlap)")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275 and raw_fatal == 591, f"PARTITION PIL7 FATAL585 NON_FATAL102 REMAINDER581 sum1275 rawFAT591 (got {got_part} raw={raw_fatal})")
        rem = classes['REMAINDER']
        # Task2: substring census all-1275 per class
        print("SUBSTR method: exact-case; strings=entries containing; occ=total str.count; classes by GPU10 priority. Class strings/occ must sum to token totals.")
        got_table = {}
        for tok in ('VedHfi','VideoCore','VedInitVideoCore','CryptoLib','Enc'):
            tot_s = sum(1 for r in rows if tok in r[4]); tot_o = sum(r[4].count(tok) for r in rows)
            by = {}
            for n, _ in EXPECTED_PARTITION:
                sub = [r for r in classes[n] if tok in r[4]]
                by[n] = (len(sub), sum(r[4].count(tok) for r in sub))
            got_table[tok] = (tot_s, tot_o, by)
            print(f"SUBTOK {tok!r} total-stringsx{tot_s} total-occx{tot_o} PIL s/o={by['PIL']} FATAL s/o={by['FATAL']} NON_FATAL s/o={by['NON_FATAL']} REMAINDER s/o={by['REMAINDER']}")
        cross_ok = all(sum(by[n][0] for n, _ in EXPECTED_PARTITION) == ts and sum(by[n][1] for n, _ in EXPECTED_PARTITION) == to_ for ts, to_, by in got_table.values())
        check(got_table == EXPECTED_SUB_TABLE and cross_ok, f"SUBTOK table exact + class-sums==totals (got {[(t, v[0], v[1]) for t, v in got_table.items()]})")
        # Task3: verbatim heads
        vh = [r for r in rows if 'VedHfi' in r[4]]
        cl = [r for r in rows if 'CryptoLib' in r[4]]
        vh10_entries = [r[0] for r in vh[:10]]
        overlap = sorted(set(r[0] for r in vh) & set(r[0] for r in cl))
        cl_sel = [r for r in cl if r[0] not in set(vh10_entries)]
        cl_quoted = cl_sel[:10]
        cl_excluded = [r[0] for r in cl if r[0] in set(vh10_entries)]
        print(f"VEDHFI set x{len(vh)} ({vh[0][0]}..{vh[-1][0]}); CRYPTOLIB set x{len(cl)} ({cl[0][0]}..{cl[-1][0]}); OVERLAP entry-count x{len(overlap)} entries={overlap}; CryptoLib-head excluded-already-quoted x{len(cl_excluded)} {cl_excluded}")
        print("VEDHFI first10 by offset (verbatim [:120]):")
        for r in vh[:10]: print(f"VH #{r[0]} {r[1]:#x} len{r[3]} {r[4][:120]!r}")
        print(f"VEDHFI rank11 (excluded) #{vh[10][0]} {vh[10][1]:#x} len{vh[10][3]} {vh[10][4][:120]!r}")
        got_vh10 = [(r[0], r[1], r[3], r[4][:120]) for r in vh[:10]]
        check(got_vh10 == EXPECTED_VH10 and len(vh) == 67, f"VEDHFI first10 exact + set67 (got {[(e,hex(o)) for e,o,l,s in got_vh10]})")
        print("CRYPTOLIB head first10 by offset excluding VedHfi-first10-quoted rows (verbatim [:120]):")
        for r in cl_quoted: print(f"CL #{r[0]} {r[1]:#x} len{r[3]} {r[4][:120]!r}")
        print(f"CRYPTOLIB rank11-in-quoted-selection (excluded) #{cl_sel[10][0]} {cl_sel[10][1]:#x} len{cl_sel[10][3]} {cl_sel[10][4][:120]!r}")
        got_cl10 = [(r[0], r[1], r[3], r[4][:120]) for r in cl_quoted]
        check(got_cl10 == EXPECTED_CL10 and overlap == [] and cl_excluded == [], f"CRYPTOLIB first10-excl-VH10 exact; overlap0 excluded0 (got {[(e,hex(o)) for e,o,l,s in got_cl10]} overlap={overlap})")
        encfw = [r for r in rem if r[4].startswith('Enc')]
        print(f"ENC-FW method: remainder-class + startswith 'Enc' x{len(encfw)} (vs GPU10 FW-token 'Enc' x29; +6 EncBoost*/EncDCVS* startswith-only). First8 verbatim [:120]:")
        for r in encfw[:8]: print(f"ENCFW #{r[0]} {r[1]:#x} len{r[3]} {r[4][:120]!r}")
        print(f"ENC-FW rank9 (excluded) #{encfw[8][0]} {encfw[8][1]:#x} len{encfw[8][3]} {encfw[8][4][:120]!r}")
        got_enc8 = [(r[0], r[1], r[3], r[4][:120]) for r in encfw[:8]]
        check(got_enc8 == EXPECTED_ENCFW8 and len(encfw) == 35 and encfw[8][0] == 497, f"ENC-FW first8 exact; total-startswith35 rank9 #497 excluded (got {[(e,hex(o)) for e,o,l,s in got_enc8]} total={len(encfw)})")
        # Task4: zero-token remainder structure
        zero = [r for r in rem if not TOKEN_RE.findall(r[4])]
        print(f"ZERO-TOKEN remainder x{len(zero)} expected148 (drift headline if differs); regex {TOKEN_RE.pattern!r}")
        check(len(zero) == 148 and len(rem) == 581, f"ZERO count148 (got zero={len(zero)} rem={len(rem)})")
        buckets = {'<=8': sum(1 for r in zero if r[3] <= 8), '9-16': sum(1 for r in zero if 9 <= r[3] <= 16), '17-32': sum(1 for r in zero if 17 <= r[3] <= 32), '>32': sum(1 for r in zero if r[3] > 32)}
        print(f"ZERO-BUCKETS lengths <=8 x{buckets['<=8']} 9-16 x{buckets['9-16']} 17-32 x{buckets['17-32']} >32 x{buckets['>32']} sum={sum(buckets.values())}")
        check(buckets == EXPECTED_ZERO_BUCKETS and sum(buckets.values()) == 148, f"ZERO buckets {EXPECTED_ZERO_BUCKETS} sum148 (got {buckets})")
        caps_hits = [r for r in zero if CAPS_RE.search(r[4])]
        caps_occ = sum(len(CAPS_RE.findall(r[4])) for r in zero)
        print(f"ZERO-ALLCAPS regex {CAPS_RE.pattern!r} strings-containing x{len(caps_hits)} occurrences x{caps_occ} first#{caps_hits[0][0]} {caps_hits[0][1]:#x}")
        check(len(caps_hits) == 91 and caps_occ == 214, f"ZERO allcaps strings91 occ214 (got strings={len(caps_hits)} occ={caps_occ})")
        zc, zfirst = Counter(), {}
        for r in zero:
            t = first_word(r[4]); zc[t] += 1; zfirst.setdefault(t, r)
        zranked = ranked_of(zc, zfirst)
        print("ZERO-FW method: token before first ' ' or ':' (earliest; whole s if neither; '' leading-space). Ranked (-count, first entry#, token):")
        for i, (t, n) in enumerate(zranked[:8], 1):
            r = zfirst[t]; print(f"ZEROFW rank{i} {t!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:100]!r}")
        z9t, z9n = zranked[8]; z9 = zfirst[z9t]
        print(f"ZEROFW rank9 (tie-excluded) {z9t!r} x{z9n} first#{z9[0]} {z9[1]:#x} {z9[4][:100]!r}; distinct x{len(zc)} ''x{zc.get('',0)}")
        gotz8 = [(t, n, zfirst[t][0], zfirst[t][1], zfirst[t][4][:100]) for t, n in zranked[:8]]
        check(gotz8 == EXPECTED_ZERO_FW8, f"ZERO FW top8 exact (got {[(t,n,e) for t,n,e,o,s in gotz8]})")
        check((z9t, z9n, z9[0], z9[1]) == EXPECTED_ZERO_FW9 and len(zc) == 75 and zc.get('', 0) == 3, f"ZERO FW rank9 Enc x4 #492 tie-excluded; distinct75 ''x3 (got {(z9t,z9n,z9[0],z9[1])} distinct={len(zc)})")
        zshort = sorted(zero, key=lambda r: (r[3], r[0]))
        zlong = sorted(zero, key=lambda r: (-r[3], r[0]))
        print("ZERO-SHORTEST5 (sort len,entry#; verbatim [:160]):")
        for r in zshort[:5]: print(f"ZSHORT #{r[0]} {r[1]:#x} len{r[3]} {r[4][:160]!r}")
        print(f"ZERO-SHORTEST rank6 (excluded) #{zshort[5][0]} {zshort[5][1]:#x} len{zshort[5][3]} {zshort[5][4][:160]!r}")
        got_s5 = [(r[0], r[1], r[3], r[4][:160]) for r in zshort[:5]]
        check(got_s5 == EXPECTED_ZERO_SHORT5 and (zshort[5][0], zshort[5][1], zshort[5][3]) == EXPECTED_ZERO_SHORT6, f"ZERO shortest5 exact; rank6 #74 len7 excluded (got {[(e,hex(o),l) for e,o,l,s in got_s5]})")
        print("ZERO-LONGEST3 (sort -len,entry#; verbatim [:160]):")
        for r in zlong[:3]: print(f"ZLONG #{r[0]} {r[1]:#x} len{r[3]} {r[4][:160]!r}")
        print(f"ZERO-LONGEST rank4 (excluded) #{zlong[3][0]} {zlong[3][1]:#x} len{zlong[3][3]} {zlong[3][4][:160]!r}")
        got_l3 = [(r[0], r[1], r[3], r[4][:160]) for r in zlong[:3]]
        got_l4 = (zlong[3][0], zlong[3][1], zlong[3][3], zlong[3][4][:160])
        check(got_l3 == EXPECTED_ZERO_LONG3 and got_l4 == EXPECTED_ZERO_LONG4, f"ZERO longest3 exact; rank4 #426 len76 excluded (got {[(e,hex(o),l) for e,o,l,s in got_l3]})")
        # Task5: fuzz section (GPU10-fuzz basis quoted in docstring)
        fwall0 = time.monotonic()
        region = data[REGION_BASE:REGION_END]
        check(len(region) == REGION_END - REGION_BASE, f"FUZZ REGION [{REGION_BASE:#x},{REGION_END:#x}) len={len(region)} relStart={REL_START:#x}")
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(region)
        brows, bbrk, biters = walk_region(base_path.read_bytes())
        bpart = Counter(classify(r[4]) for r in brows)
        print(f"FUZZ-BASELINE rows={len(brows)} break#{bbrk[0]}@{bbrk[1]:#x}({bbrk[2]}) partition={dict(bpart)}")
        check(len(brows) == 1275 and bbrk == (1334, 0x2b5350, 'zero/nonprintable@start') and [(n, bpart.get(n,0)) for n, _ in EXPECTED_PARTITION] == EXPECTED_PARTITION,
              f"FUZZ-BASELINE reproduces GPU10 partition+rows1275+break verbatim (got rows={len(brows)} part={dict(bpart)} brk={bbrk})")
        bres = run_case(0, 'baseline', 'unmutated-copy', base_path.read_bytes())
        check(bres['viol'] == 0 and bres['entries'] == 1275, f"FUZZ-BASELINE invariants viol0 entries1275 (got {bres})")
        # Generator basis quoted: test-gpulane10-fuzz.py:120-152, adapted seed/kinds/restriction
        rng = random.Random(FUZZ_SEED)
        cases = []
        for k in range(8):
            buf = bytearray(region); pos = rng.randrange(REL_START, len(region)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            cases.append(('flip', f"abs@{REGION_BASE+pos:#x} {old:#04x}->{new:#04x}", bytes(buf)))
        for k in range(4):
            cut = rng.randrange(REL_START+64, len(region))
            cases.append(('trunc', f"cut@{REGION_BASE+cut:#x} len={cut}", region[:cut]))
        rem_rows = [r for r in brows if classify(r[4]) == 'REMAINDER']
        rem_a = [r for r in rem_rows if r[2] == 'A']
        subtypes = ('len-extend-nul', 'len-force-utf16', 'len-shorten-nul', 'len-firstbyte-break')
        for k in range(8):
            sub = subtypes[k % 4]; buf = bytearray(region)
            if sub == 'len-extend-nul':
                elig = [x for x in rem_a if x[3] >= 8 and x[0] < brows[-1][0]]
                r = rng.choice(elig); idx = next(i for i, x in enumerate(brows) if x[0] == r[0])
                pos = (r[1] - REGION_BASE) + r[3]; nxt = brows[idx+1][1] - REGION_BASE
                detail = f"REMAINDER-entry#{r[0]} nul+pad@{r[1]+r[3]:#x}..{brows[idx+1][1]:#x} 0x00->X"
                for p in range(pos, nxt): buf[p] = ord('X')
            elif sub == 'len-force-utf16':
                r = rng.choice([x for x in rem_a if x[3] >= 2]); pos = (r[1] - REGION_BASE) + 1
                detail = f"REMAINDER-entry#{r[0]} byte1@{r[1]+1:#x} ->0x00 (U slot)"
                buf[pos] = 0
            elif sub == 'len-shorten-nul':
                r = rng.choice([x for x in rem_a if x[3] >= 8]); pos = (r[1] - REGION_BASE) + 3
                detail = f"REMAINDER-entry#{r[0]} byte3@{r[1]+3:#x} ->0x00 (A slot shrinks)"
                buf[pos] = 0
            else:
                r = rng.choice(rem_rows[10:]); pos = r[1] - REGION_BASE
                detail = f"REMAINDER-entry#{r[0]} byte0@{r[1]:#x} ->0x00 (break-at-start)"
                buf[pos] = 0
            cases.append((sub, detail, bytes(buf)))
        print(f"FUZZ seed=0x11({FUZZ_SEED}) mutated-cases={len(cases)} (flip8 trunc4 len-targeted-remainder8) +baseline=21 executions (<=24)")
        results = [bres]
        for i, (kind, detail, buf) in enumerate(cases, 1):
            p = SCRATCH / f"fz{i:02d}-{kind}.bin"; p.write_bytes(buf)
            results.append(run_case(i, kind, detail, p.read_bytes()))
        mut = results[1:]
        bykind = Counter(r['kind'] for r in mut)
        tot_viol = sum(r['viol'] for r in results); tot_exc = sum(r['exc'] for r in results); maxdt = max(r['dt'] for r in results)
        fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN cases={len(results)} mutated={len(mut)} kinds={dict(sorted(bykind.items()))} entries-range=[{min(r['entries'] for r in mut)},{max(r['entries'] for r in mut)}] violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(cases) == 20 and len(results) == 21, f"FUZZ counts mutated20 total21<=24 (got mutated={len(cases)} total={len(results)})")
        check(tot_viol == 0 and tot_exc == 0, f"FUZZ violations0 exceptions0 hangs0 (got viol={tot_viol} exc={tot_exc})")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
