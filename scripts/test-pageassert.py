#!/usr/bin/env python3
"""PAGEASSERT lane harness: :528 PhysicalStart + Page.c:2170/2171 merge asserts (FD10).

Stdlib only, host-only. Exit 0 PASS, 1 FAIL.

Live-source tokens (Basecore snapshot feed, embedded fallback labelled per
file when absent): MemoryProtectionSupport.c :528/:529 exact lines + 3
GetOverlapping call sites/advances/envelope + STEP order (STEP1 CoreGetMemoryMap
< STEP3 FillIn < STEP9 < STEP10 < STEP12 SplitTable < MergeMemoryMapByAttribute);
Page.c :2170/:2171/:2212/:2213/:2245/:2246 exact lines, GCD-run merge-extend
(2152-2158) + CopyMem (2285) + RShift conversion (2176-2178),
MergeMemoryMapDescriptor has no ASSERT, gMemoryMap/bin routes, gates
179/580/662/667; Gcd.c template/priming/insert-pad/PageAlign tokens;
Image.c loader SIZE_TO_PAGES + SA align-up; ImagePropertiesRecordLib
CodeSegmentBase/Size + ImageSize align + SplitTable record tokens.

FD10 descriptor side: embedded 89-entry (name,base,size) table (snapshot
MemoryMapLib.c parsed instead when present and asserted == embedded;
--memmap-c overrides). Recompute: count, all bases/sizes/ends 4K-aligned,
gcd(base,size,end) == 0x1000 (exact min alignment), all endpoint-pair
differences aligned, max end 0x1FCB00000, RtData trio values, envelope
1<<bits aligned for bits>=12.

FD binary side (out/SILICIUM_UEFI-windows10.fd, fallback windows11, else
embedded PE facts labelled FALLBACK): DxeCore PE32 assert strings exactly
once at recorded offsets; PE headers for DxeCore + AP1-AP5 + ArmCpuDxe
(SA, BaseOfCode, SizeOfImage, section VAs / code aligned sizes all page
aligned computed live, == embedded summary).

Seed: --seed writes a literal tmp descriptor table
(tmp/phase-pageassert/seed/MemoryMapLib.c) with DXE Heap base +0x800 and
re-parses it -> alignment checks FAIL exit 1. --unalign-boundary NAME is
the in-memory equivalent.
"""
import argparse, lzma, math, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
MPS = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c"
PAGE = FEED / "MdeModulePkg/Core/Dxe/Mem/Page.c"
GCD = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
IMG = FEED / "MdeModulePkg/Core/Dxe/Image/Image.c"
IPR = FEED / "MdeModulePkg/Library/ImagePropertiesRecordLib/ImagePropertiesRecordLib.c"
SNAPSHOT = ROOT / "tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
FD10 = ROOT / "out/SILICIUM_UEFI-windows10.fd"
FD11 = ROOT / "out/SILICIUM_UEFI-windows11.fd"

