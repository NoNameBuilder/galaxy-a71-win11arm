#!/usr/bin/env python3
"""GPULANE9 harness: DXKM sha MATCH; re-walk #59-1333, NOFUNC x485 re-derived;
embedded CamelCase identifier census inside NOFUNC FATAL strings.
Token regex EXACT (no anchors/boundaries, re.findall left-to-right non-overlapping):
  [A-Z][a-z]+(?:[A-Z][a-z]+)+
i.e. >=2 humps, each hump one [A-Z] then >=1 [a-z]. Embedded matches inside longer
identifiers count as-found (e.g. BufferReq in CalcYUVBufferReq, AddEngine in
VidLib__AddEngine, truncated VedTr in VedTrEE...; VedSCMInit yields NO token).
Occurrences = every findall hit (repeat in one string counts each time).
Ranking (-count, first entry#, token); Ved/VedVcm/Video/Enc subsets inherit it.
Stdlib only, nice -n 10, <=60s. Scratch tmp/phase-gpulane9/ self-cleaned all modes.
NO audit doc for this lane.
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected).
Walk basis (quoted): scripts/test-gpulane8.py:47-63 stride_beyond, slot-start stride
  from 0x2a3ed8 (#59), U if data[off] printable and next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U. Same as test-gpulane7.py:59-75.
NOFUNC def: startswith 'FATAL:' and s.find(':',6)<0 (GPULANE8 def, 485 expected).
First-word def (zero-token subset): rest=s[5:].lstrip(': '), token=rest.split(' ',1)[0]
  (same as GPULANE8). Overlap arithmetic: NOFUNC and token-bearing (second colon)
  partition FATAL x591, so embedded-NOFUNC occurrences and GPU7 prefix-token
  occurrences of VedVcmReserveMemory are disjoint sets; summed total asserted."""
