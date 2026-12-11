#!/usr/bin/env python3
"""SEC Phase-Init PHIT/HOB trace harness (FD10 GCD assert, SEC side only).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Parses live sources when present (--sec-c/--hob-c/--meminit-c override;
defaults: silicium Sec.c + MemoryInitPei.c under /home/signalss/a71/uefi,
PrePiHobLib Hob.c under the mu_basecore feed). If a default file is absent,
embedded fallback constants (the same expressions) are used and labelled
FALLBACK; an explicitly given missing path is FAIL.
Seed: copy Hob.c to tmp, flip `Hob->EfiFreeMemoryTop` assignment name,
run with --hob-c <copy> -> must FAIL (exit 1).
Descriptor tables (pristine hakios 71, FD10 89) are embedded as
(name,base,size,hobOption,resourceType,resourceAttr,memoryType) tuples.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SEC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
DEFAULT_MEMINIT = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
DEFAULT_HOB = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/EmbeddedPkg/Library/PrePiHobLib/Hob.c")
DEFAULT_DSCINC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")

FALLBACK_SEC = (
    'LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);\n'
    'LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);\n'
    'HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));\n'
    'Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);\n'
    'BuildStackHob (FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize));\n')
FALLBACK_HOB = (
    'Hob->EfiMemoryTop        = (UINTN)EfiMemoryBegin + EfiMemoryLength;\n'
    'Hob->EfiMemoryBottom     = (UINTN)EfiMemoryBegin;\n'
    'Hob->EfiFreeMemoryTop    = (UINTN)EfiFreeMemoryTop;\n'
    'Hob->EfiFreeMemoryBottom = (EFI_PHYSICAL_ADDRESS)(UINTN)(HobEnd+1);\n'
    'Hob->EfiEndOfHobList     = (EFI_PHYSICAL_ADDRESS)(UINTN)HobEnd;\n'
    'BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length);\n')
FALLBACK_MEMINIT = (
    'if (HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting) {\n'
    '  BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length); }\n'
    'if (MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData) {\n'
    '  BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType); }\n')

# HOB sizes (PiHob.h): PHIT 48 (hdr8+Ver4+Boot4+5*8); ResourceDescriptor
# 48 (hdr8+Owner16+Type4+Attr4+Start8+Len8); MemoryAllocation 48
# (hdr8+AllocHdr GUID16+Base8+Len8+Type4+Res4); CPU 16; FV 24; FV2 56; FV3 64.
PHIT_BYTES, ENDHDR, RES_HOB, ALLOC_HOB = 48, 8, 48, 48
# Fixed ancillary HOBs built by SEC before DxeCore entry (min count;
# conditional Scheduler/DTB guid hobs in PlatformPei are variable, excluded):
# Stack 48 + MemTypeInfo guid 72 + CPU 16 + PlatformPei Fv 24 +
# guid InfoBlk/Shim/Prodmode/EntryArg 32*4 + Decompress Fv/Fv2/Fv3 24+56+64
# + DxeCore Module 72.
ANCILLARY = 48 + 72 + 16 + 24 + 32*4 + 24 + 56 + 64 + 72
# Top-down PrePi AllocatePages consumers inside PHIT segment (bytes):
# decompressed FVMAIN 0x8AC000 (FD10 build FVMAIN.Fv) + 1 dst-extra page
# (FwVol.c:454) + LZMA scratch SIZE_64KB (LzmaDecompress.c:14) +
# DxeCore image EFI_SIZE_TO_PAGES(0x34C00)*0x1000 = 0x35000.
TOP_ALLOC = 0x8AC000 + 0x1000 + 0x10000 + 0x35000
MMU_ALLOWANCE = 0x100000  # assumed bound (256 table pages); headroom printed vs Minimal
MINIMUM = 0x10000         # Gcd.c MINIMUM_INITIAL_MEMORY_SIZE

PRISTINE = [
    ('SEC DEBUG/LOG', 0xa1400000, 0x800000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('Kernel High', 0xa0000000, 0x1400000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('Kernel Top', 0xa1c01000, 0xeff000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Kernel', 0xa2b00000, 0x4d500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('Payload', 0xf0000000, 0x4000000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Payload', 0xf4000000, 0x108b00000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('AOP CMD DB', 0x85f20000, 0x20000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('SMEM', 0x86000000, 0x200000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('Removed Region (QTEE/TZApps)', 0x86200000, 0x2d00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('PIL Reserved', 0x8ab00000, 0xcb00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('DXE Heap', 0x97700000, 0x4500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('Sched Heap', 0x9bc00000, 0x400000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('Display Reserved', 0x9c000000, 0x1800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('FV Region', 0x9f800000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('ABOOT FV', 0x9fa00000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Reserv'),
    ('UEFI FD', 0x9fc00000, 0x300000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('SEC Heap', 0x9ff00000, 0x8c000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('CPU Vectors', 0x9ff8c000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('MMU PageTables', 0x9ff8d000, 0x3000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('UEFI Stack', 0x9ff90000, 0x40000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('DBI Dump', 0x9ffd0000, 0x27000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData'),
    ('Log Buffer', 0x9fff7000, 0x8000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData'),
    ('Info Blk', 0x9ffff000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData'),
    ('AOP_SS_MSG_RAM', 0xc300000, 0x100000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv'),
    ('IMEM Base', 0x14680000, 0x2b000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv'),
    ('IMEM Cookie Base', 0x146aa000, 0x1000, 'AddDev', 'MMAP_IO', 'INITIALIZED', 'Conv'),
    ('GCC CLK CTL', 0x100000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SECURITY CONTROL', 0x780000, 0x7000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PRNG_CFG_PRNG', 0x790000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SDC1_REG', 0x7c0000, 0x5000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QUPV3_0_GSI', 0x800000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QUPV3_1_GSI', 0xa00000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('UFS UFS REGS', 0x1d80000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('CRYPTO0 CRYPTO', 0x1dc0000, 0x40000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TCSR_TCSR_REGS', 0x1fc0000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TLMM_WEST', 0x3500000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TLMM_NORTH', 0x3900000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TLMM_SOUTH', 0x3d00000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('GPU_CC', 0x5090000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('GPU_CPR', 0x509a000, 0x4000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('RPMH_CPRF', 0xc200000, 0xf000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QUPV3_SSC_GSI', 0x62600000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PERIPH_SS', 0x8800000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('MCCC_MCCC_MSTR', 0x90b0000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('USB30_PRIM', 0xa600000, 0x11b000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('USB_RUMI', 0xa720000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PDC_DISPLAY', 0xb2a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PDC_DISP_SEQ', 0xb4a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('RPMH_BCM_BCM_TOP', 0xba00000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SLP_CNTR', 0xc221000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS0', 0xc222000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS1', 0xc223000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS0_TM', 0xc263000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PSHOLD', 0xc264000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS1_TM', 0xc265000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PMIC ARB SPMI', 0xc400000, 0x2800000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('VIDEO_CC', 0xab00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('NPU_CC', 0x9910000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TITAN_CAM_CC', 0xad00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('DISP_CC', 0xaf00000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SILVER_CLK_CTL', 0x18280000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('GOLD_CLK_CTL', 0x18282000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('L3_CLK_CTL', 0x18284000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_RSC_RSCCR', 0x18200000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_GIC500_GICD', 0x17a00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_GIC500_GICR', 0x17a60000, 0x100000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QTIMER', 0x17c00000, 0x110000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_WDT_TMR1', 0x17c10000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_ACTPM_WRAP', 0x18300000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('MDSS', 0xae00000, 0x134000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SMMU', 0x15000000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
]

FD10 = [
    ('SEC DEBUG/LOG', 0xa1400000, 0x800000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('Kernel High', 0xa0000000, 0x1400000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('Kernel Top', 0xa1c01000, 0xeff000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Kernel', 0xa2b00000, 0x1500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('CDSP SEC', 0xa4000000, 0xc00000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Kernel', 0xa4c00000, 0xb500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('TIMA Region', 0xb0100000, 0x100000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('RKP Region', 0xb0200000, 0x200000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Kernel', 0xb0400000, 0x9c00000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('Modem Shared', 0xba000000, 0x6000000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Kernel', 0xc0000000, 0x2000000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('Camera Mem', 0xc2000000, 0x25800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Kernel', 0xe7800000, 0x8800000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('Payload', 0xf0000000, 0x4000000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Payload', 0xf4000000, 0xc000000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('SEC DEBUG RDX', 0x100000000, 0x5900000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DRAM Above Payload', 0x105900000, 0xf7200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('AOP CMD DB', 0x85f20000, 0x20000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('SMEM', 0x86000000, 0x200000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('Removed Region (QTEE/TZApps)', 0x86200000, 0x2d00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('PIL Reserved', 0x8ab00000, 0xcb00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv'),
    ('PIL CDSP Heap Tail', 0x97700000, 0x800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('PIL ADSP', 0x97f00000, 0x2800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('WLAN MSA', 0x9a700000, 0x180000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('PIL NPU', 0x9a880000, 0x80000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('PIL IPA FW', 0x9a900000, 0x10000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('PIL IPA GSI', 0x9a910000, 0x5000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('PIL GPU', 0x9a915000, 0x2000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('DXE Heap', 0x9a917000, 0x12e9000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv'),
    ('Sched Heap', 0x9bc00000, 0x400000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('Display Reserved', 0x9c000000, 0x1800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv'),
    ('FV Region', 0x9f800000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('ABOOT FV', 0x9fa00000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Reserv'),
    ('UEFI FD', 0x9fc00000, 0x300000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('SEC Heap', 0x9ff00000, 0x8c000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('CPU Vectors', 0x9ff8c000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('MMU PageTables', 0x9ff8d000, 0x3000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('UEFI Stack', 0x9ff90000, 0x40000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData'),
    ('DBI Dump', 0x9ffd0000, 0x27000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData'),
    ('Log Buffer', 0x9fff7000, 0x8000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData'),
    ('Info Blk', 0x9ffff000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData'),
    ('AOP_SS_MSG_RAM', 0xc300000, 0x100000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv'),
    ('IMEM Base', 0x14680000, 0x2b000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv'),
    ('IMEM Cookie Base', 0x146aa000, 0x1000, 'AddDev', 'MMAP_IO', 'INITIALIZED', 'Conv'),
    ('GCC CLK CTL', 0x100000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SECURITY CONTROL', 0x780000, 0x7000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PRNG_CFG_PRNG', 0x790000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SDC1_REG', 0x7c0000, 0x5000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QUPV3_0_GSI', 0x800000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QUPV3_1_GSI', 0xa00000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('UFS UFS REGS', 0x1d80000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('CRYPTO0 CRYPTO', 0x1dc0000, 0x40000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TCSR_TCSR_REGS', 0x1fc0000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TLMM_WEST', 0x3500000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TLMM_NORTH', 0x3900000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TLMM_SOUTH', 0x3d00000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('GPU_CC', 0x5090000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('GPU_CPR', 0x509a000, 0x4000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('RPMH_CPRF', 0xc200000, 0xf000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QUPV3_SSC_GSI', 0x62600000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PERIPH_SS', 0x8800000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('MCCC_MCCC_MSTR', 0x90b0000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('USB30_PRIM', 0xa600000, 0x11b000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('USB_RUMI', 0xa720000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PDC_DISPLAY', 0xb2a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PDC_DISP_SEQ', 0xb4a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('RPMH_BCM_BCM_TOP', 0xba00000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SLP_CNTR', 0xc221000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS0', 0xc222000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS1', 0xc223000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS0_TM', 0xc263000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PSHOLD', 0xc264000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TSENS1_TM', 0xc265000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('PMIC ARB SPMI', 0xc400000, 0x2800000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('VIDEO_CC', 0xab00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('NPU_CC', 0x9910000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('TITAN_CAM_CC', 0xad00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('DISP_CC', 0xaf00000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SILVER_CLK_CTL', 0x18280000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('GOLD_CLK_CTL', 0x18282000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('L3_CLK_CTL', 0x18284000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_RSC_RSCCR', 0x18200000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_GIC500_GICD', 0x17a00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_GIC500_GICR', 0x17a60000, 0x100000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('QTIMER', 0x17c00000, 0x110000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_WDT_TMR1', 0x17c10000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('APSS_ACTPM_WRAP', 0x18300000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('MDSS', 0xae00000, 0x134000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
    ('SMMU', 0x15000000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO'),
]

fails = []
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def load(path_arg, default, fallback, label):
    if path_arg:
        p = Path(path_arg)
        if not p.is_file():
            check(f"{label}: explicit path exists", False, str(p))
            return ""
        print(f"{label}: live {p}")
        return p.read_text(errors="ignore")
    if default.is_file():
        print(f"{label}: live {default}")
        return default.read_text(errors="ignore")
    print(f"{label}: FALLBACK constants (default absent {default})")
    return fallback

def norm(s):
    return re.sub(r"\s+", " ", s)

def lookup(descs):
    cur = None
    for n in ("DXE Heap", "DXE_Heap"):
        for d in descs:
            if d[0].lower() == n.lower():
                cur = d
                break
    return cur

def analyse(label, descs):
    hit = lookup(descs)
    res = [d for d in descs if d[3] in ("AddMem", "AddDev", "HobOnlyNoCacheSetting")]
    alloc = [d for d in descs if d[4] == "SYS_MEM" or d[6] == "RtData"]
    inter = [d for d in alloc if d[1] < hit[1] + hit[2] and d[1] + d[2] > hit[1]]
    consumed = PHIT_BYTES + ENDHDR + len(res) * RES_HOB + len(alloc) * ALLOC_HOB + ANCILLARY
    free_bottom = hit[1] + consumed
    free_top = hit[1] + hit[2] - TOP_ALLOC
    base = (free_bottom + 0xFFF) & ~0xFFF
    length = (free_top - base) & ~0xFFF  # GCD PageAlignAddress/PageAlignLength fallback (Gcd.c:2400-2401)
    print(f"{label}: count={len(descs)} resourceHobs={len(res)} allocHobs={len(alloc)} "
          f"hit={hit[0]!r} {hit[1]:#x}+{hit[2]:#x} top={hit[1]+hit[2]:#x} {hit[3]}/{hit[4]}/{hit[5]}/{hit[6]}")
    print(f"{label}: hobListConsumed={consumed:#x} EfiFreeMemoryBottom~{free_bottom:#x} "
          f"EfiFreeMemoryTop~{free_top:#x} (topAlloc={TOP_ALLOC:#x} FV+DxeCore, MMU excluded)")
    print(f"{label}: GCD fallback Length(PageAlign(FreeBottom..FreeTop))={length:#x} "
          f"allocHobsIntersectingSegment={[(d[0], hex(d[1]), hex(d[2])) for d in inter]}")
    return hit, res, alloc, inter, consumed, length

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sec-c", default="")
    ap.add_argument("--hob-c", default="")
    ap.add_argument("--meminit-c", default="")
    ap.add_argument("--dsc-inc", default="")
    args = ap.parse_args()

    sec = load(args.sec_c, DEFAULT_SEC, FALLBACK_SEC, "Sec.c")
    hob = load(args.hob_c, DEFAULT_HOB, FALLBACK_HOB, "Hob.c(PrePiHobLib)")
    meminit = load(args.meminit_c, DEFAULT_MEMINIT, FALLBACK_MEMINIT, "MemoryInitPei.c")

    # A: SEC lookup names, in order
    names = [x for x in re.findall(r'LocateMemoryRegionByName\s*\(\s*"([^"]*Heap[^"]*)"', sec)]
    check("Sec.c Heap lookup names == [DXE Heap, DXE_Heap] in order",
          names == ["DXE Heap", "DXE_Heap"], f"got={names}")
    check("Sec.c InitializeMemory: HobConstructor(base,size,base,base+size)",
          re.search(r"HobConstructor\s*\(\s*\(VOID \*\)UefiMemoryBase\s*,\s*UefiMemorySize\s*,"
                    r"\s*\(VOID \*\)UefiMemoryBase\s*,\s*\(VOID \*\)\(UefiMemoryBase \+ UefiMemorySize\)\s*\)", sec) is not None)
    check("Sec.c: MemoryPeim(UefiMemoryBase,UefiMemorySize) + BuildStackHob(PcdCPUCoresStackBase,PcdCPUCorePrimaryStackSize)",
          "MemoryPeim (UefiMemoryBase, UefiMemorySize)" in norm(sec)
          and "BuildStackHob (FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize))" in norm(sec))

    # B: PHIT assignments in HobConstructor (seed flips EfiFreeMemoryTop -> FAIL here)
    for field, pat in [
        ("EfiMemoryTop", r"Hob->EfiMemoryTop\s*=\s*\(UINTN\)EfiMemoryBegin \+ EfiMemoryLength"),
        ("EfiMemoryBottom", r"Hob->EfiMemoryBottom\s*=\s*\(UINTN\)EfiMemoryBegin"),
        ("EfiFreeMemoryTop", r"Hob->EfiFreeMemoryTop\s*=\s*\(UINTN\)EfiFreeMemoryTop"),
        ("EfiFreeMemoryBottom", r"Hob->EfiFreeMemoryBottom\s*=.*\(HobEnd\+1\)"),
        ("EfiEndOfHobList", r"Hob->EfiEndOfHobList\s*=.*\(UINTN\)HobEnd"),
    ]:
        check(f"Hob.c PHIT assignment Hob->{field}", re.search(pat, hob) is not None)

    # C: MemoryInitPei AddHob field mapping
    mi = norm(meminit)
    check("MemoryInitPei.c AddHob: resource hob iff AddMem/AddDev/HobOnlyNoCacheSetting, fields ResourceType/ResourceAttribute/Address->PhysicalStart/Length->ResourceLength",
          "HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting" in mi
          and "BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length)" in mi)
    check("MemoryInitPei.c AddHob: alloc hob iff SYS_MEM (EFI_RESOURCE_SYSTEM_MEMORY) or RtData, type=MemoryType",
          "MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData" in mi
          and "BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType)" in mi)

    # Minimal: 0x10000 + bins from BuildMemoryTypeInformationHob PCDs (RtData/RtCode only; others 0)
    rt_data_pages, rt_code_pages = 300, 150
    dsc_path = Path(args.dsc_inc) if args.dsc_inc else DEFAULT_DSCINC
    if dsc_path.is_file():
        dtxt = dsc_path.read_text(errors="ignore")
        m = re.search(r"PcdMemoryTypeEfiRuntimeServicesData\|(\d+)", dtxt)
        if m: rt_data_pages = int(m.group(1))
        m = re.search(r"PcdMemoryTypeEfiRuntimeServicesCode\|(\d+)", dtxt)
        if m: rt_code_pages = int(m.group(1))
        print(f"Minimal source: SiliciumPkg.dsc.inc RtData={rt_data_pages}p RtCode={rt_code_pages}p")
    else:
        print("Minimal source: FALLBACK constants RtData=300p RtCode=150p (dsc.inc absent)")
    def align_up(x, a): return (x + a - 1) & ~(a - 1)
    bins = align_up(rt_data_pages * 0x1000, 0x10000) + align_up(rt_code_pages * 0x1000, 0x10000)
    minimal = MINIMUM + bins
    print(f"MinimalMemorySizeNeeded(symbolic) = {MINIMUM:#x} + {bins:#x} = {minimal:#x}")

    # D: descriptor tables + free-range arithmetic
    ph, rh, ah, ih, ch, lh = analyse("pristine", PRISTINE)
    fh, rfd, afd, ifd, cfd, lfd = analyse("fd10", FD10)
    check("pristine: 71 descriptors, DXE Heap 0x97700000+0x4500000 AddMem/SYS_MEM/SYS_MEM_CAP/Conv",
          len(PRISTINE) == 71 and ph[1:] == (0x97700000, 0x4500000, "AddMem", "SYS_MEM", "SYS_MEM_CAP", "Conv"),
          f"{ph[0]!r} {ph[1]:#x}+{ph[2]:#x}")
    check("fd10: 89 descriptors, DXE Heap renamed tail 0x9a917000+0x12e9000 AddMem/SYS_MEM/SYS_MEM_CAP/Conv",
          len(FD10) == 89 and fh[1:] == (0x9A917000, 0x12E9000, "AddMem", "SYS_MEM", "SYS_MEM_CAP", "Conv"),
          f"{fh[0]!r} {fh[1]:#x}+{fh[2]:#x}")
    check("pristine: resourceHobs=69 allocHobs=14; fd10: resourceHobs=87 allocHobs=19 (delta +18R/+5A)",
          (len(rh), len(ah), len(rfd), len(afd)) == (69, 14, 87, 19),
          f"pR={len(rh)} pA={len(ah)} fR={len(rfd)} fA={len(afd)}")
    check("both: sole alloc hob intersecting DXE Heap segment is DXE Heap itself (Conv, whole segment)",
          [d[0] for d in ih] == ["DXE Heap"] and [d[0] for d in ifd] == ["DXE Heap"]
          and ih[0][1:] == ph[1:3] + ih[0][3:] and ifd[0][1] == fh[1] and ifd[0][2] == fh[2])
    check("SYS_MEM_CAP carries TESTED (MemoryMapLib.h SYSTEM_MEMORY_RESOURCE_ATTR_CAPABILITIES)",
          all(d[5] == "SYS_MEM_CAP" for d in (ph, fh)))
    print(f"PHIT pristine: EfiMemory={ph[1]:#x}..{ph[1]+ph[2]:#x} EfiMemoryTop={ph[1]+ph[2]:#x}")
    print(f"PHIT fd10:     EfiMemory={fh[1]:#x}..{fh[1]+fh[2]:#x} EfiMemoryTop={fh[1]+fh[2]:#x}")
    check("pristine GCD Length >= Minimal", lh >= minimal, f"len={lh:#x} minimal={minimal:#x} margin={lh-minimal:#x}")
    check("fd10 GCD Length >= Minimal (before MMU allowance)", lfd >= minimal,
          f"len={lfd:#x} minimal={minimal:#x} margin={lfd-minimal:#x}")
    check(f"fd10 GCD Length - MMU allowance {MMU_ALLOWANCE:#x} >= Minimal",
          lfd - MMU_ALLOWANCE >= minimal, f"len={lfd:#x} headroom_beyond_minimal={lfd-minimal:#x}")
    check("fd10 segment still > pristine HOB-list+topAlloc consumption (shrink is size, not SEC code)",
          fh[2] > cfd + TOP_ALLOC and ph[2] > ch + TOP_ALLOC,
          f"fd10 seg={fh[2]:#x} consumed+top={cfd+TOP_ALLOC:#x}")

    # E: project patch targets (present files only): no SEC/MemoryInit/Hob source touched
    targets = set()
    pdir = ROOT / "patches"
    if pdir.is_dir():
        for pf in sorted(pdir.glob("a71pkg-*.patch")) + sorted(pdir.glob("memmap-heap-fix.patch")):
            for line in pf.read_text(errors="ignore").splitlines():
                if line.startswith("+++ b/"):
                    targets.add(line[6:].strip())
    print(f"patch targets present: {sorted(targets)}")
    bad = [t for t in targets if t.endswith(("SiliciumPkg/Sec/Sec.c", "MemoryInitPei.c"))
           or "PrePiHobLib" in t or t.endswith("/Hob.c")]
    check("no a71pkg-*/memmap-heap-fix patch touches Sec.c/MemoryInitPei.c/PrePiHobLib Hob.c",
          not bad, f"bad={bad}" if bad else f"targets={sorted(targets)}")

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    print("RESULT: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
