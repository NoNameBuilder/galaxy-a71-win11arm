#!/usr/bin/env python3
"""FD10 zero-length/overlap descriptor audit harness (HOBZERO lane).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Parses the FD10 descriptor table from --memmap-c if given, else the
snapshot tmp/phase-fd10/.../MemoryMapLib.c when present, else the
embedded 89-entry table (marked). Asserts: count==89, no zero sizes,
every size >= 0x1000 and 4K-aligned, every base 4K-aligned, AddMem
overlap pairs == [] and all-pairs overlaps == the 4 known stock MMIO
pairs, max end == 0x1FCB00000 (nothing beyond verified DRAM end),
SEC resource/alloc HOB counts (87/19), and the SYS_MEM_CAP masked
TESTED result for Conventional HOBs. Live SEC/GCD source tokens are
checked when present (FALLBACK constants labelled when absent).

Seed: --zero-size "DXE Heap" (zeroes that entry in the parsed table)
-> zero-size/alignment asserts must FAIL, exit 1. Equivalent literal
form: copy MemoryMapLib.c to a tmp file, zero a size field, rerun
with --memmap-c <copy>.
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
MU_MEMINIT = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
MU_HOB = FEED / "EmbeddedPkg/Library/PrePiHobLib/Hob.c"
MU_GCD = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
MU_MEMMAP_H = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h")

EMBEDDED_FD10 = (
    ('SEC DEBUG/LOG', 2705326080, 8388608, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('Kernel High', 2684354560, 20971520, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('Kernel Top', 2713718784, 15724544, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 2729443328, 22020096, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('CDSP SEC', 2751463424, 12582912, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 2764046336, 189792256, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('TIMA Region', 2953838592, 1048576, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('RKP Region', 2954887168, 2097152, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 2956984320, 163577856, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Modem Shared', 3120562176, 100663296, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 3221225472, 33554432, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Camera Mem', 3254779904, 629145600, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Kernel', 3883925504, 142606336, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Payload', 4026531840, 67108864, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Payload', 4093640704, 201326592, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('SEC DEBUG RDX', 4294967296, 93323264, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DRAM Above Payload', 4388290560, 4146069504, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('AOP CMD DB', 2247229440, 131072, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('SMEM', 2248146944, 2097152, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('Removed Region (QTEE/TZApps)', 2250244096, 47185920, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('PIL Reserved', 2326790144, 212860928, 'AddMem', 'MEM_RES', 'UNCACHEABLE', 'Reserv', 'UNCACHED_UNBUFFERED_XN'),
    ('PIL CDSP Heap Tail', 2540699648, 8388608, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL ADSP', 2549088256, 41943040, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('WLAN MSA', 2591031296, 1572864, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL NPU', 2592604160, 524288, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL IPA FW', 2593128448, 65536, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL IPA GSI', 2593193984, 20480, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('PIL GPU', 2593214464, 8192, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('DXE Heap', 2593222656, 19828736, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Conv', 'WRITE_BACK_XN'),
    ('Sched Heap', 2613051392, 4194304, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('Display Reserved', 2617245696, 25165824, 'AddMem', 'MEM_RES', 'SYS_MEM_CAP', 'Reserv', 'WRITE_THROUGH_XN'),
    ('FV Region', 2675965952, 2097152, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('ABOOT FV', 2678063104, 2097152, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'Reserv', 'WRITE_BACK_XN'),
    ('UEFI FD', 2680160256, 3145728, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK'),
    ('SEC Heap', 2683305984, 573440, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('CPU Vectors', 2683879424, 4096, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK'),
    ('MMU PageTables', 2683883520, 12288, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('UEFI Stack', 2683895808, 262144, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'BsData', 'WRITE_BACK_XN'),
    ('DBI Dump', 2684157952, 159744, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('Log Buffer', 2684317696, 32768, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('Info Blk', 2684350464, 4096, 'AddMem', 'SYS_MEM', 'SYS_MEM_CAP', 'RtData', 'WRITE_BACK_XN'),
    ('AOP_SS_MSG_RAM', 204472320, 1048576, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('IMEM Base', 342360064, 176128, 'NoHob', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('IMEM Cookie Base', 342532096, 4096, 'AddDev', 'MMAP_IO', 'INITIALIZED', 'Conv', 'NS_DEVICE'),
    ('GCC CLK CTL', 1048576, 720896, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SECURITY CONTROL', 7864320, 28672, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PRNG_CFG_PRNG', 7929856, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SDC1_REG', 8126464, 20480, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_0_GSI', 8388608, 851968, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_1_GSI', 10485760, 851968, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('UFS UFS REGS', 30932992, 131072, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('CRYPTO0 CRYPTO', 31195136, 262144, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TCSR_TCSR_REGS', 33292288, 196608, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_WEST', 55574528, 3145728, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_NORTH', 59768832, 3145728, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TLMM_SOUTH', 63963136, 3145728, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GPU_CC', 84475904, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GPU_CPR', 84516864, 16384, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('RPMH_CPRF', 203423744, 61440, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QUPV3_SSC_GSI', 1650458624, 851968, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PERIPH_SS', 142606336, 2097152, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('MCCC_MCCC_MSTR', 151715840, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('USB30_PRIM', 174063616, 1159168, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('USB_RUMI', 175243264, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PDC_DISPLAY', 187301888, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PDC_DISP_SEQ', 189399040, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('RPMH_BCM_BCM_TOP', 195035136, 2097152, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SLP_CNTR', 203558912, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS0', 203563008, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS1', 203567104, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS0_TM', 203829248, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PSHOLD', 203833344, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TSENS1_TM', 203837440, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('PMIC ARB SPMI', 205520896, 41943040, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('VIDEO_CC', 179306496, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('NPU_CC', 160497664, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('TITAN_CAM_CC', 181403648, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('DISP_CC', 183500800, 131072, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SILVER_CLK_CTL', 405274624, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('GOLD_CLK_CTL', 405282816, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('L3_CLK_CTL', 405291008, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_RSC_RSCCR', 404750336, 196608, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_GIC500_GICD', 396361728, 65536, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_GIC500_GICR', 396754944, 1048576, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('QTIMER', 398458880, 1114112, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_WDT_TMR1', 398524416, 4096, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('APSS_ACTPM_WRAP', 405798912, 720896, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('MDSS', 182452224, 1261568, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
    ('SMMU', 352321536, 851968, 'AddDev', 'MMAP_IO', 'UNCACHEABLE', 'MmIO', 'NS_DEVICE'),
)

PAGE = 0x1000
DRAM_END = 0x1FCB00000  # verified max end (MemoryMapLib.c stock comment: ..0x1FCB00000)
EXPECTED_ALL_OVERLAPS = [  # descriptor-order pairs, all MMAP_IO, all bases < 0x80000000
    ("IMEM Base", "IMEM Cookie Base", 0x1000),
    ("GPU_CC", "GPU_CPR", 0x4000),
    ("DISP_CC", "MDSS", 0x20000),
    ("QTIMER", "APSS_WDT_TMR1", 0x1000),
]
# EFI_RESOURCE_ATTRIBUTE_* values (PiHob.h:248-293) for tokens in table.
ATTR_BITS = {"PRESENT":0x1,"INITIALIZED":0x2,"TESTED":0x4,"UNCACHEABLE":0x400}
# SYS_MEM_CAP = SYSTEM_MEMORY_RESOURCE_ATTR_CAPABILITIES (MemoryMapLib.h:17-25)
SYS_MEM_CAP_BITS = (0x1|0x2|0x4|0x400|0x800|0x1000|0x2000|0x400000|0x100000|0x200000)
# Gcd.c:19-34 mask / tested set (protectable+cacheability capability bits outside mask)
MEMORY_ATTRIBUTE_MASK = 0x1|0x2|0x4|0x80|0x100|0x200|0x40000|0x4000|0x8000|0x10000|0x800000|0x8000000
TESTED_ATTRS = 0x1|0x2|0x4

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)

def parse(text):
    out=[]
    for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}', text):
        out.append((m.group(1),int(m.group(2),16),int(m.group(3),16),m.group(4),m.group(5),m.group(6),m.group(7),m.group(8)))
    return out

def overlaps(descs, filt=None):
    ds=[d for d in descs if filt is None or filt(d)]
    out=[]
    for i in range(len(ds)):
        for j in range(i+1,len(ds)):
            a,b=ds[i],ds[j]
            amt=min(a[1]+a[2],b[1]+b[2])-max(a[1],b[1])
            if amt>0: out.append((a[0],b[0],amt))
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--memmap-c", help="explicit MemoryMapLib.c to parse")
    ap.add_argument("--zero-size", metavar="NAME", help="seed: zero the size of descriptor NAME")
    ap.add_argument("--no-live", action="store_true", help="skip live SEC/GCD source checks")
    args=ap.parse_args()

    if args.memmap_c:
        p=Path(args.memmap_c); check(p.exists(), f"explicit --memmap-c exists: {p}")
        descs=parse(p.read_text(errors="ignore")) if p.exists() else []
        src=str(p)
    elif SNAPSHOT.exists():
        descs=parse(SNAPSHOT.read_text(errors="ignore")); src=f"snapshot {SNAPSHOT}"
        check(descs==[tuple(d) for d in EMBEDDED_FD10], "snapshot table == embedded FD10 table (89)")
    else:
        descs=[tuple(d) for d in EMBEDDED_FD10]; src="EMBEDDED fallback (snapshot absent)"
    print(f"SOURCE {src}")
    if args.zero_size:
        descs=[(n,a,0 if n==args.zero_size else l,h,r,ra,mt,arm) for (n,a,l,h,r,ra,mt,arm) in descs]
        print(f"SEED zero-size override -> {args.zero_size!r} size=0")

    check(len(descs)==89, f"descriptor count == 89 (got {len(descs)})")
    zero=[d[0] for d in descs if d[2]==0]
    check(zero==[], f"no zero sizes (found {zero})")
    small=[(d[0],hex(d[2])) for d in descs if d[2]<PAGE]
    check(small==[], f"no size < 0x1000 (found {small}); min size == {min((d[2] for d in descs), default=0):#x}")
    unal_size=[d[0] for d in descs if d[2]%PAGE]
    check(unal_size==[], f"all sizes 4K-aligned (unaligned {unal_size})")
    unal_base=[d[0] for d in descs if d[1]%PAGE]
    check(unal_base==[], f"all bases 4K-aligned (unaligned {unal_base})")
    max_end=max((d[1]+d[2] for d in descs), default=0)
    check(max_end==DRAM_END, f"max end == verified DRAM end {DRAM_END:#x} (got {max_end:#x})")
    beyond=[d[0] for d in descs if d[1]+d[2]>DRAM_END]
    check(beyond==[], f"no entry beyond DRAM end {DRAM_END:#x} (found {beyond})")

    add_ov=overlaps(descs, lambda d: d[3]=="AddMem")
    check(add_ov==[], f"AddMem overlap pairs == [] (got {add_ov})")
    all_ov=overlaps(descs)
    check(all_ov==EXPECTED_ALL_OVERLAPS, f"all-pairs overlaps == expected 4 stock MMIO pairs (got {all_ov})")
    check(all(d[1]<0x80000000 for d in descs if any(d[0] in (x[0],x[1]) for x in all_ov)),
          "all overlapping pairs below PcdSystemMemoryBase 0x80000000 (ValidateMemoryMap skip scope)")

    res=[d for d in descs if d[3] in ("AddMem","AddDev","HobOnlyNoCacheSetting")]
    alloc=[d for d in descs if d[4]=="SYS_MEM" or d[6]=="RtData"]
    check((len(res),len(alloc))==(87,19), f"SEC HOB counts resource==87 alloc==19 (got {len(res)}/{len(alloc)})")
    from collections import Counter
    check(Counter(d[3] for d in descs)=={"AddMem":41,"AddDev":46,"NoHob":2},
          f"HobOption counts AddMem41/AddDev46/NoHob2 (got {dict(Counter(d[3] for d in descs))})")

    # Conventional-memory descriptors vs GCD TESTED/other-HOB attrs filter (table only)
    check((SYS_MEM_CAP_BITS & MEMORY_ATTRIBUTE_MASK)==TESTED_ATTRS,
          f"SYS_MEM_CAP ({SYS_MEM_CAP_BITS:#x}) & MEMORY_ATTRIBUTE_MASK == TESTED ({TESTED_ATTRS:#x})")
    conv_addmem=[d for d in descs if d[6]=="Conv" and d[3]=="AddMem"]
    check(len(conv_addmem)==8 and all(d[4]=="SYS_MEM" and d[5]=="SYS_MEM_CAP" for d in conv_addmem),
          f"AddMem Conv == 8 SYS_MEM/SYS_MEM_CAP (TESTED-mask PASS) (got {len(conv_addmem)})")
    conv_other=[d for d in descs if d[6]=="Conv" and d[3]!="AddMem"]
    check([(d[0],d[3],d[4],d[5]) for d in conv_other]==[("AOP_SS_MSG_RAM","NoHob","MMAP_IO","INITIALIZED"),("IMEM Base","NoHob","MMAP_IO","INITIALIZED"),("IMEM Cookie Base","AddDev","MMAP_IO","INITIALIZED")],
          f"non-AddMem Conv == 2 NoHob (no HOB) + 1 AddDev MMAP_IO (got {[(d[0],d[3]) for d in conv_other]})")

    if not args.no_live:
        def live(path, fallback, label):
            if path.exists(): return path.read_text(errors="ignore"), "live"
            print(f"FALLBACK {label} absent ({path}); using embedded constants")
            return fallback, "fallback"
        mi,km=live(MU_MEMINIT,
            "if (HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting) { BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length); } if (MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData) { BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType); }",
            "MemoryInitPei.c")
        nmi=re.sub(r"\s+"," ",mi)
        check("HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting" in nmi
              and "BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length)" in nmi,
              f"{km} MemoryInitPei AddHob resource rule (AddMem/AddDev/HobOnly only) verbatim, no Length filter")
        check("MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData" in nmi
              and "BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType)" in nmi,
              f"{km} MemoryInitPei AddHob alloc rule (SYS_MEM|RtData, HobOption-independent)")
        check("Length == 0" not in mi.split("AddHob")[1].split("MemoryPeim")[0] if "AddHob" in mi else False,
              "MemoryInitPei AddHob body contains no Length==0 filter")
        hob,kh=live(MU_HOB, "Hob->ResourceLength    = NumberOfBytes;", "Hob.c")
        check("Hob->ResourceLength" in hob and "= NumberOfBytes" in hob,
              f"{kh} BuildResourceDescriptorHob copies NumberOfBytes verbatim to ResourceLength (zero emitted if present)")
        gcd,kg=live(MU_GCD, "#define TESTED_MEMORY_ATTRIBUTES  (EFI_RESOURCE_ATTRIBUTE_PRESENT | EFI_RESOURCE_ATTRIBUTE_INITIALIZED | EFI_RESOURCE_ATTRIBUTE_TESTED)", "Gcd.c")
        ng=re.sub(r"\s+"," ",gcd)
        check("ASSERT (Length != 0)" in gcd and gcd.count("ASSERT (Length != 0)")>=2,
              f"{kg} Gcd.c Length!=0 asserts present (CoreInsert/CoreSearch)")
        check(ng.count("if (Length == 0)")>=2,
              f"{kg} Gcd.c Length==0 guards before assert helpers (CoreConvertSpace/CoreAllocateSpace)")
        check("ASSERT (Length >= MinimalMemorySizeNeeded)" in ng,
              f"{kg} Gcd.c Minimal assert at CoreInitializeMemoryServices (separate path)")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__=="__main__":
    sys.exit(main())
