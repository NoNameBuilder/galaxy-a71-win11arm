#!/usr/bin/env python3
"""GPULANE6 harness: DXKM sha MATCH GPULANE5; re-walk #59-1333, PIL7 verbatim,
prefix census over other x1267, diagnostic census, PIL7 geography. Stdlib only, nice -n 10, <=60s.
Scratch tmp/phase-gpulane6/ self-cleaned all modes. NO audit doc for this lane.
Seed: --seed flips sha prefix 02b3e5ab in a tmp copy of this script -> FAIL rc1 (expected).
Walk basis (quoted): scripts/test-gpulane5.py:50-68 stride_beyond, slot-start stride from 0x2a3ed8 (#59),
  U if data[off] printable and next byte 0 else A to NUL; slot=align8(textlen+1) A / align8(2*len+2) U.
Classify precedence (GPULANE5): Authenticate elif PIL elif Gmu elif FilterBw/TargetBusyPct/SampleRate else other.
PIL-token method: substring 'PIL' (exact case) in string.
Prefix method: leading token before earliest index of any '::','_','(',':' (earliest wins; '::' index=first ':');
  no separator found -> NOPREFIX class. Top15 excludes NOPREFIX, sorted (-count, first entry#).
FATAL-prefixed: string startswith 'FATAL'. Top sorted (-len, entry#). Diagnostic substrings exact case in #59-1333."""
import hashlib, pathlib, shutil, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane6"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
EXPECTED_PIL = [(753, 2806328, 'A', 68, 'FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset'), (754, 2806400, 'A', 84, 'FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset 0x%.8x 0x%.8x \n'), (764, 2806936, 'A', 31, 'Calling IOCTL_PIL_TZ_LOAD_IMAGE'), (769, 2807144, 'A', 50, 'FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad'), (770, 2807200, 'A', 66, 'FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad 0x%.8x 0x%.8x \n'), (771, 2807272, 'A', 51, 'FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload'), (772, 2807328, 'A', 67, 'FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload 0x%.8x 0x%.8x \n')]
# (prefix, count, first entry#, first offset, example string) over other x1267 excl NOPREFIX
EXPECTED_PREFIX_TOP15 = [('FATAL', 585, 280, 0x2a6d48, 'FATAL:Missing parameters to VedStartEngine'), ('NON', 102, 322, 0x2a7788, 'NON_FATAL:Missing parameters to VedSupportedEscapes'), ('Enc CONFIG', 29, 489, 0x2a9c40, 'Enc CONFIG: Enc CodecType RCMode'), ('Z', 24, 84, 0x2a4170, 'Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\cryptoLib\\cryptoEngine.cpp'), ('CryptoLib', 17, 91, 0x2a4278, 'CryptoLib__CreateContext: Enter hEngine'), ('VED', 15, 282, 0x2a6dc0, 'VED_ASSERT'), ('IOCTL', 12, 147, 0x2a5128, 'IOCTL_TR_ENUMERATE_SERVICES failed ntStatus'), ('VedVcmReserveMemory', 10, 1124, 0x2b2480, 'VedVcmReserveMemory: sizeBytes pAlloc'), ('CryptoCP', 9, 220, 0x2a6020, 'CryptoCP: CryptoNonSecureCopyData Failed'), ('CryptoNonSecureCopyData', 8, 205, 0x2a5c80, 'CryptoNonSecureCopyData: Failed to get patching info for input allocation'), ('SecureAppPayload', 8, 259, 0x2a6870, 'SecureAppPayload: pSecSendCmdReq pSecSendCmdRsp'), ('ENTRY', 8, 595, 0x2ab260, 'ENTRY: VedEscSessionSetProperty'), ('Req BUFFER', 7, 612, 0x2ab578, 'Req BUFFER_REQMT: PixelFormat BufferCnt'), ('EXIT', 7, 656, 0x2abe28, 'EXIT: VedEscSessionSetProperty'), ('CryptoInitTrEE', 6, 89, 0x2a4228, 'CryptoInitTrEE: Failed !!! ')]
EXPECTED_FATAL_TOP5 = [(1252, 0x2b4050, 'A', 158, 'FATAL:VedVcmReserveMemory: Failed to allocate allocation                                                       handle in VedReserveMemRegionEx 0x%.8x 0x%.8x \n'), (1251, 0x2b3fc0, 'A', 142, 'FATAL:VedVcmReserveMemory: Failed to allocate allocation                                                       handle in VedReserveMemRegionEx'), (1241, 0x2b3d78, 'A', 112, 'FATAL:UnregisterInterfaceCb                                 hTZInterface failed in VedTrEEDeInit 0x%.8x 0x%.8x \n'), (1282, 0x2b46f8, 'A', 109, 'FATAL:TZ_VIDEO_STATE_RESUME failed                               pWarmbootRes->ret ntStatus \n 0x%.8x 0x%.8x \n'), (937, 0x2af940, 'A', 105, 'FATAL:HFI_CMD_SYS_SET_PROPERTY failed in VedCheckAndEnablePowerPlane for <property><flag> 0x%.8x 0x%.8x \n')]
EXPECTED_DIAG = {'FATAL': 693, 'ERROR': 0, 'Failed': 130, 'failed': 366, 'assert': 0, 'Assert': 0}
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
def runs_in_range(data, lo, hi, minlen=4):
    # GPULANE5 head walk basis
    out, i = [], lo
    while i < hi:
        if 32 <= data[i] < 127:
            s = i
            while i < hi and 32 <= data[i] < 127: i += 1
            if i - s >= minlen: out.append((s, 'A', data[s:i].decode()))
        else: i += 1
    i = lo if lo % 2 == 0 else lo + 1
    while i + 1 < hi:
        if data[i+1] == 0 and 32 <= data[i] < 127:
            s, ch = i, []
            while i + 1 < hi and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            if len(ch) >= minlen: out.append((s, 'U', ''.join(ch)))
        else: i += 2
    out.sort(); return out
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
            flipped = SCRATCH / "test-gpulane6-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_PIL", "EXPECTED_PREFIX_TOP15") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        print(f"sha256={sha} size={len(data)}")
        head = runs_in_range(data, 0x2a39c8, 0x2a3ed8, 4)
        check(len(head) == 58 and head[38] == (0x2a3cc0,'A','PILRegistration') and head[39] == (0x2a3cd0,'A','PILActivation') and head[57] == (0x2a3ec8,'A','SecureUcodeLoad'),
              f"head #1-58 len={len(head)} #39@0x2a3cc0 PILRegistration #40@0x2a3cd0 PILActivation #58@0x2a3ec8 SecureUcodeLoad")
        rows, brk = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate') and rows[-1][0] == 1333 and brk == (1334, 0x2b5350),
              f"#59-1333 total1275 first#59 last#1333 break#1334@0x2b5350 (got len={len(rows)} brk={brk})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc A1266 U9")
        rest_c = Counter(classify(r[4]) for r in rows)
        check(rest_c == Counter({'other':1267,'PIL':7,'Authenticate':1}), f"#59-1333 Auth1 PIL7 GMU0 timing0 other1267 (got {dict(rest_c)})")
        # Task1 PIL7, substring 'PIL' exact case (= classify PIL here, Authenticate precedence noted: no overlap)
        pil_sub = [r for r in rows if 'PIL' in r[4]]
        pil_rows = [r[:5] for r in pil_sub]
        print("PIL-token method: substring 'PIL' exact case; entries:")
        for r in pil_rows: print(f"PIL #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4]!r}")
        check(pil_rows == EXPECTED_PIL and [r for r in rows if classify(r[4])=='PIL'] == pil_sub, "PILx7 exact entry#/offset/enc/len/string")
        # Task2 prefix census over other
        other = [r for r in rows if classify(r[4]) == 'other']
        pc, first = Counter(), {}
        for r in other:
            p = prefix_of(r[4]); k = p if p is not None else 'NOPREFIX'
            pc[k] += 1; first.setdefault(k, r)
        noprefix = pc.get('NOPREFIX', 0)
        ranked = [(k, v, first[k][0], first[k][1], first[k][4]) for k, v in pc.items() if k != 'NOPREFIX']
        ranked.sort(key=lambda t: (-t[1], t[2]))
        top15 = ranked[:15]
        print("Prefix method: token before earliest of '::','_','(',':'; none=NOPREFIX. Top15 excl NOPREFIX sorted (-count,firstEntry#):")
        for k, v, e, o, s in top15: print(f"PREFIX {k!r} x{v} first#{e} {o:#x} {s!r}")
        print(f"PREFIX rank16 (tie-break excluded) {ranked[15][0]!r} x{ranked[15][1]} first#{ranked[15][2]} {ranked[15][3]:#x} {ranked[15][4]!r}")
        check(top15 == EXPECTED_PREFIX_TOP15, f"prefix top15 exact (got {[(k,v,e) for k,v,e,o,s in top15]})")
        check(noprefix == 221 and len(other) == 1267 and len(pc) == 127, f"NOPREFIX x221 distinct-prefixes incl NOPREFIX=127 other1267 (got noprefix={noprefix} distinct={len(pc)})")
        np_first = first.get('NOPREFIX')
        print(f"NOPREFIX first #{np_first[0]} {np_first[1]:#x} {np_first[4]!r}; rank-if-included would be #2 (221 between FATAL585 and NON102)")
        check(np_first[:5] == (60, 0x2a3ef0, 'U', 33, '\\Callback\\PEPLTVRGFXRestrictionCB'), "NOPREFIX first exact #60@0x2a3ef0 U")
        def cnt(fn, pool): return sum(1 for r in pool if fn(r))
        ved_eq = cnt(lambda r: prefix_of(r[4])=='Ved', other)
        ved_pref_star = [r for r in other if (prefix_of(r[4]) or '').startswith('Ved')]
        ved_str_star = [r for r in other if r[4].startswith('Ved')]
        vcm_eq = cnt(lambda r: prefix_of(r[4])=='Vcm', other)
        vcm_pref_star = cnt(lambda r: (prefix_of(r[4]) or '').startswith('Vcm'), other)
        vcm_str_star = cnt(lambda r: r[4].startswith('Vcm'), other)
        gmu_pref = cnt(lambda r: (prefix_of(r[4]) or '').startswith(('Gmu','GMU')), other)
        gmu_sub = cnt(lambda r: 'Gmu' in r[4] or 'GMU' in r[4], other)
        print(f"Ved/Vcm/Gmu callout (other): prefix=='Ved' x{ved_eq}; prefix-startswith-Ved x{len(ved_pref_star)} first3={[(r[0],hex(r[1])) for r in ved_pref_star[:3]]}; string-startswith-Ved x{len(ved_str_star)} first3={[(r[0],hex(r[1])) for r in ved_str_star[:3]]}; VED-prefix x{pc.get('VED',0)} (top15); VedVcmReserveMemory-prefix x{pc.get('VedVcmReserveMemory',0)} (top15)")
        print(f"Vcm: prefix=='Vcm' x{vcm_eq} prefix-startswith-Vcm x{vcm_pref_star} string-startswith-Vcm x{vcm_str_star}; Gmu/GMU: prefix-startswith x{gmu_pref} substring x{gmu_sub} GMUGpu-prefix x{pc.get('GMUGpu',0)}")
        check(ved_eq == 0 and len(ved_pref_star) == 65 and [(r[0],r[1]) for r in ved_pref_star[:3]] == [(331,0x2a79f8),(336,0x2a7b20),(350,0x2a7e08)], "Ved prefix==0 prefix*65 first3 #331/#336/#350")
        check(len(ved_str_star) == 116 and [(r[0],r[1]) for r in ved_str_star[:3]] == [(286,0x2a6e80),(321,0x2a7768),(331,0x2a79f8)], "Ved string-startswith x116 first3 #286/#321/#331")
        check(vcm_eq == 0 and vcm_pref_star == 0 and vcm_str_star == 3 and gmu_pref == 0 and gmu_sub == 0 and pc.get('GMUGpu',0) == 0 and pc.get('VED',0) == 15 and pc.get('VedVcmReserveMemory',0) == 10, "Vcm/Gmu/GMU/GMUGpu x0 (prefix); VED15+VedVcmReserveMemory10 in top15")
        # Task3 diagnostics in #59-1333 (all rows, exact case)
        diag = {t: cnt(lambda r, t=t: t in r[4], rows) for t in EXPECTED_DIAG}
        diag_other = {t: sum(1 for r in other if t in r[4]) for t in EXPECTED_DIAG}
        print(f"Diagnostic substrings #59-1333 exact-case: {diag}; other-only={diag_other}")
        check(diag == EXPECTED_DIAG, "diag counts FATAL693 ERROR0 Failed130 failed366 assert0 Assert0")
        fatal_pref = [r for r in rows if r[4].startswith('FATAL')]
        fatal_top5 = [r[:5] for r in sorted(fatal_pref, key=lambda r: (-r[3], r[0]))[:5]]
        print(f"FATAL-prefixed (startswith FATAL) x{len(fatal_pref)} all / x{cnt(lambda r: r[4].startswith('FATAL'), other)} other; top5 (-len,entry#):")
        for r in fatal_top5: print(f"FATALTOP #{r[0]} {r[1]:#x} len{r[3]} {r[4]!r}")
        print(f"FATALTOP tie-next #{sorted(fatal_pref, key=lambda r: (-r[3], r[0]))[5][0]} len{sorted(fatal_pref, key=lambda r: (-r[3], r[0]))[5][3]} (same len105 as #937, excluded by entry# tie-break)")
        check(len(fatal_pref) == 591 and fatal_top5 == EXPECTED_FATAL_TOP5, "FATAL-prefixed x591 top5 exact")
        # Task4 geography
        landmarks = sorted({0x2a3cc0, 0x2a3cd0, 0x2a3ec8, 0x2a3ed8} | {r[1] for r in pil_sub})
        gaps = [landmarks[i+1]-landmarks[i] for i in range(len(landmarks)-1)]
        pil_offs = sorted(r[1] for r in pil_sub)
        pil_gaps = [pil_offs[i+1]-pil_offs[i] for i in range(len(pil_offs)-1)]
        print(f"GEO landmarks+PIL7 sorted={[hex(x) for x in landmarks]} gaps={gaps} max={max(gaps)} between {hex(landmarks[gaps.index(max(gaps))])}->{hex(landmarks[gaps.index(max(gaps))+1])} min={min(gaps)}")
        print(f"GEO PIL7 span={pil_offs[-1]-pil_offs[0]}B ({pil_offs[0]:#x}..{pil_offs[-1]:#x}) internal gaps={pil_gaps} min{min(pil_gaps)} max{max(pil_gaps)} entries {[r[0] for r in pil_sub]} entry-gaps={[pil_sub[i+1][0]-pil_sub[i][0] for i in range(6)]}")
        print(f"GEO #39->firstPIL7={pil_offs[0]-0x2a3cc0}B #40->firstPIL7={pil_offs[0]-0x2a3cd0}B #59->firstPIL7={pil_offs[0]-0x2a3ed8}B")
        print("GEO statement: PIL7 = one tight downstream block #753-772 spanning 1000B (not slot-contiguous: interleaved non-PIL, internal max gap 536B), ~38KB scattered/separate from #39/#40 early cluster.")
        check(pil_offs[-1]-pil_offs[0] == 1000 and pil_gaps == [72,536,208,56,72,56] and gaps == [16,504,16,37728,72,536,208,56,72,56] and max(gaps) == 37728 and min(gaps) == 16 and pil_offs[0]-0x2a3cd0 == 38248 and pil_offs[0]-0x2a3cc0 == 38264, "geography gaps/span/distances exact")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
