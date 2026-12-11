#!/usr/bin/env python3
"""PEI MMU page-table allocation harness (MMUALLOC lane).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Question: SEC/PEI MMU tables -- descriptor-fixed at "MMU PageTables"
0x9FF8D000+0x3000, or heap-allocated? -- and how many PHIT bytes eat.

Method: faithful Python mirror of Basecore ArmMmuLibCore
UpdateRegionMappingRecursive allocation counting (root level 0 for
40-bit PA: T0SZ=24, GetRootTableLevel=0), fed the full descriptor
tables. Embedded pristine (71) + FD10 (89, reconstructed by applying
the memmap patch stack to pristine) are parsed; live Mu / Basecore
sources are checked when present (FALLBACK constants labelled when a
live file is absent; an explicitly given --memmap-c missing is FAIL).

Seed: --mmu-address 0x9B000000 (descriptor moved inside DXE Heap
segment) -> descriptor asserts must FAIL, exit 1.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MU = Path("/home/signalss/a71/uefi")
BASE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
DEF_MEMMAP = MU / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DEF_MEMINIT = MU / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
DEF_SEC = MU / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
DEF_ARMMMU = BASE / "UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c"
DEF_ALLOC = BASE / "EmbeddedPkg/Library/PrePiMemoryAllocationLib/MemoryAllocationLib.c"
DEF_HOB = BASE / "EmbeddedPkg/Library/PrePiHobLib/Hob.c"
DEF_MMUH = BASE / "MdePkg/Include/AArch64/AArch64Mmu.h"

# Descriptor tuple: (name, addr, len, hobOption, resourceType,
# resourceAttr, memoryType, armAttr) -- MemoryMapLib.c field order.
EMBEDDED_PRISTINE = (
    ('SEC DEBUG/LOG', 0xa1400000, 0x800000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('Kernel High', 0xa0000000, 0x1400000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('Kernel Top', 0xa1c01000, 0xeff000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 0xa2b00000, 0x4d500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Payload', 0xf0000000, 0x4000000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Payload', 0xf4000000, 0x108b00000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('AOP CMD DB', 0x85f20000, 0x20000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('SMEM', 0x86000000, 0x200000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('Removed Region (QTEE/TZApps)', 0x86200000, 0x2d00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('PIL Reserved', 0x8ab00000, 0xcb00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('DXE Heap', 0x97700000, 0x4500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Sched Heap', 0x9bc00000, 0x400000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('Display Reserved', 0x9c000000, 0x1800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_THROUGH_XN'),
    ('FV Region', 0x9f800000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('ABOOT FV', 0x9fa00000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('UEFI FD', 0x9fc00000, 0x300000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK'),
    ('SEC Heap', 0x9ff00000, 0x8c000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('CPU Vectors', 0x9ff8c000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK'),
    ('MMU PageTables', 0x9ff8d000, 0x3000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('UEFI Stack', 0x9ff90000, 0x40000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('DBI Dump', 0x9ffd0000, 0x27000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('Log Buffer', 0x9fff7000, 0x8000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('Info Blk', 0x9ffff000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('AOP_SS_MSG_RAM', 0xc300000, 0x100000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('IMEM Base', 0x14680000, 0x2b000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('IMEM Cookie Base', 0x146aa000, 0x1000, 'AddDev', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('GCC CLK CTL', 0x100000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SECURITY CONTROL', 0x780000, 0x7000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PRNG_CFG_PRNG', 0x790000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SDC1_REG', 0x7c0000, 0x5000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_0_GSI', 0x800000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_1_GSI', 0xa00000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('UFS UFS REGS', 0x1d80000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('CRYPTO0 CRYPTO', 0x1dc0000, 0x40000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TCSR_TCSR_REGS', 0x1fc0000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_WEST', 0x3500000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_NORTH', 0x3900000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_SOUTH', 0x3d00000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GPU_CC', 0x5090000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GPU_CPR', 0x509a000, 0x4000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('RPMH_CPRF', 0xc200000, 0xf000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_SSC_GSI', 0x62600000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PERIPH_SS', 0x8800000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('MCCC_MCCC_MSTR', 0x90b0000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('USB30_PRIM', 0xa600000, 0x11b000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('USB_RUMI', 0xa720000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PDC_DISPLAY', 0xb2a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PDC_DISP_SEQ', 0xb4a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('RPMH_BCM_BCM_TOP', 0xba00000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SLP_CNTR', 0xc221000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS0', 0xc222000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS1', 0xc223000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS0_TM', 0xc263000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PSHOLD', 0xc264000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS1_TM', 0xc265000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PMIC ARB SPMI', 0xc400000, 0x2800000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('VIDEO_CC', 0xab00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('NPU_CC', 0x9910000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TITAN_CAM_CC', 0xad00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('DISP_CC', 0xaf00000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SILVER_CLK_CTL', 0x18280000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GOLD_CLK_CTL', 0x18282000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('L3_CLK_CTL', 0x18284000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_RSC_RSCCR', 0x18200000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_GIC500_GICD', 0x17a00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_GIC500_GICR', 0x17a60000, 0x100000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QTIMER', 0x17c00000, 0x110000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_WDT_TMR1', 0x17c10000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_ACTPM_WRAP', 0x18300000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('MDSS', 0xae00000, 0x134000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SMMU', 0x15000000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
)
EMBEDDED_FD10 = (
    ('SEC DEBUG/LOG', 0xa1400000, 0x800000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('Kernel High', 0xa0000000, 0x1400000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('Kernel Top', 0xa1c01000, 0xeff000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 0xa2b00000, 0x1500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('CDSP SEC', 0xa4000000, 0xc00000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 0xa4c00000, 0xb500000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('TIMA Region', 0xb0100000, 0x100000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('RKP Region', 0xb0200000, 0x200000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 0xb0400000, 0x9c00000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Modem Shared', 0xba000000, 0x6000000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 0xc0000000, 0x2000000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Camera Mem', 0xc2000000, 0x25800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 0xe7800000, 0x8800000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Payload', 0xf0000000, 0x4000000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Payload', 0xf4000000, 0xc000000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('SEC DEBUG RDX', 0x100000000, 0x5900000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Payload', 0x105900000, 0xf7200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('AOP CMD DB', 0x85f20000, 0x20000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('SMEM', 0x86000000, 0x200000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('Removed Region (QTEE/TZApps)', 0x86200000, 0x2d00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('PIL Reserved', 0x8ab00000, 0xcb00000, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('PIL CDSP Heap Tail', 0x97700000, 0x800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL ADSP', 0x97f00000, 0x2800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('WLAN MSA', 0x9a700000, 0x180000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL NPU', 0x9a880000, 0x80000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL IPA FW', 0x9a900000, 0x10000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL IPA GSI', 0x9a910000, 0x5000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL GPU', 0x9a915000, 0x2000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DXE Heap', 0x9a917000, 0x12e9000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Sched Heap', 0x9bc00000, 0x400000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('Display Reserved', 0x9c000000, 0x1800000, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_THROUGH_XN'),
    ('FV Region', 0x9f800000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('ABOOT FV', 0x9fa00000, 0x200000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('UEFI FD', 0x9fc00000, 0x300000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK'),
    ('SEC Heap', 0x9ff00000, 0x8c000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('CPU Vectors', 0x9ff8c000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK'),
    ('MMU PageTables', 0x9ff8d000, 0x3000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('UEFI Stack', 0x9ff90000, 0x40000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('DBI Dump', 0x9ffd0000, 0x27000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('Log Buffer', 0x9fff7000, 0x8000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('Info Blk', 0x9ffff000, 0x1000, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('AOP_SS_MSG_RAM', 0xc300000, 0x100000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('IMEM Base', 0x14680000, 0x2b000, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('IMEM Cookie Base', 0x146aa000, 0x1000, 'AddDev', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('GCC CLK CTL', 0x100000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SECURITY CONTROL', 0x780000, 0x7000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PRNG_CFG_PRNG', 0x790000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SDC1_REG', 0x7c0000, 0x5000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_0_GSI', 0x800000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_1_GSI', 0xa00000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('UFS UFS REGS', 0x1d80000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('CRYPTO0 CRYPTO', 0x1dc0000, 0x40000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TCSR_TCSR_REGS', 0x1fc0000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_WEST', 0x3500000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_NORTH', 0x3900000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_SOUTH', 0x3d00000, 0x300000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GPU_CC', 0x5090000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GPU_CPR', 0x509a000, 0x4000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('RPMH_CPRF', 0xc200000, 0xf000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_SSC_GSI', 0x62600000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PERIPH_SS', 0x8800000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('MCCC_MCCC_MSTR', 0x90b0000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('USB30_PRIM', 0xa600000, 0x11b000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('USB_RUMI', 0xa720000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PDC_DISPLAY', 0xb2a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PDC_DISP_SEQ', 0xb4a0000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('RPMH_BCM_BCM_TOP', 0xba00000, 0x200000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SLP_CNTR', 0xc221000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS0', 0xc222000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS1', 0xc223000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS0_TM', 0xc263000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PSHOLD', 0xc264000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS1_TM', 0xc265000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PMIC ARB SPMI', 0xc400000, 0x2800000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('VIDEO_CC', 0xab00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('NPU_CC', 0x9910000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TITAN_CAM_CC', 0xad00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('DISP_CC', 0xaf00000, 0x20000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SILVER_CLK_CTL', 0x18280000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GOLD_CLK_CTL', 0x18282000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('L3_CLK_CTL', 0x18284000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_RSC_RSCCR', 0x18200000, 0x30000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_GIC500_GICD', 0x17a00000, 0x10000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_GIC500_GICR', 0x17a60000, 0x100000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QTIMER', 0x17c00000, 0x110000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_WDT_TMR1', 0x17c10000, 0x1000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_ACTPM_WRAP', 0x18300000, 0xb0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('MDSS', 0xae00000, 0x134000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SMMU', 0x15000000, 0xd0000, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
)

MMU_NAME, MMU_ADDR, MMU_LEN = "MMU PageTables", 0x9FF8D000, 0x3000
HEAP_TOP = 0x9BC00000
FD10_HEAP = (0x9A917000, 0x12E9000)
PRI_HEAP = (0x97700000, 0x4500000)
ALLOC_HOB, PAGE = 48, 0x1000
ANCILLARY = 48 + 72 + 16 + 24 + 32*4 + 24 + 56 + 64 + 72  # 504 B, SECPHIT sec.4b
TOP_EXCL_MMU = 0x8AC000 + 0x1000 + 0x10000 + 0x35000     # FVMAIN+dst page+scratch+DxeCore = 0x8F2000
MINIMUM = 0x1E0000                                        # SECPHIT sec.5 MinimalMemorySizeNeeded

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)

def overlap(a_start, a_len, b_start, b_len):
    return max(0, min(a_start+a_len, b_start+b_len) - max(a_start, b_start))

def hob_counts(descs):
    res = sum(1 for d in descs if d[3] in ("AddMem", "AddDev", "HobOnlyNoCacheSetting"))
    alloc = sum(1 for d in descs if d[4] == "SYS_MEM" or d[6] == "RtData")
    return res, alloc

def simulate(descs, heap_top):
    """Mirror UpdateRegionMappingRecursive (ArmMmuLibCore.c:280ff):
    root level 0, 512 entries/table, AllocatePages(1) top-down per new
    table. Returns allocated page addresses in allocation order."""
    regions = sorted(descs, key=lambda d: d[1])
    tables, allocs, free_top = {}, [], [heap_top]
    def allocate():
        addr = free_top[0] - PAGE; free_top[0] = addr
        tables[addr] = [[0, None, None] for _ in range(512)]; allocs.append(addr)
        return addr
    def upd(rs, re_, pt, level, tag):
        block_shift = (level + 1) * 9 + 16
        block_mask = (1 << (64 - block_shift)) - 1
        while rs < re_:
            block_end = min(re_, (rs | block_mask) + 1)
            idx = (rs >> (64 - block_shift)) & 511
            etype, child, etag = tables[pt][idx]
            is_table = level < 3 and etype == 3
            is_block = (etype == 3) if level == 3 else (etype == 1)
            force = (level <= 0 or ((rs | block_end) & block_mask) != 0
                     or (level < 3 and (pt & ~block_mask & (2**64-1)) == rs) or is_table)
            if force:
                assert level < 3
                if not is_table:
                    if is_block and etag == tag:
                        rs = block_end; continue
                    new_child = allocate()
                    if is_block:  # split existing block entry, keep old attrs
                        upd(rs & ~block_mask & (2**64-1), (rs | block_mask) + 1, new_child, level+1, etag)
                    child = new_child
                upd(rs, block_end, child, level+1, tag)
                if not is_table: tables[pt][idx] = [3, child, tag]
            else:
                tables[pt][idx] = [3 if level == 3 else 1, rs, tag]
            rs = block_end
    root = allocate()
    for d in regions: upd(d[1], d[1] + d[2], root, 0, d[7])
    return allocs

def parse_descriptors(text):
    out = []
    for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}', text):
        out.append((m.group(1), int(m.group(2), 16), int(m.group(3), 16),
                    m.group(4), m.group(5), m.group(6), m.group(7), m.group(8)))
    return out

def live_text(path, fallback, label):
    if path.exists(): return path.read_text(errors="ignore"), "live"
    print(f"FALLBACK {label} absent ({path}); using embedded constants")
    return fallback, "fallback"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--memmap-c", help="explicit MemoryMapLib.c to parse (pristine live)")
    ap.add_argument("--mmu-address", help="seed: override MMU PageTables descriptor address (hex)")
    ap.add_argument("--no-live", action="store_true", help="skip live Mu/Basecore files, embedded only")
    args = ap.parse_args()

    pri = [tuple(d) for d in EMBEDDED_PRISTINE]
    fd10 = [tuple(d) for d in EMBEDDED_FD10]
    if args.mmu_address:
        seed_addr = int(args.mmu_address, 0)
        fd10 = [(n, seed_addr if n == MMU_NAME else a, l, h, r, ra, mt, arm) for (n, a, l, h, r, ra, mt, arm) in fd10]
        pri = [(n, seed_addr if n == MMU_NAME else a, l, h, r, ra, mt, arm) for (n, a, l, h, r, ra, mt, arm) in pri]
        print(f"SEED mmu-address override -> {seed_addr:#x}")

    # --- descriptor asserts (embedded) ---
    for label, descs, heap, n_exp, res_exp, alloc_exp in (
            ("pristine71", pri, PRI_HEAP, 71, 69, 14),
            ("fd10-89", fd10, FD10_HEAP, 89, 87, 19)):
        by_name = {d[0]: d for d in descs}
        check(len(descs) == n_exp, f"{label} descriptor count == {n_exp}")
        check(hob_counts(descs) == (res_exp, alloc_exp), f"{label} resource/alloc HOB counts == {(res_exp, alloc_exp)}")
        mmu = by_name[MMU_NAME]
        check((mmu[1], mmu[2]) == (MMU_ADDR, MMU_LEN), f"{label} MMU PageTables == {MMU_ADDR:#x}+{MMU_LEN:#x} (got {mmu[1]:#x}+{mmu[2]:#x})")
        check(by_name["CPU Vectors"][1] + by_name["CPU Vectors"][2] == mmu[1], f"{label} CPU Vectors ends where MMU PageTables starts")
        check(mmu[1] + mmu[2] == by_name["UEFI Stack"][1] == 0x9FF90000, f"{label} MMU PageTables ends where UEFI Stack starts (0x9FF90000)")
        seg = by_name["DXE Heap"]
        check((seg[1], seg[2]) == heap and seg[1] + seg[2] == HEAP_TOP, f"{label} DXE Heap == {heap[0]:#x}+{heap[1]:#x} top {HEAP_TOP:#x}")
        check(overlap(mmu[1], mmu[2], heap[0], heap[1]) == 0, f"{label} MMU descriptor overlap with DXE Heap segment == 0")

    # --- live MemoryMapLib parse (pristine) ---
    if args.memmap_c:
        p = Path(args.memmap_c)
        check(p.exists(), f"explicit --memmap-c exists: {p}")
        if p.exists():
            live = parse_descriptors(p.read_text(errors="ignore"))
            check(len(live) == 71, "live memmap descriptor count == 71")
            lm = {d[0]: d for d in live}.get(MMU_NAME)
            check(lm is not None and (lm[1], lm[2]) == (MMU_ADDR, MMU_LEN), "live MMU PageTables descriptor matches")
    elif not args.no_live and DEF_MEMMAP.exists():
        live = parse_descriptors(DEF_MEMMAP.read_text(errors="ignore"))
        lm = {d[0]: d for d in live}.get(MMU_NAME)
        check(len(live) == 71 and lm is not None and (lm[1], lm[2]) == (MMU_ADDR, MMU_LEN),
              "live Mu MemoryMapLib.c: 71 descs, MMU PageTables 0x9FF8D000+0x3000")
    else:
        print("FALLBACK live memmap absent; embedded pristine used")

    # --- code trail (live or fallback) ---
    if not args.no_live:
        meminit, km = live_text(DEF_MEMINIT, "ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);", "MemoryInitPei.c")
        check("ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize)" in meminit, f"{km} MemoryInitPei.c ArmConfigureMmu call")
        check(meminit.count("TranslationTableBase") == 2 and meminit.count("TranslationTableSize") == 2,
              "MemoryInitPei.c TranslationTableBase/Size outputs never read (decl+call only)")
        check("MMU PageTables" not in meminit, "MemoryInitPei.c never references descriptor address")
        sec, ks = live_text(DEF_SEC, "HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));", "Sec.c")
        check("HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize" in sec, f"{ks} Sec.c HobConstructor at heap base")
        check("MMU PageTables" not in sec, "Sec.c never references descriptor address")
        arm, ka = live_text(DEF_ARMMMU, "TranslationTable = AllocatePages (1);", "ArmMmuLibCore.c")
        check(arm.count("AllocatePages (1)") >= 2, f"{ka} ArmMmuLibCore.c AllocatePages(1) root+recursive (>={2})")
        check("ArmSetTTBR0 (TranslationTable)" in arm, "ArmMmuLibCore.c TTBR0 = heap allocation")
        check("MMU PageTables" not in arm, "ArmMmuLibCore.c never references descriptor address")
        alloc, kl = live_text(DEF_ALLOC, "return InternalAllocatePages (Pages, EfiBootServicesData);", "PrePiMemoryAllocationLib")
        check("InternalAllocatePages (Pages, EfiBootServicesData)" in alloc and "BuildMemoryAllocationHob (" in alloc, f"{kl} PrePi AllocatePages top-down BsData + alloc HOB")
        check("allocated memory is lost" in alloc, "PrePi FreePages is no-op (orphans lost too)")
        hob, kh = live_text(DEF_HOB, "CreateHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, sizeof (EFI_HOB_MEMORY_ALLOCATION))", "PrePiHobLib")
        check("EFI_HOB_TYPE_MEMORY_ALLOCATION, sizeof (EFI_HOB_MEMORY_ALLOCATION)" in hob, f"{kh} BuildMemoryAllocationHob = MEMORY_ALLOCATION HOB (48B)")

    # --- simulation: exact table counts ---
    for label, descs, heap, pages_exp in (("pristine", pri, PRI_HEAP, 41), ("fd10", fd10, FD10_HEAP, 47)):
        allocs = simulate(descs, heap[0] + heap[1])
        lo, hi = min(allocs), max(allocs) + PAGE
        check(len(allocs) == pages_exp, f"{label} MMU tables == {pages_exp} pages ({pages_exp*PAGE:#x} B)")
        check(allocs == sorted(allocs, reverse=True) and hi == heap[0] + heap[1] and lo == hi - len(allocs)*PAGE,
              f"{label} tables contiguous top-down [{lo:#x}, {hi:#x})")
        check(overlap(lo, hi-lo, heap[0], heap[1]) == hi-lo, f"{label} runtime tables 100% inside DXE Heap segment")
        check(not any(MMU_ADDR <= a < MMU_ADDR + MMU_LEN for a in allocs), f"{label} no table page inside MMU descriptor range")

    # --- PHIT/GCD arithmetic, FD10 ---
    res, alc = hob_counts(fd10)
    low_excl = 56 + (res + alc) * ALLOC_HOB + ANCILLARY
    low_incl = low_excl + 47 * ALLOC_HOB
    len_excl = FD10_HEAP[1] - low_excl - TOP_EXCL_MMU
    len_incl = FD10_HEAP[1] - low_incl - (TOP_EXCL_MMU + 47 * PAGE)
    check(low_excl == 0x1610, f"fd10 HOB-list low-end excl MMU == 0x1610 (got {low_excl:#x})")
    check(low_incl == 0x1EE0, f"fd10 HOB-list low-end incl MMU == 0x1EE0 (got {low_incl:#x})")
    check(len_excl - len_incl == 0x2F8D0, f"fd10 MMU PHIT shrink == 0x2F8D0 (top 0x2F000 + 47x48B HOBs)")
    check(len_incl > MINIMUM, f"fd10 GCD length incl MMU {len_incl:#x} > Minimal {MINIMUM:#x}; margin {len_incl-MINIMUM:#x}")
    check(len_incl - MINIMUM == 0x7E6120, "fd10 exact margin after MMU == 0x7E6120")
    print(f"INFO fd10 len excl={len_excl:#x} incl={len_incl:#x} mmu_total={len_excl-len_incl:#x} tables_top={47*PAGE:#x} alloc_hobs={47*ALLOC_HOB:#x}")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
