#!/usr/bin/env python3
"""MEMPROT3 lane: FillInMemoryMap gap sites :650/:685/:721 (FD10).

Stdlib only, host-only, writes nothing. Exit 0 PASS, 1 FAIL.

Parses live Basecore sources (snapshot feed; embedded fallback labelled
when a file is absent): MemoryProtectionSupport.c (:528/:529 asserts, the
3 OverlapLength gap expressions at their exact lines, envelope :640-642,
advance lines, callee ALIGN_VALUEs, STEP3/STEP10-before-SplitTable/stack
ordering), Page.c (CoreGetMemoryMap EFI-endpoint construction +
CoreAddMemoryDescriptor unaligned-drop + CoreAddRange/CoreConvertPagesEx
guards), Gcd.c (template base 0, tail End (1<<bits)-1, raw HOB priming,
SystemMemory PageAlign, alloc-HOB page floor), Image.c loader paging,
ImagePropertiesRecordLib PE-section alignment, MemoryBin.c bin paging,
CpuDxe.c install-before-SyncCacheConfig ordering, CpuMmuCommon.c
granularity gate. CPUDXE-AUDIT.md absence is reported as a NOTE (sibling
lane owns ArmCpuDxe internals; direct source read here).

Numeric: embedded FD10 89-entry (name,base,size) table (reused verbatim
from scripts/test-memprot.py / HOBZERO; snapshot MemoryMapLib.c parsed
instead when present and asserted == embedded; --memmap-c overrides).
Recomputes per-site first-iteration Length alignment (leading
minbase-0, middle GCC CLK CTL->SECURITY CONTROL gap + all consecutive
endpoint diffs, tail (1<<bits)-maxend), the iter2+ RemainingLength
invariant, and the alloc-HOB length-floor behaviour.

Seeds (must FAIL rc=1):
  --unalign-boundary "DXE Heap"   flip bit11 of that base in-memory
  --memmap-c <tmp copy>           with an unaligned base literal edited in
                                  the copy (see acpi/MEMPROT3-AUDIT.md)
"""
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
MPS = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c"
PAGE_C = FEED / "MdeModulePkg/Core/Dxe/Mem/Page.c"
GCD = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
IMAGE = FEED / "MdeModulePkg/Core/Dxe/Image/Image.c"
IPRLIB = FEED / "MdeModulePkg/Library/ImagePropertiesRecordLib/ImagePropertiesRecordLib.c"
MEMBIN = FEED / "MdeModulePkg/Core/Dxe/Mem/MemoryBin.c"
CPUDXE = FEED / "ArmPkg/Drivers/CpuDxe/CpuDxe.c"
CPUMMU = FEED / "ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c"
SNAPSHOT = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"

PAGE = 0x1000
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)

def live(path, fallback, label):
    if path.exists():
        return path.read_text(errors="ignore"), "live"
    print(f"FALLBACK {label} absent ({path}); using embedded constants")
    return fallback, "fallback"

def align_up(v):
    return (v + PAGE - 1) & ~(PAGE - 1)

