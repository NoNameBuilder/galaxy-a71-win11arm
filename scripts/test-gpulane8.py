#!/usr/bin/env python3
"""GPULANE8 harness: DXKM sha MATCH GPULANE7; re-walk #59-1333 FATAL x591,
NOFUNC x485 (no ':' at s[6:], i.e. no second colon after 'FATAL:') structure
census: pos5 char dist, first-word top15, separator + colon-later split,
subsystem substring counts, longest5. Stdlib only, nice -n 10, <=60s.
Scratch tmp/phase-gpulane8/ self-cleaned all modes. NO audit doc for this lane.
Seed: --seed flips sha prefix 02b3e5ab in a tmp copy of this script -> FAIL rc1 (expected).
Walk basis (quoted): scripts/test-gpulane7.py:59-75 stride_beyond, slot-start stride
  from 0x2a3ed8 (#59), U if data[off] printable and next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U. Same as test-gpulane7.py:59-75.
NOFUNC def (GPULANE7 func_token None): startswith 'FATAL:' (all x591 asserted)
  and s.find(':',6)<0. Token-bearing = find(':',6)>=0 (x106).
Pos5: char at index5 (immediately after 'FATAL'), Counter over NOFUNC, repr quoted.
First-word def: rest=s[5:].lstrip(': '), token=rest.split(' ',1)[0] ('' if rest
  empty). Leading separators class stated: run of ':' and/or ' ' stripped from
  s[5:] (any order/count). Sole case affected: #341 'FATAL: Returning...'
  (s[6]==' '), naive s[6:].split(' ')[0]=='' x1 vs this def 'Returning' x1;
  top15 identical under both (asserted via naive-empty/Returning checks).
  Ranked (-count, first entry#); example = first string verbatim [:100].
Separators: ' - ' strings-containing over whole string (==over s[6:], asserted);
  ': ' PRIMARY later scope = in s[6:] (after 'FATAL:' prefix); whole-string
  ': ' also reported (prefix colon at index5 + space, #341 only).
Colon-later: any ':' in s[6:] vs none in s[6:]; colon-count dists for s[6:] and
  whole string. NOTE: by NOFUNC def colon-in-s[6:] is excluded, so a nonzero
  colon-later subpopulation is impossible within NOFUNC (asserted degenerate).
Subsystem: strings containing exact-case substring (per-string count, not
  occurrences; occurrences also printed/asserted). Longest: sort (-len, entry#)."""
