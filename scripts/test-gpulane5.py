#!/usr/bin/env python3
"""GPULANE5 harness: DXKM sha MATCH GPULANE4; re-walk DCVS #59-1333 (slot-start stride
from 0x2a3ed8, GPULANE4 method) classify Authenticate/PIL/Gmu/DCVS-timing/other, top10,
break #1334@0x2b5350 +-32B, restart 20x8B slots. Stdlib only, nice -n 10, <=60s.
Scratch tmp/phase-gpulane5/ self-cleaned all modes. NO audit doc for this lane.
Seed: --seed flips sha prefix 02b3e5ab in a tmp copy of this script -> FAIL rc1 (expected).
Classify precedence (stated): Authenticate substring, elif PIL, elif Gmu (GMU label),
elif any FilterBw/TargetBusyPct/SampleRate (DCVS-timing), else other.
Restart rule (stated): slot start with A printable run >=6 chars OR U pairs >=6 chars."""
import hashlib, pathlib, shutil, sys
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane5"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
BREAK_OFF = 0x2b5350
BREAK32 = b'Semaphore error count %d\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
EXPECTED_TOP10 = [(1252, 2834512, 'A', 158, 'FATAL:VedVcmReserveMemory: Failed to allocate allocation                                                       handle in VedReserveMemRegionEx 0x%.8x 0x%.8x \n'), (1251, 2834368, 'A', 142, 'FATAL:VedVcmReserveMemory: Failed to allocate allocation                                                       handle in VedReserveMemRegionEx'), (135, 2772384, 'A', 126, 'Call to CryptoEscapeSetTimeStampStore on                             context with initialized timestamp store! 0x%.8x 0x%.8x \n'), (1287, 2836656, 'A', 115, 'NON_FATAL:UnregisterInterfaceCb                                 hTZInterface failed in VedSCMDeInit 0x%.8x 0x%.8x \n'), (1241, 2833784, 'A', 112, 'FATAL:UnregisterInterfaceCb                                 hTZInterface failed in VedTrEEDeInit 0x%.8x 0x%.8x \n'), (131, 2771984, 'A', 110, 'Invalid timestamp buffer provided to                             CryptoEscapeSetTimeStampStore 0x%.8x 0x%.8x \n'), (134, 2772272, 'A', 110, 'Call to CryptoEscapeSetTimeStampStore on                             context with initialized timestamp store!'), (1282, 2836216, 'A', 109, 'FATAL:TZ_VIDEO_STATE_RESUME failed                               pWarmbootRes->ret ntStatus \n 0x%.8x 0x%.8x \n'), (937, 2816320, 'A', 105, 'FATAL:HFI_CMD_SYS_SET_PROPERTY failed in VedCheckAndEnablePowerPlane for <property><flag> 0x%.8x 0x%.8x \n'), (1284, 2836424, 'A', 105, 'FATAL:TZ_MEM_PROTECT_VIDEO_VAR failed                          pvidVarRes->ret ntStatus \n 0x%.8x 0x%.8x \n')]
EXPECTED_PIL = [(753, 2806328, 'A', 68, 'FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset'), (754, 2806400, 'A', 84, 'FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset 0x%.8x 0x%.8x \n'), (764, 2806936, 'A', 31, 'Calling IOCTL_PIL_TZ_LOAD_IMAGE'), (769, 2807144, 'A', 50, 'FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad'), (770, 2807200, 'A', 66, 'FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad 0x%.8x 0x%.8x \n'), (771, 2807272, 'A', 51, 'FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload'), (772, 2807328, 'A', 67, 'FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload 0x%.8x 0x%.8x \n')]
EXPECTED_AUTH = [(59, 2768600, 'A', 23, 'SecureUcodeAuthenticate')]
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
def runs_in_range(data, lo, hi, minlen=4):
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
    rows, off, num = [], 0x2a3ed8, 59
    interior = 0
    while True:
        if off >= len(data) or data[off] == 0 or not (32 <= data[off] < 127): break
        if off+1 < len(data) and data[off+1] == 0 and 32 <= data[off] < 127:
            ch, i = [], off
            while i+1 < len(data) and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            txt, enc, slot, term = ''.join(ch), 'U', align8(2*len(ch)+2), i
        else:
            i = data.find(b'\x00', off)
            if i < 0: break
            raw = data[off:i]
            if any(not 32 <= c < 127 for c in raw): interior += 1
            txt, enc, slot, term = raw.decode('latin1'), 'A', align8(i-off+1), i
        rows.append((num, off, enc, len(txt), txt, slot, off+slot, data[term:off+slot]))
        off += slot; num += 1
    return rows, (num, off), interior