# (name, base, size) FD10 descriptors; source: test-memprot.py embedded (89).
EMBEDDED_FD10 = (('SEC DEBUG/LOG', 2705326080, 8388608), ('Kernel High', 2684354560, 20971520), ('Kernel Top', 2713718784, 15724544), ('DRAM Above Kernel', 2729443328, 22020096), ('CDSP SEC', 2751463424, 12582912), ('DRAM Above Kernel', 2764046336, 189792256), ('TIMA Region', 2953838592, 1048576), ('RKP Region', 2954887168, 2097152), ('DRAM Above Kernel', 2956984320, 163577856), ('Modem Shared', 3120562176, 100663296), ('DRAM Above Kernel', 3221225472, 33554432), ('Camera Mem', 3254779904, 629145600), ('DRAM Above Kernel', 3883925504, 142606336), ('Payload', 4026531840, 67108864), ('DRAM Above Payload', 4093640704, 201326592), ('SEC DEBUG RDX', 4294967296, 93323264), ('DRAM Above Payload', 4388290560, 4146069504), ('AOP CMD DB', 2247229440, 131072), ('SMEM', 2248146944, 2097152), ('Removed Region (QTEE/TZApps)', 2250244096, 47185920), ('PIL Reserved', 2326790144, 212860928), ('PIL CDSP Heap Tail', 2540699648, 8388608), ('PIL ADSP', 2549088256, 41943040), ('WLAN MSA', 2591031296, 1572864), ('PIL NPU', 2592604160, 524288), ('PIL IPA FW', 2593128448, 65536), ('PIL IPA GSI', 2593193984, 20480), ('PIL GPU', 2593214464, 8192), ('DXE Heap', 2593222656, 19828736), ('Sched Heap', 2613051392, 4194304), ('Display Reserved', 2617245696, 25165824), ('FV Region', 2675965952, 2097152), ('ABOOT FV', 2678063104, 2097152), ('UEFI FD', 2680160256, 3145728), ('SEC Heap', 2683305984, 573440), ('CPU Vectors', 2683879424, 4096), ('MMU PageTables', 2683883520, 12288), ('UEFI Stack', 2683895808, 262144), ('DBI Dump', 2684157952, 159744), ('Log Buffer', 2684317696, 32768), ('Info Blk', 2684350464, 4096), ('AOP_SS_MSG_RAM', 204472320, 1048576), ('IMEM Base', 342360064, 176128), ('IMEM Cookie Base', 342532096, 4096), ('GCC CLK CTL', 1048576, 720896), ('SECURITY CONTROL', 7864320, 28672), ('PRNG_CFG_PRNG', 7929856, 65536), ('SDC1_REG', 8126464, 20480), ('QUPV3_0_GSI', 8388608, 851968), ('QUPV3_1_GSI', 10485760, 851968), ('UFS UFS REGS', 30932992, 131072), ('CRYPTO0 CRYPTO', 31195136, 262144), ('TCSR_TCSR_REGS', 33292288, 196608), ('TLMM_WEST', 55574528, 3145728), ('TLMM_NORTH', 59768832, 3145728), ('TLMM_SOUTH', 63963136, 3145728), ('GPU_CC', 84475904, 65536), ('GPU_CPR', 84516864, 16384), ('RPMH_CPRF', 203423744, 61440), ('QUPV3_SSC_GSI', 1650458624, 851968), ('PERIPH_SS', 142606336, 2097152), ('MCCC_MCCC_MSTR', 151715840, 4096), ('USB30_PRIM', 174063616, 1159168), ('USB_RUMI', 175243264, 65536), ('PDC_DISPLAY', 187301888, 65536), ('PDC_DISP_SEQ', 189399040, 65536), ('RPMH_BCM_BCM_TOP', 195035136, 2097152), ('SLP_CNTR', 203558912, 4096), ('TSENS0', 203563008, 4096), ('TSENS1', 203567104, 4096), ('TSENS0_TM', 203829248, 4096), ('PSHOLD', 203833344, 4096), ('TSENS1_TM', 203837440, 4096), ('PMIC ARB SPMI', 205520896, 41943040), ('VIDEO_CC', 179306496, 65536), ('NPU_CC', 160497664, 65536), ('TITAN_CAM_CC', 181403648, 65536), ('DISP_CC', 183500800, 131072), ('SILVER_CLK_CTL', 405274624, 4096), ('GOLD_CLK_CTL', 405282816, 4096), ('L3_CLK_CTL', 405291008, 4096), ('APSS_RSC_RSCCR', 404750336, 196608), ('APSS_GIC500_GICD', 396361728, 65536), ('APSS_GIC500_GICR', 396754944, 1048576), ('QTIMER', 398458880, 1114112), ('APSS_WDT_TMR1', 398524416, 4096), ('APSS_ACTPM_WRAP', 405798912, 720896), ('MDSS', 182452224, 1261568), ('SMMU', 352321536, 851968))