PAGE_SIZE = 0x1000
EMBEDDED_FD10 = (
    ('SEC DEBUG/LOG', 0xa1400000, 0x800000),
    ('Kernel High', 0xa0000000, 0x1400000),
    ('Kernel Top', 0xa1c01000, 0xeff000),
    ('DRAM Above Kernel', 0xa2b00000, 0x1500000),
    ('CDSP SEC', 0xa4000000, 0xc00000),
    ('DRAM Above Kernel', 0xa4c00000, 0xb500000),
    ('TIMA Region', 0xb0100000, 0x100000),
    ('RKP Region', 0xb0200000, 0x200000),
    ('DRAM Above Kernel', 0xb0400000, 0x9c00000),
    ('Modem Shared', 0xba000000, 0x6000000),
    ('DRAM Above Kernel', 0xc0000000, 0x2000000),
    ('Camera Mem', 0xc2000000, 0x25800000),
    ('DRAM Above Kernel', 0xe7800000, 0x8800000),
    ('Payload', 0xf0000000, 0x4000000),
    ('DRAM Above Payload', 0xf4000000, 0xc000000),
    ('SEC DEBUG RDX', 0x100000000, 0x5900000),
    ('DRAM Above Payload', 0x105900000, 0xf7200000),
    ('AOP CMD DB', 0x85f20000, 0x20000),
    ('SMEM', 0x86000000, 0x200000),
    ('Removed Region (QTEE/TZApps)', 0x86200000, 0x2d00000),
    ('PIL Reserved', 0x8ab00000, 0xcb00000),
    ('PIL CDSP Heap Tail', 0x97700000, 0x800000),
    ('PIL ADSP', 0x97f00000, 0x2800000),
    ('WLAN MSA', 0x9a700000, 0x180000),
    ('PIL NPU', 0x9a880000, 0x80000),
    ('PIL IPA FW', 0x9a900000, 0x10000),
    ('PIL IPA GSI', 0x9a910000, 0x5000),
    ('PIL GPU', 0x9a915000, 0x2000),
    ('DXE Heap', 0x9a917000, 0x12e9000),
    ('Sched Heap', 0x9bc00000, 0x400000),
    ('Display Reserved', 0x9c000000, 0x1800000),
    ('FV Region', 0x9f800000, 0x200000),
    ('ABOOT FV', 0x9fa00000, 0x200000),
    ('UEFI FD', 0x9fc00000, 0x300000),
    ('SEC Heap', 0x9ff00000, 0x8c000),
    ('CPU Vectors', 0x9ff8c000, 0x1000),
    ('MMU PageTables', 0x9ff8d000, 0x3000),
    ('UEFI Stack', 0x9ff90000, 0x40000),
    ('DBI Dump', 0x9ffd0000, 0x27000),
    ('Log Buffer', 0x9fff7000, 0x8000),
    ('Info Blk', 0x9ffff000, 0x1000),
    ('AOP_SS_MSG_RAM', 0xc300000, 0x100000),
    ('IMEM Base', 0x14680000, 0x2b000),
    ('IMEM Cookie Base', 0x146aa000, 0x1000),
    ('GCC CLK CTL', 0x100000, 0xb0000),
    ('SECURITY CONTROL', 0x780000, 0x7000),
    ('PRNG_CFG_PRNG', 0x790000, 0x10000),
    ('SDC1_REG', 0x7c0000, 0x5000),
    ('QUPV3_0_GSI', 0x800000, 0xd0000),
    ('QUPV3_1_GSI', 0xa00000, 0xd0000),
    ('UFS UFS REGS', 0x1d80000, 0x20000),
    ('CRYPTO0 CRYPTO', 0x1dc0000, 0x40000),
    ('TCSR_TCSR_REGS', 0x1fc0000, 0x30000),
    ('TLMM_WEST', 0x3500000, 0x300000),
    ('TLMM_NORTH', 0x3900000, 0x300000),
    ('TLMM_SOUTH', 0x3d00000, 0x300000),
    ('GPU_CC', 0x5090000, 0x10000),
    ('GPU_CPR', 0x509a000, 0x4000),
    ('RPMH_CPRF', 0xc200000, 0xf000),
    ('QUPV3_SSC_GSI', 0x62600000, 0xd0000),
    ('PERIPH_SS', 0x8800000, 0x200000),
    ('MCCC_MCCC_MSTR', 0x90b0000, 0x1000),
    ('USB30_PRIM', 0xa600000, 0x11b000),
    ('USB_RUMI', 0xa720000, 0x10000),
    ('PDC_DISPLAY', 0xb2a0000, 0x10000),
    ('PDC_DISP_SEQ', 0xb4a0000, 0x10000),
    ('RPMH_BCM_BCM_TOP', 0xba00000, 0x200000),
    ('SLP_CNTR', 0xc221000, 0x1000),
    ('TSENS0', 0xc222000, 0x1000),
    ('TSENS1', 0xc223000, 0x1000),
    ('TSENS0_TM', 0xc263000, 0x1000),
    ('PSHOLD', 0xc264000, 0x1000),
    ('TSENS1_TM', 0xc265000, 0x1000),
    ('PMIC ARB SPMI', 0xc400000, 0x2800000),
    ('VIDEO_CC', 0xab00000, 0x10000),
    ('NPU_CC', 0x9910000, 0x10000),
    ('TITAN_CAM_CC', 0xad00000, 0x10000),
    ('DISP_CC', 0xaf00000, 0x20000),
    ('SILVER_CLK_CTL', 0x18280000, 0x1000),
    ('GOLD_CLK_CTL', 0x18282000, 0x1000),
    ('L3_CLK_CTL', 0x18284000, 0x1000),
    ('APSS_RSC_RSCCR', 0x18200000, 0x30000),
    ('APSS_GIC500_GICD', 0x17a00000, 0x10000),
    ('APSS_GIC500_GICR', 0x17a60000, 0x100000),
    ('QTIMER', 0x17c00000, 0x110000),
    ('APSS_WDT_TMR1', 0x17c10000, 0x1000),
    ('APSS_ACTPM_WRAP', 0x18300000, 0xb0000),
    ('MDSS', 0xae00000, 0x134000),
    ('SMMU', 0x15000000, 0xd0000),
)
# (SA, BaseOfCode, SizeOfImage, nsec, ncode) measured FD10/FD11-identical PE32
PE_FACTS = {
    "DxeCore": (0x1000, 0x2000, 0x94000, 107, 103),
    "PcdDxe": (0x1000, 0x2000, 0x71000, 105, 101),
    "EnvDxe": (0x1000, 0x1000, 0x10000, 3, 1),
    "ReportStatusCodeRouterRuntimeDxe": (0x10000, 0x10000, 0x6A0000, 105, 101),
    "StatusCodeHandlerRuntimeDxe": (0x10000, 0x10000, 0x690000, 104, 101),
    "RuntimeDxe": (0x10000, 0x10000, 0x6A0000, 105, 101),
    "ArmCpuDxe": (0x1000, 0x2000, 0x77000, 108, 104),
}
DXECORE_STRINGS = {
    b"(*PhysicalStart & 0xFFF) == 0": 0x1DD80,
    b"(*Length & 0xFFF) == 0": 0x1DDE8,
    b"(MergeGcdMapEntry.BaseAddress & 0xFFF) == 0": 0x1DDB8,
    b"((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0": 0x21260,
}
RTDATA = [("DBI Dump", 0x9FFD0000, 0x27000), ("Log Buffer", 0x9FFF7000, 0x8000),
          ("Info Blk", 0x9FFFF000, 0x1000)]
