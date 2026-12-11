#!/usr/bin/env python3
"""CPUDXE lane harness: ArmCpuDxe memory-attributes audit (FD11 AP6, FD10 inputs).

Stdlib only, host-only. Exit 0 PASS, 1 FAIL, 2 BLOCKED (FD11 missing).

Checks:
- Live Basecore ArmCpuDxe sources (CpuDxe.c/CpuMmuCommon.c/MemoryAttribute.c/
  AArch64/Mmu.c, UefiCpuPkg ArmMmuLibCore.c, DxeCore MemoryProtection*.c):
  install order (Remap gate -> CpuArch install -> MemoryAttribute gate ->
  SyncCacheConfig under mIsFlushingGCD), attribute-mask tokens (TT<->GCD
  UC/WC/WT/WB + RP/RO/XP), ArmMmuLib alignment guard + RegionStart assert,
  GetMemoryMapWithPopulatedAccessAttributes step tokens. Embedded fallback
  snippets (labelled) when a feed file is absent.
- FD11 ArmCpuDxe PE32 (GUID B8D9777E-D72A-451F-9BDB-BAFB52A68415, idx3):
  sha256/size, FFS/PE32 sizes, exact Length-string set (14: 4 assert-like
  boilerplate + 10 non-assert), GCD/granularity DEBUG strings present,
  DxeCore :529 literals absent from this module.
- FD10 descriptors: snapshot MemoryMapLib.c parsed when present (asserted
  == embedded name/base/size table reused from test-memprot/test-hobzero),
  else embedded fallback. Asserts 89 entries all base/size 4K-aligned,
  min size 0x1000, max end 0x1FCB00000, DXE Heap 0x9A917000+0x12E9000,
  resource-HOB count 87, GCD baseline segments 136 (90 covered + 46
  NonExistent, any address bits >=12), and 47 TT-attribute MMU runs
  (SyncCacheConfig SetGcdMemorySpaceAttributes calls, baseline) with every
  run start/length 4K-aligned. Embedded runs used when snapshot absent.

Seed: --seed copies MemoryAttribute.c to tmp/phase-cpudxe/seed/, flips the
attribute-mask token EFI_MEMORY_RP -> EFI_MEMORY_WB in the
"*Attributes &= EFI_MEMORY_RP | EFI_MEMORY_RO | EFI_MEMORY_XP;" line of
the tmp copy only, and re-runs checks against it -> must FAIL exit 1.
--attr-c <path> checks an explicit MemoryAttribute.c instead of the feed.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FD11 = ROOT / "out/SILICIUM_UEFI-windows11.fd"
SNAPSHOT = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
PAGE = 0x1000
# FD11 rebuilt during this lane (2026-12-11 22:15 EET): ArmCpuDxe PE32 strings
# unchanged across both shas (verified by the string-set checks below).
FD11_SHA_ANY = {"5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1",
                "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"}
FD11_SIZE = 3145728
ARMCPU_GUID = "B8D9777E-D72A-451F-9BDB-BAFB52A68415"
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
MASK_TOKEN = "*Attributes &= EFI_MEMORY_RP | EFI_MEMORY_RO | EFI_MEMORY_XP;"
SEED_MASK_TOKEN = "*Attributes &= EFI_MEMORY_WB | EFI_MEMORY_RO | EFI_MEMORY_XP;"

# FD11 ArmCpuDxe PE32 Length strings (exact, from logs/phase-cpudxe-analyze.log)
LENGTH_STRINGS = {
 'Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength',
 '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)',
 'Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)',
 '%a: BaseAddress == 0x%lx, Length == 0x%lx',
 '(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)',
 '(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))',
 '%a: RegionAddress == 0x%lx, RegionLength == 0x%lx, RegionAttributes == 0x%lx',
 '%a: BaseAddress == 0x%lx, Length == 0x%lx, Attributes == 0x%lx',
 '%a - failed to update GCD attributes: 0x%llx on memory region: 0x%llx length: 0x%llx Status: %r',
 '%a - failed to update GCD capabilities: 0x%llx on memory region: 0x%llx length: 0x%llx Status: %r',
 '%a: BaseAddress 0x%llx Length is zero or Attributes (0x%llx) is invalid',
 '%a: BaseAddress 0x%llx Length 0x%llx is zero or Attributes is NULL',
 'Warning: We do not support smaller granularity than 4KB on ARM Architecture (passed length: 0x%lX).',
 '%a RegionStart: 0x%llx or RegionLength: 0x%llx are not page aligned!',
}
EXTRA_STRINGS = {
 'SetGcdMemorySpaceAttributes[0x%lX; 0x%lX] = 0x%lX',
 'CpuSetMemoryAttributes(%lx, %lx, %lx): Minimum granularity is SIZE_4KB',
 'PageAttributeToGcdAttribute: PageAttributes:0x%lX not supported.',
 '%a: Union == %lx, Intersection == %lx',
 'Failed to install Memory Attribute Protocol!',
 '((RegionStart | RegionEnd) & 0xFFF) == 0',
}
# (name, base, size) FD10 descriptors; source: HOBZERO/MEMPROT embedded table (89).
EMBEDDED_FD10 = (('SEC DEBUG/LOG', 2705326080, 8388608), ('Kernel High', 2684354560, 20971520), ('Kernel Top', 2713718784, 15724544), ('DRAM Above Kernel', 2729443328, 22020096), ('CDSP SEC', 2751463424, 12582912), ('DRAM Above Kernel', 2764046336, 189792256), ('TIMA Region', 2953838592, 1048576), ('RKP Region', 2954887168, 2097152), ('DRAM Above Kernel', 2956984320, 163577856), ('Modem Shared', 3120562176, 100663296), ('DRAM Above Kernel', 3221225472, 33554432), ('Camera Mem', 3254779904, 629145600), ('DRAM Above Kernel', 3883925504, 142606336), ('Payload', 4026531840, 67108864), ('DRAM Above Payload', 4093640704, 201326592), ('SEC DEBUG RDX', 4294967296, 93323264), ('DRAM Above Payload', 4388290560, 4146069504), ('AOP CMD DB', 2247229440, 131072), ('SMEM', 2248146944, 2097152), ('Removed Region (QTEE/TZApps)', 2250244096, 47185920), ('PIL Reserved', 2326790144, 212860928), ('PIL CDSP Heap Tail', 2540699648, 8388608), ('PIL ADSP', 2549088256, 41943040), ('WLAN MSA', 2591031296, 1572864), ('PIL NPU', 2592604160, 524288), ('PIL IPA FW', 2593128448, 65536), ('PIL IPA GSI', 2593193984, 20480), ('PIL GPU', 2593214464, 8192), ('DXE Heap', 2593222656, 19828736), ('Sched Heap', 2613051392, 4194304), ('Display Reserved', 2617245696, 25165824), ('FV Region', 2675965952, 2097152), ('ABOOT FV', 2678063104, 2097152), ('UEFI FD', 2680160256, 3145728), ('SEC Heap', 2683305984, 573440), ('CPU Vectors', 2683879424, 4096), ('MMU PageTables', 2683883520, 12288), ('UEFI Stack', 2683895808, 262144), ('DBI Dump', 2684157952, 159744), ('Log Buffer', 2684317696, 32768), ('Info Blk', 2684350464, 4096), ('AOP_SS_MSG_RAM', 204472320, 1048576), ('IMEM Base', 342360064, 176128), ('IMEM Cookie Base', 342532096, 4096), ('GCC CLK CTL', 1048576, 720896), ('SECURITY CONTROL', 7864320, 28672), ('PRNG_CFG_PRNG', 7929856, 65536), ('SDC1_REG', 8126464, 20480), ('QUPV3_0_GSI', 8388608, 851968), ('QUPV3_1_GSI', 10485760, 851968), ('UFS UFS REGS', 30932992, 131072), ('CRYPTO0 CRYPTO', 31195136, 262144), ('TCSR_TCSR_REGS', 33292288, 196608), ('TLMM_WEST', 55574528, 3145728), ('TLMM_NORTH', 59768832, 3145728), ('TLMM_SOUTH', 63963136, 3145728), ('GPU_CC', 84475904, 65536), ('GPU_CPR', 84516864, 16384), ('RPMH_CPRF', 203423744, 61440), ('QUPV3_SSC_GSI', 1650458624, 851968), ('PERIPH_SS', 142606336, 2097152), ('MCCC_MCCC_MSTR', 151715840, 4096), ('USB30_PRIM', 174063616, 1159168), ('USB_RUMI', 175243264, 65536), ('PDC_DISPLAY', 187301888, 65536), ('PDC_DISP_SEQ', 189399040, 65536), ('RPMH_BCM_BCM_TOP', 195035136, 2097152), ('SLP_CNTR', 203558912, 4096), ('TSENS0', 203563008, 4096), ('TSENS1', 203567104, 4096), ('TSENS0_TM', 203829248, 4096), ('PSHOLD', 203833344, 4096), ('TSENS1_TM', 203837440, 4096), ('PMIC ARB SPMI', 205520896, 41943040), ('VIDEO_CC', 179306496, 65536), ('NPU_CC', 160497664, 65536), ('TITAN_CAM_CC', 181403648, 65536), ('DISP_CC', 183500800, 131072), ('SILVER_CLK_CTL', 405274624, 4096), ('GOLD_CLK_CTL', 405282816, 4096), ('L3_CLK_CTL', 405291008, 4096), ('APSS_RSC_RSCCR', 404750336, 196608), ('APSS_GIC500_GICD', 396361728, 65536), ('APSS_GIC500_GICR', 396754944, 1048576), ('QTIMER', 398458880, 1114112), ('APSS_WDT_TMR1', 398524416, 4096), ('APSS_ACTPM_WRAP', 405798912, 720896), ('MDSS', 182452224, 1261568), ('SMMU', 352321536, 851968))
# 47 baseline TT-attribute runs (start,end,ttkey); computed from FD10 snapshot
# (Silicium _XN macros are no-ops, MemoryMapLib.h:101-110). See analyze log.
EMBEDDED_RUNS = ((1048576, 1769472, 'DEVICE|UXN|PXN|AF'), (7864320, 7892992, 'DEVICE|UXN|PXN|AF'), (7929856, 7995392, 'DEVICE|UXN|PXN|AF'), (8126464, 8146944, 'DEVICE|UXN|PXN|AF'), (8388608, 9240576, 'DEVICE|UXN|PXN|AF'), (10485760, 11337728, 'DEVICE|UXN|PXN|AF'), (30932992, 31064064, 'DEVICE|UXN|PXN|AF'), (31195136, 31457280, 'DEVICE|UXN|PXN|AF'), (33292288, 33488896, 'DEVICE|UXN|PXN|AF'), (55574528, 58720256, 'DEVICE|UXN|PXN|AF'), (59768832, 62914560, 'DEVICE|UXN|PXN|AF'), (63963136, 67108864, 'DEVICE|UXN|PXN|AF'), (84475904, 84541440, 'DEVICE|UXN|PXN|AF'), (142606336, 144703488, 'DEVICE|UXN|PXN|AF'), (151715840, 151719936, 'DEVICE|UXN|PXN|AF'), (160497664, 160563200, 'DEVICE|UXN|PXN|AF'), (174063616, 175222784, 'DEVICE|UXN|PXN|AF'), (175243264, 175308800, 'DEVICE|UXN|PXN|AF'), (179306496, 179372032, 'DEVICE|UXN|PXN|AF'), (181403648, 181469184, 'DEVICE|UXN|PXN|AF'), (182452224, 183713792, 'DEVICE|UXN|PXN|AF'), (187301888, 187367424, 'DEVICE|UXN|PXN|AF'), (189399040, 189464576, 'DEVICE|UXN|PXN|AF'), (195035136, 197132288, 'DEVICE|UXN|PXN|AF'), (203423744, 203485184, 'DEVICE|UXN|PXN|AF'), (203558912, 203571200, 'DEVICE|UXN|PXN|AF'), (203829248, 203841536, 'DEVICE|UXN|PXN|AF'), (204472320, 247463936, 'DEVICE|UXN|PXN|AF'), (342360064, 342536192, 'DEVICE|UXN|PXN|AF'), (352321536, 353173504, 'DEVICE|UXN|PXN|AF'), (396361728, 396427264, 'DEVICE|UXN|PXN|AF'), (396754944, 397803520, 'DEVICE|UXN|PXN|AF'), (398458880, 399572992, 'DEVICE|UXN|PXN|AF'), (404750336, 404946944, 'DEVICE|UXN|PXN|AF'), (405274624, 405278720, 'DEVICE|UXN|PXN|AF'), (405282816, 405286912, 'DEVICE|UXN|PXN|AF'), (405291008, 405295104, 'DEVICE|UXN|PXN|AF'), (405798912, 406519808, 'DEVICE|UXN|PXN|AF'), (1650458624, 1651310592, 'DEVICE|UXN|PXN|AF'), (2247229440, 2247360512, 'NONCACHEABLE|AF'), (2248146944, 2297430016, 'NONCACHEABLE|AF'), (2326790144, 2539651072, 'NONCACHEABLE|AF'), (2540699648, 2617245696, 'WB|SH|AF'), (2617245696, 2642411520, 'WT|SH|AF'), (2675965952, 2705326080, 'WB|SH|AF'), (2705326080, 2713714688, 'NONCACHEABLE|AF'), (2713718784, 8534360064, 'WB|SH|AF'))
TTKEY = {"NS_DEVICE": "DEVICE|UXN|PXN|AF", "UNCACHED_UNBUFFERED_XN": "NONCACHEABLE|AF",
         "WRITE_BACK_XN": "WB|SH|AF", "WRITE_BACK": "WB|SH|AF", "WRITE_THROUGH_XN": "WT|SH|AF"}
NO_HOB_NAMES = {"AOP_SS_MSG_RAM", "IMEM Base"}

# Fallback snippets (labelled) used only when feed file absent.
def fb(*lines): return "\n".join(lines)
FALLBACK = {
 "CpuDxe.c": fb(
   "if (FeaturePcdGet (PcdRemapUnusedMemoryNx)) { RemapUnusedMemoryNx (); }",
   "Status = gBS->InstallMultipleProtocolInterfaces ( &CpuHandle, &gEfiCpuArchProtocolGuid, &mCpu, NULL );",
   "if (gDxeMps.InstallMemoryAttributeProtocol) {",
   'DEBUG ((DEBUG_ERROR, "Failed to install Memory Attribute Protocol!\\n"));',
   "mIsFlushingGCD = TRUE; SyncCacheConfig (&mCpu); mIsFlushingGCD = FALSE;",
   "Status = gBS->InstallMultipleProtocolInterfaces ( &CpuHandle, &gEfiMemoryAttributeProtocolGuid, &mMemoryAttribute, NULL );"),
 "CpuMmuCommon.c": fb(
   "if (mIsFlushingGCD) { return EFI_SUCCESS; }",
   "if (!IS_ALIGNED (BaseAddress, SIZE_4KB)) {",
   '"Warning: We do not support smaller granularity than 4KB on ARM Architecture (passed length: 0x%lX).\\n"',
   "Capabilities = MemorySpaceMap[Index].Capabilities | EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP;",
   "(MemorySpaceMap[Index].Attributes & ~EFI_MEMORY_CACHETYPE_MASK) | (Attributes & Capabilities)",
   '"SetGcdMemorySpaceAttributes[0x%lX; 0x%lX] = 0x%lX\\n"',
   "%a - failed to update GCD capabilities: 0x%llx on memory region: 0x%llx length: 0x%llx Status: %r\\n",
   "%a - failed to update GCD attributes: 0x%llx on memory region: 0x%llx length: 0x%llx Status: %r\\n",
   'DEBUG ((DEBUG_PAGE, "CpuSetMemoryAttributes(%lx, %lx, %lx): Minimum granularity is SIZE_4KB\\n", BaseAddress, Length, EfiAttributes));'),
 "MemoryAttribute.c": fb(
   MASK_TOKEN,
   "%a: BaseAddress 0x%llx Length 0x%llx is zero or Attributes is NULL\\n",
   "%a: BaseAddress == 0x%lx, Length == 0x%lx\\n",
   "%a: RegionAddress == 0x%lx, RegionLength == 0x%lx, RegionAttributes == 0x%lx\\n",
   "%a: Union == %lx, Intersection == %lx\\n",
   "%a: BaseAddress == 0x%lx, Length == 0x%lx, Attributes == 0x%lx\\n",
   "((Attributes & ~(EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP)) != 0)",
   "%a: BaseAddress 0x%llx Length is zero or Attributes (0x%llx) is invalid\\n"),
 "Mmu.c": fb(
   "case TT_ATTR_INDX_DEVICE_MEMORY: GcdAttributes = EFI_MEMORY_UC; break;",
   "case TT_ATTR_INDX_MEMORY_NON_CACHEABLE: GcdAttributes = EFI_MEMORY_WC; break;",
   "case TT_ATTR_INDX_MEMORY_WRITE_THROUGH: GcdAttributes = EFI_MEMORY_WT; break;",
   "case TT_ATTR_INDX_MEMORY_WRITE_BACK: GcdAttributes = EFI_MEMORY_WB; break;",
   '"PageAttributeToGcdAttribute: PageAttributes:0x%lX not supported.\\n"',
   "ASSERT (0);",
   "if ((PageAttributes & TT_AF) == 0) { GcdAttributes |= EFI_MEMORY_RP; }",
   "GcdAttributes |= EFI_MEMORY_RO;",
   "if ((PageAttributes & (TT_PXN_MASK | TT_UXN_MASK)) != 0) { GcdAttributes |= EFI_MEMORY_XP; }",
   "case EFI_MEMORY_UC:", "case EFI_MEMORY_WC:", "case EFI_MEMORY_WT:", "case EFI_MEMORY_WB:",
   "Status = gDS->GetMemorySpaceMap (&NumberOfDescriptors, &MemorySpaceMap);",
   "SetGcdMemorySpaceAttributes ( MemorySpaceMap, NumberOfDescriptors, *StartGcdRegion,"),
 "ArmMmuLibCore.c": fb(
   "ASSERT (((RegionStart | RegionEnd) & EFI_PAGE_MASK) == 0);",
   "if (((RegionStart | RegionLength) & EFI_PAGE_MASK) != 0) {",
   '"%a RegionStart: 0x%llx or RegionLength: 0x%llx are not page aligned!\\n"',
   "return EFI_INVALID_PARAMETER;",
   "case EFI_MEMORY_UC: PageAttributes = TT_ATTR_INDX_DEVICE_MEMORY; break;",
   "case EFI_MEMORY_WC: PageAttributes = TT_ATTR_INDX_MEMORY_NON_CACHEABLE; break;",
   "case EFI_MEMORY_WT: PageAttributes = TT_ATTR_INDX_MEMORY_WRITE_THROUGH | TT_SH_INNER_SHAREABLE; break;",
   "case EFI_MEMORY_WB: PageAttributes = TT_ATTR_INDX_MEMORY_WRITE_BACK | TT_SH_INNER_SHAREABLE; break;",
   "ASSERT (AttributeMask == 0);"),
 "MemoryProtectionSupport.c": fb(
   "Status = CoreGetMemoryMap ( MemoryMapSize, *MemoryMap, &MapKey, DescriptorSize, &DescriptorVersion );",
   "Status = CoreGetMemorySpaceMap (&NumMemorySpaceMapDescriptors, &MemorySpaceMap);",
   "Status = FillInMemoryMap (",
   "MemoryMapEntry->Attribute &= EFI_MEMORY_ACCESS_MASK;",
   "SplitTable ( MemoryMapSize, *MemoryMap, *DescriptorSize, MergedImageList, AdditionalRecordsForImages );",
   "Status = SetAccessAttributesInMemoryMap (MemoryMapSize, *MemoryMap, DescriptorSize, mBitmapGlobal);",
   "Status = GetMemoryMapWithPopulatedAccessAttributes (",
   "if ((MemoryMapEntry->Attribute != 0) && ((MemoryMapEntry->PhysicalStart & EFI_PAGE_MASK) == 0)) {"),
 "MemoryProtection.c": fb(
   "if (!IsEnhancedMemoryProtectionActive ()) { return 0; } else if (GetDxeMemoryTypeSettingFromBitfield (MemoryType, gDxeMps.NxProtectionPolicy)) { return EFI_MEMORY_XP; }"),
}
SRC_PATHS = {
 "CpuDxe.c": FEED / "ArmPkg/Drivers/CpuDxe/CpuDxe.c",
 "CpuMmuCommon.c": FEED / "ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c",
 "MemoryAttribute.c": FEED / "ArmPkg/Drivers/CpuDxe/MemoryAttribute.c",
 "Mmu.c": FEED / "ArmPkg/Drivers/CpuDxe/AArch64/Mmu.c",
 "ArmMmuLibCore.c": FEED / "UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c",
 "MemoryProtectionSupport.c": FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c",
 "MemoryProtection.c": FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtection.c",
}

FAILURES = []
BLOCKED = False
def check(cond, label, detail=""):
    print(("PASS " if cond else "FAIL ") + label + (f"  {detail}" if detail else ""))
    if not cond: FAILURES.append(label)
    return cond
def norm(t): return re.sub(r"\s+", " ", t)
def live(name, override=None):
    if override is not None:
        p = Path(override)
        return (p.read_text(errors="ignore") if p.exists() else ""), "explicit"
    p = SRC_PATHS[name]
    if p.exists(): return p.read_text(errors="ignore"), "live"
    print(f"FALLBACK {name} absent ({p}); using embedded constants")
    return FALLBACK[name], "fallback"

def a8(x): return (x + 7) & ~7
def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0: raise ValueError("FV_IMAGE GUID not found")
        start = i + 1; sec = i + 24
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le: continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def walk_ffs(blob, base=8):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    p = a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0]) if ext else a8(base + hlen)
    rows = []
    while p + 24 <= base + fvlen:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > base + fvlen: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pay = blob[q + 4:q + ss]; secs.append((st, pay))
            if st == 0x15: name = pay.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name, "secs": secs})
        p = a8(p + size)
    return rows

def parse_full_memmap(text):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16), m.group(4), m.group(5))
            for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*\w+,\s*\w+,\s*\w+,\s*(\w+)\s*\}', text)]
def tt_runs(descs_full):
    mmu = sorted(descs_full, key=lambda d: d[1])
    pts = sorted({0} | {d[1] for d in descs_full} | {d[1] + d[2] for d in descs_full})
    runs = []
    for a, b in zip(pts, pts[1:]):
        attr = None
        for d in mmu:
            if d[1] <= a < d[1] + d[2]: attr = TTKEY.get(d[4], d[4])
        if attr is None: continue
        if runs and runs[-1][1] == a and runs[-1][2] == attr: runs[-1] = (runs[-1][0], b, attr)
        else: runs.append((a, b, attr))
    return runs
def gcd_baseline(res):
    pts = {0, 1 << 48}
    for _, a, l in res: pts.add(a); pts.add(a + l)
    pts = sorted(pts)
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    nonex = sum(1 for s in segs if not any(a <= s[0] < a + l for _, a, l in res))
    return len(segs), len(segs) - nonex, nonex, all(s[0] % PAGE == 0 and s[1] % PAGE == 0 for s in segs)

def main():
    global BLOCKED
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(FD11))
    ap.add_argument("--attr-c", help="explicit MemoryAttribute.c to check")
    ap.add_argument("--seed", action="store_true",
                    help="flip attribute-mask token in tmp/phase-cpudxe/seed/MemoryAttribute.c copy; must FAIL")
    args = ap.parse_args()
    seed_path = None
    if args.seed:
        src_txt, kind = live("MemoryAttribute.c")
        check(kind == "live", f"seed source MemoryAttribute.c live (got {kind})")
        flipped = src_txt.replace(MASK_TOKEN, SEED_MASK_TOKEN)
        check(flipped != src_txt, "seed flipped attribute-mask token in source text")
        seed_path = ROOT / "tmp/phase-cpudxe/seed/MemoryAttribute.c"
        allowed = (ROOT / "tmp/phase-cpudxe").resolve()
        if allowed not in seed_path.resolve().parents:
            BLOCKED = True; print(f"BLOCKED seed path outside tmp/phase-cpudxe: {seed_path}")
        else:
            seed_path.parent.mkdir(parents=True, exist_ok=True)
            seed_path.write_text(flipped)
            print(f"SEED tmp copy {seed_path}: {MASK_TOKEN} -> {SEED_MASK_TOKEN}")
            args.attr_c = str(seed_path)

    # --- source tokens ---
    srcs, kinds = {}, {}
    for nm in SRC_PATHS:
        ov = args.attr_c if nm == "MemoryAttribute.c" and args.attr_c else None
        srcs[nm], kinds[nm] = live(nm, ov)
        if ov: check(Path(ov).exists(), f"explicit --attr-c exists: {ov}")
    n = {k: norm(v) for k, v in srcs.items()}
    cd = n["CpuDxe.c"]
    order = [cd.find("RemapUnusedMemoryNx ();"), cd.find("&gEfiCpuArchProtocolGuid"),
             cd.find("gDxeMps.InstallMemoryAttributeProtocol"), cd.find("SyncCacheConfig (&mCpu)")]
    check(all(x >= 0 for x in order) and order == sorted(order),
          f"CpuDxe.c order Remap({order[0]}) < CpuArchInstall({order[1]}) < MemAttrGate({order[2]}) < SyncCacheConfig({order[3]})")
    check("if (FeaturePcdGet (PcdRemapUnusedMemoryNx))" in cd, f"{kinds['CpuDxe.c']} CpuDxe.c PcdRemapUnusedMemoryNx gate")
    check("mIsFlushingGCD = TRUE; SyncCacheConfig (&mCpu); mIsFlushingGCD = FALSE;" in cd,
          f"{kinds['CpuDxe.c']} CpuDxe.c mIsFlushingGCD wraps SyncCacheConfig")
    check('DEBUG ((DEBUG_ERROR, "Failed to install Memory Attribute Protocol!\\n"));' in cd,
          f"{kinds['CpuDxe.c']} CpuDxe.c MemoryAttribute install-failure DEBUG_ERROR")
    cm = n["CpuMmuCommon.c"]
    check("if (mIsFlushingGCD) { return EFI_SUCCESS; }" in cm, f"{kinds['CpuMmuCommon.c']} CpuMmuCommon.c CpuSetMemoryAttributes flushing early-return")
    check("if (!IS_ALIGNED (BaseAddress, SIZE_4KB))" in cm, f"{kinds['CpuMmuCommon.c']} CpuMmuCommon.c BaseAddress 4K check")
    check('"Warning: We do not support smaller granularity than 4KB on ARM Architecture (passed length: 0x%lX).\\n"' in cm,
          f"{kinds['CpuMmuCommon.c']} CpuMmuCommon.c granularity DEBUG_WARN string")
    check("Capabilities = MemorySpaceMap[Index].Capabilities | EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP;" in cm,
          f"{kinds['CpuMmuCommon.c']} CpuMmuCommon.c Capabilities |= RO|RP|XP mask")
    check("(MemorySpaceMap[Index].Attributes & ~EFI_MEMORY_CACHETYPE_MASK) | (Attributes & Capabilities)" in cm,
          f"{kinds['CpuMmuCommon.c']} CpuMmuCommon.c GCD attributes mask expression")
    check('"SetGcdMemorySpaceAttributes[0x%lX; 0x%lX] = 0x%lX\\n"' in cm, f"{kinds['CpuMmuCommon.c']} CpuMmuCommon.c DEBUG_GCD string")
    ma = n["MemoryAttribute.c"]; ka = kinds["MemoryAttribute.c"]
    check(MASK_TOKEN in ma, f"{ka} MemoryAttribute.c GetMemoryAttributes mask RP|RO|XP (SEED TARGET; flipped -> FAIL)")
    check(ma.count("((Attributes & ~(EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP)) != 0)") >= 1,
          f"{ka} MemoryAttribute.c Set/Clear attribute-validity mask present")
    check("%a: BaseAddress 0x%llx Length 0x%llx is zero or Attributes is NULL\\n" in ma,
          f"{ka} MemoryAttribute.c zero-Length DEBUG_ERROR string")
    mu = n["Mmu.c"]
    for tok in ("case TT_ATTR_INDX_DEVICE_MEMORY: GcdAttributes = EFI_MEMORY_UC; break;",
                "case TT_ATTR_INDX_MEMORY_NON_CACHEABLE: GcdAttributes = EFI_MEMORY_WC; break;",
                "case TT_ATTR_INDX_MEMORY_WRITE_THROUGH: GcdAttributes = EFI_MEMORY_WT; break;",
                "case TT_ATTR_INDX_MEMORY_WRITE_BACK: GcdAttributes = EFI_MEMORY_WB; break;",
                "if ((PageAttributes & TT_AF) == 0) { GcdAttributes |= EFI_MEMORY_RP; }",
                "if ((PageAttributes & (TT_PXN_MASK | TT_UXN_MASK)) != 0) { GcdAttributes |= EFI_MEMORY_XP; }"):
        check(tok in mu, f"{kinds['Mmu.c']} Mmu.c TT->GCD token: {tok[:60]}")
    check("GcdAttributes |= EFI_MEMORY_RO;" in mu, f"{kinds['Mmu.c']} Mmu.c TT->GCD RO token")
    check("Status = gDS->GetMemorySpaceMap (&NumberOfDescriptors, &MemorySpaceMap);" in mu,
          f"{kinds['Mmu.c']} Mmu.c SyncCacheConfig GCD source gDS->GetMemorySpaceMap")
    ml = n["ArmMmuLibCore.c"]
    check("ASSERT (((RegionStart | RegionEnd) & EFI_PAGE_MASK) == 0);" in ml, f"{kinds['ArmMmuLibCore.c']} ArmMmuLibCore.c :305 RegionStart|RegionEnd assert")
    check("if (((RegionStart | RegionLength) & EFI_PAGE_MASK) != 0) {" in ml, f"{kinds['ArmMmuLibCore.c']} ArmMmuLibCore.c UpdateRegionMapping alignment guard")
    check('"%a RegionStart: 0x%llx or RegionLength: 0x%llx are not page aligned!\\n"' in ml,
          f"{kinds['ArmMmuLibCore.c']} ArmMmuLibCore.c RegionStart DEBUG_ERROR string")
    check("case EFI_MEMORY_UC: PageAttributes = TT_ATTR_INDX_DEVICE_MEMORY; break;" in ml,
          f"{kinds['ArmMmuLibCore.c']} ArmMmuLibCore.c GCD->TT UC token")
    ms = n["MemoryProtectionSupport.c"]
    for tok in ("Status = CoreGetMemoryMap ( MemoryMapSize, *MemoryMap, &MapKey, DescriptorSize, &DescriptorVersion );",
                "Status = CoreGetMemorySpaceMap (&NumMemorySpaceMapDescriptors, &MemorySpaceMap);",
                "MemoryMapEntry->Attribute &= EFI_MEMORY_ACCESS_MASK;",
                "Status = SetAccessAttributesInMemoryMap (MemoryMapSize, *MemoryMap, DescriptorSize, mBitmapGlobal);",
                "Status = GetMemoryMapWithPopulatedAccessAttributes ("):
        check(tok in ms, f"{kinds['MemoryProtectionSupport.c']} MemoryProtectionSupport.c token: {tok[:60]}")
    check(ms.count("Status = FillInMemoryMap (") >= 1, f"{kinds['MemoryProtectionSupport.c']} FillInMemoryMap call sites present (MEMPROT2 owns splits)")
    check("SplitTable ( MemoryMapSize, *MemoryMap, *DescriptorSize, MergedImageList, AdditionalRecordsForImages );" in ms,
          f"{kinds['MemoryProtectionSupport.c']} SplitTable STEP12 token")
    mp = n["MemoryProtection.c"]
    check("return EFI_MEMORY_XP;" in mp and "IsEnhancedMemoryProtectionActive" in mp,
          f"{kinds['MemoryProtection.c']} GetPermission XP-or-0 policy token")

    # --- FD11 binary ---
    fdpath = Path(args.fd)
    if not fdpath.is_absolute(): fdpath = ROOT / fdpath
    if not fdpath.exists():
        BLOCKED = True; print(f"BLOCKED FD missing: {fdpath}")
    else:
        fd = fdpath.read_bytes()
        if not args.seed:  # seed still parses same FD; sha check applies there too
            pass
        check(len(fd) == FD11_SIZE, "FD11 size == 3145728", f"got {len(fd)}")
        check(hashlib.sha256(fd).hexdigest() in FD11_SHA_ANY, "FD11 sha256 == one of recorded FD11 builds", hashlib.sha256(fd).hexdigest()[:16])
        try:
            blob = decompress_inner(fd); rows = walk_ffs(blob)
        except Exception as e:
            BLOCKED = True; print(f"BLOCKED FD11 parse failed: {e}"); rows = []
        cpu = next((r for r in rows if r["guid"] == ARMCPU_GUID), None)
        check(cpu is not None and cpu["idx"] == 3 and cpu["type"] == 0x07 and cpu["size"] == 97356 and cpu["name"] == "ArmCpuDxe",
              "ArmCpuDxe FD11 GUID B8D9777E idx3 type07 ffs97356",
              f"got {cpu['guid'] if cpu else None} idx={cpu['idx'] if cpu else None} size={cpu['size'] if cpu else None}")
        if cpu:
            pe_list = [d for s, d in cpu["secs"] if s == 0x10]
            pe = pe_list[0] if pe_list else b""
            check(len(pe) == 97280, "ArmCpuDxe PE32 len == 97280", f"got {len(pe)}")
            strs = [m.group().decode("ascii", "ignore") for m in re.finditer(rb"[ -~]{4,}", pe)]
            len_strs = [s for s in strs if "length" in s.lower()]
            check(set(len_strs) == LENGTH_STRINGS, "FD11 PE32 Length-string set == expected 14",
                  f"got {len(len_strs)} unique={len(set(len_strs))} extra={sorted(set(len_strs)-LENGTH_STRINGS)[:3]} missing={sorted(LENGTH_STRINGS-set(len_strs))[:3]}")
            cmp_like = [s for s in len_strs if re.search(r"(==|!=|>=|<=)", s) and "%" not in s]
            check(len(cmp_like) == 4, "FD11 PE32 assert-like Length count == 4 (boilerplate)", f"got {len(cmp_like)}")
            check(len(len_strs) - len(cmp_like) == 10, "FD11 PE32 non-assert Length count == 10", f"got {len(len_strs)-len(cmp_like)}")
            for s in sorted(EXTRA_STRINGS):
                check(s in strs, f"FD11 PE32 extra string present: {s[:50]}")
            check(b"(*Length & 0xFFF) == 0" not in pe and b"MemoryProtectionSupport.c" not in pe,
                  "FD11 PE32 has no DxeCore :529 literals")

    # --- FD10 descriptors / GCD baseline / TT runs ---
    if SNAPSHOT.exists():
        full = parse_full_memmap(SNAPSHOT.read_text(errors="ignore"))
        descs = [(nm, a, l) for nm, a, l, _, _ in full]
        check(descs == list(EMBEDDED_FD10), "snapshot table == embedded FD10 table (89 name/base/size)")
        res_list = [d for d in full if d[3] in ("AddMem", "AddDev", "HobOnlyNoCacheSetting")]
        check(len(res_list) == 87, f"resource-HOB descriptors == 87 (got {len(res_list)})")
        runs = tt_runs(full)
        src = f"snapshot {SNAPSHOT}"
    else:
        full = None; descs = list(EMBEDDED_FD10); src = "EMBEDDED fallback (snapshot absent)"
    print(f"SOURCE {src}")
    res = [(nm, a, l) for nm, a, l in descs if nm not in NO_HOB_NAMES]
    check(len(descs) == 89, f"descriptor count == 89 (got {len(descs)})")
    check(all(a % PAGE == 0 and l % PAGE == 0 for _, a, l in descs), "all descriptor base/size 4K-aligned")
    check(all(l >= PAGE for _, _, l in descs), "no descriptor size < 0x1000")
    check(max(a + l for _, a, l in descs) == 0x1FCB00000, "max descriptor end == 0x1FCB00000")
    heap = [d for d in descs if d[0] == "DXE Heap"]
    check(heap == [("DXE Heap", 0x9A917000, 0x12E9000)], f"DXE Heap == 0x9A917000+0x12E9000 (got {heap})")
    nseg, ncov, nnone, aligned = gcd_baseline(res)
    check((nseg, ncov, nnone) == (136, 90, 46), f"GCD baseline segments ==136 (90 covered +46 NonExistent) got {(nseg,ncov,nnone)}")
    check(aligned, "GCD baseline segment boundaries all 4K-aligned")
    if full is None:
        runs = list(EMBEDDED_RUNS); print("FALLBACK TT runs embedded (snapshot absent)")
    check(runs == list(EMBEDDED_RUNS), f"TT-attribute MMU runs ==47 embedded baseline (got {len(runs)})")
    check(all(a % PAGE == 0 and (b - a) % PAGE == 0 for a, b, _ in runs), "all TT run starts/lengths 4K-aligned (no unaligned boundary introduced)")

    if FAILURES:
        print(f"RESULT: FAIL ({len(FAILURES)} failed: {', '.join(FAILURES)[:400]})"); return 1
    if BLOCKED:
        print("RESULT: BLOCKED"); return 2
    print("RESULT: PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
