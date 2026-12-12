#!/usr/bin/env python3
"""GPULANE4 harness: live DCVS #1-58 re-walk + beyond-58 stride + MBN LOAD runs + entry windows asserts GPULANE4-AUDIT.
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-gpulane4/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix 02b3e5ab in a tmp copy of GPULANE4-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, struct, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPULANE4-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpulane4"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
QCVSS_SHA = "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"
SUC_SHA = "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771"
HEAD58 = [(0x2a39c8,'A','InitSMMUDisplay'),(0x2a39d8,'A','InitSMMUEngine%d'),(0x2a39f0,'A','GFX_REGS'),(0x2a3a00,'A','GFX_REG_CONT'),(0x2a3a10,'A','GPU_PDC_SEQ_MEM'),(0x2a3a20,'A','GPU_PDC_REGS'),(0x2a3a30,'A','GPU_CC'),(0x2a3a38,'A','GPU_RPMH_CPRF'),(0x2a3a48,'A','GPU_RSCC'),(0x2a3a58,'A','EnableSysCacheForGpuhtw'),(0x2a3a70,'A','Enable'),(0x2a3a78,'A','DCVS'),(0x2a3a80,'A','GmemSize'),(0x2a3a90,'A','GmemBaseAddr'),(0x2a3aa0,'A','SMMUCount'),(0x2a3ab0,'A','LoadMicrocode'),(0x2a3ac0,'A','OverrideMicrocode'),(0x2a3ad8,'A','ForceFullMicrocodeReload'),(0x2a3af8,'A','DisableUCodeBootstrap'),(0x2a3b10,'A','VertexFetchInterruptsActive'),(0x2a3b30,'A','EnableTrash'),(0x2a3b40,'A','FlushTLBOnEverySubmit'),(0x2a3b68,'U','Offset'),(0x2a3b78,'U','Address'),(0x2a3b98,'A','DCVS\\%s'),(0x2a3ba0,'A','AlgMaxClampPstate'),(0x2a3bb8,'A','AlgMinClampPstate'),(0x2a3bd0,'A','UseDefaultModel'),(0x2a3be0,'A','IncreaseFilterBw'),(0x2a3bf8,'A','IncreaseFilterBwOffscreen'),(0x2a3c18,'A','DecreaseFilterBw'),(0x2a3c30,'A','DecreaseFilterBwOffscreen'),(0x2a3c50,'A','TargetBusyPct'),(0x2a3c60,'A','TargetBusyPctOffscreen'),(0x2a3c78,'A','SampleRate'),(0x2a3c88,'A','SampleRateOffscreen'),(0x2a3ca0,'A','GpuResetValue'),(0x2a3cb0,'A','BusResetValue'),(0x2a3cc0,'A','PILRegistration'),(0x2a3cd0,'A','PILActivation'),(0x2a3ce0,'A','SleepMode'),(0x2a3cf8,'A','DisableICG'),(0x2a3d08,'A','DisableGmuCG'),(0x2a3d18,'A','DisableGmuACD'),(0x2a3d28,'A','EnableFallbackToDisableSecureMode'),(0x2a3d50,'A','DisableCPCrashDump'),(0x2a3d68,'A','Preemption'),(0x2a3d78,'A','PreemptionCounter'),(0x2a3d90,'A','UcheClientId'),(0x2a3da0,'A','ClearPageFaultOnReset'),(0x2a3db8,'A','ICBID_MASTER_GFX3D'),(0x2a3dd0,'A','ICBID_SLAVE_EBI1'),(0x2a3de8,'U','GraphicsClientRegisterConfig'),(0x2a3e28,'U','qcdxkmsuc850.mbn'),(0x2a3e50,'U','qcdxkmsuc8180.mbn'),(0x2a3e78,'U','qcdxkmsuc7180.mbn'),(0x2a3ea0,'U','qcdxkmsuc8280.mbn'),(0x2a3ec8,'A','SecureUcodeLoad')]
FRAG1 = b'\n\x00\x00\x00\x00\x00\x00\x00 \x00,\x00\n\x00\x00\x00'
FRAG2 = b',\x00\x00\x00\x00\x00\x00\x00%\x00i\x00\x00\x00\x00\x00'
BEYOND20 = [(59,0x2a3ed8,'A',23,'SecureUcodeAuthenticate',0x18,0x2a3ef0,b'\x00'),
            (60,0x2a3ef0,'U',33,'\\Callback\\PEPLTVRGFXRestrictionCB',0x48,0x2a3f38,b'\x00'*6),
            (61,0x2a3f38,'U',22,'\\Device\\QCOM_PEPDriver',0x30,0x2a3f68,b'\x00'*4),
            (62,0x2a3f68,'A',7,'gfx.lvl',0x8,0x2a3f70,b'\x00'),
            (63,0x2a3f70,'A',6,'mx.lvl',0x8,0x2a3f78,b'\x00'*2),
            (64,0x2a3f78,'U',5,'Width',0x10,0x2a3f88,b'\x00'*6),
            (65,0x2a3f88,'U',22,'Miniport\\PanelOverride',0x30,0x2a3fb8,b'\x00'*4),
            (66,0x2a3fb8,'U',6,'Height',0x10,0x2a3fc8,b'\x00'*4),
            (67,0x2a3fc8,'A',17,'LimitScalingModes',0x18,0x2a3fe0,b'\x00'*7),
            (68,0x2a3fe0,'A',15,'DisableExternal',0x10,0x2a3ff0,b'\x00'),
            (69,0x2a3ff0,'A',17,'MultiplaneSupport',0x18,0x2a4008,b'\x00'*7),
            (70,0x2a4008,'A',20,'EnablePartialUpdates',0x18,0x2a4020,b'\x00'*4),
            (71,0x2a4020,'A',14,'QDIDriverEntry',0x10,0x2a4030,b'\x00'*2),
            (72,0x2a4030,'A',14,'WriteEDIDToReg',0x10,0x2a4040,b'\x00'*2),
            (73,0x2a4040,'U',9,'PanelEdid',0x18,0x2a4058,b'\x00'*6),
            (74,0x2a4058,'U',7,'Display',0x10,0x2a4068,b'\x00'*2),
            (75,0x2a4068,'A',10,'vDisp_HDPI',0x10,0x2a4078,b'\x00'*6),
            (76,0x2a4078,'A',10,'vDisp_VDPI',0x10,0x2a4088,b'\x00'*6),
            (77,0x2a4088,'A',15,'ReadEDIDFromReg',0x10,0x2a4098,b'\x00'),
            (78,0x2a4098,'A',17,'UseNonSecDataCopy',0x18,0x2a40b0,b'\x00'*7)]
TOKENS = ['QC_IMAGE_VERSION_STRING','IMAGE_VARIANT_STRING','OEM_IMAGE_VERSION_STRING','VCODEC','CVP','access fault','Exception','Rogue','NOC error','CV_HOG','SVM_ONLY','HCD_ONLY','FTEXTURE','DFS_ONLY','NCC_ONLY','CVP_INVALID_OP','Jun 24 2021']
SOC = ['7150','qcvss','qcdxkmsuc','GFXSUC','QCOM','Qualcomm','SM7150','SDM7150','850','8180','SecureUcode','.mbn','Adreno','Hexagon']
PH2_Q15 = [(0xe691c,'A','QC_IMAGE_VERSION_STRING=VIDEO.IR.1.2-00054-PROD-1'),(0xe694e,'A','IMAGE_VARIANT_STRING=PROD'),(0xe6968,'A','OEM_IMAGE_VERSION_STRING=CRM'),(0xe69ee,'A','VCODEC access fault, ERRLOG2:0x%x, ERRLOG3:0x%x, CP_status:%x:%x:%x'),(0xe6a32,'A','CVP access fault, ERRLOG2:0x%x, ERRLOG3:0x%x, CP_status:%x:%x:%x'),(0xe6a73,'A','ARM access fault'),(0xe6aa0,'A','Exception: TID = Unknown IP = 0x%x FA = 0x%x cause = 0x%x'),(0xe6ada,'A','Exception: TID = Unknown IP = 0x%x FA = 0x%x cause = 0xFFFFFFFF'),(0xe6b1a,'A','Rogue core%d ISR: status =0x%x,0x%x,0x%x'),(0xe6b43,'A','NOC error: PC1:0x%x, PC2:0x%x, %s'),(0xe6b65,'A','Rogue CVP ISR status %x : Reg =0x%x,0x%x,0x%x'),(0xe6b93,'A','Rogue CVP WD ISR status %x : Reg =0x%x,0x%x,0x%x'),(0xe6c42,'A','Exception: Stack overflow around sp = 0x%x'),(0xe7d3d,'A','%s(%d): CVP ISE Driver QUEUE is full'),(0xe803b,'A','CVP ISE queue is empty')]
PH3_Q11 = [(0x10bd40,'A','CV_HOG_ONLY'),(0x10bd60,'A','SVM_ONLY'),(0x10bd70,'A','HCD_ONLY'),(0x10bd80,'A','FTEXTURE'),(0x10bd90,'A','DFS_ONLY'),(0x10bda0,'A','NCC_ONLY'),(0x10bdb0,'A','CV_HOG_SVM'),(0x10bdc0,'A','CV_HOG_HCD'),(0x10bdd0,'A','CV_HOG_SVM_HCD'),(0x10bdf0,'A','CVP_INVALID_OP'),(0x10c0ec,'A','Jun 24 2021')]
ELF_EXP = {"qcvss7150.mbn": (1159200, QCVSS_SHA, (2,40,1,0x0f500000,0x34,0,0x05000000,52,32,5,40,0,0),
             [(0,0x0,0x0,0x0,0xd4,0x0),(0,0x1000,0xfa00000,0xfa00000,0x1a98,0x2000),
              (1,0x4000,0x0,0xf500000,0x102f48,0x102f48),(1,0x10b000,0x103000,0xf603000,0x9e44,0x3f1000),
              (1,0x11b000,0x4ff000,0xf9ff000,0x20,0x20)]),
           "qcdxkmsuc7150.mbn": (14272, SUC_SHA, (2,164,1,0x5000,0x34,0,0x00000003,52,32,3,0,0,0),
             [(0,0x0,0x0,0x0,0x94,0x0),(0,0x1000,0x6000,0x6000,0x1a38,0x2000),(1,0x3000,0x5000,0x5000,0x7c0,0x7c0)])}
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPULANE4-DC58-CLASSIFIED-BEYOND1275-MBNLOAD-STRINGS-NODRIFT", SYS_SHA, QCVSS_SHA, SUC_SHA,
            "0x2a39c8", "0x2a3ed8", "0x2b5350", "1275", "2833", "0x4000", "0x3000",
            "QC_IMAGE_VERSION_STRING=VIDEO.IR.1.2-00054-PROD-1", "Jun 24 2021",
            "0a0000000000000020002c000a000000", "SecureUcodeAuthenticate"]
    return [t for t in toks if t not in text]

def align8(n):
    return (n + 7) & ~7

def runs_in_range(data, lo, hi, minlen=4):
    out, i = [], lo
    while i < hi:
        if 32 <= data[i] < 127:
            s = i
            while i < hi and 32 <= data[i] < 127:
                i += 1
            if i - s >= minlen:
                out.append((s, 'A', data[s:i].decode()))
        else:
            i += 1
    i = lo if lo % 2 == 0 else lo + 1
    while i + 1 < hi:
        if data[i+1] == 0 and 32 <= data[i] < 127:
            s, ch = i, []
            while i + 1 < hi and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            if len(ch) >= minlen:
                out.append((s, 'U', ''.join(ch)))
        else:
            i += 2
    out.sort()
    return out

def classify(s):
    if 'PIL' in s: return 'PIL'
    if 'Gmu' in s: return 'GMU'
    if any(t in s for t in ('FilterBw','TargetBusyPct','SampleRate')): return 'DCVS-timing'
    return 'other'

def stride_beyond(data):
    rows, off, num = [], 0x2a3ed8, 59
    interior_slots, first_interior, first_a0 = 0, None, None
    while True:
        if off >= len(data) or data[off] == 0 or not (32 <= data[off] < 127):
            break
        if off+1 < len(data) and data[off+1] == 0 and 32 <= data[off] < 127:
            ch, i = [], off
            while i+1 < len(data) and data[i+1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            txt, enc, slot, term = ''.join(ch), 'U', align8(2*len(ch)+2), i
        else:
            i = data.find(b'\x00', off)
            if i < 0:
                break
            raw = data[off:i]
            np = [(off+j, c) for j, c in enumerate(raw) if not 32 <= c < 127]
            if np:
                interior_slots += 1
                if first_interior is None:
                    first_interior = (num, np[0][0], np[0][1])
                for bo, bv in np:
                    if bv == 0xa0 and first_a0 is None:
                        first_a0 = (num, bo, bv)
            txt, enc, slot, term = raw.decode('latin1'), 'A', align8(i-off+1), i
        rows.append((num, off, enc, len(txt), txt, slot, off+slot, data[term:off+slot]))
        off += slot; num += 1
    return rows, (num, off), interior_slots, first_interior, first_a0

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPULANE4-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = SYS.read_bytes() if SYS.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SYS_SHA,
              "DXKM sys 2875504 sha=02b3e5ab... MATCH GPULANE3")
        qb = (DXKM / "qcvss7150.mbn").read_bytes(); sb = (DXKM / "qcdxkmsuc7150.mbn").read_bytes()
        check(len(qb) == 1159200 and hashlib.sha256(qb).hexdigest() == QCVSS_SHA, "qcvss mbn sha MATCH")
        check(len(sb) == 14272 and hashlib.sha256(sb).hexdigest() == SUC_SHA, "suc mbn sha MATCH")

        table = runs_in_range(data, 0x2a39c8, 0x2a3ed8, 4)
        check(table == HEAD58, f"DCVS re-walk #1-58 exact 58 (got {len(table)})")
        check(table[:29] == HEAD58[:29], "DCVS head #1-29 exact")
        check(data[0x2a3b58:0x2a3b68] == FRAG1, "fragment F1 [0x2a3b58,0x2a3b68) verbatim repr")
        check(data[0x2a3b88:0x2a3b98] == FRAG2, "fragment F2 [0x2a3b88,0x2a3b98) verbatim repr")
        entries = [(i+1, s) for i, (_, _, s) in enumerate(table)]
        c29 = Counter(classify(s) for n, s in entries if n <= 29)
        c3058 = Counter(classify(s) for n, s in entries if 30 <= n <= 58)
        c58 = Counter(classify(s) for n, s in entries)
        check(c29 == Counter({'other':28,'DCVS-timing':1}), f"class #1-29 timing1 PIL0 GMU0 other28 (got {dict(c29)})")
        check(c3058 == Counter({'DCVS-timing':7,'other':18,'PIL':2,'GMU':2}), f"class #30-58 timing7 PIL2 GMU2 other18 (got {dict(c3058)})")
        check(c58 == Counter({'DCVS-timing':8,'other':46,'PIL':2,'GMU':2}), f"class #1-58 timing8 PIL2 GMU2 other46 (got {dict(c58)})")
        multi29 = [s for n, s in entries if n <= 29 and
                   sum(['PIL' in s, 'Gmu' in s, any(t in s for t in ('FilterBw','TargetBusyPct','SampleRate'))]) > 1]
        check(not multi29, f"class multi-match #1-29 x0 (got {multi29})")
        check([s for n, s in entries if n <= 29 and 'DCVS' in s] == ['DCVS', 'DCVS\\%s'],
              "#1-29 DCVS-substring entries #12/#25 class other")

        rows, brk, interior_slots, first_interior, first_a0 = stride_beyond(data)
        check(rows[:20] == BEYOND20, f"beyond #59-78 exact first20 (got {rows[:2]}...)")
        check(rows[0][1] == 0x2a3ed8 and rows[0][4] == 'SecureUcodeAuthenticate',
              "Authenticate #59@0x2a3ed8 MATCH GPU13 quote")
        check(len(rows) == 1275 and rows[0][0] == 59 and rows[-1][0] == 1333,
              f"beyond total 1275 #59-1333 (got {len(rows)})")
        check(Counter(r[2] for r in rows) == Counter({'A':1266,'U':9}), "beyond enc A1266 U9")
        check(rows[-1] == (1333,0x2b5328,'A',32,'BLTLIB: Semaphore error count %d',0x28,0x2b5350,b'\x00'*8),
              f"beyond last #1333 exact (got {rows[-1]})")
        zr = len(data[brk[1]:]) - len(data[brk[1]:].lstrip(b'\x00'))
        check(brk == (1334, 0x2b5350) and data[0x2b5350] == 0 and zr == 176,
              f"beyond break #1334@0x2b5350 empty byte00 zerorun176 (got {brk} zr={zr})")
        check(all(set(r[7]) <= {0} for r in rows), "beyond post-bytes all zero x1275")
        check(interior_slots == 445 and first_interior == (86, 0x2a41f1, 0x0a) and first_a0 == (173, 0x2a56cb, 0xa0),
              f"beyond interior-nonprint 445 first#86@0x2a41f1=0x0a first0xa0#173@0x2a56cb (got {interior_slots} {first_interior} {first_a0})")
        check(all(not (32 <= b < 127) or True for b in data[0x2a3ed8:0x2a40b0]) and
              not any(not 32 <= c < 127 for r in rows[:20] if r[2]=='A' for c in r[4].encode('latin1')),
              "beyond quoted #59-78 A interior printable x0")

        LOAD_EXP = {"qcvss7150.mbn": (qb, [(2,0x4000,0x106f48,2833,168,PH2_Q15,
                        {'QC_IMAGE_VERSION_STRING':1,'IMAGE_VARIANT_STRING':1,'OEM_IMAGE_VERSION_STRING':1,'VCODEC':17,'CVP':142,'access fault':3,'Exception':3,'Rogue':3,'NOC error':1,'CV_HOG':7,'FTEXTURE':3}),
                       (3,0x10b000,0x114e44,109,41,PH3_Q11,
                        {'CVP':4,'CV_HOG':16,'SVM_ONLY':4,'HCD_ONLY':4,'FTEXTURE':4,'DFS_ONLY':4,'NCC_ONLY':4,'CVP_INVALID_OP':4,'Jun 24 2021':1}),
                       (4,0x11b000,0x11b020,0,0,[],{})]),
                    "qcdxkmsuc7150.mbn": (sb, [(2,0x3000,0x37c0,0,0,[],{})])}
        for name, (size, sha, elf, phdrs) in ELF_EXP.items():
            b = qb if name.startswith("qcvss") else sb
            check(len(b) == size and hashlib.sha256(b).hexdigest() == sha, f"{name} size/sha MATCH")
            flds = struct.unpack_from('<HHIIIIIHHHHHH', b, 16)
            check(flds == elf, f"{name} ELF fields exact (got {flds})")
            gotph = [struct.unpack_from('<IIIIIIII', b, flds[4] + i*flds[8])[:6] for i in range(flds[9])]
            check(gotph == phdrs, f"{name} phdr rows (type/off/vaddr/paddr/filesz/memsz) exact")
            for (phi, lo, hi, nruns, ntb, quoted, tokcounts) in LOAD_EXP[name][1]:
                p = struct.unpack_from('<IIIIIIII', b, flds[4] + phi*flds[8])
                check(p[0] == 1 and p[1] == lo and p[1]+p[4] == hi, f"{name} ph{phi} PT_LOAD file-range [{lo:#x},{hi:#x})")
                runs = runs_in_range(b, lo, hi, 8)
                tb = [r for r in runs if any(t in r[2] for t in TOKENS)]
                ded, seen = [], set()
                for r in tb:
                    if r[2] not in seen:
                        seen.add(r[2]); ded.append(r)
                check(len(runs) == nruns, f"{name} ph{phi} runs>=8={nruns} (got {len(runs)})")
                check(len(tb) == ntb, f"{name} ph{phi} token-bearing={ntb} (got {len(tb)})")
                check(ded[:15] == quoted, f"{name} ph{phi} quoted dedup token-bearing exact {len(quoted)}")
                got_tok = {t: sum(1 for r in runs if t in r[2]) for t in TOKENS if any(t in r[2] for r in runs)}
                check(got_tok == tokcounts, f"{name} ph{phi} token-in-runs counts exact (got {got_tok})")
                seg = b[lo:hi]
                soc_ok = all(seg.count(t.encode()) == 0 and seg.count(t.encode('utf-16le')) == 0 for t in SOC)
                check(soc_ok, f"{name} ph{phi} SoC/loader tokens x0 A/U raw")
                cls = 'firmware-role' if tb else 'x0-token'
                exp_cls = 'firmware-role' if ntb else 'x0-token'
                check(cls == exp_cls, f"{name} ph{phi} token class {exp_cls}")

        qf = struct.unpack_from('<HHIIIIIHHHHHH', qb, 16); sf = struct.unpack_from('<HHIIIIIHHHHHH', sb, 16)
        qph = [struct.unpack_from('<IIIIIIII', qb, qf[4]+i*qf[8]) for i in range(qf[9])]
        sph = [struct.unpack_from('<IIIIIIII', sb, sf[4]+i*sf[8]) for i in range(sf[9])]
        check(qf[3] == 0x0f500000 and not any(p[2] <= qf[3] < p[2]+p[4] for p in qph if p[0]==1),
              "qcvss entry vaddr-unmappable: outside all LOAD vaddr filesz intervals")
        check(qph[2][3] == 0x0f500000 and qph[2][1] + (qf[3]-qph[2][3]) == 0x4000,
              "qcvss entry paddr ph2 delta0 -> fileoff 0x4000")
        check(sf[3] == 0x5000 and sph[2][2] == sph[2][3] == 0x5000 and sph[2][1] + (sf[3]-sph[2][2]) == 0x3000,
              "suc entry vaddr==paddr ph2 delta0 -> fileoff 0x3000")
        check(runs_in_range(qb, 0x4000-256, 0x4000+256, 6) == [], "qcvss entry window [0x3f00,0x4100) runs>=6 x0")
        check(runs_in_range(sb, 0x3000-256, 0x3000+256, 6) == [], "suc entry window [0x2f00,0x3100) runs>=6 x0")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPULANE4-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