FALLBACK = {
    MPS: ("ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);\n"
          "  ASSERT ((*Length & EFI_PAGE_MASK) == 0);\n"
          "RemainingLength = GetOverlappingMemorySpaceRegion (\n" * 3 +
          "OverlapLength   = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;\n"
          "OverlapLength   = NextEntryStart - LastEntryEnd;\n"
          "OverlapLength   = EndOfAddressSpace - LastEntryEnd;\n"
          "StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;\n"
          "LastEntryEnd = NextEntryStart - RemainingLength;\n"
          "LastEntryEnd = EndOfAddressSpace - RemainingLength;\n"
          "StartOfAddressSpace    = MemorySpaceMap[0].BaseAddress;\n"
          "Status = CoreGetMemoryMap (\nStatus = FillInMemoryMap (\nSplitTable (\n"
          "MergeMemoryMapByAttribute (MemoryMap, &MemoryMapSize, &DescriptorSize);"),
    PAGE: ("ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);\n"
           "ASSERT (((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & EFI_PAGE_MASK) == 0);\n"),
}

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)

def live(path, label):
    if path.exists():
        return path.read_text(errors="ignore"), "live"
    print(f"FALLBACK {label} absent ({path}); using embedded constants")
    return FALLBACK.get(path, ""), "fallback"