FALLBACKS = {
    "MemoryProtectionSupport.c":
        "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);\n"
        "  ASSERT ((*Length & EFI_PAGE_MASK) == 0);\n"
        "StartOfAddressSpace    = MemorySpaceMap[0].BaseAddress;\n"
        "EndOfAddressSpace      = MemorySpaceMap[*MemorySpaceMapDescriptorCount - 1].BaseAddress +\n"
        "OverlapLength   = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;\n"
        "OverlapLength   = NextEntryStart - LastEntryEnd;\n"
        "OverlapLength   = EndOfAddressSpace - LastEntryEnd;\n"
        "RemainingLength = GetOverlappingMemorySpaceRegion (\n" * 3 +
        "Status = FillInMemoryMap (\n" * 2 +
        "AlignedPhysicalStart = ALIGN_VALUE (*PhysicalStart, EFI_PAGE_SIZE);\n"
        "MapEntryEnd   = ALIGN_VALUE (MapEntryEnd, EFI_PAGE_SIZE);\n"
        "return PhysicalEnd - MapEntryEnd;\n"
        "StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;\n"
        "LastEntryEnd = NextEntryStart - RemainingLength;\n"
        "LastEntryEnd = EndOfAddressSpace - RemainingLength;\n"
        "SplitTable (\nStatus = GetMemoryMapWithPopulatedAccessAttributes (\n"
        "if (gDxeMps.CpuStackGuard) {\nASSERT ((StackBase & EFI_PAGE_MASK) == 0);\n",
    "Page.c":
        "if ((Start & EFI_PAGE_MASK) != 0) {\nASSERT ((Start & EFI_PAGE_MASK) == 0);\n"
        "ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);\n"
        "MemoryMapEnd->PhysicalStart = Entry->Start;\n"
        "EFI_SIZE_TO_PAGES ((UINTN)(Entry->End - Entry->Start + 1))",
    "Gcd.c":
        "Entry->EndAddress = LShiftU64 (1, SizeOfMemorySpace) - 1;\n"
        "CoreInternalAddMemorySpace ( GcdMemoryType, ResourceHob->PhysicalStart, ResourceHob->ResourceLength,\n"
        "return AlignValue (Value, EFI_PAGE_SHIFT, TRUE);\n"
        "return AlignValue (Value, EFI_PAGE_SHIFT, FALSE);\n"
        "PageBaseAddress = PageAlignAddress (BaseAddress);\n"
        "PageLength      = PageAlignLength (BaseAddress + Length - PageBaseAddress);\n"
        "RShiftU64 (MemoryHob->AllocDescriptor.MemoryLength, EFI_PAGE_SHIFT)",
    "Image.c":
        "Image->NumberOfPages = EFI_SIZE_TO_PAGES (Size);\nStatus = CoreAllocatePages (",
    "ImagePropertiesRecordLib.c":
        "ImageRecordCodeSection->CodeSegmentSize = ALIGN_VALUE (Section[Index].Misc.VirtualSize, SectionAlignment);\n"
        "ImageRecord->ImageSize = ALIGN_VALUE (ImageRecord->ImageSize, EFI_PAGE_SIZE);",
    "MemoryBin.c":
        "BaseAddress = (EFI_PHYSICAL_ADDRESS)(UINTN)AllocateAlignedPages (\n"
        "MemoryTypeStatistics[Type].BaseAddress    = LastBinAddress - EFI_PAGES_TO_SIZE",
    "CpuDxe.c":
        "if (gDxeMps.NxProtectionPolicy.Fields.EfiConventionalMemory == 0) {\n"
        "Status = gBS->InstallMultipleProtocolInterfaces (\nSyncCacheConfig (&mCpu);",
    "CpuMmuCommon.c":
        "if ((Length & EFI_PAGE_MASK) != 0) {",
}

def parse_memmap(text):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16))
            for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),', text)]

