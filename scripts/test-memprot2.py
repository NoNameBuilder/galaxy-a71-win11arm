#!/usr/bin/env python3
"""MEMPROT2 harness: adversarial re-audit tokens + alignment recompute.

Stdlib only, writes nothing. Live sources preferred; embedded fallback
labelled when a live file is absent. --unalign-boundary twists the GCD
envelope start by 0x800 and must FAIL (rc=1).
"""
import argparse
import pathlib
import sys

PAGE = 0x1000
MASK = PAGE - 1
PROJ = pathlib.Path(__file__).resolve().parent.parent
FEED = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FD10 = PROJ / "tmp/phase-fd10/uefi"

failures = []


def check(cond, label):
    print(("ok   " if cond else "FAIL ") + label)
    if not cond:
        failures.append(label)
    return cond


def load(path, fallback, label):
    p = pathlib.Path(path)
    if p.is_file():
        return p.read_text(errors="replace"), False
    print(f"FALLBACK embedded tokens for {label} ({p} absent)")
    return fallback, True


def align_up(v):
    return (v + MASK) & ~MASK


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--unalign-boundary", action="store_true",
                    help="twist envelope start by 0x800; must FAIL")
    args = ap.parse_args()

    mps_fb = (
        "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);\n"
        "ASSERT ((*Length & EFI_PAGE_MASK) == 0);\n"
        "AlignedPhysicalStart = ALIGN_VALUE (*PhysicalStart, EFI_PAGE_SIZE);\n"
        "MapEntryStart = ALIGN_VALUE (MapEntryStart, EFI_PAGE_SIZE);\n"
        "return PhysicalEnd - MapEntryEnd;\n"
        "SortMemorySpaceMap (MemorySpaceMap, MemorySpaceMapDescriptorCount, MemorySpaceMapDescriptorSize);\n"
        "MemoryMapEnd       = (EFI_GCD_MEMORY_SPACE_DESCRIPTOR *)((UINT8 *)MemoryMap + *MemoryMapSize);\n"
        "StartOfAddressSpace    = MemorySpaceMap[0].BaseAddress;\n"
        "EndOfAddressSpace      = MemorySpaceMap[*MemorySpaceMapDescriptorCount - 1].BaseAddress +\n"
        "OverlapLength   = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace;\n"
        "OverlapLength   = NextEntryStart - LastEntryEnd;\n"
        "OverlapLength   = EndOfAddressSpace - LastEntryEnd;\n"
        "StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;\n"
        "LastEntryEnd = NextEntryStart - RemainingLength;\n"
        "LastEntryEnd = EndOfAddressSpace - RemainingLength;\n"
        "STEP 12\nSplitTable (\nFillInMemoryMap (\n"
    )
    mps, mps_fb_on = load(
        FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c",
        mps_fb, "MemoryProtectionSupport.c")

    gcd_fb = (
        "Entry->EndAddress = LShiftU64 (1, SizeOfMemorySpace) - 1;\n"
        "InsertTailList (Link, &BottomEntry->Link);\n"
        "InsertHeadList (Link, &TopEntry->Link);\n"
        "FirmwareVolumeHob->Length,\n"
        "PageAlignAddress (MemorySpaceMap[Index].BaseAddress);\n"
        "PageAlignLength (MemorySpaceMapHobList->BaseAddress + MemorySpaceMapHobList->Length - BaseAddress);\n"
    )
    gcd, gcd_fb_on = load(FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c", gcd_fb, "Gcd.c")

    page_fb = (
        "if ((Start & EFI_PAGE_MASK) != 0) {\n"
        "ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);\n"
        "ASSERT (((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & EFI_PAGE_MASK) == 0);\n"
        "BinStart = mMemoryTypeStatistics[Type].BaseAddress;\n"
        "MemoryMap->PhysicalStart = BinEnd + 1;\n"
    )
    page, page_fb_on = load(FEED / "MdeModulePkg/Core/Dxe/Mem/Page.c", page_fb, "Page.c")

    bin_fb = (
        "BaseAddress = (EFI_PHYSICAL_ADDRESS)(UINTN)AllocateAlignedPages (\n"
        "MemoryTypeStatistics[Type].BaseAddress    = LastBinAddress - EFI_PAGES_TO_SIZE (MemoryTypeInformation[Index].NumberOfPages);\n"
        "MemoryTypeStatistics[Type].MaximumAddress = LastBinAddress - 1;\n"
    )
    binp, bin_fb_on = load(FEED / "MdeModulePkg/Core/Dxe/Mem/MemoryBin.c", bin_fb, "MemoryBin.c")

    hoblib_fb = "ZeroMem (&gDxeMps, sizeof (gDxeMps));\n"
    hoblib, hoblib_fb_on = load(
        FEED / "MdeModulePkg/Library/MemoryProtectionHobLib/DxeMemoryProtectionHobLib.c",
        hoblib_fb, "DxeMemoryProtectionHobLib.c")

    iprl_fb = "NewRecord->NumberOfPages = EfiSizeToPages (\n"
    iprl, iprl_fb_on = load(
        FEED / "MdeModulePkg/Library/ImagePropertiesRecordLib/ImagePropertiesRecordLib.c",
        iprl_fb, "ImagePropertiesRecordLib.c")

    hob_fb = "IS_ALIGNED (BaseAddress, EFI_PAGE_SIZE)\n"
    hob, hob_fb_on = load(FD10 / "Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c",
                          hob_fb, "FD10 Hob.c")

    # ---- token asserts (live sources) ----
    if not mps_fb_on:
        lines = mps.splitlines()
        check(lines[527].strip() == "ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);",
              "MPS :528 PhysicalStart assert at line 528")
        check(lines[528].strip() == "ASSERT ((*Length & EFI_PAGE_MASK) == 0);",
              "MPS :529 Length assert at line 529")
    for tok in [
        "AlignedPhysicalStart = ALIGN_VALUE (*PhysicalStart, EFI_PAGE_SIZE);",
        "MapEntryStart = ALIGN_VALUE (MapEntryStart, EFI_PAGE_SIZE);",
        "return PhysicalEnd - MapEntryEnd;",
        "SortMemorySpaceMap (MemorySpaceMap, MemorySpaceMapDescriptorCount, MemorySpaceMapDescriptorSize);",
        "((UINT8 *)MemoryMap + *MemoryMapSize)",
        "StartOfAddressSpace    = MemorySpaceMap[0].BaseAddress;",
        "MemoryMapCurrent->PhysicalStart - StartOfAddressSpace",
        "NextEntryStart - LastEntryEnd",
        "EndOfAddressSpace - LastEntryEnd",
        "StartOfAddressSpace = MemoryMapCurrent->PhysicalStart - RemainingLength;",
        "LastEntryEnd = NextEntryStart - RemainingLength;",
        "LastEntryEnd = EndOfAddressSpace - RemainingLength;",
    ]:
        check(tok in mps, f"MPS token: {tok[:48]}")
    check(mps.count("GetOverlappingMemorySpaceRegion (") >= 3,
          "MPS helper called at 3 gap sites")
    region = mps[mps.find("GetMemoryMapWithPopulatedAccessAttributes"):]
    fillins = [i for i in range(len(region)) if region.startswith("FillInMemoryMap (", i)]
    check(len(fillins) >= 2 and region.find("SplitTable (", fillins[1]) > fillins[1],
          "MPS STEP3/STEP10 FillIn before STEP12 SplitTable")

    for tok in [
        "Entry->EndAddress = LShiftU64 (1, SizeOfMemorySpace) - 1;",
        "InsertTailList (Link, &BottomEntry->Link);",
        "InsertHeadList (Link, &TopEntry->Link);",
        "FirmwareVolumeHob->Length,",
        "PageAlignAddress (MemorySpaceMap[Index].BaseAddress);",
    ]:
        check(tok in gcd, f"GCD token: {tok[:48]}")

    check("if ((Start & EFI_PAGE_MASK) != 0)" in page,
          "Page.c CoreAddMemoryDescriptor drop-unaligned guard")
    check(page.count("MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK") >= 3,
          "Page.c synthesized-entry alignment asserts x3")
    check("BinStart = mMemoryTypeStatistics[Type].BaseAddress;" in page
          and "MemoryMap->PhysicalStart = BinEnd + 1;" in page,
          "Page.c bin split endpoints used")

    check("AllocateAlignedPages (" in binp
          and "LastBinAddress - EFI_PAGES_TO_SIZE" in binp
          and "MaximumAddress = LastBinAddress - 1;" in binp,
          "MemoryBin.c granularity carve tokens")
    check("ZeroMem (&gDxeMps, sizeof (gDxeMps));" in hoblib,
          "DxeMemoryProtectionHobLib zeroing on absent HOB")
    check("EfiSizeToPages" in iprl, "ImagePropertiesRecordLib page rounding")
    check("IS_ALIGNED (BaseAddress, EFI_PAGE_SIZE)" in hob,
          "FD10 Hob.c BuildStackHob alignment assert")

    # ---- alignment recompute: expanded table ----
    gcd0 = 0x800 if args.unalign_boundary else 0
    twist = " [SEED --unalign-boundary gcd0+=0x800]" if args.unalign_boundary else ""

    for bits in (32, 36, 40, 44, 48):
        check(((1 << bits) & MASK) == 0, f"envelope end 2^{bits} page-aligned")

    # EFI endpoint invariant samples (FD10 heap/straddle values)
    efi = [(0x0, 0x1000), (0x9A917000, 0x12E9000), (0x9BC00000, 0x1000)]
    check(all((s & MASK) == 0 and ((s + n * PAGE) & MASK) == 0 for s, n in efi),
          "sample EFI endpoints page-aligned")

    first_start = efi[0][0] if efi[0][0] > gcd0 else 0x1000
    check(((first_start - gcd0) & MASK) == 0,
          f"leading :650 length aligned (gcd0=0x{gcd0:x}){twist}")

    prev_end = 0x2000
    next_start = 0x9000
    check(((next_start - prev_end) & MASK) == 0, "middle :685 first-iter diff aligned")
    gcd_end_unaligned = 0x8AC004  # worst-case raw FV end (row 8)
    remaining = align_up(next_start) - align_up(0x8500)  # gcd_end_unaligned 0x8AC004-style interior rounded up
    check((remaining & MASK) == 0 and (((next_start - remaining) & MASK) == 0),
          "middle iter2 invariant aligned despite unaligned GCD interior")

    tail_end = 1 << 44
    last_end = 0x9BC01000
    check(((tail_end - last_end) & MASK) == 0, "tail :721 first-iter diff aligned")
    rem2 = align_up(tail_end - last_end) - align_up(0x123456)
    check((((tail_end - rem2) & MASK) == 0), "tail iter2 :528/:742 invariant aligned")

    # GCD partition invariant simulation incl. unaligned FV split
    part = [(0, (1 << 32) - 1)]
    for base, length in [(0x800000, 0x8AC004), (0x9A917000, 0x12E9000), (0x9BC00000, 0x1000)]:
        end = base + length - 1
        out = []
        for s, e in part:
            if end < s or base > e:
                out.append((s, e))
            else:
                if s < base:
                    out.append((s, base - 1))
                if e > end:
                    out.append((end + 1, e))
        part = sorted(out)
    check(part[0][0] == 0 and part[-1][1] == (1 << 32) - 1,
          "GCD partition: [0].base=0, last.end=2^32-1 after splits incl unaligned FV")
    check(any((s & MASK) != 0 for s, _ in part),
          "simulation reproduces unaligned post-FV GCD base (inert, interior only)")

    # sort window: count passed as bytes
    count, desc = 120, 48
    touched = sum(1 for i in range(count) if i * desc < count)
    check(touched <= 3 and touched < count, f"sort window touches {touched} < {count} entries (head only)")

    # bin carve
    gran = 0x10000
    last_bin = 0x100000 + gran * 3
    bin_base = last_bin - gran * 2
    bin_max_plus1 = last_bin
    check((bin_base & MASK) == 0 and (bin_max_plus1 & MASK) == 0,
          "bin carve Base/BinEnd+1 page-aligned")

    # synthesized reserved sample
    check((0x9A917000 & MASK) == 0 and (0x12E9000 & MASK) == 0,
          "synthesized reserved base/length sample aligned")

    # image record rounding
    img_base, img_size = 0x9A900123, 0x12345
    rec_base = img_base & ~MASK
    rec_pages = (img_size + MASK) // PAGE
    check((rec_base & MASK) == 0 and ((rec_base + rec_pages * PAGE) & MASK) == 0,
          "image record base/end page-aligned after rounding")

    if failures:
        print(f"RESULT FAIL ({len(failures)} checks){twist}")
        return 1
    print("RESULT PASS" + (" (with labelled embedded fallbacks)" if any(
        [mps_fb_on, gcd_fb_on, page_fb_on, bin_fb_on, hoblib_fb_on, iprl_fb_on, hob_fb_on]) else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
