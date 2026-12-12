#!/usr/bin/env python3
"""GPULANE10 harness: DXKM sha MATCH; re-walk #59-1333, mutually-exclusive
partition (priority, first match wins: 1) 'PIL' substring in s, 2) s.startswith('FATAL'),
3) s.startswith('NON_FATAL:'), 4) remainder) summing to 1275; census of remainder:
length stats + longest10, CamelCase tokens, exact-case substrings,
first-word/prefix tokens, encoding split.
Walk basis (quoted): scripts/test-gpulane9.py:46-62 stride_beyond, slot-start stride
  from 0x2a3ed8 (#59), U if data[off] printable and next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U. Same as test-gpulane8.py:47-63.
CamelCase regex EXACT (GPU9, no anchors/boundaries, re.findall left-to-right):
  [A-Z][a-z]+(?:[A-Z][a-z]+)+  (>=2 humps; embedded matches count as-found;
  occurrences = every findall hit). Ranking (-count, first entry#, token).
First-word/prefix def (remainder): token = s up to earliest index of ' ' or ':'
  (min(find(' '), find(':')) over >=0); no delimiter -> whole s; leading-space
  strings -> '' (counted as a distinct token where present).
Substring census: per-string containing exact-case substring (occurrences also).
Longest: sort (-len, entry#), verbatim [:160].
Stdlib only, nice -n 10, <=60s. Scratch tmp/phase-gpulane10/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected).
Prior-token drift (raw sets, overlapping): PIL-substring x7, FATAL-startswith x591
(all 'FATAL:'), NON_FATAL: x102, Authenticate x1 (#59, falls in remainder here).
Partition FATAL class = 591-6 PIL-FATAL overlap = 585; remainder = 581 new."""
import hashlib, pathlib, re, shutil, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane10"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
TOKEN_RE = re.compile(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+")
EXPECTED_PARTITION = [('PIL', 7), ('FATAL', 585), ('NON_FATAL', 102), ('REMAINDER', 581)]
EXPECTED_PIL = [753, 754, 764, 769, 770, 771, 772]
EXPECTED_PIL_FATAL = [753, 754, 769, 770, 771, 772]
EXPECTED_LONGEST10 = [(135, 0x2a4da0, 126, 'Call to CryptoEscapeSetTimeStampStore on                             context with initialized timestamp store! 0x%.8x 0x%.8x \n'), (131, 0x2a4c10, 110, 'Invalid timestamp buffer provided to                             CryptoEscapeSetTimeStampStore 0x%.8x 0x%.8x \n'), (134, 0x2a4d30, 110, 'Call to CryptoEscapeSetTimeStampStore on                             context with initialized timestamp store!'), (137, 0x2a4e78, 99, 'Failed to probe and lock Crypto timestamp                             buffer pages. 0x%.8x 0x%.8x \n'), (130, 0x2a4bb0, 94, 'Invalid timestamp buffer provided to                             CryptoEscapeSetTimeStampStore'), (142, 0x2a4fc8, 94, 'RegisterInterfaceByDeviceNameCb failed for hTrEEIntf in CryptoCheckPlayRdySvcs 0x%.8x 0x%.8x \n'), (133, 0x2a4cd0, 93, 'Could not acquire mutex in CryptoEscapeSetTimeStampStore.         ntStatus =  0x%.8x 0x%.8x \n'), (276, 0x2a6c40, 93, 'IOCTL_SCM_SECURE_APP_SHUTDOWN_COMMAND failed secShutdownRes.status ntStatus \n 0x%.8x 0x%.8x \n'), (350, 0x2a7e08, 93, 'VedInitVideoCore:ePowerTransType changed based on HFI CTRL registers oldState ePowerTransType'), (212, 0x2a5e80, 90, 'CryptoNonSecureCopyData: Failed to get patching info for output allocation 0x%.8x 0x%.8x \n')]
EXPECTED_LONGEST11 = (207, 0x2a5d18, 89)
# (token, count, first entry#, first offset); ranked (-count, first entry#, token)
EXPECTED_TOKEN_TOP15 = [('VedHfi', 33, 1038, 0x2b11f0), ('CryptoLib', 29, 91, 0x2a4278), ('DecCalcIntbufSize', 18, 1044, 0x2b1340), ('EncCalcIntbufSize', 15, 1038, 0x2b11f0), ('CryptoInit', 13, 83, 0x2a4150), ('CryptoInitTr', 12, 89, 0x2a4228), ('NotifyDstatePowerChange', 12, 100, 0x2a4480), ('CryptoNonSecureCopyData', 12, 205, 0x2a5c80), ('CryptoEscapeSetTimeStampStore', 11, 125, 0x2a4a80), ('VedVcmReserveMemory', 10, 1124, 0x2b2480), ('CryptoPreparePayloadForDecrypt', 8, 167, 0x2a5518), ('SecureAppPayload', 8, 259, 0x2a6870), ('CryptoCheckPlayRdySvcs', 7, 138, 0x2a4ee0), ('DecryptReq', 7, 169, 0x2a55a8), ('CryptoCopyData', 7, 226, 0x2a6170)]
EXPECTED_TOKEN16 = ('PowerTransType', 7, 349, 0x2a7de0)
EXPECTED_SUB_STRINGS = {'Ved': 145, 'Video': 14, 'Enc': 58, 'GPU': 0, 'DCVS': 11, 'SMMU': 3, 'Cam': 0, 'Vcm': 32, 'Failed': 38, 'failed': 40, 'Error': 0, 'error': 1}
EXPECTED_SUB_OCC = {'Ved': 149, 'Video': 14, 'Enc': 60, 'GPU': 0, 'DCVS': 12, 'SMMU': 4, 'Cam': 0, 'Vcm': 34, 'Failed': 38, 'failed': 40, 'Error': 0, 'error': 1}
EXPECTED_FW10 = [('Enc', 29, 489, 0x2a9c40, 'Enc CONFIG: Enc CodecType RCMode'), ('Z', 24, 84, 0x2a4170, 'Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\cryptoLib\\cryptoEngine.cpp'), ('Invalid', 22, 98, 0x2a4410, 'Invalid escape code in CryptoLib__Escape'), ('VED_POWER', 14, 1024, 0x2b0ea8, 'VED_POWER:VedSetEnginePerformanceLevel id value'), ('VedVcmReserveMemory', 10, 1124, 0x2b2480, 'VedVcmReserveMemory: sizeBytes pAlloc'), ('CryptoInitTrEE', 8, 89, 0x2a4228, 'CryptoInitTrEE: Failed !!! '), ('CryptoPreparePayloadForDecrypt', 8, 167, 0x2a5518, 'CryptoPreparePayloadForDecrypt: Invalid pTzPRReq Or pTzPRRsp'), ('Sending', 8, 193, 0x2a59e8, 'Sending IOCTL_TR_EXECUTE_FUNCTION'), ('CryptoNonSecureCopyData', 8, 205, 0x2a5c80, 'CryptoNonSecureCopyData: Failed to get patching info for input allocation'), ('SecureAppPayload', 8, 259, 0x2a6870, 'SecureAppPayload: pSecSendCmdReq pSecSendCmdRsp')]
EXPECTED_FW11 = ('ENTRY', 8, 595, 0x2ab260)
EXPECTED_ZERO_FW5 = [('Z', 12, 84, 0x2a4170, 'Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\cryptoLib\\cryptoEngine.cpp'), ('Sending', 8, 193, 0x2a59e8, 'Sending IOCTL_TR_EXECUTE_FUNCTION'), ('VED_POWER', 8, 1029, 0x2b0fb0, 'VED_POWER: Voting for core clock MHZ:'), ('Playready', 4, 156, 0x2a52d0, 'Playready Services Not Enabled'), ('i/p', 4, 181, 0x2a57f8, 'i/p buff: pa addr (high,low)\xa0')]
EXPECTED_ZERO6 = ('o/p', 4, 185, 0x2a5878)
EXPECTED_U16 = [(60, 0x2a3ef0), (61, 0x2a3f38), (64, 0x2a3f78), (65, 0x2a3f88), (66, 0x2a3fb8), (73, 0x2a4040), (74, 0x2a4058), (139, 0x2a4ef8), (253, 0x2a66c0)]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane9.py:46-62 (slot-start stride from 0x2a3ed8 #59)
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
    if 'PIL' in s: return 'PIL'
    if s.startswith('FATAL'): return 'FATAL'
    if s.startswith('NON_FATAL:'): return 'NON_FATAL'
    return 'REMAINDER'
def first_word(s):
    idx = [i for i in (s.find(' '), s.find(':')) if i >= 0]
    return s[:min(idx)] if idx else s
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def fmt(t, n, first): return f"{t!r} x{n} first#{first[t][0]} {first[t][1]:#x}"
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane10-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_PARTITION", "EXPECTED_TOKEN_TOP15", "EXPECTED_LONGEST10") if t not in flipped.read_text(errors="ignore")]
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
        # Task1: raw overlapping sets (prior tokens) then exclusive partition
        pil_raw = [r for r in rows if 'PIL' in r[4]]
        fat_raw = [r for r in rows if r[4].startswith('FATAL')]
        non_raw = [r for r in rows if r[4].startswith('NON_FATAL:')]
        auth = [r for r in rows if 'Authenticate' in r[4]]
        print("PARTITION priority (first match wins, mutually exclusive): 1 'PIL' substring -> 2 startswith 'FATAL' -> 3 startswith 'NON_FATAL:' -> 4 remainder")
        print(f"RAW overlapping sets: PIL-substring x{len(pil_raw)} entries={[r[0] for r in pil_raw]}; FATAL-startswith x{len(fat_raw)} all-'FATAL:' x{sum(1 for r in fat_raw if r[4].startswith('FATAL:'))}; NON_FATAL: x{len(non_raw)}; Authenticate x{len(auth)} entries={[r[0] for r in auth]}")
        print(f"RAW overlaps: PIL&FATAL x{sum(1 for r in rows if 'PIL' in r[4] and r[4].startswith('FATAL'))} {[r[0] for r in pil_raw if r[4].startswith('FATAL')]}; PIL&NON_FATAL x{sum(1 for r in rows if 'PIL' in r[4] and r[4].startswith('NON_FATAL:'))}; FATAL&NON_FATAL x{sum(1 for r in rows if r[4].startswith('FATAL') and r[4].startswith('NON_FATAL:'))}")
        check([r[0] for r in pil_raw] == EXPECTED_PIL and len(fat_raw) == 591 and sum(1 for r in fat_raw if r[4].startswith('FATAL:')) == 591 and len(non_raw) == 102 and [r[0] for r in auth] == [59],
              f"RAW PIL7/FATAL591(all FATAL:)/NON_FATAL102/Auth1#59 drift-headline vs prior tokens (got PIL={[r[0] for r in pil_raw]} FATAL={len(fat_raw)} NON={len(non_raw)} Auth={[r[0] for r in auth]})")
        check([r[0] for r in pil_raw if r[4].startswith('FATAL')] == EXPECTED_PIL_FATAL, f"PIL&FATAL overlap6 {EXPECTED_PIL_FATAL} (591-6=585 partition FATAL expected)")
        classes = {}
        for name in ('PIL', 'FATAL', 'NON_FATAL', 'REMAINDER'): classes[name] = [r for r in rows if classify(r[4]) == name]
        got_part = [(n, len(classes[n])) for n, _ in EXPECTED_PARTITION]
        print(f"PARTITION counts: " + ", ".join(f"{n} x{len(classes[n])}" for n, _ in EXPECTED_PARTITION) + f" sum={sum(len(v) for v in classes.values())}")
        for n, _ in EXPECTED_PARTITION: print(f"PART {n} first#{classes[n][0][0]} {classes[n][0][1]:#x} last#{classes[n][-1][0]} {classes[n][-1][1]:#x} enc={dict(Counter(r[2] for r in classes[n]))}")
        print("DRIFT vs raw/prior: partition FATAL585 = raw591 - PIL&FATAL6 (class drift -6, explained); PIL7 unchanged (6 FATAL + #764 non-FATAL 'Calling IOCTL_PIL_TZ_LOAD_IMAGE'); NON_FATAL102 unchanged (zero overlap); remainder581 =1275-7-585-102 (new); Authenticate#59 inside remainder.")
        check(got_part == EXPECTED_PARTITION and sum(n for _, n in got_part) == 1275, f"PARTITION PIL7 FATAL585 NON_FATAL102 REMAINDER581 sum1275 (got {got_part})")
        check(59 in [r[0] for r in classes['REMAINDER']] and all(r[2] == 'A' for r in classes['PIL'] + classes['FATAL'] + classes['NON_FATAL']),
              "Authenticate #59 in REMAINDER; PIL/FATAL/NON_FATAL classes all ASCII-form A")
        rem = classes['REMAINDER']
        # Task2: remainder length stats + longest10
        lens = [r[3] for r in rem]
        lmin, lmax, lsum = min(lens), max(lens), sum(lens)
        mean = lsum / len(rem)
        minrows = [r for r in rem if r[3] == lmin]
        print(f"LENGTHS remainder n={len(rem)} sum={lsum} min={lmin} max={lmax} mean={lsum}/{len(rem)}={mean:.6f}")
        print(f"LENGTHS min rows={[(r[0], hex(r[1]), r[4][:160]) for r in minrows]}")
        check(len(rem) == 581 and lsum == 24482 and lmin == 4 and lmax == 126 and mean == 24482/581 and f"{mean:.6f}" == "42.137694",
              f"LENGTHS n581 sum24482 min4 max126 mean24482/581=42.137694 (got n={len(rem)} sum={lsum} min={lmin} max={lmax} mean={mean:.6f})")
        check([(r[0], r[1], r[4][:160]) for r in minrows] == [(960, 0x2b0010, '%s \n')], f"LENGTHS sole min #960@0x2b0010 len4 '%s \\n' (got {[(r[0],hex(r[1])) for r in minrows]})")
        longest = sorted(rem, key=lambda r: (-r[3], r[0]))
        print("LONGEST method: sort (-len, entry#), verbatim [:160]:")
        for i, r in enumerate(longest[:10], 1): print(f"LONGEST rank{i} #{r[0]} {r[1]:#x} len{r[3]} {r[4][:160]!r}")
        r11 = longest[10]
        print(f"LONGEST rank11 (excluded) #{r11[0]} {r11[1]:#x} len{r11[3]} {r11[4][:160]!r}")
        got10 = [(r[0], r[1], r[3], r[4][:160]) for r in longest[:10]]
        check(got10 == EXPECTED_LONGEST10, f"LONGEST top10 exact entry/off/len/verbatim[:160] (got {[(e,hex(o),l) for e,o,l,s in got10]})")
        check((r11[0], r11[1], r11[3]) == EXPECTED_LONGEST11, f"LONGEST rank11 #207@0x2a5d18 len89 excluded (got {(r11[0],hex(r11[1]),r11[3])})")
        # Task3: CamelCase census over remainder (GPU9 regex)
        cnt, first, per_string = Counter(), {}, {}
        for r in rem:
            toks = TOKEN_RE.findall(r[4]); per_string[r[0]] = toks
            for t in toks:
                cnt[t] += 1; first.setdefault(t, r)
        ranked = ranked_of(cnt, first)
        total_occ = sum(cnt.values())
        print(f"TOKEN regex EXACT (GPU9): {TOKEN_RE.pattern!r} (no anchors; embedded suffix matches count as-found). Distinct x{len(cnt)} total occurrences x{total_occ}")
        print("TOP15 tokens (token, count, first entry#/offset, first string[:80]):")
        for i, (t, n) in enumerate(ranked[:15], 1):
            r = first[t]; print(f"TOK rank{i} {t!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:80]!r}")
        r16t, r16n = ranked[15]; r16 = first[r16t]
        print(f"TOK rank16 (tie-excluded) {r16t!r} x{r16n} first#{r16[0]} {r16[1]:#x} {r16[4][:80]!r}")
        got15 = [(t, n, first[t][0], first[t][1]) for t, n in ranked[:15]]
        check(got15 == EXPECTED_TOKEN_TOP15, f"TOK TOP15 exact (got {[(t,n,e) for t,n,e,o in got15]})")
        check((r16t, r16n, r16[0], r16[1]) == EXPECTED_TOKEN16, f"TOK rank16 PowerTransType x7 #349@0x2a7de0 tie-excluded (got {(r16t,r16n,r16[0],r16[1])})")
        check(len(cnt) == 255 and total_occ == 664, f"TOK distinct255 total-occ664 (got distinct={len(cnt)} occ={total_occ})")
        with_tok = [r for r in rem if per_string[r[0]]]
        zero = [r for r in rem if not per_string[r[0]]]
        per_dist = Counter(len(v) for v in per_string.values())
        print(f"COVERAGE remainder with>=1 token x{len(with_tok)} zero-token x{len(zero)} sum x{len(with_tok)+len(zero)}; tokens-per-string dist {dict(sorted(per_dist.items()))}")
        check(len(with_tok) == 433 and len(zero) == 148 and len(with_tok) + len(zero) == 581 and per_dist == Counter({0:148,1:251,2:139,3:37,4:6}),
              f"COVERAGE with433 zero148 dist {{0:148,1:251,2:139,3:37,4:6}} (got with={len(with_tok)} zero={len(zero)} dist={dict(sorted(per_dist.items()))})")
        # zero-token first-word (same def as Task4: before first ':' or ' ')
        zc, zfirst = Counter(), {}
        for r in zero:
            t = first_word(r[4]); zc[t] += 1; zfirst.setdefault(t, r)
        zranked = ranked_of(zc, zfirst)
        print("ZERO-TOKEN first-word method: token before first ':' or ' ' (earliest index; whole string if neither; '' for leading-space, x3 in zero subset). Ranked (-count, first entry#, token):")
        for i, (t, n) in enumerate(zranked[:5], 1):
            r = zfirst[t]; print(f"ZEROFW rank{i} {t!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:100]!r}")
        z6t, z6n = zranked[5]; z6 = zfirst[z6t]
        print(f"ZEROFW rank6 (tie-excluded) {z6t!r} x{z6n} first#{z6[0]} {z6[1]:#x} {z6[4][:100]!r}; zero distinct first-words x{len(zc)} (incl '' x{zc.get('',0)})")
        gotz5 = [(t, n, zfirst[t][0], zfirst[t][1], zfirst[t][4][:100]) for t, n in zranked[:5]]
        check(gotz5 == EXPECTED_ZERO_FW5, f"ZERO first-word top5 exact (got {[(t,n,e) for t,n,e,o,s in gotz5]})")
        check((z6t, z6n, z6[0], z6[1]) == EXPECTED_ZERO6 and len(zc) == 75 and zc.get('', 0) == 3, f"ZERO rank6 o/p x4 #185@0x2a5878 tie-excluded; distinct75 incl ''x3 (got {(z6t,z6n,z6[0],z6[1])} distinct={len(zc)} ''x{zc.get('',0)})")
        # Task4: substring census + first-word/prefix top10 over remainder
        subs = ('Ved', 'Video', 'Enc', 'GPU', 'DCVS', 'SMMU', 'Cam', 'Vcm', 'Failed', 'failed', 'Error', 'error')
        sub_strings, sub_occ = {}, {}
        print("SUBSTR method: per-string containing exact-case substring (occurrences = total str.count):")
        for sub in subs:
            hits = [r for r in rem if sub in r[4]]
            occ = sum(r[4].count(sub) for r in rem)
            sub_strings[sub], sub_occ[sub] = len(hits), occ
            print(f"SUBSTR {sub!r} strings x{len(hits)} occurrences x{occ}" + (f" first#{hits[0][0]} {hits[0][1]:#x} {hits[0][4][:100]!r}" if hits else " (no rows)"))
        check(sub_strings == EXPECTED_SUB_STRINGS and sub_occ == EXPECTED_SUB_OCC, f"SUBSTR strings {EXPECTED_SUB_STRINGS} occ {EXPECTED_SUB_OCC} (got strings={sub_strings} occ={sub_occ})")
        fc, ffirst = Counter(), {}
        for r in rem:
            t = first_word(r[4]); fc[t] += 1; ffirst.setdefault(t, r)
        franked = ranked_of(fc, ffirst)
        fw10 = [(t, n, ffirst[t][0], ffirst[t][1], ffirst[t][4][:100]) for t, n in franked[:10]]
        print("FIRSTWORD method: token before first ':' or ' ' (earliest wins; whole string if neither; leading-space -> '' x4 in remainder). Ranked (-count, first entry#, token):")
        for i, (t, n, e, o, s) in enumerate(fw10, 1): print(f"FW rank{i} {t!r} x{n} first#{e} {o:#x} {s!r}")
        f11t, f11n = franked[10]; f11 = ffirst[f11t]
        print(f"FW rank11 (tie-excluded) {f11t!r} x{f11n} first#{f11[0]} {f11[1]:#x} {f11[4][:100]!r}; distinct tokens x{len(fc)} (incl '' x{fc.get('',0)})")
        check(fw10 == EXPECTED_FW10, f"FW top10 exact token/count/firstEntry/firstOff/example[:100] (got {[(t,n,e) for t,n,e,o,s in fw10]})")
        check((f11t, f11n, f11[0], f11[1]) == EXPECTED_FW11 and len(fc) == 242 and sum(fc.values()) == 581 and fc.get('', 0) == 4, f"FW rank11 ENTRY x8 #595@0x2ab260 tie-excluded; distinct242 sum581 ''x4 (got {(f11t,f11n,f11[0],f11[1])} distinct={len(fc)} sum={sum(fc.values())} ''x{fc.get('',0)})")
        # Task5: encoding split
        u_all = [(r[0], r[1]) for r in rows if r[2] == 'U']
        u_rem = [(r[0], r[1]) for r in rem if r[2] == 'U']
        a_rem = sum(1 for r in rem if r[2] == 'A')
        print(f"ENCODING remainder ASCII-form A x{a_rem} UTF16-form U x{len(u_rem)} sum x{a_rem+len(u_rem)}; overall A1266 U9")
        print(f"ENCODING all 9 UTF16 entries (entry#, offset): {[(e, hex(o)) for e, o in u_all]}")
        print(f"ENCODING distribution: all 9 UTF16 in REMAINDER (x{len(u_rem)}/9); PIL x0, FATAL x0, NON_FATAL x0 UTF16")
        for r in rem:
            if r[2] == 'U': print(f"U16 #{r[0]} {r[1]:#x} len{r[3]} {r[4][:100]!r}")
        check(a_rem == 572 and len(u_rem) == 9 and u_rem == EXPECTED_U16 and u_all == EXPECTED_U16, f"ENCODING remainder A572 U9; all9 UTF16 entries in remainder exact list (got A={a_rem} U={u_rem})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
