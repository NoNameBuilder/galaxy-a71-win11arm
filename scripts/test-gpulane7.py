#!/usr/bin/env python3
"""GPULANE7 harness: DXKM sha MATCH GPULANE6; re-walk #59-1333, FATAL reconcile
(585 prefix-token other-only vs 591 startswith all), FATAL function-token census
top15 + NOFUNC, GMU-substring subset, VedVcmReserveMemory x10 pool + span,
NON first3 sample. Stdlib only, nice -n 10, <=60s.
Scratch tmp/phase-gpulane7/ self-cleaned all modes. NO audit doc for this lane.
Seed: --seed flips sha prefix 02b3e5ab in a tmp copy of this script -> FAIL rc1 (expected).
Walk basis (quoted): scripts/test-gpulane5.py:50-68 stride_beyond, slot-start stride
  from 0x2a3ed8 (#59), U if data[off] printable and next byte 0 else A to NUL;
  slot=align8(textlen+1) A / align8(2*len+2) U. Same as test-gpulane6.py:57-73.
Classify precedence (GPULANE5/6): Authenticate elif PIL elif Gmu elif
  FilterBw/TargetBusyPct/SampleRate else other.
Prefix-token method (GPULANE6): token before earliest index of any '::','_','(',':'
  (earliest wins); none -> NOPREFIX. GPULANE6 census scope was other x1267 only.
FATAL-prefixed (this lane): string startswith 'FATAL' over all #59-1333.
Function token: for FATAL-prefixed strings (all x591 also startswith 'FATAL:',
  asserted), token = text between leading 'FATAL:' and next ':'; no second
  colon -> NOFUNC class. Ranked (-count, first entry#).
GMU subset: substring exact case 'GMU' / 'Gmu' / 'gmu' separate; union = any form.
VedVcmReserveMemory x10 pool: GPU6 prefix method, prefix_of=='VedVcmReserveMemory'
  over other (non-FATAL strings starting 'VedVcmReserveMemory:'). Distinct from
  FATAL-token pool (token=='VedVcmReserveMemory', x14) asserted separately.
NON sample: prefix_of=='NON' over other; first 3 in walk order."""
import hashlib, pathlib, shutil, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane7"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
# (token, count, first entry#, first offset, first string verbatim) ranked (-count, first entry#)
EXPECTED_TOP15 = [('VedInitSMMUInterface', 22, 1057, 0x2b1578, 'FATAL:VedInitSMMUInterface: SMMU guid ptrs not set '), ('VedVcmReserveMemory', 14, 1122, 0x2b23d0, 'FATAL:VedVcmReserveMemory: Failed to allocate handle in VedReserveMemRegionEx'), ('Encoder', 10, 557, 0x2aa920, 'FATAL:Encoder:Invalid mean bitrate'), ('VedCheckAndEnablePowerPlane', 8, 934, 0x2af830, 'FATAL:VedCheckAndEnablePowerPlane: Core0 HW power plane Control not enabled'), ('VedVcmMapMemory', 6, 1145, 0x2b28c8, 'FATAL:VedVcmMapMemory: Unknown alloc handle'), ('VedVcmMapPhysicalAddr', 6, 1170, 0x2b2d28, 'FATAL:VedVcmMapPhysicalAddr: MmAllocateMdlForIoSpace failed'), ('VedDeInitVideoCore', 4, 860, 0x2ae998, 'FATAL:VedDeInitVideoCore: VedVcmUnMapPhysicalAddr failed'), ('VedSysCacheActivate', 4, 1288, 0x2b4928, 'FATAL:VedSysCacheActivate: GetSliceInfo failed '), ('MaxNumRefFrames too low', 2, 554, 0x2aa880, 'FATAL:MaxNumRefFrames too low: requested, needed '), ('VedSessionCalcBitsBufferRequirements ', 2, 715, 0x2acac0, 'FATAL:VedSessionCalcBitsBufferRequirements : unknown domain'), ('Timeout happened polling for WFI and CTRL_STATUS ', 2, 839, 0x2ae450, 'FATAL:Timeout happened polling for WFI and CTRL_STATUS :'), ('A9SS_STANDBYWFI & PC_READY_STATUS, venusStatus ctrlStatus', 2, 841, 0x2ae4e0, 'FATAL:A9SS_STANDBYWFI & PC_READY_STATUS, venusStatus ctrlStatus:'), ('QueryInterfaceCb', 2, 956, 0x2aff00, 'FATAL:QueryInterfaceCb: Unable to get SMEM Interface'), ('smem_get_addr', 2, 958, 0x2aff80, 'FATAL:smem_get_addr: Unable to get SMEM_IMAGE_VERSION_TABLE'), ('VedInitSMMUInterfaceV2', 2, 1054, 0x2b14a8, 'FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo')]
# VedVcmReserveMemory x10 prefix pool (entry, offset, enc, len, string); all len<120 so [:120]==full
EXPECTED_VEDPREFIX10 = [(1124, 0x2b2480, 'A', 37, 'VedVcmReserveMemory: sizeBytes pAlloc'), (1125, 0x2b24a8, 'A', 31, 'VedVcmReserveMemory: alignShift'), (1126, 0x2b24c8, 'A', 43, 'VedVcmReserveMemory: nAllocLen, nAlignShift'), (1129, 0x2b2568, 'A', 45, 'VedVcmReserveMemory: nCntxtBankType nSmmuCBID'), (1130, 0x2b2598, 'A', 45, 'VedVcmReserveMemory: nCntxtBankType nSmmuARID'), (1131, 0x2b25c8, 'A', 36, 'VedVcmReserveMemory: vcmHandle resId'), (1134, 0x2b2670, 'A', 31, 'VedVcmReserveMemory: engineAddr'), (1137, 0x2b2700, 'A', 52, 'VedVcmReserveMemory: sysCache.bAvailable  vcmAccess '), (1142, 0x2b2838, 'A', 45, 'VedVcmReserveMemory: nCntxtBankType hSmmuARID'), (1253, 0x2b40f0, 'A', 43, 'VedVcmReserveMemory: nCBIndex, nVcmRegStart')]
# FATAL-token VedVcmReserveMemory pool x14 (distinct from prefix x10); last2 have 55-space run verbatim
_VEDLONG = 'FATAL:VedVcmReserveMemory: Failed to allocate allocation' + ' ' * 55 + 'handle in VedReserveMemRegionEx'
EXPECTED_VEDTOKEN14 = [(1122, 0x2b23d0, 'A', 77, 'FATAL:VedVcmReserveMemory: Failed to allocate handle in VedReserveMemRegionEx'), (1123, 0x2b2420, 'A', 93, 'FATAL:VedVcmReserveMemory: Failed to allocate handle in VedReserveMemRegionEx 0x%.8x 0x%.8x \n'), (1127, 0x2b24f8, 'A', 44, 'FATAL:VedVcmReserveMemory: VcmReserve failed'), (1128, 0x2b2528, 'A', 60, 'FATAL:VedVcmReserveMemory: VcmReserve failed 0x%.8x 0x%.8x \n'), (1132, 0x2b25f0, 'A', 49, 'FATAL:VedVcmReserveMemory: address exceeds 32-bit'), (1133, 0x2b2628, 'A', 65, 'FATAL:VedVcmReserveMemory: address exceeds 32-bit 0x%.8x 0x%.8x \n'), (1135, 0x2b2690, 'A', 47, 'FATAL:VedVcmReserveMemory: VcmGetDevAddr failed'), (1136, 0x2b26c0, 'A', 63, 'FATAL:VedVcmReserveMemory: VcmGetDevAddr failed 0x%.8x 0x%.8x \n'), (1138, 0x2b2738, 'A', 52, 'FATAL:VedVcmReserveMemory: Failed to allocate handle'), (1139, 0x2b2770, 'A', 68, 'FATAL:VedVcmReserveMemory: Failed to allocate handle 0x%.8x 0x%.8x \n'), (1140, 0x2b27b8, 'A', 51, 'FATAL:VedVcmReserveMemory: VcmReserveAligned failed'), (1141, 0x2b27f0, 'A', 67, 'FATAL:VedVcmReserveMemory: VcmReserveAligned failed 0x%.8x 0x%.8x \n'), (1251, 0x2b3fc0, 'A', 142, _VEDLONG), (1252, 0x2b4050, 'A', 158, _VEDLONG + ' 0x%.8x 0x%.8x \n')]
EXPECTED_NON3 = [(322, 0x2a7788, 'A', 51, 'NON_FATAL:Missing parameters to VedSupportedEscapes'), (323, 0x2a77c0, 'A', 67, 'NON_FATAL:Missing parameters to VedSupportedEscapes 0x%.8x 0x%.8x \n'), (324, 0x2a7808, 'A', 51, 'NON_FATAL:Missing parameters to VedQueryActiveFence')]
EXPECTED_GMU = {'GMU': 0, 'Gmu': 0, 'gmu': 0}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def align8(n): return (n + 7) & ~7
def classify(s):
    if 'Authenticate' in s: return 'Authenticate'
    if 'PIL' in s: return 'PIL'
    if 'Gmu' in s: return 'GMU'
    if any(t in s for t in ('FilterBw','TargetBusyPct','SampleRate')): return 'DCVS-timing'
    return 'other'