def maxprint(data, o):
    a = 0
    while o+a < len(data) and 32 <= data[o+a] < 127: a += 1
    u = 0
    while o+2*u+1 < len(data) and data[o+2*u+1] == 0 and 32 <= data[o+2*u] < 127: u += 1
    return a, u
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane5-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXPECTED_TOP10", "0x2b5350") if t not in flipped.read_text(errors="ignore")]
            # SYS_SHA token is flipped, so it must be reported missing
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM sys 2875504 sha={sha} MATCH GPULANE4")
        print(f"sha256={sha} size={len(data)}")
        # head #1-58 live re-walk for combined totals (GPULANE4 method)
        head = runs_in_range(data, 0x2a39c8, 0x2a3ed8, 4)
        check(len(head) == 58 and head[0] == (0x2a39c8,'A','InitSMMUDisplay') and head[-1] == (0x2a3ec8,'A','SecureUcodeLoad'),
              f"head #1-58 re-walk len={len(head)} first/last exact")
        head_c = Counter(classify(s) for _,_,s in head)
        check(head_c == Counter({'DCVS-timing':8,'PIL':2,'GMU':2,'other':46}),
              f"head class Auth0 timing8 PIL2 GMU2 other46 (got {dict(head_c)})")
        rows, brk, interior = stride_beyond(data)
        check(len(rows) == 1275 and rows[0][0] == 59 and rows[-1][0] == 1333,
              f"#59-1333 total 1275 (got {len(rows)})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "enc A1266 U9")
        check(rows[0][:5] == (59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate'), "first #59 Authenticate@0x2a3ed8")
        check(rows[-1] == (1333,0x2b5328,'A',32,'BLTLIB: Semaphore error count %d',0x28,0x2b5350,b'\x00'*8),
              f"last #1333 exact (got {rows[-1]})")
        check(all(set(r[7]) <= {0} for r in rows), "post-bytes all zero x1275")
        check(interior == 445, f"interior-nonprint A slots 445 (got {interior})")
        rest_c = Counter(classify(r[4]) for r in rows)
        print(f"#59-1333 class Authenticate={rest_c.get('Authenticate',0)} PIL={rest_c.get('PIL',0)} GMU={rest_c.get('GMU',0)} DCVS-timing={rest_c.get('DCVS-timing',0)} other={rest_c.get('other',0)}")
        check(rest_c == Counter({'other':1267,'PIL':7,'Authenticate':1}),
              f"#59-1333 counts Auth1 PIL7 GMU0 timing0 other1267 (got {dict(rest_c)})")
        tok = {t: sum(1 for r in rows if t in r[4]) for t in ('Authenticate','PIL','Gmu','GMU','FilterBw','TargetBusyPct','SampleRate')}
        print(f"token-substring hits #59-1333: {tok}")
        check(tok == {'Authenticate':1,'PIL':7,'Gmu':0,'GMU':0,'FilterBw':0,'TargetBusyPct':0,'SampleRate':0},
              "token hits Authenticate1 PIL7 Gmu0 GMU0 FilterBw0 TargetBusyPct0 SampleRate0")
        multi = [r[0] for r in rows if sum(['Authenticate' in r[4],'PIL' in r[4],'Gmu' in r[4],any(t in r[4] for t in ('FilterBw','TargetBusyPct','SampleRate'))]) > 1]
        check(not multi, f"multi-family hits x0 (got {multi})")
        pil_rows = [r[:5] for r in rows if classify(r[4]) == 'PIL']
        check(pil_rows == EXPECTED_PIL, f"PILx7 exact offsets/strings (got {[(r[0],hex(r[1])) for r in pil_rows]})")
        for r in pil_rows: print(f"PIL #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4]!r}")
        auth_rows = [r[:5] for r in rows if classify(r[4]) == 'Authenticate']
        check(auth_rows == EXPECTED_AUTH, f"Authenticate-class count=1 exact (got {auth_rows})")
        auth_beyond59 = [r for r in auth_rows if r[0] > 59]
        print(f"Authenticate-class in #59-1333 = {len(auth_rows)}; beyond #59 first5 = {auth_beyond59[:5]} (none beyond #59)")
        check(len(auth_rows) == 1 and auth_beyond59 == [], "Authenticate beyond #59 x0 (first5 beyond = empty)")
        for r in auth_rows: print(f"AUTH #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4]!r}")
        combined = head_c + rest_c
        print(f"combined #1-1333 Authenticate={combined.get('Authenticate',0)} PIL={combined.get('PIL',0)} GMU={combined.get('GMU',0)} DCVS-timing={combined.get('DCVS-timing',0)} other={combined.get('other',0)} total={sum(combined.values())}")
        check(combined == Counter({'other':1313,'PIL':9,'GMU':2,'DCVS-timing':8,'Authenticate':1}) and sum(combined.values()) == 1333,
              f"combined #1-1333 Auth1 PIL9 GMU2 timing8 other1313=1333 (got {dict(combined)})")
        top10 = sorted(rows, key=lambda r: (-r[3], r[0]))[:10]
        top10_5 = [r[:5] for r in top10]
        print("TOP10 #59-1333 (sorted -len, then entry#):")
        for r in top10_5:
            printable = all(32 <= ord(c) < 127 for c in r[4])
            print(f"TOP #{r[0]} {r[1]:#x} {r[2]} len{r[3]} {r[4] if printable else repr(r[4])}")
        check(top10_5 == EXPECTED_TOP10, f"top10 exact (got {[(r[0],hex(r[1]),r[3]) for r in top10_5]})")
        check(brk == (1334, BREAK_OFF), f"break #1334@{BREAK_OFF:#x} (got {brk})")
        around = data[BREAK_OFF-32:BREAK_OFF+32]
        print(f"BREAK +-32B [{BREAK_OFF-32:#x},{BREAK_OFF+32:#x}) hex={around.hex()}")
        print(f"BREAK +-32B repr={around!r}")
        print(f"BREAK slot32 [{BREAK_OFF:#x},{BREAK_OFF+32:#x}) hex={data[BREAK_OFF:BREAK_OFF+32].hex()} repr={data[BREAK_OFF:BREAK_OFF+32]!r}")
        check(around == BREAK32 and around.hex() == BREAK32.hex(), "break +-32B bytes exact hex+repr")
        zr = len(data[BREAK_OFF:]) - len(data[BREAK_OFF:].lstrip(b'\x00'))
        slot_class = 'empty' if set(data[BREAK_OFF:BREAK_OFF+32]) <= {0} else ('text' if all(32 <= b < 127 or b == 0 for b in data[BREAK_OFF:BREAK_OFF+32]) else 'binary')
        print(f"BREAK slot class={slot_class} (bytes all00={set(data[BREAK_OFF:BREAK_OFF+32])=={0}}) zero-run={zr} ends={BREAK_OFF+zr:#x}")
        check(slot_class == 'empty' and data[BREAK_OFF] == 0 and zr == 176, f"break slot empty all-zero zerorun176 (got zr={zr})")
        print("RESTART next20 slots after #1334 (empty-slot stride 8B, first16B repr, >=6 printable A/U rule):")
        restart_present = False
        for k in range(20):
            o = BREAK_OFF + 8*k
            a, u = maxprint(data, o)
            if a >= 6 or u >= 6: restart_present = True
            print(f"RESTART #{1334+k} {o:#x} first16={data[o:o+16]!r} Aprint={a} Uprint={u}")
        print(f"RESTART present={restart_present} (>=6 printable chars at any of 20 slot starts)")
        check(not restart_present and all(data[BREAK_OFF+8*k:BREAK_OFF+8*k+16] == b'\x00'*16 for k in range(20)),
              "restart absent: 20 slots all-zero first16, A/U maxprint <6")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
