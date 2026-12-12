#!/usr/bin/env python3
"""GPULANE3 harness: live stride re-walk + classification + ELF re-parse asserts GPULANE3-AUDIT.
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-gpulane3/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix 02b3e5ab in a tmp copy of GPULANE3-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, struct, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPULANE3-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpulane3"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
QCVSS_SHA = "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"
SUC_SHA = "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771"
DCVS52 = [(0x2a39c8,'A','InitSMMUDisplay'),(0x2a39d8,'A','InitSMMUEngine%d'),(0x2a39f0,'A','GFX_REGS'),(0x2a3a00,'A','GFX_REG_CONT'),(0x2a3a10,'A','GPU_PDC_SEQ_MEM'),(0x2a3a20,'A','GPU_PDC_REGS'),(0x2a3a30,'A','GPU_CC'),(0x2a3a38,'A','GPU_RPMH_CPRF'),(0x2a3a48,'A','GPU_RSCC'),(0x2a3a58,'A','EnableSysCacheForGpuhtw'),(0x2a3a70,'A','Enable'),(0x2a3a78,'A','DCVS'),(0x2a3a80,'A','GmemSize'),(0x2a3a90,'A','GmemBaseAddr'),(0x2a3aa0,'A','SMMUCount'),(0x2a3ab0,'A','LoadMicrocode'),(0x2a3ac0,'A','OverrideMicrocode'),(0x2a3ad8,'A','ForceFullMicrocodeReload'),(0x2a3af8,'A','DisableUCodeBootstrap'),(0x2a3b10,'A','VertexFetchInterruptsActive'),(0x2a3b30,'A','EnableTrash'),(0x2a3b40,'A','FlushTLBOnEverySubmit'),(0x2a3b68,'U','Offset'),(0x2a3b78,'U','Address'),(0x2a3b98,'A','DCVS\\%s'),(0x2a3ba0,'A','AlgMaxClampPstate'),(0x2a3bb8,'A','AlgMinClampPstate'),(0x2a3bd0,'A','UseDefaultModel'),(0x2a3be0,'A','IncreaseFilterBw'),(0x2a3bf8,'A','IncreaseFilterBwOffscreen'),(0x2a3c18,'A','DecreaseFilterBw'),(0x2a3c30,'A','DecreaseFilterBwOffscreen'),(0x2a3c50,'A','TargetBusyPct'),(0x2a3c60,'A','TargetBusyPctOffscreen'),(0x2a3c78,'A','SampleRate'),(0x2a3c88,'A','SampleRateOffscreen'),(0x2a3ca0,'A','GpuResetValue'),(0x2a3cb0,'A','BusResetValue'),(0x2a3cc0,'A','PILRegistration'),(0x2a3cd0,'A','PILActivation'),(0x2a3ce0,'A','SleepMode'),(0x2a3cf8,'A','DisableICG'),(0x2a3d08,'A','DisableGmuCG'),(0x2a3d18,'A','DisableGmuACD'),(0x2a3d28,'A','EnableFallbackToDisableSecureMode'),(0x2a3d50,'A','DisableCPCrashDump'),(0x2a3d68,'A','Preemption'),(0x2a3d78,'A','PreemptionCounter'),(0x2a3d90,'A','UcheClientId'),(0x2a3da0,'A','ClearPageFaultOnReset'),(0x2a3db8,'A','ICBID_MASTER_GFX3D'),(0x2a3dd0,'A','ICBID_SLAVE_EBI1')]
WALK58 = [(53,0x2a3de8,'U',28,'GraphicsClientRegisterConfig',0x40,0x2a3e28,b'\x00'*8),
          (54,0x2a3e28,'U',16,'qcdxkmsuc850.mbn',0x28,0x2a3e50,b'\x00'*8),
          (55,0x2a3e50,'U',17,'qcdxkmsuc8180.mbn',0x28,0x2a3e78,b'\x00'*6),
          (56,0x2a3e78,'U',17,'qcdxkmsuc7180.mbn',0x28,0x2a3ea0,b'\x00'*6),
          (57,0x2a3ea0,'U',17,'qcdxkmsuc8280.mbn',0x28,0x2a3ec8,b'\x00'*6),
          (58,0x2a3ec8,'A',15,'SecureUcodeLoad',0x10,0x2a3ed8,b'\x00')]
PM64 = [(0x2a3e88,'U','c7180.mbn'),(0x2a3ea0,'U','qcdxkmsuc8280.mbn'),(0x2a3ec8,'A','SecureUcodeLoad'),
        (0x2a3ed8,'A','SecureUcodeAuthenticate'),(0x2a3eee,'U','e\\Callback\\PE')]
ELF_EXP = {"qcvss7150.mbn": (1159200, QCVSS_SHA, (2,40,1,0x0f500000,0x34,0,0x05000000,52,32,5,40,0,0),
             [(0,0x0,0x0,0x0,0xd4,0x0,0x7000000,0x0),(0,0x1000,0xfa00000,0xfa00000,0x1a98,0x2000,0x2200000,0x1000),
              (1,0x4000,0x0,0xf500000,0x102f48,0x102f48,0x8000005,0x100000),(1,0x10b000,0x103000,0xf603000,0x9e44,0x3f1000,0x8000006,0x4000),
              (1,0x11b000,0x4ff000,0xf9ff000,0x20,0x20,0x8000006,0x4000)]),
           "qcdxkmsuc7150.mbn": (14272, SUC_SHA, (2,164,1,0x5000,0x34,0,0x00000003,52,32,3,0,0,0),
             [(0,0x0,0x0,0x0,0x94,0x0,0x7000000,0x0),(0,0x1000,0x6000,0x6000,0x1a38,0x2000,0x2200000,0x1000),
              (1,0x3000,0x5000,0x5000,0x7c0,0x7c0,0x8000007,0x100000)])}
PTMAP = {0:'PT_NULL', 1:'PT_LOAD'}  # standard ELF mapping, interpretation only
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPULANE3-WALK53-58LANDS-MBNELF-PARSED-NODRIFT", SYS_SHA, QCVSS_SHA, SUC_SHA,
            "0x2a3ec8", "0x0f500000", "0x00005000", "0x0fa00000", "0x004f4000",
            "different address spaces", "0000000000000000", "SecureUcodeLoad"]
    return [t for t in toks if t not in text]

def align8(n):
    return (n + 7) & ~7

def runs_in_range(data, lo, hi):
    out, i = [], lo
    while i < hi:
        if 32 <= data[i] < 127:
            s = i
            while i < hi and 32 <= data[i] < 127:
                i += 1
            if i - s >= 4:
                out.append((s, 'A', data[s:i].decode()))
        else:
            i += 1
    i = lo if lo % 2 == 0 else lo + 1
    while i + 1 < hi:
        if data[i+1] == 0 and 32 <= data[i] < 127:
            s, ch = i, []
            while i + 1 < hi and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            if len(ch) >= 4:
                out.append((s, 'U', ''.join(ch)))
        else:
            i += 2
    out.sort()
    return out

def stride_walk(data, start, target):
    rows, off, num = [], start, 53
    while True:
        if off+1 < len(data) and data[off+1] == 0 and 32 <= data[off] < 127:
            ch, i = [], off
            while i+1 < len(data) and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            txt, enc, slot = ''.join(ch), 'U', align8(2*len(ch)+2)
        elif 32 <= data[off] < 127:
            i = data.find(b'\x00', off)
            txt, enc, slot = data[off:i].decode(), 'A', align8(i-off+1)
        else:
            rows.append((num, off, 'BREAK', 0, repr(data[off:off+16]), 0, off, b''))
            break
        rows.append((num, off, enc, len(txt), txt, slot, off+slot, data[i:off+slot]))
        reached = off >= target
        off += slot; num += 1
        if reached or num > 80:
            break
    return rows

def classify(s):
    if 'PIL' in s: return 'PIL'
    if 'Gmu' in s: return 'GMU'
    if any(t in s for t in ('FilterBw','TargetBusyPct','SampleRate')): return 'DCVS-timing'
    return 'other'

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPULANE3-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = SYS.read_bytes() if SYS.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SYS_SHA,
              "DXKM sys 2875504 sha=02b3e5ab... MATCH GPULANE2")

        table = runs_in_range(data, 0x2a39c8, 0x2a3de8)
        check(table == DCVS52, f"DCVS re-walk 52 entries exact (got {len(table)})")
        check(table[-1][0] + align8(len(table[-1][2]) + 1) == 0x2a3de8, "DCVS #52 slot ends 0x2a3de8")

        got = stride_walk(data, 0x2a3de8, 0x2a3ec8)
        check(got == WALK58, f"stride walk #53-58 exact incl slot/post-bytes (got {got})")
        check(got[-1][1] == 0x2a3ec8 and got[-1][4] == 'SecureUcodeLoad' and got[-2][6] == 0x2a3ec8,
              "walk LANDS exactly on SecureUcodeLoad@0x2a3ec8 as #58 (no earlier break)")
        check(all(set(post) <= {0} for *_, post in got) and all(r[2] != 'BREAK' for r in got),
              "fragments x0 before landing: all post bytes zero, no BREAK row")

        entries = [(i+1, s) for i, (_, _, s) in enumerate(table)] + [(n, s) for n, _, _, _, s, _, _, _ in got]
        c1 = Counter(classify(s) for n, s in entries if 30 <= n <= 52)
        c2 = Counter(classify(s) for n, s in entries if 53 <= n <= 57)
        c3 = Counter(classify(s) for n, s in entries if 53 <= n <= 58)
        c4 = Counter(classify(s) for n, s in entries if 30 <= n <= 58)
        check(c1 == Counter({'DCVS-timing':7,'other':12,'PIL':2,'GMU':2}), f"class #30-52 timing7 PIL2 GMU2 other12 (got {dict(c1)})")
        check(c2 == Counter({'other':5}) and c3 == Counter({'other':6}), "class new #53-57 other5 / #53-58 other6")
        check(c4 == Counter({'DCVS-timing':7,'other':18,'PIL':2,'GMU':2}), f"class #30-58 timing7 PIL2 GMU2 other18 (got {dict(c4)})")
        multi = [s for n, s in entries if 30 <= n <= 58 and
                 sum(['PIL' in s, 'Gmu' in s, any(t in s for t in ('FilterBw','TargetBusyPct','SampleRate'))]) > 1]
        check(not multi, f"class multi-match #30-58 x0 (got {multi})")
        check(not any('DCVS' in s for n, s in entries if 30 <= n <= 58), "substring DCVS x0 in #30-58")

        pm = runs_in_range(data, 0x2a3ec8-64, 0x2a3ec8+64)
        check(pm == PM64, f"+-64B window runs exact 5 (got {pm})")
        wider = [r for r in runs_in_range(data, 0x2a3ec8-128, 0x2a3ec8+128) if 0x2a3ec8-64 <= r[0] < 0x2a3ec8+64]
        check(wider[0] == (0x2a3ea0,'U','qcdxkmsuc8280.mbn') and wider[-1] == (0x2a3eee,'U','e\\Callback\\PEPLTVRGFXRestrictionCB')
              and (0x2a3ef0 and data[0x2a3ef0:0x2a3ef0+66].decode('utf-16le', 'ignore').startswith('\\Callback\\')),
              "+-64B full neighbours suc8280/Secure pair/Callback verbatim")

        int_hits = []
        for name, (size, sha, elf, phdrs) in ELF_EXP.items():
            b = (DXKM / name).read_bytes() if (DXKM / name).is_file() else b""
            check(len(b) == size and hashlib.sha256(b).hexdigest() == sha, f"{name} size/sha MATCH GPUFW1")
            check(b[:4] == b'\x7fELF' and list(b[4:7]) == [1,1,1] and b[7] == 0,
                  f"{name} ident class/data/ver bytes 1/1/1 osabi7=0")
            flds = struct.unpack_from('<HHIIIIIHHHHHH', b, 16)
            check(flds == elf, f"{name} ELF fields@0x10.. {elf} (got {flds})")
            check(f"0x{flds[3]:08x}" in ("0x0f500000", "0x00005000"), f"{name} e_entry hex 0x{flds[3]:08x}")
            gotph = [struct.unpack_from('<IIIIIIII', b, flds[4] + i*flds[8]) for i in range(flds[9])]
            check(gotph == phdrs, f"{name} phdr rows exact {len(phdrs)} (got {gotph})")
            check(all(PTMAP.get(p[0]) for p in gotph), f"{name} p_type names via stated PT mapping {Counter(PTMAP[p[0]] for p in gotph)}")
            for i, p in enumerate(gotph):
                if p[2] < 0x2a3ec8 and 0x2a39c8 < p[2] + p[5]:
                    int_hits.append((name, i))
            pts_ok = all(not (0x2a39c8 <= p[2] < 0x2a3ec8) and not (0x2a39c8 <= p[3] < 0x2a3ec8) for p in gotph)
            check(pts_ok, f"{name} p_vaddr/p_paddr point tokens x0 in DCVS range [0x2a39c8,0x2a3ec8)")
        check(int_hits == [("qcvss7150.mbn", 3)],
              f"integer-interval overlap disclosed x1 qcvss ph3 only (got {int_hits}); different address spaces, not counted")
        qb = (DXKM / "qcvss7150.mbn").read_bytes(); sb = (DXKM / "qcdxkmsuc7150.mbn").read_bytes()
        check(struct.unpack_from('<I', qb, 0x18)[0] == struct.unpack_from('<I', qb, 0x74+12)[0] == 0x0f500000
              and struct.unpack_from('<I', sb, 0x18)[0] == struct.unpack_from('<I', sb, 0x74+8)[0] == 0x5000,
              "entry equalities numeric: qcvss entry==ph2 p_paddr, suc entry==ph2 p_vaddr")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPULANE3-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
