#!/usr/bin/env python3
"""ValidateMemoryMap overlap/deadloop audit harness (VALMEM lane).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Parses the FD10 descriptor table from --memmap-c if given, else the
snapshot tmp/phase-fd10/.../MemoryMapLib.c when present, else the
embedded 89-entry FD10 table (marked). Recomputes, independently:

  * ValidateMemoryMap's exact algorithm (MemoryInitPei.c:43-82):
    sort by Address, for each adjacent pair skip if
    CurrentRegion->Address < PcdSystemMemoryBase (0x80000000 in
    a71.dsc), else flag if EndAddress > NextRegion->Address.
    In-filter adjacent overlaps must be [] (no CpuDeadLoop).
  * AddMem x AddMem all-pairs overlaps == [] (41 AddMem).
  * All-pairs overlaps == the 4 known stock MMIO pairs, every pair
    out-of-filter (sorted-low base < 0x80000000, no AddMem member).

Live source tokens (snapshot-first, labelled FALLBACK constants when
absent / --fallback) assert: no alignment/zero/class check inside
ValidateMemoryMap, overlap DEBUG_ERROR + CpuDeadLoop failure path,
MemoryPeim order GetMemoryMap -> ValidateMemoryMap -> AddHob loop,
and Sec.c order Locate("DXE Heap") -> failure-only DEBUG ->
HobConstructor -> MemoryPeim (inside SecMain before LoadDxeCore).

Seeds (must FAIL exit 1):
  --seed-overlap                expand "DXE Heap" by 0x1000 in-memory
  --memmap-c <tmp copy>         literal copy with DXE Heap size +0x1000
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "tmp/phase-fd10/uefi"
SNAP_MEMMAP = SNAP / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SNAP_MEMINIT = SNAP / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
SNAP_SEC = SNAP / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
SNAP_ENTRY = SNAP / "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S"
SNAP_DSC = SNAP / "Platforms/Samsung/a71Pkg/a71.dsc"
PRI = Path("/home/signalss/a71/uefi")
PRI_MEMINIT = PRI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
PRI_SEC = PRI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
PRI_ENTRY = PRI / "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S"
PRI_DSC = PRI / "Platforms/Samsung/a71Pkg/a71.dsc"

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

SYSBASE_DEFAULT = 0x80000000
EXPECTED_OVERLAPS = {  # (sorted-low name, sorted-high name, intersection bytes)
    ("GPU_CC", "GPU_CPR", 0x4000),
    ("MDSS", "DISP_CC", 0x20000),
    ("IMEM Base", "IMEM Cookie Base", 0x1000),
    ("QTIMER", "APSS_WDT_TMR1", 0x1000),
}

FALLBACK_MEMINIT = """
ValidateMemoryMap (
  IN OUT EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor,
  IN     UINT8                         MemoryDescriptorCount)
{
  BOOLEAN IsInvalid = FALSE;
  ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);
  PerformQuickSort (MemoryDescriptor, MemoryDescriptorCount, sizeof (EFI_MEMORY_REGION_DESCRIPTOR), CompareMemoryRegions);
  for (UINT8 i = 0; i < MemoryDescriptorCount - 1; i++) {
    EFI_PHYSICAL_ADDRESS EndAddress = CurrentRegion->Address + CurrentRegion->Length;
    if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {
      continue;
    }
    if (EndAddress > NextRegion->Address) {
      DEBUG ((EFI_D_ERROR, "\\"%a\\" (0x%llx) and \\"%a\\" (0x%llx) Overlap!\\n", CurrentRegion->Name, CurrentRegion->Address, NextRegion->Name, NextRegion->Address));
      IsInvalid = TRUE;
    }
  }
  if (IsInvalid) {
    CpuDeadLoop ();
  }
}
STATIC VOID AddHob (IN EFI_MEMORY_REGION_DESCRIPTOR MemoryRegion) { }
  GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);
  ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);
  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
    AddHob (MemoryDescriptor[i]);