import hashlib, pathlib, shutil, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane8"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
# first-word top15 (token, count, first entry#, first offset, first string[:100]); ranked (-count, first entry#)
EXPECTED_FW15 = [('Failed', 62, 289, 0x2a6ef8, 'FATAL:Failed to allocate pSessionPropScratchBuf in VedStartEngine'), ('Unknown', 22, 284, 0x2a6e10, 'FATAL:Unknown engine handle in VedStartEngine'), ('Missing', 20, 280, 0x2a6d48, 'FATAL:Missing parameters to VedStartEngine'), ('Invalid', 20, 430, 0x2a9128, 'FATAL:Invalid register offset in VED_HWIO_OUT'), ('RegisterInterfaceCb', 10, 293, 0x2a7028, 'FATAL:RegisterInterfaceCb failed for hPilInterface in VedStartEngine'), ('ActivateInterfaceCb', 10, 295, 0x2a70c8, 'FATAL:ActivateInterfaceCb failed for hPilInterface in VedStartEngine'), ('CalcYUVBufferReq', 10, 583, 0x2ab000, 'FATAL:CalcYUVBufferReq failed'), ('VedSmmuSetState', 8, 781, 0x2ad7d8, 'FATAL:VedSmmuSetState failed in VedInitVideoCore '), ('Fatal', 6, 313, 0x2a7588, 'FATAL:Fatal video engine error VedStartEngine'), ('Incorrect', 6, 524, 0x2aa258, 'FATAL:Incorrect i/p Height Width set.'), ('HW', 6, 530, 0x2aa398, "FATAL:HW doesn't support scaling. Output size out of allowed range."), ('SetActiveCb', 6, 630, 0x2ab8f8, 'FATAL:SetActiveCb failed'), ('VedEscSetTimestampStore', 6, 694, 0x2ac658, 'FATAL:VedEscSetTimestampStore could not allocate MDL '), ('VedInitVideoCore', 4, 305, 0x2a7398, 'FATAL:VedInitVideoCore failed in VedStartEngine'), ('VedUpdateVenusImgVersSmem', 4, 307, 0x2a7408, 'FATAL:VedUpdateVenusImgVersSmem failed in VedStartEngine')]
EXPECTED_FW16 = ('VedDeInitVideoCore', 4, 354, 0x2a7f18)
EXPECTED_SUB_STRINGS = {'Ved': 274, 'Enc': 20, 'GPU': 0, 'DCVS': 0, 'SMMU': 2, 'Cam': 0, 'Video': 70}
EXPECTED_SUB_OCC = {'Ved': 360, 'Enc': 20, 'GPU': 0, 'DCVS': 0, 'SMMU': 2, 'Cam': 0, 'Video': 70}
EXPECTED_LONGEST5 = [(1241, 0x2b3d78, 112, 'FATAL:UnregisterInterfaceCb' + ' ' * 33 + 'hTZInterface failed in VedTrEEDeInit 0x%.8x 0x%.8x \n'), (1282, 0x2b46f8, 109, 'FATAL:TZ_VIDEO_STATE_RESUME failed' + ' ' * 31 + 'pWarmbootRes->ret ntStatus \n 0x%.8x 0x%.8x \n'), (937, 0x2af940, 105, 'FATAL:HFI_CMD_SYS_SET_PROPERTY failed in VedCheckAndEnablePowerPlane for <property><flag> 0x%.8x 0x%.8x \n'), (1284, 0x2b47c8, 105, 'FATAL:TZ_MEM_PROTECT_VIDEO_VAR failed' + ' ' * 26 + 'pvidVarRes->ret ntStatus \n 0x%.8x 0x%.8x \n'), (964, 0x2b00f8, 104, 'FATAL:UnregisterInterfaceCb' + ' ' * 10 + 'hGlinkInterface failed in VedUpdateVenusImgVersSmem 0x%.8x 0x%.8x \n')]
EXPECTED_LONGEST_HITS = {1241: ['Ved'], 1282: [], 937: ['Ved'], 1284: [], 964: ['Ved']}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane7.py:59-75 (slot-start stride from 0x2a3ed8 #59)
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
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane8-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_FW15", "EXPECTED_LONGEST5") if t not in flipped.read_text(errors="ignore")]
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
        # Task1: FATAL-startswith set + NOFUNC re-derived
        all_start = [r for r in rows if r[4].startswith('FATAL')]
        nofunc = [r for r in all_start if r[4].find(':', 6) < 0]
        bearing = [r for r in all_start if r[4].find(':', 6) >= 0]
        print(f"FATAL startswith x{len(all_start)} all-startswith-'FATAL:' x{sum(1 for r in all_start if r[4].startswith('FATAL:'))} NOFUNC(no ':' in s[6:]) x{len(nofunc)} token-bearing(second colon) x{len(bearing)}")
        print(f"NOFUNC first #{nofunc[0][0]} {nofunc[0][1]:#x} {nofunc[0][4][:100]!r}")
        check(len(all_start) == 591 and sum(1 for r in all_start if r[4].startswith('FATAL:')) == 591, "FATAL startswith x591 all 'FATAL:' (drift headline if differs)")
        check(len(nofunc) == 485 and len(bearing) == 106 and len(nofunc) + len(bearing) == 591, f"NOFUNC x485 token-bearing x106 sum591 (got nofunc={len(nofunc)} bearing={len(bearing)})")
        # Task2a: pos5 char distribution over NOFUNC
        pos5 = Counter(r[4][5] if len(r[4]) > 5 else '<EOF>' for r in nofunc)
        print("POS5 method: char at index5 (after 'FATAL') over NOFUNC, counts per distinct char, repr quoted:")
        for ch, n in sorted(pos5.items(), key=lambda kv: (-kv[1], kv[0])): print(f"POS5 {ch!r} x{n}")
        check(pos5 == Counter({':': 485}), f"POS5 dist {{':':485}} only (got {dict(pos5)})")
        check(all(len(r[4]) > 5 for r in nofunc), "POS5 all NOFUNC len>5 (no EOF-truncated pos5)")
        # Task2b: first-word token top15
        fc, ffirst = Counter(), {}
        for r in nofunc:
            t = first_word(r[4]); fc[t] += 1; ffirst.setdefault(t, r)
        ranked = sorted(fc.items(), key=lambda kv: (-kv[1], ffirst[kv[0]][0]))
        fw15 = [(t, n, ffirst[t][0], ffirst[t][1], ffirst[t][4][:100]) for t, n in ranked[:15]]
        print("FIRSTWORD method: rest=s[5:].lstrip(': ') [leading separators class = ':'/' ' run]; token=rest.split(' ',1)[0]. Ranked (-count, first entry#):")
        for i, (t, n, e, o, s) in enumerate(fw15, 1): print(f"FW rank{i} {t!r} x{n} first#{e} {o:#x} {s!r}")
        r16 = ranked[15]; rr = ffirst[r16[0]]
        print(f"FW rank16 (tie-break excluded) {r16[0]!r} x{r16[1]} first#{rr[0]} {rr[1]:#x} {rr[4][:100]!r}; distinct tokens x{len(fc)}")
        naive_empty = [r for r in nofunc if r[4][6:].split(' ')[0] == '']
        space6 = [r for r in nofunc if len(r[4]) > 6 and r[4][6] == ' ']
        print(f"FW leading-sep sole case: s[6]==' ' rows={[(r[0], hex(r[1])) for r in space6]} naive-empty x{len(naive_empty)} {[r[0] for r in naive_empty]}; 'Returning' x{fc.get('Returning',0)} first#{ffirst['Returning'][0] if 'Returning' in ffirst else '-'}")
        check(fw15 == EXPECTED_FW15, f"FW top15 exact token/count/firstEntry/firstOff/example[:100] (got {[(t,n,e) for t,n,e,o,s in fw15]})")
        check(len(fc) == 138 and sum(fc.values()) == 485 and '' not in fc, f"FW distinct138 sum485 no-empty-token (got distinct={len(fc)} sum={sum(fc.values())})")
        check((r16[0], r16[1], rr[0], rr[1]) == EXPECTED_FW16, f"FW rank16 VedDeInitVideoCore x4 #354@0x2a7f18 tie-excluded (got {(r16[0], r16[1], rr[0], rr[1])})")
        check([r[0] for r in space6] == [341] and [r[0] for r in naive_empty] == [341] and fc.get('Returning', 0) == 1 and ffirst['Returning'][0] == 341 and ffirst['Returning'][4] == 'FATAL: Returning with core in unrecoverable state', "FW leading-sep #341 sole s[6]==' ': naive '' x1 -> stated-def 'Returning' x1")
        # Task3: separator census + colon-later split
        dash_whole = [r for r in nofunc if ' - ' in r[4]]
        dash_later = [r for r in nofunc if ' - ' in r[4][6:]]
        cs_later = [r for r in nofunc if ': ' in r[4][6:]]
        cs_whole = [r for r in nofunc if ': ' in r[4]]
        print(f"SEP ' - ' (space-dash-space) whole x{len(dash_whole)} after-prefix s[6:] x{len(dash_later)}; ': ' (colon-space) after-prefix s[6:] x{len(cs_later)} whole-string x{len(cs_whole)} whole-entries={[r[0] for r in cs_whole]}")
        for r in cs_whole: print(f"SEP ': ' whole #{r[0]} {r[1]:#x} index{r[4].find(': ')} {r[4][:100]!r} (prefix colon at index5 + space at index6; sole whole-string hit)")
        any_colon_after = [r for r in nofunc if ':' in r[4][6:]]
        zero_colon_after = [r for r in nofunc if ':' not in r[4][6:]]
        colon_after_dist = Counter(r[4][6:].count(':') for r in nofunc)
        colon_whole_dist = Counter(r[4].count(':') for r in nofunc)
        colon_positions = [(r[0], r[4].find(':')) for r in any_colon_after[:5]]
        print(f"COLON-LATER any ':' in s[6:] x{len(any_colon_after)} vs zero-colon-in-s[6:] x{len(zero_colon_after)}; s[6:] colon-count dist {dict(sorted(colon_after_dist.items()))}; whole-string colon-count dist {dict(sorted(colon_whole_dist.items()))}; later-colon positions (first5) {colon_positions}")
        print("COLON-LATER verdict: split degenerate 0/485 by definition (NOFUNC = no ':' in s[6:]); whole-string colon is exactly the single prefix ':' x485. No hidden later-colon subpopulation exists inside NOFUNC.")
        check(len(dash_whole) == 0 and len(dash_later) == 0, "SEP ' - ' x0 whole and after-prefix")
        check(len(cs_later) == 0 and len(cs_whole) == 1 and cs_whole[0][0] == 341 and cs_whole[0][4].find(': ') == 5, "SEP ': ' after-prefix x0; whole x1 #341 @index5 (prefix colon+space)")
        check(len(any_colon_after) == 0 and len(zero_colon_after) == 485 and colon_after_dist == Counter({0: 485}) and colon_whole_dist == Counter({1: 485}), "COLON-LATER any-in-s[6:] x0 zero x485; s[6:] count-dist {0:485}; whole count-dist {1:485}")
        # Task4a: subsystem substring counts in NOFUNC (exact case as listed)
        subs = ('Ved', 'Enc', 'GPU', 'DCVS', 'SMMU', 'Cam', 'Video')
        sub_strings, sub_occ = {}, {}
        print("SUBSYS method: per-string containing exact-case substring (occurrences = total str.count):")
        for sub in subs:
            hits = [r for r in nofunc if sub in r[4]]
            occ = sum(r[4].count(sub) for r in nofunc)
            sub_strings[sub], sub_occ[sub] = len(hits), occ
            print(f"SUBSYS {sub!r} strings x{len(hits)} occurrences x{occ}" + (f" first#{hits[0][0]} {hits[0][1]:#x} {hits[0][4][:100]!r}" if hits else " (no rows)"))
        check(sub_strings == EXPECTED_SUB_STRINGS and sub_occ == EXPECTED_SUB_OCC, f"SUBSYS strings {EXPECTED_SUB_STRINGS} occ {EXPECTED_SUB_OCC} (got strings={sub_strings} occ={sub_occ})")
        # Task4b: longest5 + subsystem carry
        longest = sorted(nofunc, key=lambda r: (-r[3], r[0]))
        top5 = longest[:5]
        got5 = [(r[0], r[1], r[3], r[4][:160]) for r in top5]
        print("LONGEST method: sort (-len, entry#), verbatim [:160]:")
        for r in top5:
            hits = [s for s in subs if s in r[4]]
            print(f"LONGEST #{r[0]} {r[1]:#x} len{r[3]} subsys-hits={hits} {r[4][:160]!r}")
        r6 = longest[5]
        print(f"LONGEST rank6 (excluded) #{r6[0]} {r6[1]:#x} len{r6[3]} {r6[4][:160]!r} (len104 tie with rank5 #964, entry# order cuts top5)")
        got_hits = {r[0]: [s for s in subs if s in r[4]] for r in top5}
        check(got5 == EXPECTED_LONGEST5, f"LONGEST top5 exact entry/off/len/verbatim[:160] (got {[(e,hex(o),l) for e,o,l,s in got5]})")
        check(got_hits == EXPECTED_LONGEST_HITS and sum(1 for v in got_hits.values() if v) == 3, f"LONGEST subsystem carry: 3/5 carry 'Ved' only (#1241/#937/#964), #1282/#1284 none (got {got_hits})")
        check((r6[0], r6[1], r6[3]) == (1312, 0x2b4ec8, 104), f"LONGEST rank6 #1312@0x2b4ec8 len104 tie-excluded (got {(r6[0], hex(r6[1]), r6[3])})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