def prefix_of(s):
    idx = [s.find(sep) for sep in ('::','_','(',':') if s.find(sep) >= 0]
    return s[:min(idx)] if idx else None
def func_token(s):
    # text between leading 'FATAL:' and next ':'; None (NOFUNC) if no 'FATAL:' lead or no second colon
    if not s.startswith('FATAL:'): return None
    j = s.find(':', 6)
    return s[6:j] if j >= 0 else None
def stride_beyond(data):
    # Basis quoted: scripts/test-gpulane5.py:50-68 (slot-start stride from 0x2a3ed8 #59)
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
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane7-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_TOP15", "EXPECTED_VEDPREFIX10") if t not in flipped.read_text(errors="ignore")]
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
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc A1266 U9")
        rest_c = Counter(classify(r[4]) for r in rows)
        check(rest_c == Counter({'other':1267,'PIL':7,'Authenticate':1}), f"#59-1333 Auth1 PIL7 GMU-class0 timing0 other1267 (got {dict(rest_c)})")
        other = [r for r in rows if classify(r[4]) == 'other']
        # Task1 FATAL reconcile: 585 prefix-token (other scope) vs 591 startswith (all rows)
        all_start = [r for r in rows if r[4].startswith('FATAL')]
        other_start = [r for r in other if r[4].startswith('FATAL')]
        other_pref = [r for r in other if prefix_of(r[4]) == 'FATAL']
        all_pref = [r for r in rows if prefix_of(r[4]) == 'FATAL']
        pil_fatal = [r for r in all_start if classify(r[4]) == 'PIL']
        print("FATAL method: startswith 'FATAL' (all #59-1333) vs prefix_of=='FATAL' (GPULANE6 token, other scope).")
        print(f"FATAL-RECONCILE all-startswith x{len(all_start)} all-prefix x{len(all_pref)} other-startswith x{len(other_start)} other-prefix x{len(other_pref)} PIL-FATAL x{len(pil_fatal)} entries={[r[0] for r in pil_fatal]}")
        print("FATAL-RECONCILE delta: 591-585=6 = PIL-class FATAL strings excluded from GPULANE6 other-only prefix census (classify precedence PIL before other); within other, startswith set == prefix set exactly.")
        check(len(all_start) == 591 and len(all_pref) == 591 and [r[0] for r in all_start] == [r[0] for r in all_pref], "FATAL all startswith x591 == all prefix x591 (same entry set)")
        check(len(other_start) == 585 and len(other_pref) == 585 and [r[0] for r in other_start] == [r[0] for r in other_pref], "FATAL other startswith x585 == other prefix-token x585 (same entry set)")
        check([r[0] for r in pil_fatal] == [753,754,769,770,771,772] and [r[0] for r in all_start if r[0] not in {x[0] for x in other_start}] == [753,754,769,770,771,772], "FATAL delta6 = PIL entries #753/#754/#769/#770/#771/#772 excluded by other scope")
        check(sum(1 for r in all_start if r[4].startswith('FATAL:')) == 591, "FATAL-prefixed x591 all startswith 'FATAL:' (token precondition)")
        # Task2 function-token census over all_start
        nofunc = [r for r in all_start if func_token(r[4]) is None]
        nofunc_other = [r for r in other_start if func_token(r[4]) is None]
        tok_rows = [(func_token(r[4]), r) for r in all_start if func_token(r[4]) is not None]
        tc, tfirst = Counter(t for t,_ in tok_rows), {}
        for t, r in tok_rows: tfirst.setdefault(t, r)
        ranked = sorted(tc.items(), key=lambda kv: (-kv[1], tfirst[kv[0]][0]))
        top15 = [(t, n, tfirst[t][0], tfirst[t][1], tfirst[t][4]) for t, n in ranked[:15]]
        print(f"FUNC-TOKEN method: token=between 'FATAL:' and next ':'; no second colon=NOFUNC. token-bearing x{len(tok_rows)} distinct x{len(tc)} NOFUNC(all) x{len(nofunc)} NOFUNC(other) x{len(nofunc_other)} (delta6 = PIL-FATAL all NOFUNC, no token)")
        print(f"NOFUNC first #{nofunc[0][0]} {nofunc[0][1]:#x} {nofunc[0][4]!r}")
        for i, (t, n, e, o, s) in enumerate(top15, 1): print(f"FUNC rank{i} {t!r} x{n} first#{e} {o:#x} {s!r}")
        print(f"FUNC rank16 (tie-break excluded) {ranked[15][0]!r} x{ranked[15][1]} first#{tfirst[ranked[15][0]][0]} {tfirst[ranked[15][0]][1]:#x} {tfirst[ranked[15][0]][4]!r}; ranks16-24 all x2")
        ved_rank = [i for i,(t,n) in enumerate(ranked,1) if t == 'VedVcmReserveMemory'][0]
        print(f"FUNC VedVcmReserveMemory rank={ved_rank} count={tc['VedVcmReserveMemory']} first#{tfirst['VedVcmReserveMemory'][0]} {tfirst['VedVcmReserveMemory'][1]:#x}")
        check(top15 == EXPECTED_TOP15, f"FUNC top15 exact token/count/firstEntry/firstOff/firstString (got {[(t,n,e) for t,n,e,o,s in top15]})")
        check(len(nofunc) == 485 and len(nofunc_other) == 479 and len(tok_rows) == 106 and len(tc) == 24 and sum(tc.values()) == 106, f"NOFUNC all485 other479 token-bearing106 distinct24 sum106 (got nofunc={len(nofunc)} other={len(nofunc_other)} bearing={len(tok_rows)} distinct={len(tc)})")
        check(ved_rank == 2 and tc['VedVcmReserveMemory'] == 14 and ranked[16:] and all(n == 2 for _,n in ranked[15:]) and '' not in tc, "VedVcmReserveMemory token rank2 x14; ranks16-24 x2 each; empty-token x0")
        # Task3 GMU subset (exact-case substrings, separate counts + union)
        gmu = {sub: [r for r in rows if sub in r[4]] for sub in ('GMU','Gmu','gmu')}
        union = [r for r in rows if 'GMU' in r[4] or 'Gmu' in r[4] or 'gmu' in r[4]]
        gmu_ins = sum(1 for r in rows if 'gmu' in r[4].lower())
        print(f"GMU-SUBSET 'GMU' x{len(gmu['GMU'])} 'Gmu' x{len(gmu['Gmu'])} 'gmu' x{len(gmu['gmu'])} union x{len(union)} case-insensitive x{gmu_ins}")
        for sub in ('GMU','Gmu','gmu'):
            if gmu[sub]:
                for r in gmu[sub][:10]: print(f"GMU {sub!r} #{r[0]} {r[1]:#x} {r[4][:120]!r}")
            else: print(f"GMU {sub!r} x0 (no verbatim rows to quote)")
        if union:
            for r in union[:10]: print(f"GMU-UNION #{r[0]} {r[1]:#x} {r[4][:120]!r}")
        else: print("GMU-UNION x0 (no verbatim rows to quote)")
        check({k: len(v) for k,v in gmu.items()} == EXPECTED_GMU and len(union) == 0 and gmu_ins == 0, "GMU subset GMU0 Gmu0 gmu0 union0 case-insensitive0")
        # Task4a VedVcmReserveMemory x10 prefix pool + span (strings verbatim, <=120 chars)
        vedpref = [r for r in other if prefix_of(r[4]) == 'VedVcmReserveMemory']
        vedpref_rows = [r[:5] for r in vedpref]
        print(f"VEDPREFIX method: prefix_of=='VedVcmReserveMemory' over other x{len(vedpref)} (GPULANE6 top15 pool); entries={[r[0] for r in vedpref]}")
        for r in vedpref_rows: print(f"VEDPREFIX #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4][:120]!r}")
        vedpref_span = vedpref[-1][1] - vedpref[0][1] if vedpref else 0
        print(f"VEDPREFIX span {vedpref_span}B first#{vedpref[0][0]} {vedpref[0][1]:#x} last#{vedpref[-1][0]} {vedpref[-1][1]:#x}")
        check(vedpref_rows == EXPECTED_VEDPREFIX10 and vedpref_span == 7280, f"VedVcmReserveMemory prefix x10 exact entry/off/enc/len/string span7280 (got span={vedpref_span})")
        # Task4a2 FATAL-token VedVcmReserveMemory x14 (separate pool, do not conflate with prefix x10)
        vedtok = [r for r in all_start if func_token(r[4]) == 'VedVcmReserveMemory']
        vedtok_rows = [r[:5] for r in vedtok]
        vedtok_exp = [(e,o,enc,l,s[:120]) for e,o,enc,l,s in EXPECTED_VEDTOKEN14]
        vedtok_got = [(r[0],r[1],r[2],r[3],r[4][:120]) for r in vedtok]
        print(f"VEDTOKEN method: FATAL func_token=='VedVcmReserveMemory' x{len(vedtok)} entries={[r[0] for r in vedtok]} (distinct pool from prefix x10)")
        for r in vedtok: print(f"VEDTOKEN #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4][:120]!r}")
        vedtok_span = vedtok[-1][1] - vedtok[0][1] if vedtok else 0
        print(f"VEDTOKEN span {vedtok_span}B first#{vedtok[0][0]} {vedtok[0][1]:#x} last#{vedtok[-1][0]} {vedtok[-1][1]:#x}")
        check(vedtok_got == vedtok_exp and vedtok_span == 7296, f"VedVcmReserveMemory FATAL-token x14 exact entry/off/len/trunc120 span7296 (got span={vedtok_span} entries={[r[0] for r in vedtok]})")
        # Task4b NON x102 sample: first 3 NON-prefixed strings
        nonpref = [r for r in other if prefix_of(r[4]) == 'NON']
        nonstart = [r for r in rows if r[4].startswith('NON')]
        non3 = [r[:5] for r in nonpref[:3]]
        print(f"NON method: prefix_of=='NON' over other x{len(nonpref)}; startswith 'NON' all x{len(nonstart)} same-set={ [r[0] for r in nonpref]==[r[0] for r in nonstart] }; startswith 'NON_FATAL:' x{sum(1 for r in nonpref if r[4].startswith('NON_FATAL:'))}")
        for r in non3: print(f"NON #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4]!r}")
        print("NON interpretation (from text only): literal prefix is 'NON_FATAL:' (underscore form) x102/102 - i.e. NON-FATAL class, not a bare 'NON:' label.")
        check(len(nonpref) == 102 and [r[0] for r in nonpref] == [r[0] for r in nonstart] and all(r[4].startswith('NON_FATAL:') for r in nonpref), "NON prefix x102 == startswith x102 all 'NON_FATAL:'")
        check(non3 == EXPECTED_NON3, f"NON first3 exact (got {[(r[0],hex(r[1])) for r in non3]})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