"""

FALLBACK_SEC = """
InitializeMemory (VOID)
{
  LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
  LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
  if (UefiMemoryBase == 0 && UefiMemorySize == 0) {
    DEBUG ((EFI_D_ERROR, "Failed to Locate \\"DXE Heap\\" Memory Region!\\n"));
    return EFI_NOT_FOUND;
  }
  HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));
  PrePeiSetHobList (HobList);
  Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);
}
STATIC VOID SecMain (VOID)
{
  Status = InitializeMemory ();
  if (EFI_ERROR (Status)) { return; }
  BuildCpuHob (ArmGetPhysicalAddressBits (), PcdGet8 (PcdPrePiCpuIoSize));
  Status = PlatformPeim ();
  Status = DecompressFirstFv ();
  Status = LoadDxeCoreFromFv (NULL, 0);
}
"""

FALLBACK_ENTRY = "  blr   x1\n\n  // Do Infinite Spin\n  b     .\n"

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)

def parse(text):
    out = []
    for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}', text):
        out.append((m.group(1), int(m.group(2), 16), int(m.group(3), 16),
                    m.group(4), m.group(5), m.group(6), m.group(7), m.group(8)))
    return out

def inter(a, b):
    return min(a[1] + a[2], b[1] + b[2]) - max(a[1], b[1])

def norm_pair(a, b, amt):
    lo, hi = (a, b) if (a[1], a[0]) <= (b[1], b[0]) else (b, a)
    return (lo[0], hi[0], amt)

def all_pairs(descs, filt=None):
    ds = [d for d in descs if filt is None or filt(d)]
    out = set()
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            amt = inter(ds[i], ds[j])
            if amt > 0:
                out.add(norm_pair(ds[i], ds[j], amt))
    return out

def validate_sim(descs, sysbase):
    """Exact MemoryInitPei.c:53-76 semantics on the parsed table."""
    s = sorted(descs, key=lambda d: d[1])
    in_filter, skipped = [], []
    for cur, nxt in zip(s, s[1:]):
        if cur[1] + cur[2] > nxt[1]:  # EndAddress > NextRegion->Address
            amt = inter(cur, nxt)
            rec = (cur[0], nxt[0], amt, hex(cur[1]), hex(cur[2]), hex(nxt[1]), hex(nxt[2]))
            (skipped if cur[1] < sysbase else in_filter).append(rec)
    return in_filter, skipped

def load_live(snap, pri, fallback, label, force):
    if force:
        print(f"FALLBACK {label} forced (--fallback); using embedded constants")
        return fallback, "fallback"
    for p, kind in ((snap, "snapshot"), (pri, "pristine")):
        if p is not None and p.exists():
            return p.read_text(errors="ignore"), kind
    print(f"FALLBACK {label} absent; using embedded constants")
    return fallback, "fallback"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--memmap-c", help="explicit MemoryMapLib.c to parse")
    ap.add_argument("--seed-overlap", action="store_true",
                    help="seed: expand DXE Heap size by 0x1000 (in-filter overlap)")
    ap.add_argument("--fallback", action="store_true",
                    help="force embedded table + embedded source constants")
    ap.add_argument("--no-live", action="store_true", help="skip live source checks")
    args = ap.parse_args()

    if args.memmap_c:
        p = Path(args.memmap_c)
        check(p.exists(), f"explicit --memmap-c exists: {p}")
        descs = parse(p.read_text(errors="ignore")) if p.exists() else []
        src = str(p)
    elif not args.fallback and SNAP_MEMMAP.exists():
        descs = parse(SNAP_MEMMAP.read_text(errors="ignore"))
        src = f"snapshot {SNAP_MEMMAP}"
        check(descs == [tuple(d) for d in EMBEDDED_FD10],
              "snapshot table == embedded FD10 table (89)")
    else:
        descs = [tuple(d) for d in EMBEDDED_FD10]
        src = "EMBEDDED fallback (snapshot absent or --fallback)"
    print(f"SOURCE {src}")

    if args.seed_overlap:
        descs = [(n, a, l + 0x1000 if n == "DXE Heap" else l, h, r, ra, mt, arm)
                 for (n, a, l, h, r, ra, mt, arm) in descs]
        print("SEED --seed-overlap: DXE Heap length +0x1000 (overlaps Sched Heap)")

    # PcdSystemMemoryBase (live dsc, snapshot-first)
    dsc_text, dsc_kind = load_live(SNAP_DSC, PRI_DSC,
                                   "gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000",
                                   "a71.dsc", args.fallback or args.no_live)
    m = re.search(r"PcdSystemMemoryBase\s*\|\s*(0x[0-9A-Fa-f]+)", dsc_text)
    sysbase = int(m.group(1), 16) if m else SYSBASE_DEFAULT
    check(sysbase == SYSBASE_DEFAULT,
          f"{dsc_kind} PcdSystemMemoryBase == 0x80000000 (got {sysbase:#x})")

    check(len(descs) == 89, f"descriptor count == 89 (got {len(descs)})")
    dup_bases = sorted({d[1] for d in descs if [x[1] for x in descs].count(d[1]) > 1})
    check(dup_bases == [], f"no duplicate bases (sort stability irrelevant) (got {dup_bases})")

    in_filter, skipped = validate_sim(descs, sysbase)
    print(f"VALIDATE-SIM in-filter adjacent overlaps: {in_filter}")
    print(f"VALIDATE-SIM skipped (<{sysbase:#x} current) adjacent overlaps: {skipped}")
    check(in_filter == [],
          "ValidateMemoryMap in-filter adjacent overlaps == [] (CpuDeadLoop NOT triggered)")
    skipped_norm = {(c, n, amt) for (c, n, amt, *_rest) in skipped}
    check(skipped_norm == EXPECTED_OVERLAPS,
          f"ValidateMemoryMap skipped adjacent overlaps == expected 4 (got {sorted(skipped_norm)})")

    add_ov = all_pairs(descs, lambda d: d[3] == "AddMem")
    check(add_ov == set(), f"AddMem overlaps == [] (got {sorted(add_ov)})")
    all_ov = all_pairs(descs)
    check(all_ov == EXPECTED_OVERLAPS,
          f"all-pairs overlaps == expected 4 stock MMIO pairs (got {sorted(all_ov)})")

    by_name = {}
    for d in descs:
        by_name.setdefault(d[0], []).append(d)
    pair_bases_ok = all(
        all(dd[1] < sysbase for dd in by_name.get(lo, []) + by_name.get(hi, []))
        for (lo, hi, _amt) in all_ov)
    check(pair_bases_ok and len(all_ov) == 4,
          "every overlapping pair: both bases < PcdSystemMemoryBase (out-of-filter)")
    addmem_members = sorted({d[3] for (lo, hi, _a) in all_ov for nm in (lo, hi)
                             for d in by_name.get(nm, [])})
    check(addmem_members in (["AddDev"], ["AddDev", "NoHob"]),
          f"no overlapping pair involves AddMem (HobOptions involved: {addmem_members})")
    ge = [d for d in descs if d[1] >= sysbase]
    lt = [d for d in descs if d[1] < sysbase]
    check(all(d[3] == "AddMem" for d in ge) and all(d[3] != "AddMem" for d in lt),
          f"FD10 coincidence: base>=0x80000000 <=> AddMem ({len(ge)} AddMem >=base, "
          f"{len(lt)} AddDev/NoHob <base); code filter itself is address-only")
    check(sum(1 for d in descs if d[3] == "AddMem") == 41,
          "AddMem count == 41")

    if not args.no_live:
        mi, km = load_live(SNAP_MEMINIT, PRI_MEMINIT, FALLBACK_MEMINIT,
                           "MemoryInitPei.c", args.fallback)
        nmi = re.sub(r"\s+", " ", mi)
        # ValidateMemoryMap body: first def up to AddHob definition
        body = mi.split("ValidateMemoryMap (", 1)[1].split("AddHob", 1)[0] if "ValidateMemoryMap (" in mi else ""
        check("ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT)" in nmi,
              f"{km} ValidateMemoryMap count ASSERT (:50) present")
        check("PerformQuickSort (MemoryDescriptor, MemoryDescriptorCount" in nmi
              and "CompareMemoryRegions" in nmi,
              f"{km} ValidateMemoryMap sorts by Address via PerformQuickSort (:53)")
        check("if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase))" in nmi,
              f"{km} ValidateMemoryMap skip: CurrentRegion->Address < PcdSystemMemoryBase (:65)")
        check("if (EndAddress > NextRegion->Address)" in nmi
              and "Overlaps" not in nmi,
              f"{km} ValidateMemoryMap adjacent overlap test EndAddress > NextRegion->Address (:70)")
        check('DEBUG ((EFI_D_ERROR, "\\"%a\\" (0x%llx) and \\"%a\\" (0x%llx) Overlap!\\n"' in nmi
              or 'Overlap!' in mi,
              f"{km} ValidateMemoryMap failure DEBUG_ERROR 'Overlap!' line (:71)")
        check("IsInvalid = TRUE" in mi and "CpuDeadLoop ();" in mi.split("IsInvalid", 1)[-1],
              f"{km} ValidateMemoryMap sets IsInvalid then CpuDeadLoop() (:74,:79-81), VOID/no return")
        forbidden = ["0xFFF", "Length == 0", "AddMem", "AddDev", "NoHob",
                     "EFI_RESOURCE", "MemoryType", "HobOption"]
        bad = [t for t in forbidden if t in body]
        check("ValidateMemoryMap (" in mi and bad == [],
              f"{km} ValidateMemoryMap body has NO alignment/zero/HobOption/ResourceType/MemoryType check (all classes in, found {bad})")
        gi, vi, ai = nmi.find("GetMemoryMap (&MemoryDescriptor"), nmi.find("ValidateMemoryMap (MemoryDescriptor"), nmi.find("AddHob (MemoryDescriptor[i])")
        check(0 <= gi < vi < ai,
              f"{km} MemoryPeim order GetMemoryMap(:120) < ValidateMemoryMap(:123) < AddHob loop(:126-128)")

        sec, ks = load_live(SNAP_SEC, PRI_SEC, FALLBACK_SEC, "Sec.c", args.fallback)
        nsec = re.sub(r"\s+", " ", sec)
        i_loc = nsec.find('LocateMemoryRegionByName ("DXE Heap"')
        i_fail = nsec.find('DEBUG ((EFI_D_ERROR, "Failed to Locate \\"DXE Heap\\" Memory Region!\\n"))')
        if i_fail < 0:
            i_fail = sec.find("Failed to Locate")
        i_hob = nsec.find("HobConstructor")
        i_mem = nsec.find("MemoryPeim (UefiMemoryBase")
        check(0 <= i_loc < i_fail < i_hob < i_mem,
              f"{ks} Sec.c InitializeMemory order Locate DXE Heap(:62) < Failed DEBUG(:71) < return NOT_FOUND < HobConstructor(:76) < MemoryPeim(:80)")
        init_body = sec.split("InitializeMemory (VOID)", 1)[1].split("SecMain", 1)[0] if "InitializeMemory (VOID)" in sec else ""
        n_dbg = init_body.count("DEBUG ((")
        check(n_dbg == 1 and "Failed to Locate" in init_body,
              f"{ks} InitializeMemory has exactly ONE DEBUG line (failure only, :71); NO success DXE Heap line (found DEBUG count {n_dbg})")
        order = [nsec.find(t) for t in ("Status = InitializeMemory ();", "BuildCpuHob (",
                                        "Status = PlatformPeim ();", "Status = DecompressFirstFv ();",
                                        "Status = LoadDxeCoreFromFv (NULL, 0);")]
        check(all(x >= 0 for x in order) and order == sorted(order),
              f"{ks} SecMain order InitializeMemory(:118) < BuildCpuHob(:124) < PlatformPeim(:130) < DecompressFirstFv(:145) < LoadDxeCore(:152); Validate (inside MemoryPeim) long before DxeCore/GCD")

        ent, ke = load_live(SNAP_ENTRY, PRI_ENTRY, FALLBACK_ENTRY, "ModuleEntryPoint.S", args.fallback)
        nent = re.sub(r"\s+", " ", ent)
        b_idx = nent.find("blr x1")
        dot_idx = nent.find("b .", b_idx) if b_idx >= 0 else -1
        check(0 <= b_idx < dot_idx,
              f"{ke} ModuleEntryPoint.S: blr SecEntry (:70) then spin 'b .' (:73) on any SecMain error return")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