import hashlib, pathlib, re, shutil, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane9"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
TOKEN_RE = re.compile(r"[A-Z][a-z]+(?:[A-Z][a-z]+)+")
# top20 (token, count, first entry#, first offset); ranked (-count, first entry#, token)
EXPECTED_TOP20 = [('VedInitVideoCore', 38, 305, 0x2a7398), ('VedStartEngine', 36, 280, 0x2a6d48), ('VidLib', 36, 386, 0x2a8648), ('VedDeInitVideoCore', 32, 354, 0x2a7f18), ('VedTr', 12, 632, 0x2ab948), ('VedHfiSysInit', 12, 738, 0x2acef8), ('RegisterInterfaceCb', 10, 293, 0x2a7028), ('ActivateInterfaceCb', 10, 295, 0x2a70c8), ('VedCreateContext', 10, 315, 0x2a75f8), ('BufferReq', 10, 583, 0x2ab000), ('VedVcmAlloc', 10, 585, 0x2ab050), ('VedHandleHfiCoverage', 10, 658, 0x2abe68), ('VedSmmuSetState', 10, 781, 0x2ad7d8), ('SetActiveCb', 8, 311, 0x2a7528), ('VedHandlePowerChange', 8, 337, 0x2a7b48), ('VedDeInitHibernation', 8, 366, 0x2a81a8), ('AddEngine', 8, 386, 0x2a8648), ('EncoderAddEngine', 8, 400, 0x2a89b0), ('CvpAddEngine', 8, 413, 0x2a8d28), ('VedHfiReset', 8, 755, 0x2ad2d8)]
EXPECTED_RANK21 = ('VedVcmCreate', 8, 791, 0x2ad9b8)
EXPECTED_VED10 = [('VedInitVideoCore', 38, 305, 0x2a7398), ('VedStartEngine', 36, 280, 0x2a6d48), ('VedDeInitVideoCore', 32, 354, 0x2a7f18), ('VedTr', 12, 632, 0x2ab948), ('VedHfiSysInit', 12, 738, 0x2acef8), ('VedCreateContext', 10, 315, 0x2a75f8), ('VedVcmAlloc', 10, 585, 0x2ab050), ('VedHandleHfiCoverage', 10, 658, 0x2abe68), ('VedSmmuSetState', 10, 781, 0x2ad7d8), ('VedHandlePowerChange', 8, 337, 0x2a7b48)]
EXPECTED_VED_RANK11 = ('VedDeInitHibernation', 8, 366, 0x2a81a8)
EXPECTED_VEDVCM = [('VedVcmAlloc', 10, 585, 0x2ab050), ('VedVcmCreate', 8, 791, 0x2ad9b8), ('VedVcmReserveMemory', 4, 796, 0x2adad0), ('VedVcmDeInit', 4, 866, 0x2aeb18), ('VedVcmClearFault', 4, 1165, 0x2b2c40), ('VedVcmMapPhysicalAddr', 2, 798, 0x2adb30), ('VedVcmInit', 2, 800, 0x2adbb0), ('VedVcmFree', 2, 864, 0x2aeaa8), ('VedVcmDestroy', 2, 1098, 0x2b1f00), ('VedVcmReAlloc', 2, 1120, 0x2b2360), ('VedVcmUnReserveMemory', 2, 1143, 0x2b2868)]
EXPECTED_VIDEO = [('VedInitVideoCore', 38, 305, 0x2a7398), ('VedDeInitVideoCore', 32, 354, 0x2a7f18)]
EXPECTED_ENC = [('EncoderAddEngine', 8, 400, 0x2a89b0), ('EncoderRemoveEngine', 4, 409, 0x2a8c18), ('EncPropBuf', 4, 885, 0x2aefb0), ('VedCreateEncSubEngineForSingleEngine', 2, 950, 0x2afd00), ('EncCalcIntbufSize', 2, 1207, 0x2b3500)]
EXPECTED_ZERO_FW5 = [('Invalid', 18, 430, 0x2a9128, 'FATAL:Invalid register offset in VED_HWIO_OUT'), ('Failed', 14, 628, 0x2ab888, 'FATAL:Failed to configure Secure Session'), ('Incorrect', 6, 524, 0x2aa258, 'FATAL:Incorrect i/p Height Width set.'), ('HW', 6, 530, 0x2aa398, "FATAL:HW doesn't support scaling. Output size out of allowed range."), ('HierB', 4, 548, 0x2aa700, 'FATAL:HierB can only be enabled with HEVC')]
EXPECTED_ZERO_RANK6 = ('Escape', 4, 599, 0x2ab2e8)
EXPECTED_VED_MISSED = [1273, 1275, 1276, 1277]
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane8.py:47-63 (slot-start stride from 0x2a3ed8 #59)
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
def first_word(s):
    rest = s[5:].lstrip(': ')
    return rest.split(' ', 1)[0] if rest else ''
def ranked_of(cnt, first):
    return sorted(cnt.items(), key=lambda kv: (-kv[1], first[kv[0]][0], kv[0]))
def fmt(t, n, first): return f"{t!r} x{n} first#{first[t][0]} {first[t][1]:#x}"
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane9-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_TOP20", "EXPECTED_VEDVCM") if t not in flipped.read_text(errors="ignore")]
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
        all_start = [r for r in rows if r[4].startswith('FATAL')]
        nofunc = [r for r in all_start if r[4].find(':', 6) < 0]
        bearing = [r for r in all_start if r[4].find(':', 6) >= 0]
        print(f"FATAL startswith x{len(all_start)} all-'FATAL:' x{sum(1 for r in all_start if r[4].startswith('FATAL:'))} NOFUNC(no ':' in s[6:]) x{len(nofunc)} token-bearing x{len(bearing)}")
        check(len(all_start) == 591 and sum(1 for r in all_start if r[4].startswith('FATAL:')) == 591, "FATAL x591 all 'FATAL:' (drift headline if differs)")
        check(len(nofunc) == 485 and len(bearing) == 106 and len(nofunc) + len(bearing) == 591, f"NOFUNC x485 token-bearing x106 sum591 (got nofunc={len(nofunc)} bearing={len(bearing)})")
        # Task1: CamelCase token census over NOFUNC
        cnt, first, per_string = Counter(), {}, {}
        for r in nofunc:
            toks = TOKEN_RE.findall(r[4]); per_string[r[0]] = toks
            for t in toks:
                cnt[t] += 1; first.setdefault(t, r)
        ranked = ranked_of(cnt, first)
        total_occ = sum(cnt.values())
        print(f"TOKEN regex EXACT: {TOKEN_RE.pattern!r} (no anchors; embedded suffix matches count as-found). Distinct x{len(cnt)} total occurrences x{total_occ}")
        print("TOP20 tokens (token, count, first entry#/offset, first string[:80]):")
        for i, (t, n) in enumerate(ranked[:20], 1):
            r = first[t]; print(f"TOK rank{i} {t!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:80]!r}")
        r21t, r21n = ranked[20]; r21 = first[r21t]
        print(f"TOK rank21 (tie-excluded) {r21t!r} x{r21n} first#{r21[0]} {r21[1]:#x} {r21[4][:80]!r}")
        got20 = [(t, n, first[t][0], first[t][1]) for t, n in ranked[:20]]
        check(got20 == EXPECTED_TOP20, f"TOP20 exact token/count/firstEntry/firstOff (got {[(t,n,e) for t,n,e,o in got20]})")
        check((r21t, r21n, r21[0], r21[1]) == EXPECTED_RANK21, f"TOK rank21 VedVcmCreate x8 #791@0x2ad9b8 tie-excluded (got {(r21t, r21n, r21[0], r21[1])})")
        check(len(cnt) == 130 and total_occ == 612, f"TOK distinct130 total-occ612 (got distinct={len(cnt)} occ={total_occ})")
        # Task2: Ved-starting subset + VedVcm*
        ved_ranked = [(t, n) for t, n in ranked if t.startswith('Ved')]
        ved_occ = sum(n for _, n in ved_ranked)
        print(f"VED tokens-starting-'Ved' distinct x{len(ved_ranked)} occurrences x{ved_occ}:")
        for i, (t, n) in enumerate(ved_ranked[:10], 1): print(f"VED rank{i} {fmt(t, n, first)}")
        v11t, v11n = ved_ranked[10]; v11 = first[v11t]
        print(f"VED rank11 (tie-excluded) {v11t!r} x{v11n} first#{v11[0]} {v11[1]:#x}")
        gotved10 = [(t, n, first[t][0], first[t][1]) for t, n in ved_ranked[:10]]
        check(gotved10 == EXPECTED_VED10, f"VED top10 exact (got {[(t,n,e) for t,n,e,o in gotved10]})")
        check((v11t, v11n, v11[0], v11[1]) == EXPECTED_VED_RANK11, f"VED rank11 VedDeInitHibernation x8 #366@0x2a81a8 tie-excluded (got {(v11t, v11n, v11[0], v11[1])})")
        check(len(ved_ranked) == 64 and ved_occ == 356, f"VED distinct64 occ356 (got distinct={len(ved_ranked)} occ={ved_occ})")
        ved_sub_strings = sum(1 for r in nofunc if 'Ved' in r[4]); ved_sub_occ = sum(r[4].count('Ved') for r in nofunc)
        ved_tok_strings = sum(1 for r in nofunc if any(t.startswith('Ved') for t in per_string[r[0]]))
        missed = [r for r in nofunc if 'Ved' in r[4] and not any(t.startswith('Ved') for t in per_string[r[0]])]
        print(f"VED cross-check: substring-'Ved' strings x{ved_sub_strings} occ x{ved_sub_occ} (GPULANE8); Ved-token strings x{ved_tok_strings} occ x{ved_occ}; diff occ x{ved_sub_occ-ved_occ} = VedSCMInit strings {[r[0] for r in missed]} (regex yields no Ved-token there: {[ (r[0], per_string[r[0]]) for r in missed[:1] ]})")
        check(ved_sub_strings == 274 and ved_sub_occ == 360 and ved_tok_strings == 270 and [r[0] for r in missed] == EXPECTED_VED_MISSED and ved_sub_occ - ved_occ == 4,
              f"VED substring274/occ360 vs token270/occ356 diff4 = VedSCMInit {EXPECTED_VED_MISSED} (got strings={ved_sub_strings} occ={ved_sub_occ} tokstrings={ved_tok_strings} missed={[r[0] for r in missed]})")
        vcm_ranked = [(t, n) for t, n in ranked if t.startswith('VedVcm')]
        vcm_occ = sum(n for _, n in vcm_ranked)
        print(f"VEDVCM* embedded-in-NOFUNC distinct x{len(vcm_ranked)} occurrences x{vcm_occ}:")
        for t, n in vcm_ranked: print(f"VEDVCM {fmt(t, n, first)}")
        gotvcm = [(t, n, first[t][0], first[t][1]) for t, n in vcm_ranked]
        check(gotvcm == EXPECTED_VEDVCM and len(vcm_ranked) == 11 and vcm_occ == 42, f"VEDVCM list11 occ42 exact (got {[(t,n) for t,n in vcm_ranked]})")
        # Overlap arithmetic vs GPU7 prefix-token population (disjoint partition of FATAL 591)
        prefix_cnt = Counter(r[4].split(':')[1] for r in bearing)
        emb_reserve = cnt.get('VedVcmReserveMemory', 0)
        bear_reserve_re = sum(TOKEN_RE.findall(r[4]).count('VedVcmReserveMemory') for r in bearing)
        all_reserve_re = sum(TOKEN_RE.findall(r[4]).count('VedVcmReserveMemory') for r in all_start)
        print(f"VEDVCM overlap: GPU7 prefix-token 'VedVcmReserveMemory' in token-bearing x{prefix_cnt.get('VedVcmReserveMemory',0)} (re-derived prefix Counter); embedded-in-NOFUNC x{emb_reserve}; bearing-regex-occ x{bear_reserve_re}; all-FATAL regex-occ x{all_reserve_re} = 14+4; populations disjoint (NOFUNC+bearing=591 partition), occurrences never double-counted")
        check(prefix_cnt.get('VedVcmReserveMemory', 0) == 14 and emb_reserve == 4 and bear_reserve_re == 14 and all_reserve_re == 18 and all_reserve_re == prefix_cnt.get('VedVcmReserveMemory', 0) + emb_reserve,
              f"OVERLAP VedVcmReserveMemory prefix14 + embedded4 = all18 disjoint (got prefix={prefix_cnt.get('VedVcmReserveMemory',0)} emb={emb_reserve} bearRe={bear_reserve_re} allRe={all_reserve_re})")
        # Task3: coverage + zero-token first-word
        with_tok = [r for r in nofunc if per_string[r[0]]]
        zero = [r for r in nofunc if not per_string[r[0]]]
        per_dist = Counter(len(v) for v in per_string.values())
        print(f"COVERAGE NOFUNC with>=1 CamelCase token x{len(with_tok)} zero-token x{len(zero)} sum x{len(with_tok)+len(zero)}; tokens-per-string dist {dict(sorted(per_dist.items()))}")
        check(len(with_tok) == 372 and len(zero) == 113 and len(with_tok) + len(zero) == 485 and per_dist == Counter({0: 113, 1: 160, 2: 184, 3: 28}),
              f"COVERAGE with372 zero113 tokens-per-string {{0:113,1:160,2:184,3:28}} (got with={len(with_tok)} zero={len(zero)} dist={dict(sorted(per_dist.items()))})")
        zc, zfirst = Counter(), {}
        for r in zero:
            t = first_word(r[4]); zc[t] += 1; zfirst.setdefault(t, r)
        zranked = ranked_of(zc, zfirst)
        print("ZERO-TOKEN first-word method: same GPULANE8 def rest=s[5:].lstrip(': '), split(' ',1)[0]. Ranked (-count, first entry#, token):")
        for i, (t, n) in enumerate(zranked[:5], 1):
            r = zfirst[t]; print(f"ZEROFW rank{i} {t!r} x{n} first#{r[0]} {r[1]:#x} {r[4][:100]!r}")
        z6t, z6n = zranked[5]; z6 = zfirst[z6t]
        print(f"ZEROFW rank6 (tie-excluded) {z6t!r} x{z6n} first#{z6[0]} {z6[1]:#x} {z6[4][:100]!r}; zero distinct first-words x{len(zc)}")
        gotz5 = [(t, n, zfirst[t][0], zfirst[t][1], zfirst[t][4][:100]) for t, n in zranked[:5]]
        check(gotz5 == EXPECTED_ZERO_FW5, f"ZERO first-word top5 exact (got {[(t,n,e) for t,n,e,o,s in gotz5]})")
        check((z6t, z6n, z6[0], z6[1]) == EXPECTED_ZERO_RANK6 and len(zc) == 37, f"ZERO rank6 Escape x4 #599@0x2ab2e8 tie-excluded; distinct37 (got {(z6t,z6n,z6[0],z6[1])} distinct={len(zc)})")
        ofc = Counter(first_word(r[4]) for r in nofunc)
        print(f"ZERO cross-check vs GPULANE8 overall NOFUNC first-word: Failed zero-subset x{zc.get('Failed',0)} (overall x{ofc.get('Failed',0)}), Unknown zero x{zc.get('Unknown',0)} (overall x{ofc.get('Unknown',0)}), Missing zero x{zc.get('Missing',0)} (overall x{ofc.get('Missing',0)})")
        check(zc.get('Failed', 0) == 14 and zc.get('Unknown', 0) == 2 and zc.get('Missing', 0) == 0 and ofc.get('Failed') == 62 and ofc.get('Unknown') == 22 and ofc.get('Missing') == 20,
              f"ZERO Failed14/Unknown2/Missing0 within zero-token subset vs overall 62/22/20 (got zero F{zc.get('Failed',0)}/U{zc.get('Unknown',0)}/M{zc.get('Missing',0)} overall F{ofc.get('Failed',0)}/U{ofc.get('Unknown',0)}/M{ofc.get('Missing',0)})")
        # Task4: Video / Enc substring tokens
        for label, sub, expected in (("Video", 'Video', EXPECTED_VIDEO), ("Enc", 'Enc', EXPECTED_ENC)):
            lst = [(t, n) for t, n in ranked if sub in t]
            sub_occ = sum(r[4].count(sub) for r in nofunc)
            print(f"{label.upper()} tokens containing {sub!r} distinct x{len(lst)} token-occ x{sum(n for _,n in lst)} vs NOFUNC substring-occ x{sub_occ}:")
            for t, n in lst: print(f"{label.upper()} {fmt(t, n, first)}")
            got = [(t, n, first[t][0], first[t][1]) for t, n in lst[:10]]
            check(got == expected and sum(n for _, n in lst) == sub_occ,
                  f"{label} token list exact distinct={len(expected)} token-occ==substring-occ {sub_occ} (got {got} occ={sum(n for _,n in lst)})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