def norm(t):
    return re.sub(r"\s+", " ", t)

def line_is(lines, n, token, label, kind):
    got = lines[n - 1] if 1 <= n <= len(lines) else ""
    check(token in got, f"{kind} {label} line {n}: {token!r} (got {got.strip()!r})")

def parse_memmap(text):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16))
            for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),', text)]

# ---- minimal FD/FV/FFS/PE plumbing (dxepost method) ----
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
def a8(x):
    return (x + 7) & ~7
def fv_header_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)
def walk_ffs(blob, base):
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            payload = blob[q + 4:q + ss]
            secs.append((st, payload))
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name, "secs": secs})
        p = a8(p + size)
    return rows
def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found")
        start = i + 1
        sec = i + 24
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def pe_facts(pe):
    e, = struct.unpack_from("<I", pe, 0x3C)
    nsec, = struct.unpack_from("<H", pe, e + 6)
    optsize, = struct.unpack_from("<H", pe, e + 20)
    opt = e + 24
    boc, sa, soi = (struct.unpack_from("<I", pe, opt + off)[0] for off in (20, 32, 56))
    secs = []
    for k in range(nsec):
        s = pe[opt + optsize + k * 40: opt + optsize + k * 40 + 40]
        vs, va = struct.unpack_from("<II", s, 8)
        chars, = struct.unpack_from("<I", s, 36)
        secs.append((va, vs, chars))
    code = [x for x in secs if x[2] & 0x20]
    return (sa, boc, soi, nsec, len(code)), secs, code

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--memmap-c", help="explicit MemoryMapLib.c to parse")
    ap.add_argument("--seed", action="store_true",
                    help="write tmp seed table (DXE Heap base +0x800), must FAIL exit 1")
    ap.add_argument("--unalign-boundary", metavar="NAME",
                    help="seed: flip bit11 of NAME base in-memory, must FAIL exit 1")
    args = ap.parse_args()

    # ---------- MemoryProtectionSupport.c :528/:529 + FillIn ----------
    mps, km = live(MPS, "MemoryProtectionSupport.c")
    ml = mps.splitlines(); nm = norm(mps)
    if km == "live":
        line_is(ml, 528, "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);", "PhysicalStart assert", km)
        line_is(ml, 529, "ASSERT ((*Length & EFI_PAGE_MASK) == 0);", "Length assert", km)
        line_is(ml, 527, "// Ensure the PhysicalStart is page aligned", "predecessor comment", km)
        for n, tok in [(653, "&StartOfAddressSpace,"), (688, "&LastEntryEnd,"), (724, "&LastEntryEnd,"),
                       (649, "OverlapLength   = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;"),
                       (684, "OverlapLength   = NextEntryStart - LastEntryEnd;"),
                       (720, "OverlapLength   = EndOfAddressSpace - LastEntryEnd;"),
                       (672, "StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;"),
                       (706, "LastEntryEnd = NextEntryStart - RemainingLength;"),
                       (742, "LastEntryEnd = EndOfAddressSpace - RemainingLength;"),
                       (678, "LastEntryEnd   = MemoryMapCurrent->PhysicalStart + LShiftU64 (MemoryMapCurrent->NumberOfPages, EFI_PAGE_SHIFT);"),
                       (640, "StartOfAddressSpace    = MemorySpaceMap[0].BaseAddress;"),
                       (1711, "MergeMemoryMapByAttribute (MemoryMap, &MemoryMapSize, &DescriptorSize);")]:
            line_is(ml, n, tok, "FillIn/merge", km)
        check(nm.count("RemainingLength = GetOverlappingMemorySpaceRegion (") == 3,
              f"{km} GetOverlapping call sites == 3 (got {nm.count('RemainingLength = GetOverlappingMemorySpaceRegion (')})")
        i1 = nm.find("STEP 1: Get the Initial Memory Map")
        i3 = nm.find("STEP 3: Determine the Space Required")
        i9 = nm.find("STEP 9: Get the EFI Memory Map")
        i10 = nm.find("STEP 10: Update the EFI Memory Map")
        i12 = nm.find("STEP 12: Break up the Memory Map Based on Loaded Images")
        check(0 <= i1 < i3 < i9 < i10 < i12, "STEP order 1<3<9<10<12 (STEP1 CoreGetMemoryMap precedes FillIn; SplitTable after STEP10)")
        check(nm.find("SplitTable (", i12) > i10 and nm.find("MergeMemoryMapByAttribute (MemoryMap") > nm.find("SplitTable (", i12),
              "SplitTable then MergeMemoryMapByAttribute (caller, after GetMemoryMapWithPopulated returns)")
    else:
        for tok in ("ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);", "ASSERT ((*Length & EFI_PAGE_MASK) == 0);"):
            check(tok in mps, f"{km} token present: {tok}")

    # ---------- Page.c merge asserts ----------
    pg, kp = live(PAGE, "Page.c")
    pl = pg.splitlines(); npg = norm(pg)
    if kp == "live":
        for n in (2170, 2212, 2245):
            line_is(pl, n, "ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);", "merge-base assert", kp)
        for n in (2171, 2213, 2246):
            line_is(pl, n, "ASSERT (((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & EFI_PAGE_MASK) == 0);",
                    "merge-length assert", kp)
        for n, tok in [(2162, "if ((MergeGcdMapEntry.GcdMemoryType == EfiGcdMemoryTypeReserved) ||"),
                       (2207, "if (MergeGcdMapEntry.GcdMemoryType == EfiGcdMemoryTypePersistent) {"),
                       (2240, "if (MergeGcdMapEntry.GcdMemoryType == EfiGcdMemoryTypeUnaccepted) {"),
                       (2157, "MergeGcdMapEntry.EndAddress = GcdMapEntry->EndAddress;"),
                       (2285, "CopyMem (&MergeGcdMapEntry, GcdMapEntry, sizeof (MergeGcdMapEntry));"),
                       (2176, "MemoryMap->PhysicalStart = MergeGcdMapEntry.BaseAddress;"),
                       (2178, "MemoryMap->NumberOfPages = RShiftU64 ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1), EFI_PAGE_SHIFT);"),
                       (1954, "MemoryMapEnd->PhysicalStart = Entry->Start;"),
                       (1956, "MemoryMapEnd->NumberOfPages = EFI_SIZE_TO_PAGES ((UINTN)(Entry->End - Entry->Start + 1));"),
                       (2057, "MemoryMap->PhysicalStart = BinStart;"),
                       (2087, "MemoryMap->PhysicalStart = BinEnd + 1;"),
                       (2127, "MemoryMap->PhysicalStart = BinEnd + 1;"),
                       (179, "ASSERT ((Start & EFI_PAGE_MASK) == 0);"),
                       (580, "if ((Start & EFI_PAGE_MASK) != 0) {"),
                       (662, "ASSERT ((Start & EFI_PAGE_MASK) == 0);"),
                       (667, "if ((NumberOfPages == 0) || ((Start & EFI_PAGE_MASK) != 0) || (Start >= End)) {")]:
            line_is(pl, n, tok, "CoreGetMemoryMap/gates", kp)
        check("2166" not in pg and "Page Align GCD range is required. When it is converted to EFI_MEMORY_DESCRIPTOR," in npg,
              "predecessor comment: Page Align GCD range is required (2170/2212/2245 blocks)")
        check("(MergeGcdMapEntry.Capabilities == GcdMapEntry->Capabilities)" in npg
              and "(MergeGcdMapEntry.GcdMemoryType == GcdMapEntry->GcdMemoryType)" in npg,
              "GCD-run merge key: Capabilities/Attributes/GcdMemoryType/GcdIoType equality (2152-2155)")
        d0 = npg.find("MergeMemoryMapDescriptor ( IN EFI_MEMORY_DESCRIPTOR *MemoryMap,")
        d1 = npg.find("SetEfiMemoryDescriptorType", d0)
        check(0 <= d0 < d1 and "ASSERT" not in npg[d0:d1],
              "MergeMemoryMapDescriptor body (1626+) contains no ASSERT (2170s are pre-conversion, not EFI-merge)")
        check(npg.count("MergeMemoryMapDescriptor (MemoryMapStart,") >= 4,
              "MergeMemoryMapDescriptor call sites in CoreGetMemoryMap (gMemoryMap + 3 GCD branches)")
    else:
        check("ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);" in pg, "fallback merge-base token")

    # ---------- Gcd.c / Image.c / ImagePropertiesRecordLib ----------
    gc, kg = live(GCD, "Gcd.c"); ng = norm(gc)
    if kg == "live":
        line_is(gc.splitlines(), 2630, "Entry->EndAddress = LShiftU64 (1, SizeOfMemorySpace) - 1;", "template end", kg)
        for tok in ("CoreInternalAddMemorySpace ( GcdMemoryType, ResourceHob->PhysicalStart, ResourceHob->ResourceLength,",
                    "MemoryHob->AllocDescriptor.MemoryLength,",
                    "FirmwareVolumeHob->Length,",
                    "BaseAddress = PageAlignAddress (PhitHob->EfiMemoryTop);",
                    "Length = PageAlignLength (ResourceHobMemoryTop - BaseAddress);",
                    "BaseAddress = PageAlignAddress (MemorySpaceMap[Index].BaseAddress);",
                    "Length = PageAlignLength (MemorySpaceMap[Index].BaseAddress + MemorySpaceMap[Index].Length - BaseAddress);",
                    "BottomEntry->EndAddress = BaseAddress - 1;",
                    "TopEntry->BaseAddress = BaseAddress + Length;",
                    "PageBaseAddress = PageAlignAddress (BaseAddress);",
                    "PageLength = PageAlignLength (BaseAddress + Length - PageBaseAddress);"):
            check(tok in ng, f"{kg} token: {tok}")
        conv = ng[ng.find("mAttributeConversionTable[]"):ng.find("mAttributeConversionTable[]") + 1200]
        check("EFI_MEMORY_RUNTIME" not in conv, "resource->capability table has no EFI_MEMORY_RUNTIME row (MMIO-runtime is Attributes-gated)")
    im, ki = live(IMG, "Image.c"); nim = norm(im)
    if ki == "live":
        for tok in ("Image->NumberOfPages = EFI_SIZE_TO_PAGES (Size);",
                    "(Image->ImageContext.ImageAddress + Image->ImageContext.SectionAlignment - 1) & ~((EFI_PHYSICAL_ADDRESS)Image->ImageContext.SectionAlignment - 1)",
                    "Image->Info.ImageBase = (VOID *)(UINTN)Image->ImageContext.ImageAddress;",
                    "Image->NumberOfPages = (UINTN)(EFI_SIZE_TO_PAGES ((UINTN)(DxeCoreImageLength)));"):
            check(tok in nim, f"{ki} loader token: {tok[:70]}")
    ip, kip = live(IPR, "ImagePropertiesRecordLib.c"); nip = norm(ip)
    if kip == "live":
        for n, tok in [(1134, "ImageRecordCodeSection->CodeSegmentBase = (UINTN)ImageBase + Section[Index].VirtualAddress;"),
                       (1137, "ImageRecordCodeSection->CodeSegmentSize = ALIGN_VALUE (Section[Index].Misc.VirtualSize, SectionAlignment);"),
                       (1161, "ImageRecord->ImageSize = ALIGN_VALUE (ImageRecord->ImageSize, EFI_PAGE_SIZE);"),
                       (250, "NewRecord->PhysicalStart = ImageRecordCodeSection->CodeSegmentBase;"),
                       (252, "NewRecord->NumberOfPages = EfiSizeToPages (ImageRecordCodeSection->CodeSegmentSize);")]:
            line_is(ip.splitlines(), n, tok, "image-split", kip)

    # ---------- FD10 descriptor recompute (embedded) ----------
    if args.seed:
        seed_path = ROOT / "tmp/phase-pageassert/seed/MemoryMapLib.c"
        seed_path.parent.mkdir(parents=True, exist_ok=True)
        out = []
        for (n, b, s) in EMBEDDED_FD10:
            if n == "DXE Heap":
                b += 0x800
            out.append('    {"%s", 0x%X, 0x%X, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},' % (n, b, s))
        seed_path.write_text("\n".join(out) + "\n", errors="ignore")
        descs = parse_memmap(seed_path.read_text(errors="ignore"))
        src = f"SEED tmp table {seed_path} (DXE Heap base +0x800)"
        check(len(descs) == 89, f"seed table parsed 89 descriptors (got {len(descs)})")
    elif args.memmap_c:
        p = Path(args.memmap_c)
        check(p.exists(), f"explicit --memmap-c exists: {p}")
        descs = parse_memmap(p.read_text(errors="ignore")) if p.exists() else []
        src = str(p)
    elif SNAPSHOT.exists():
        descs = parse_memmap(SNAPSHOT.read_text(errors="ignore"))
        src = f"snapshot {SNAPSHOT}"
        check(descs == list(EMBEDDED_FD10), "snapshot table == embedded FD10 table (89 name/base/size)")
    else:
        descs = list(EMBEDDED_FD10); src = "EMBEDDED fallback (snapshot absent)"
    print(f"SOURCE {src}")
    if args.unalign_boundary:
        descs = [(n, (b ^ 0x800) if n == args.unalign_boundary else b, s) for (n, b, s) in descs]
        print(f"SEED unalign-boundary override -> {args.unalign_boundary!r} base ^= 0x800")

    check(len(descs) == 89, f"descriptor count == 89 (got {len(descs)})")
    unal_base = [d[0] for d in descs if d[1] % PAGE_SIZE]
    check(unal_base == [], f"all bases 4K-aligned (unaligned {unal_base})")
    unal_size = [(d[0], hex(d[2])) for d in descs if d[2] % PAGE_SIZE]
    check(unal_size == [], f"all sizes 4K-aligned (unaligned {unal_size})")
    small = [(d[0], hex(d[2])) for d in descs if d[2] < PAGE_SIZE]
    check(small == [], f"no size < 0x1000 (found {small})")
    ends_set = sorted({0} | {d[1] for d in descs} | {d[1] + d[2] for d in descs})
    bad_ends = [hex(x) for x in ends_set if x % PAGE_SIZE]
    check(bad_ends == [], f"all endpoints (0/bases/ends) 4K-aligned (bad {bad_ends[:4]})")
    bad_diffs = [(hex(a), hex(b)) for a, b in zip(ends_set, ends_set[1:]) if (b - a) % PAGE_SIZE]
    check(bad_diffs == [], f"all consecutive endpoint differences aligned (bad {bad_diffs[:4]})")
    g = 0
    for d in descs:
        g = math.gcd(g, math.gcd(d[1], math.gcd(d[2], d[1] + d[2])))
    check(g == PAGE_SIZE, f"min alignment gcd(bases,sizes,ends) == 0x1000 (got {g:#x})")
    check(any((d[2] % (2 * PAGE_SIZE)) != 0 for d in descs) and g == PAGE_SIZE,
          "min alignment is exactly 0x1000, not 0x2000 (witness: a size with bit12 clear)")
    pair_bad = [(hex(a), hex(b)) for a in ends_set for b in ends_set
                if b >= a and ((b - a) % PAGE_SIZE or a % PAGE_SIZE)]
    check(pair_bad == [], f"all endpoint-pair merged-run (base,length) aligned for :528/:2170/:2171 algebra (bad {pair_bad[:4]})")
    max_end = max((b + s for _, b, s in descs), default=0)
    check(max_end == 0x1FCB00000, f"max end == 0x1FCB00000 (got {max_end:#x})")
    for rt in RTDATA:
        check(rt in descs, f"RtData (RuntimeData HOB start) present aligned: {rt[0]} {rt[1]:#x}+{rt[2]:#x}")
    check(("AOP CMD DB", 0x85F20000, 0x20000) in descs,
          "lowest MEM_RES descriptor AOP CMD DB 0x85F20000+0x20000 aligned (first Reserved GCD flush candidate, exonerated)")
    check(all(((1 << bits) % PAGE_SIZE) == 0 for bits in range(12, 64)),
          "GCD envelope ends 0 and 1<<SizeOfMemorySpace aligned for any bits>=12")

    # ---------- FD binary: DxeCore strings + PE headers ----------
    fd_path = FD10 if FD10.exists() else (FD11 if FD11.exists() else None)
    if fd_path is None:
        print("FALLBACK FD absent; using embedded PE facts " + str({k: v[0] for k, v in PE_FACTS.items()}))
        for name, (sa, boc, soi, _ns, _nc) in PE_FACTS.items():
            check(sa % PAGE_SIZE == 0 and boc % PAGE_SIZE == 0 and soi % PAGE_SIZE == 0,
                  f"fallback PE {name} SA/BaseOfCode/SizeOfImage page-aligned")
    else:
        try:
            blob = decompress_inner(fd_path.read_bytes())
            rows = walk_ffs(blob, 8)
        except Exception as e:
            check(False, f"FD parse failed for {fd_path}: {e}")
            rows = []
        if rows:
            print(f"FD SOURCE {fd_path} FFS={len(rows)}")
            dxe = next((r for r in rows if r["name"] == "DxeCore"), None)
            check(dxe is not None, "DxeCore FFS present")
            if dxe:
                pe = [d for s, d in dxe["secs"] if s == 0x10][0]
                for needle, off in DXECORE_STRINGS.items():
                    occ = []
                    i = pe.find(needle)
                    while i >= 0:
                        occ.append(i); i = pe.find(needle, i + 1)
                    check(occ == [off], f"DxeCore PE assert string exactly once @PE+{off:#x}: {needle.decode()!r} (got {[hex(x) for x in occ]})")
            for name, want in PE_FACTS.items():
                r = next((x for x in rows if x["name"] == name), None)
                if r is None:
                    check(False, f"PE {name} present in FD")
                    continue
                pe = [d for s, d in r["secs"] if s == 0x10]
                if not pe:
                    check(False, f"PE {name} PE32 section present")
                    continue
                got, secs, code = pe_facts(pe[0])
                check(got == want, f"PE {name} (SA,BOC,SizeOfImage,nsec,ncode) == embedded {want} (got {got})")
                sa = got[0]
                check(sa % PAGE_SIZE == 0 and got[1] % PAGE_SIZE == 0 and got[2] % PAGE_SIZE == 0,
                      f"PE {name} SA/BaseOfCode/SizeOfImage page-aligned")
                badva = [hex(v) for v, _s, _c in secs if v % PAGE_SIZE]
                check(badva == [], f"PE {name} all section VAs 4K-aligned (bad {badva[:3]})")
                badcode = [hex(v) for v, _s, _c in code if v % sa] if sa else ["sa0"]
                check(badcode == [], f"PE {name} all code-section VAs SectionAlignment-aligned (bad {badcode[:3]})")
                badsz = [hex((s + sa - 1) & ~(sa - 1)) for _v, s, _c in code if ((s + sa - 1) & ~(sa - 1)) % PAGE_SIZE]
                check(badsz == [], f"PE {name} ALIGN(VirtualSize,SA) page-aligned for all code sections (bad {badsz[:3]})")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
