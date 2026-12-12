#!/usr/bin/env python3
"""GPULANE2 harness: live re-walk asserts GPULANE2-AUDIT tables/counts/head bytes.
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-gpulane2/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix 02b3e5ab in a tmp copy of GPULANE2-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPULANE2-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpulane2"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
INF = DXKM / "qcdx7150.inf"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
QCVSS_SHA = "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"
SUC_SHA = "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771"
HEAD128_SHA = {"qcvss7150.mbn": "fd3f23c6ff6f6e9e499aa67c309f1cb1527b95e5ccf10437c0844d73bc877da2",
               "qcdxkmsuc7150.mbn": "297d4d076bb14c80ed4f8b9ce4d657c545f0bf78884e17754bb0f6c5d571c694"}
DCVS52 = [(0x2a39c8,'A','InitSMMUDisplay'),(0x2a39d8,'A','InitSMMUEngine%d'),(0x2a39f0,'A','GFX_REGS'),(0x2a3a00,'A','GFX_REG_CONT'),(0x2a3a10,'A','GPU_PDC_SEQ_MEM'),(0x2a3a20,'A','GPU_PDC_REGS'),(0x2a3a30,'A','GPU_CC'),(0x2a3a38,'A','GPU_RPMH_CPRF'),(0x2a3a48,'A','GPU_RSCC'),(0x2a3a58,'A','EnableSysCacheForGpuhtw'),(0x2a3a70,'A','Enable'),(0x2a3a78,'A','DCVS'),(0x2a3a80,'A','GmemSize'),(0x2a3a90,'A','GmemBaseAddr'),(0x2a3aa0,'A','SMMUCount'),(0x2a3ab0,'A','LoadMicrocode'),(0x2a3ac0,'A','OverrideMicrocode'),(0x2a3ad8,'A','ForceFullMicrocodeReload'),(0x2a3af8,'A','DisableUCodeBootstrap'),(0x2a3b10,'A','VertexFetchInterruptsActive'),(0x2a3b30,'A','EnableTrash'),(0x2a3b40,'A','FlushTLBOnEverySubmit'),(0x2a3b68,'U','Offset'),(0x2a3b78,'U','Address'),(0x2a3b98,'A','DCVS\\%s'),(0x2a3ba0,'A','AlgMaxClampPstate'),(0x2a3bb8,'A','AlgMinClampPstate'),(0x2a3bd0,'A','UseDefaultModel'),(0x2a3be0,'A','IncreaseFilterBw'),(0x2a3bf8,'A','IncreaseFilterBwOffscreen'),(0x2a3c18,'A','DecreaseFilterBw'),(0x2a3c30,'A','DecreaseFilterBwOffscreen'),(0x2a3c50,'A','TargetBusyPct'),(0x2a3c60,'A','TargetBusyPctOffscreen'),(0x2a3c78,'A','SampleRate'),(0x2a3c88,'A','SampleRateOffscreen'),(0x2a3ca0,'A','GpuResetValue'),(0x2a3cb0,'A','BusResetValue'),(0x2a3cc0,'A','PILRegistration'),(0x2a3cd0,'A','PILActivation'),(0x2a3ce0,'A','SleepMode'),(0x2a3cf8,'A','DisableICG'),(0x2a3d08,'A','DisableGmuCG'),(0x2a3d18,'A','DisableGmuACD'),(0x2a3d28,'A','EnableFallbackToDisableSecureMode'),(0x2a3d50,'A','DisableCPCrashDump'),(0x2a3d68,'A','Preemption'),(0x2a3d78,'A','PreemptionCounter'),(0x2a3d90,'A','UcheClientId'),(0x2a3da0,'A','ClearPageFaultOnReset'),(0x2a3db8,'A','ICBID_MASTER_GFX3D'),(0x2a3dd0,'A','ICBID_SLAVE_EBI1')]
PIL25 = [(0x2a3c50,'A','TargetBusyPct'),(0x2a3c60,'A','TargetBusyPctOffscreen'),(0x2a3c78,'A','SampleRate'),(0x2a3c88,'A','SampleRateOffscreen'),(0x2a3ca0,'A','GpuResetValue'),(0x2a3cb0,'A','BusResetValue'),(0x2a3cc0,'A','PILRegistration'),(0x2a3cd0,'A','PILActivation'),(0x2a3ce0,'A','SleepMode'),(0x2a3cf8,'A','DisableICG'),(0x2a3d08,'A','DisableGmuCG'),(0x2a3d18,'A','DisableGmuACD'),(0x2a3d28,'A','EnableFallbackToDisableSecureMode'),(0x2a3d50,'A','DisableCPCrashDump'),(0x2a3d68,'A','Preemption'),(0x2a3d78,'A','PreemptionCounter'),(0x2a3d90,'A','UcheClientId'),(0x2a3da0,'A','ClearPageFaultOnReset'),(0x2a3db8,'A','ICBID_MASTER_GFX3D'),(0x2a3dd0,'A','ICBID_SLAVE_EBI1'),(0x2a3de8,'U','GraphicsClientRegisterConfig'),(0x2a3e28,'U','qcdxkmsuc850.mbn'),(0x2a3e50,'U','qcdxkmsuc8180.mbn'),(0x2a3e78,'U','qcdxkmsuc7180.mbn'),(0x2a3ea0,'U','qcdxkmsuc8280.mb')]
SUC25 = [(0x2a3cc8,'A','tration'),(0x2a3cd0,'A','PILActivation'),(0x2a3ce0,'A','SleepMode'),(0x2a3cf8,'A','DisableICG'),(0x2a3d08,'A','DisableGmuCG'),(0x2a3d18,'A','DisableGmuACD'),(0x2a3d28,'A','EnableFallbackToDisableSecureMode'),(0x2a3d50,'A','DisableCPCrashDump'),(0x2a3d68,'A','Preemption'),(0x2a3d78,'A','PreemptionCounter'),(0x2a3d90,'A','UcheClientId'),(0x2a3da0,'A','ClearPageFaultOnReset'),(0x2a3db8,'A','ICBID_MASTER_GFX3D'),(0x2a3dd0,'A','ICBID_SLAVE_EBI1'),(0x2a3de8,'U','GraphicsClientRegisterConfig'),(0x2a3e28,'U','qcdxkmsuc850.mbn'),(0x2a3e50,'U','qcdxkmsuc8180.mbn'),(0x2a3e78,'U','qcdxkmsuc7180.mbn'),(0x2a3ea0,'U','qcdxkmsuc8280.mbn'),(0x2a3ec8,'A','SecureUcodeLoad'),(0x2a3ed8,'A','SecureUcodeAuthenticate'),(0x2a3eee,'U','e\\Callback\\PEPLTVRGFXRestrictionCB'),(0x2a3f38,'U','\\Device\\QCOM_PEPDriver'),(0x2a3f68,'A','gfx.lvl'),(0x2a3f70,'A','mx.lvl')]
INF29 = [(293,'qcdxkm7150.sys','qcdxkm7150.sys','[QCDX.Files.NTarm_13]','13',''),(294,'qcdx11arm32um7150.dll','qcdx11arm32um7150.dll','[QCDX.Files.NTarm_13]','13',''),(295,'qcdxarm32compiler7150.DLL','qcdxarm32compiler7150.DLL','[QCDX.Files.NTarm_13]','13',''),(296,'qcdx12arm32um7150.dll','qcdx12arm32um7150.dll','[QCDX.Files.NTarm_13]','13',''),(297,'qcdx11arm64xum7150.dll','qcdx11arm64xum7150.dll','[QCDX.Files.NTarm_13]','13',''),(298,'qcdx12arm64xum7150.dll','qcdx12arm64xum7150.dll','[QCDX.Files.NTarm_13]','13',''),(299,'qcdxarm64xcompiler7150.DLL','qcdxarm64xcompiler7150.DLL','[QCDX.Files.NTarm_13]','13',''),(300,'qcvidencarm64xmfth2647150.DLL','qcvidencarm64xmfth2647150.DLL','[QCDX.Files.NTarm_13]','13',''),(301,'qcvidencarm64xmfthevc7150.DLL','qcvidencarm64xmfthevc7150.DLL','[QCDX.Files.NTarm_13]','13',''),(302,'qcvidencmfth2647150.DLL','qcvidencmfth2647150.DLL','[QCDX.Files.NTarm_13]','13',''),(303,'qcvidencmfthevc7150.DLL','qcvidencmfthevc7150.DLL','[QCDX.Files.NTarm_13]','13',''),(304,'qcdxsdarm32.dll','qcdxsdarm32.dll','[QCDX.Files.NTarm_13]','13',''),(305,'qcdxsdarm64x.dll','qcdxsdarm64x.dll','[QCDX.Files.NTarm_13]','13',''),(308,'qcvidencarm64xum7150.DLL','qcvidencarm64xum7150.DLL','[QCDX.Files.NTarm_11]','11','0x00004000'),(309,'qchdcpumd7150.dll','qchdcpumd7150.dll','[QCDX.Files.NTarm_11]','11','0x00004000'),(310,'qcvss7150.mbn','qcvss7150.mbn','[QCDX.Files.NTarm_11]','11','0x00004000'),(311,'qcdxkmsuc7150.mbn','qcdxkmsuc7150.mbn','[QCDX.Files.NTarm_11]','11','0x00004000'),(314,'qcdx11x86um7150.dll','qcdx11x86um7150.dll','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(315,'qcdxx86compiler7150.DLL','qcdxx86compiler7150.DLL','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(316,'qcdx12x86um7150.dll','qcdx12x86um7150.dll','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(317,'qcvidencum7150.DLL','qcvidencx86um7150.DLL','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(318,'qcvidencmfth2647150.DLL','qcvidencx86mfth2647150.DLL','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(319,'qcvidencmfthevc7150.DLL','qcvidencx86mfthevc7150.DLL','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(320,'qcdxsdx86.dll','qcdxsdx86.dll','[QCDX.Files.NTarm_10]','10, SysWow64','0x00004000'),(324,'qcvidencum7150.DLL','qcvidencum7150.DLL','[QCDX.Files.NTarm_10_2]','10, SysArm32','0x00004000'),(327,'qcdx11x86um7150.dll','qcdx11chpeum7150.dll','[QCDX.Files.NTarm_10_3]','10, SyChpe32',''),(328,'qcdxx86compiler7150.DLL','qcdxchpecompiler7150.dll','[QCDX.Files.NTarm_10_3]','10, SyChpe32',''),(329,'qcdx12x86um7150.dll','qcdx12chpeum7150.dll','[QCDX.Files.NTarm_10_3]','10, SyChpe32',''),(330,'qcdxsdx86.dll','qcdxsdchpe.dll','[QCDX.Files.NTarm_10_3]','10, SyChpe32','')]
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPULANE2-DC52-PIL520-MBNELF-COPIES29-NODRIFT", SYS_SHA, INF_SHA, QCVSS_SHA, SUC_SHA,
            "4136780000000000", "0a0000000000000020002c000a000000", "0x2a3ec8", "PILRegistration", "520"]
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
        if data[i + 1] == 0 and 32 <= data[i] < 127:
            s, ch = i, []
            while i + 1 < hi and data[i + 1] == 0 and 32 <= data[i] < 127:
                ch.append(chr(data[i])); i += 2
            if len(ch) >= 4:
                out.append((s, 'U', ''.join(ch)))
        else:
            i += 2
    out.sort()
    return out

def runs_ge6_first4k(head):
    hits = []
    i = 0
    while i < len(head):
        if 32 <= head[i] < 127:
            s = i
            while i < len(head) and 32 <= head[i] < 127:
                i += 1
            if i - s >= 6:
                hits.append((s, 'A', head[s:i].decode()))
        else:
            i += 1
    i = 0
    while i + 1 < len(head):
        if head[i + 1] == 0 and 32 <= head[i] < 127:
            s, ch = i, []
            while i + 1 < len(head) and head[i + 1] == 0 and 32 <= head[i] < 127:
                ch.append(chr(head[i])); i += 2
            if len(ch) >= 6:
                hits.append((s, 'U', ''.join(ch)))
        else:
            i += 2
    return hits

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPULANE2-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = SYS.read_bytes() if SYS.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SYS_SHA,
              "DXKM sys 2875504 sha=02b3e5ab... MATCH GPULANE1")

        table = runs_in_range(data, 0x2a39c8, 0x2a3de8)
        check(table == DCVS52, f"DCVS re-walk 52 entries exact (got {len(table)})")
        check(len(DCVS52) == 52 and DCVS52[38] == (0x2a3cc0, 'A', 'PILRegistration')
              and DCVS52[39] == (0x2a3cd0, 'A', 'PILActivation'), "#39 PILRegistration@0x2a3cc0 #40 PILActivation@0x2a3cd0 MATCH")
        check(all(o % 8 == 0 for o, _, _ in table), "DCVS all offsets 8-aligned")
        exc = []
        for idx, (off, enc, s) in enumerate(table):
            slot = align8(len(s) + 1) if enc == 'A' else align8(2 * len(s) + 2)
            nxt = table[idx + 1][0] if idx + 1 < len(table) else 0x2a3de8
            if nxt - off != slot:
                exc.append((idx + 1, nxt - off, slot))
        check(exc == [(22, 0x28, 0x18), (24, 0x20, 0x10), (41, 0x18, 0x10)],
              f"DCVS stride exceptions exactly #22/#24/#41 (got {exc})")
        check(table[-1][0] + align8(len(table[-1][2]) + 1) == 0x2a3de8, "DCVS #52 slot ends 0x2a3de8")
        frags = {(0x2a3b58, 0x2a3b68): "0a0000000000000020002c000a000000",
                 (0x2a3b88, 0x2a3b98): "2c000000000000002500690000000000",
                 (0x2a3cf0, 0x2a3cf8): "4136780000000000"}
        check(all(data[a:b].hex() == hx for (a, b), hx in frags.items()),
              "DCVS fragment slots F1/F2/F3 verbatim hex")
        check(data[0x2a3cf0:0x2a3cf8] == b'A6x\x00\x00\x00\x00\x00', "F3 verbatim bytes b'A6x\\x00x5'")

        pil = runs_in_range(data, 0x2a3cc0 - 512, 0x2a3cc0 + 512)
        suc = runs_in_range(data, 0x2a3ec8 - 512, 0x2a3ec8 + 512)
        check(len(pil) == 41 and sum(1 for _, e, _ in pil if e == 'A') == 34 and sum(1 for _, e, _ in pil if e == 'U') == 7,
              f"PIL window 41 runs A34/U7 (got {len(pil)})")
        check(len(suc) == 41 and sum(1 for _, e, _ in suc if e == 'A') == 29 and sum(1 for _, e, _ in suc if e == 'U') == 12,
              f"Secure window 41 runs A29/U12 (got {len(suc)})")
        check(pil[-25:] == PIL25, "PIL window quoted final-25 exact")
        check(suc[:25] == SUC25, "Secure window quoted first-25 exact")
        check(0x2a3ec8 - 0x2a3cc0 == 520 and 0x2a3ec8 - 0x2a3ec0 == 8 and 0x2a3cc8 - 0x2a3cc0 == 8
              and min(0x2a3cc0 + 512, 0x2a3ec8 + 512) - max(0x2a3cc0 - 512, 0x2a3ec8 - 512) == 504,
              "distances centre520 / past-end8 / before-start8 / overlap504")
        check(0x2a3de8 + align8(2 * 28 + 2) == 0x2a3e28 and 0x2a3ea0 + align8(2 * 17 + 2) == 0x2a3ec8
              and data[0x2a3ec8:0x2a3ec8 + 15] == b'SecureUcodeLoad',
              "bridge slot chain GraphicsClient->suc8280 ends exactly SecureUcodeLoad@0x2a3ec8")
        between = [r for r in runs_in_range(data, 0x2a39c8, 0x2a3ec8) if 0x2a3cc0 < r[0] < 0x2a3ec8]
        check(len(between) == 18 and between[0][2] == 'PILActivation' and between[-1][2] == 'qcdxkmsuc8280.mbn',
              f"18 full bridge runs between centres (got {len(between)})")

        elf_exp = {"qcvss7150.mbn": (1159200, QCVSS_SHA, (2, 40, 1, 0x0f500000, 0x34, 0, 0x05000000, 52, 32, 5, 40, 0, 0)),
                   "qcdxkmsuc7150.mbn": (14272, SUC_SHA, (2, 164, 1, 0x5000, 0x34, 0, 0x00000003, 52, 32, 3, 0, 0, 0))}
        soc_toks = ['7150','qcvss','qcdxkmsuc','GFXSUC','QCOM','Qualcomm','SM7150','SDM7150','sm7150','sdm7150',
                    '850','8180','7180','8280','8974','SDCC','Adreno','adreno','Hexagon','hexagon']
        for name, (size, sha, elf) in elf_exp.items():
            b = (DXKM / name).read_bytes() if (DXKM / name).is_file() else b""
            check(len(b) == size and hashlib.sha256(b).hexdigest() == sha, f"{name} size/sha MATCH GPUFW1")
            check(hashlib.sha256(b[:128]).hexdigest() == HEAD128_SHA[name], f"{name} first128B sha")
            check(b[:4] == b'\x7fELF' and struct.unpack_from('<HHIIIIIHHHHHH', b, 16) == elf,
                  f"{name} ELF fields {elf}")
            check(not runs_ge6_first4k(b[:4096]), f"{name} first4k string runs>=6 x0 A/U")
            bad = [t for t in soc_toks if b[:4096].count(t.encode()) or b[:4096].count(t.encode('utf-16le'))]
            check(not bad and b[:4096].count(b'ELF') == 1 and b.find(b'ELF') == 1,
                  f"{name} first4k SoC tokens x0 list, ELF x1@1 (bad={bad})")

        raw = INF.read_bytes() if INF.is_file() else b""
        check(len(raw) == 77110 and hashlib.sha256(raw).hexdigest() == INF_SHA and raw[:2] == b"\xff\xfe",
              "INF staged 77110 sha=f8c319e4... BOM")
        lines = raw.decode('utf-16').splitlines() if raw else []
        check(len(lines) == 369, f"INF lines=369 (got {len(lines)})")
        check([lines[n - 1].strip() for n in (29, 30, 31, 32, 33)] ==
              ["QCDX.Files.NTarm_13   = 13", "QCDX.Files.NTarm_11   = 11", "QCDX.Files.NTarm_10   = 10, SysWow64",
               "QCDX.Files.NTarm_10_2 = 10, SysArm32", "QCDX.Files.NTarm_10_3 = 10, SyChpe32"],
              "DestinationDirs :29-33 verbatim")
        check([i + 1 for i, l in enumerate(lines) if l.strip().startswith("CopyFiles")] == [112, 118, 124, 130, 136],
              "CopyFiles directives x5 :112/118/124/130/136")
        dirid = {'[QCDX.Files.NTarm_13]': '13', '[QCDX.Files.NTarm_11]': '11', '[QCDX.Files.NTarm_10]': '10, SysWow64',
                 '[QCDX.Files.NTarm_10_2]': '10, SysArm32', '[QCDX.Files.NTarm_10_3]': '10, SyChpe32'}
        got29 = []
        cur = None
        for i, l in enumerate(lines, 1):
            st = l.strip()
            if st.startswith('['):
                cur = st
                continue
            if cur in dirid and st:
                parts = [p.strip() for p in st.split(',')]
                dest = parts[0]
                src = parts[1] if len(parts) > 1 and parts[1] else dest
                flag = parts[-1] if parts[-1].startswith('0x') else ''
                got29.append((i, dest, src, cur, dirid[cur], flag))
        check(got29 == INF29, f"INF CopyFiles file-lines 29 exact source->dest/section/DIRID (got {len(got29)})")
        check(lines[309].strip() == "qcvss7150.mbn,,,            0x00004000"
              and lines[310].strip() == "qcdxkmsuc7150.mbn,,,        0x00004000",
              ":310/:311 mbn verbatim NTarm_11 DIRID11")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPULANE2-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