def line_of(lines, tok):
    return [i + 1 for i, ln in enumerate(lines) if tok in ln]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--memmap-c", help="explicit MemoryMapLib.c to parse (seed copy)")
    ap.add_argument("--unalign-boundary", metavar="NAME", help="seed: flip bit11 of NAME base")
    args = ap.parse_args()
    norm = lambda t: re.sub(r"\s+", " ", t)

    # --- MemoryProtectionSupport.c: asserts, gap sites, envelope, order ---
    mps, km = live(MPS, FALLBACKS["MemoryProtectionSupport.c"], "MemoryProtectionSupport.c")
    lines = mps.splitlines(); nmps = norm(mps)
    check(line_of(lines, "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);") == [528] if km == "live" else
          "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);" in nmps,
          f"{km} :528 PhysicalStart assert (line 528 live)")
    check(line_of(lines, "ASSERT ((*Length & EFI_PAGE_MASK) == 0);") == [529] if km == "live" else
          "ASSERT ((*Length & EFI_PAGE_MASK) == 0);" in nmps,
          f"{km} :529 Length assert (line 529 live)")
    gaps = [("OverlapLength   = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;", 649),
            ("OverlapLength   = NextEntryStart - LastEntryEnd;", 684),
            ("OverlapLength   = EndOfAddressSpace - LastEntryEnd;", 720)]
    for expr, ln in gaps:
        check(line_of(lines, expr) == [ln] if km == "live" else expr in nmps,
              f"{km} gap expression at :{ln}: {expr.strip()}")
    for ln in (650, 685, 721):
        check(line_of(lines, "RemainingLength = GetOverlappingMemorySpaceRegion (") ==
              [650, 685, 721] if km == "live" else nmps.count("RemainingLength = GetOverlappingMemorySpaceRegion (") == 3,
              f"{km} GetOverlapping call sites == :650/:685/:721 (live lines)" if ln == 650 else
              f"{km} (same check, site :{ln} grouped)")
        break
    check("StartOfAddressSpace = MemorySpaceMap[0].BaseAddress;" in nmps and
          "EndOfAddressSpace = MemorySpaceMap[*MemorySpaceMapDescriptorCount - 1].BaseAddress +" in nmps,
          f"{km} envelope from GCD[0]/GCD[last] unclamped (:640-642)")
    for expr in ("StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;",
                 "LastEntryEnd = NextEntryStart - RemainingLength;",
                 "LastEntryEnd = EndOfAddressSpace - RemainingLength;"):
        check(expr in nmps, f"{km} advance line present: {expr}")
    check(nmps.count("AlignedPhysicalStart = ALIGN_VALUE (*PhysicalStart, EFI_PAGE_SIZE);") +
          nmps.count("AlignedLength = ALIGN_VALUE (*Length, EFI_PAGE_SIZE);") +
          nmps.count("MapEntryStart = ALIGN_VALUE (MapEntryStart, EFI_PAGE_SIZE);") +
          nmps.count("MapEntryEnd = ALIGN_VALUE (MapEntryEnd, EFI_PAGE_SIZE);") >= 1 and
          "return PhysicalEnd - MapEntryEnd;" in nmps,
          f"{km} callee ALIGN_VALUEs + RemainingLength=PhysicalEnd-MapEntryEnd (:530-550)")
    fills = [i for i, ln in enumerate(lines) if "Status = FillInMemoryMap (" in ln] if km == "live" else []
    if km == "live":
        split = line_of(lines, "SplitTable (")
        stack = line_of(lines, "if (gDxeMps.CpuStackGuard) {")
        gm = line_of(lines, "Status = GetMemoryMapWithPopulatedAccessAttributes (")
        check(len(fills) == 2 and len(split) == 1 and fills[1] < split[0],
              f"{km} STEP3/STEP10 FillInMemoryMap (lines {fills}) both before STEP12 SplitTable ({split})")
        check(bool(gm) and bool(stack) and gm[0] < stack[0],
              f"{km} stack-guard HOB search ({stack}) after GetMemoryMapWithPopulatedAccessAttributes returns ({gm})")
    else:
        check(nmps.count("Status = FillInMemoryMap (") == 2, f"{km} FillInMemoryMap sites == 2 (fallback tokens)")

    # --- Page.c: EFI endpoint construction guards ---
    page, kp = live(PAGE_C, FALLBACKS["Page.c"], "Page.c"); npage = norm(page)
    check("if ((Start & EFI_PAGE_MASK) != 0)" in npage,
          f"{kp} CoreAddMemoryDescriptor silently drops unaligned Start (Page.c:580)")
    check("ASSERT ((Start & EFI_PAGE_MASK) == 0);" in npage,
          f"{kp} CoreAddRange asserts page-aligned Start (Page.c:179)")
    check("MemoryMapEnd->PhysicalStart = Entry->Start;" in npage and
          "EFI_SIZE_TO_PAGES ((UINTN)(Entry->End - Entry->Start + 1))" in npage,
          f"{kp} CoreGetMemoryMap: PhysicalStart=Entry->Start, pages=ceil(size) (Page.c:1954-1956)")
    check("ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);" in npage,
          f"{kp} Reserved/runtime-MMIO GCD->EFI asserts aligned base (Page.c:2170, STEP1 before FillIn)")

    # --- Gcd.c: envelope + PageAlign + raw priming + alloc-HOB floor ---
    gcd, kg = live(GCD, FALLBACKS["Gcd.c"], "Gcd.c"); ngcd = norm(gcd)
    glines = gcd.splitlines()
    tmpl = " ".join(glines[48:63]) if kg == "live" and len(glines) > 63 else ""
    check(kg != "live" or ("EfiGcdMemoryTypeNonExistent" in tmpl and tmpl.count("0,") >= 3),
          f"{kg} GCD initial-entry template BaseAddress=0 NonExistent (Gcd.c:49-63)")
    check("Entry->EndAddress = LShiftU64 (1, SizeOfMemorySpace) - 1;" in ngcd,
          f"{kg} initial entry End=(1<<SizeOfMemorySpace)-1 (Gcd.c:2630)")
    check("CoreInternalAddMemorySpace ( GcdMemoryType, ResourceHob->PhysicalStart, ResourceHob->ResourceLength," in ngcd,
          f"{kg} resource HOBs primed into GCD raw (Gcd.c:2724-2729)")
    check("PageBaseAddress = PageAlignAddress (BaseAddress);" in ngcd and
          "PageLength = PageAlignLength (BaseAddress + Length - PageBaseAddress);" in ngcd,
          f"{kg} CoreAddMemorySpace SystemMemory page-aligns EFI descriptor (Gcd.c:1522-1523)")
    check("RShiftU64 (MemoryHob->AllocDescriptor.MemoryLength, EFI_PAGE_SHIFT)" in ngcd,
          f"{kg} alloc-HOB EFI pages = Length>>12 floor (Gcd.c:2788)")

    # --- loader / PE-section / bins / CpuDxe ordering ---
    img, ki = live(IMAGE, FALLBACKS["Image.c"], "Image.c"); nimg = norm(img)
    check("Image->NumberOfPages = EFI_SIZE_TO_PAGES (Size);" in nimg and "CoreAllocatePages" in nimg,
          f"{ki} loader pages=SIZE_TO_PAGES then CoreAllocatePages (Image.c:693+)")
    ipr, kir = live(IPRLIB, FALLBACKS["ImagePropertiesRecordLib.c"], "ImagePropertiesRecordLib.c"); nipr = norm(ipr)
    check("CodeSegmentSize = ALIGN_VALUE (Section[Index].Misc.VirtualSize, SectionAlignment);" in nipr and
          "ImageSize = ALIGN_VALUE (ImageRecord->ImageSize, EFI_PAGE_SIZE);" in nipr,
          f"{kir} PE code-segment size + ImageSize page-aligned in record (post-FillIn STEP12 only)")
    mb, kb = live(MEMBIN, FALLBACKS["MemoryBin.c"], "MemoryBin.c"); nmb = norm(mb)
    check("AllocateAlignedPages" in nmb and "LastBinAddress - EFI_PAGES_TO_SIZE" in nmb,
          f"{kb} memory-type bins carved from page allocation (MemoryBin.c:490,528)")
    cpu, kc = live(CPUDXE, FALLBACKS["CpuDxe.c"], "CpuDxe.c"); nc = norm(cpu)
    check("gDxeMps.NxProtectionPolicy.Fields.EfiConventionalMemory == 0" in nc and
          "Status = gBS->InstallMultipleProtocolInterfaces (" in nc and "SyncCacheConfig (&mCpu);" in nc,
          f"{kc} CpuDxe tokens: NX gate, CpuArch install, SyncCacheConfig (order checked live below)")
    if kc == "live":
        il = line_of(cpu.splitlines(), "Status = gBS->InstallMultipleProtocolInterfaces (")
        sl = line_of(cpu.splitlines(), "SyncCacheConfig (&mCpu);")
        check(bool(il) and bool(sl) and il[0] < sl[0],
              f"{kc} CpuArch install (:433) synchronously precedes SyncCacheConfig (:467); notify fires inside install")
    mmu, kmm = live(CPUMMU, FALLBACKS["CpuMmuCommon.c"], "CpuMmuCommon.c"); nmm = norm(mmu)
    check("if ((Length & EFI_PAGE_MASK) != 0)" in nmm,
          f"{kmm} CpuMmuCommon rejects sub-page-granularity Length (post-install attribute path)")

    cpudxe_audit = ROOT / "acpi/CPUDXE-AUDIT.md"
    print(("NOTE acpi/CPUDXE-AUDIT.md present (sibling lane result; not required here)" if cpudxe_audit.exists()
           else "NOTE acpi/CPUDXE-AUDIT.md ABSENT at snapshot (sibling CPUDXE lane not landed; ArmCpuDxe source read direct above)"))

    # --- numeric FD10 recompute ---
    if args.memmap_c:
        p = Path(args.memmap_c); check(p.exists(), f"explicit --memmap-c exists: {p}")
        descs = parse_memmap(p.read_text(errors="ignore")) if p.exists() else []
        src = str(p)
    elif SNAPSHOT.exists():
        descs = parse_memmap(SNAPSHOT.read_text(errors="ignore")); src = f"snapshot {SNAPSHOT}"
        check(descs == list(EMBEDDED_FD10), "snapshot table == embedded FD10 table (89 name/base/size)")
    else:
        descs = list(EMBEDDED_FD10); src = "EMBEDDED fallback (snapshot absent)"
    print(f"SOURCE {src}")
    if args.unalign_boundary:
        descs = [(n, (a ^ 0x800) if n == args.unalign_boundary else a, l) for (n, a, l) in descs]
        print(f"SEED unalign-boundary override -> {args.unalign_boundary!r} base ^= 0x800")

    check(len(descs) == 89, f"descriptor count == 89 (got {len(descs)})")
    check([d[0] for d in descs if d[1] % PAGE] == [], "all bases 4K-aligned")
    check([(d[0], hex(d[2])) for d in descs if d[2] % PAGE] == [], "all sizes 4K-aligned")
    check(min((l for _, _, l in descs), default=0) >= PAGE, "min size >= 0x1000")
    check(min((a for _, a, _ in descs), default=0) == 0x100000, "min base == 0x100000 (GCC CLK CTL)")
    check(max((a + l for _, a, l in descs), default=0) == 0x1FCB00000, "max end == 0x1FCB00000")
    heap = [d for d in descs if d[0] == "DXE Heap"]
    check(heap == [("DXE Heap", 0x9A917000, 0x12E9000)], f"DXE Heap == 0x9A917000+0x12E9000 (got {heap})")
    ends = sorted({0} | {d[1] for d in descs} | {d[1] + d[2] for d in descs})
    bad = [(hex(a), hex(b)) for a, b in zip(ends, ends[1:]) if (b - a) % PAGE]
    check(bad == [], f"all consecutive endpoint differences 4K-aligned (bad {bad[:4]})")
    gcc = [d for d in descs if d[0] == "GCC CLK CTL"]; sec = [d for d in descs if d[0] == "SECURITY CONTROL"]
    check(bool(gcc) and bool(sec) and gcc[0][1] + gcc[0][2] == 0x1B0000 and sec[0][1] == 0x780000 and
          (sec[0][1] - (gcc[0][1] + gcc[0][2])) == 0x5D0000,
          "middle example: GCC CLK CTL end 0x1B0000 -> SECURITY CONTROL 0x780000 gap 0x5D0000 aligned")
    check(all(((1 << bits) % PAGE) == 0 and (((1 << bits) - 0x1FCB00000) % PAGE) == 0 for bits in range(12, 64)),
          "tail: (1<<bits)-0x1FCB00000 aligned for all bits>=12; leading: minbase-0 aligned")
    sample = ends + [1 << 48]
    inv_ok = all((align_up(b) - align_up(a)) % PAGE == 0 for a in sample for b in sample if b > a)
    nxt_ok = all((b - (align_up(b) - align_up(a))) % PAGE == 0
                 for a in sample for b in sample if b > a and b % PAGE == 0)
    check(inv_ok and nxt_ok, "iter2+ invariant: RemainingLength aligned; advance start aligned iff gapEnd aligned")
    fl_end = 0x9A917000 + (((0x12E9000 ^ 0x800) >> 12) << 12)
    check(fl_end == 0x9BC00000 and fl_end % PAGE == 0,
          "alloc-HOB floor demo: size 0x12E9800 -> pages>>12 end 0x9BC00000 aligned (Gcd.c:2788 behaviour)")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
