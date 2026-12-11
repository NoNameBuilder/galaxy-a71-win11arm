# SECASSERT-AUDIT — SEC assert-string census, heap timing, FD10 reachability (FD10)

Host-only static. No device ops, no Mu edits, no git. Scratch only
`tmp/phase-secassert/` (deleted at end). Logs `logs/phase-secassert-*.log`.
Binary: `out/SILICIUM_UEFI-windows10.fd` (3145728 B, sha256
`11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd`). Scope: SEC FFS in FD10 outer FVMAIN_COMPACT (`9AFFB503-…`,
499640 B @fd 0x48; TE payload 499368 B @fd 0x158): the single SEC TE
image, 111 sections, ImageBase `0x9fc00000`. The inner FVMAIN (95 FFS
via `scripts/test-fd10fv.py`) contains only DXE modules — no PEI
modules, no PEIM FFS — so `logs/phase-secassert-probe.log` + disasm
logs are the whole census (ASSERTSCAN RAW layer = SEC only).
Prior lanes cited: CAP128 (89<128 cap), HOBPOOL (pool = DXE Heap
segment, dead), SECMAIN (heap point + post-heap window), ASSERTSCAN
(census method), DXEASSERT (format/DxeCore ownership).

## Verdict

**75 DebugAssert call sites in the FD10 SEC TE, all module token `[Sec]`
(47 unique expressions, 22 files). 8 sites are BEFORE the
heap point (first execution pre-HobConstructor; dual-use noted),
67 AFTER (post-heap, pre-DxeCore). No AFTER site is
reachable-failing on FD10 inputs: every AFTER condition passes as
built (FV discovery/decompress/DxeCore load modelled valid, pool
margin HOBPOOL, cap 89<128 CAP128). Top photo candidate (modelled
only): `ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)`. If the screen
shows `[DxeCore]` or `Length & 0xFFF`, no SEC site matches (DXEASSERT).

**Binary-vs-source corrections (ground truth = FD10 TE literals):**
`Hob != NULL` (source) is `Hob != ((void *) 0)` in binary (NULL
macro-expanded before stringification); the CAP128 cap expression
`MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT`
and file `MemoryInitPei.c` are **absent** from the TE (0 hits) — consistent
with constant-folding (count is compile-time `ARRAY_SIZE` = 89; inferred,
not proven); CAP128's source-derived screen text cannot appear verbatim.
`((UINTN)SecVectorTable …) == 0` string present x1 but **zero**
DebugAssert references (adrp+add/adr/op_str search,
`logs/phase-secassert-disasm5.log`) — string-only, modelled BEFORE.
DestMax family (3 exprs) are `SAFE_STRING_CONSTRAINT_CHECK` *prints*
(SafeString.c full-path fmt, return-code, no deadloop), not asserts.

## 1. Census — method and counts

- TE ASCII≥4 strings: **585** (`logs/phase-secassert-probe.log`).
- Assert-like (cmp token, no `%`): **58 hits / 56 unique**, of which
  5 unique garbage `.text` runs (`'.text.Ar<'`, `'Th>@'` ×3 hits,
  `'@9c<'`, `'4x>@'`, `'>jc8'`) and 3 `'<null *>'` non-asserts; **48**
  real assert-like literals = 44 referenced by DA sites + SecVectorTable
  (unreferenced) + 3 DestMax SAFE_STRING prints (excluded in §5).
- `.c` file literals: **23** in TE (22 used by DA sites + `Sec.c`,
  string-only §5). `MemoryInitPei.c`/`PlatformPei.c` literals absent.
- Assert fmt `ASSERT [%a] %a(%d): %a\n` ×1 @TE+0xb230; caller base
  `Sec\x00` ×1 @TE+0xa618 → token `[Sec]`; `Pei\x00` ×0 (no PEI).
- Pairing: capstone over exec sections, VA = ImageBase + 0x158 + TEoff
  (empirical delta −0x158 brute-forced, `logs/phase-secassert-disasm*.log`);
  DebugAssert @TE+0x3e9c (fmt ref + `mov x4,x0/x5,x1/x6,x2` shuffling);
  forward adrp+add tracking → **75/75 file literals `.c`, 71/75 cmp-
  exprs** (exceptions: `ASSERT(0)` ×2 sites expr `0`, `AsciiStrSize(…)`
  ×2 sites, no cmp token — all verified in source). 71 `bl` + 4 tail `b`.
- Screen form (DebugLib.c:222): `ASSERT [Sec] <file>(<line>): <expr>`.

### Census by file (verbatim exprs; line = binary immediate)

| File | Sites | Lines : expr |
|---|---|---|
| `ArmArchTimerLib.c` | 1 | 34: `TimerFreq != 0` |
| `ArmMmuLibCore.c` | 8 | 97: `0`; 167: `RootTableLevel >= 0 || ArmLpa2Enabled ()`; 226: `Level <= 3`; 305: `((RegionStart | RegionEnd) & 0xFFF) == 0`; 345: `Level < 3`; 566: `((CcaProtectionAttribute & (CcaProtectionAttribute - 1)) == 0)`; 728: `ArmReadCurrentEL () < 0xC`; 784: `0` |
| `AutoGen.c` | 1 | 387: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` |
| `BasePeCoff.c` | 4 | 1211: `(UINTN)FixupData <= (UINTN)ImageContext->FixupData + ImageContext->FixupDataSize`; 2021: `ReadSize != ((void *) 0)`; 2022: `FileHandle != ((void *) 0)`; 2023: `Buffer != ((void *) 0)` |
| `BaseUefiDecompressLib.c` | 2 | 687: `Source != ((void *) 0)`; 751: `Source != ((void *) 0)` |
| `CopyMemWrapper.c` | 2 | 51: `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)`; 52: `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)` |
| `DebugLib.c` | 1 | 110: `Format != ((void *) 0)` |
| `FwVol.c` | 7 | 222: `((BOOLEAN)(0==1))`; 279: `(((EFI_COMMON_SECTION_HEADER2 *) (UINTN) Section)->ExtendedSize) > 0x00FFFFFF`; 321: `Section->Type == 0x01`; 343: `Section->Type == 0x01`; 517: `SectionLength != 0`; 932: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`; 964: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` |
| `GuidedSectionExtraction.c` | 6 | 55: `InputSection != ((void *) 0)`; 56: `OutputBufferSize != ((void *) 0)`; 57: `ScratchBufferSize != ((void *) 0)`; 58: `SectionAttribute != ((void *) 0)`; 139: `OutputBuffer != ((void *) 0)`; 140: `InputSection != ((void *) 0)` |
| `Hob.c` | 12 | 169: `Hob != ((void *) 0)`; 273: `HobStart != ((void *) 0)`; 448: `(((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)`; 451: `Hob != ((void *) 0)`; 503: `Hob != ((void *) 0)`; 574: `Hob != ((void *) 0)`; 609: `Hob != ((void *) 0)`; 654: `Hob != ((void *) 0)`; 713: `Hob != ((void *) 0)`; 754: `Hob != ((void *) 0)`; 835: `(((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)`; 838: `Hob != ((void *) 0)` |
| `IoLibNoIo.c` | 2 | 547: `(Address & 3) == 0`; 581: `(Address & 3) == 0` |
| `LShiftU64.c` | 1 | 33: `Count < 64` |
| `LzmaDecompress.c` | 2 | 47: `((BOOLEAN)(0==1))`; 146: `SourceSize >= (5 + 8)` |
| `PrePiLib.c` | 8 | 51: `((BOOLEAN)(0==1))`; 76: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`; 82: `Buffer != 0`; 90: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`; 96: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`; 141: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`; 147: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`; 187: `((BOOLEAN)(0==1))` |
| `PrintLibInternal.c` | 2 | 599: `(Format != ((void *) 0))`; 633: `(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` |
| `QuickSort.c` | 2 | 48: `BufferToSort != ((void *) 0)`; 50: `BufferOneElement != ((void *) 0)` |
| `SetMem16Wrapper.c` | 3 | 53: `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)`; 54: `((((UINTN) (Buffer)) & ((sizeof (Value)) - 1U)) == 0U)`; 55: `(((Length) & ((sizeof (Value)) - 1U)) == 0U)` |
| `SetMemWrapper.c` | 1 | 48: `(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` |
| `String.c` | 4 | 647: `String != ((void *) 0)`; 655: `Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength`; 825: `AsciiStrSize (FirstString)`; 826: `AsciiStrSize (SecondString)` |
| `UefiConfig.c` | 1 | 20: `PlatformType != "NULL"` |
| `Unaligned.c` | 3 | 144: `Buffer != ((void *) 0)`; 195: `Buffer != ((void *) 0)`; 222: `Buffer != ((void *) 0)` |
| `ZeroMemWrapper.c` | 2 | 47: `Buffer != ((void *) 0)`; 48: `Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)` |

## 2. Timing map vs heap point

Heap point per SECMAIN §2: no success `DXE Heap` line exists;
BEFORE = first execution before `HobConstructor` (`Sec.c:76`) returns,
AFTER = first execution at/after it (step order SECMAIN §2). Shared
libraries assigned by first traced SEC caller on the happy path with
FD10 mask `0x80000040` (WARN prints masked out, so PrintLibInternal
formatting first executes AFTER); dual-use flagged in the stage text.

| Timing | Site (VA) | file(line): expr | Stage |
|---|---|---|---|
| AFTER | `0x9fc025b4` | `Hob.c(169): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc025e0` | `ArmMmuLibCore.c(728): ArmReadCurrentEL () < 0xC` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc02750` | `ArmMmuLibCore.c(566): ((CcaProtectionAttribute & (CcaProtectionAttribute - 1)) == 0)` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc027d4` | `ArmMmuLibCore.c(97): 0` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc02818` | `ArmMmuLibCore.c(167): RootTableLevel >= 0 || ArmLpa2Enabled ()` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc02a04` | `Hob.c(754): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc02a4c` | `Hob.c(713): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc02e54` | `AutoGen.c(387): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step6 ProcessLibraryConstructorList |
| AFTER | `0x9fc02f4c` | `FwVol.c(932): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc03010` | `FwVol.c(964): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc030dc` | `Hob.c(609): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc0313c` | `Hob.c(654): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc031c4` | `PrePiLib.c(76): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc03234` | `PrePiLib.c(51): ((BOOLEAN)(0==1))` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc0324c` | `PrePiLib.c(82): Buffer != 0` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc03344` | `ArmMmuLibCore.c(784): 0` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc034e0` | `PrePiLib.c(90): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc037d4` | `PrePiLib.c(96): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc03854` | `PrePiLib.c(141): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc038d8` | `PrePiLib.c(147): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc03904` | `Hob.c(448): (((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc03974` | `Hob.c(451): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc039bc` | `PrePiLib.c(187): ((BOOLEAN)(0==1))` | AFTER step8 LoadDxeCoreFromFv/LoadPeCoff |
| AFTER | `0x9fc03b08` | `BasePeCoff.c(1211): (UINTN)FixupData <= (UINTN)ImageContext->FixupData + ImageContext->FixupDataSize` | AFTER step8 LoadPeCoff (LoadDxeCoreFromFv) |
| BEFORE | `0x9fc03fa8` | `DebugLib.c(110): Format != ((void *) 0)` | BEFORE DebugPrint internal check; dual-use AFTER (every DEBUG print) |
| BEFORE | `0x9fc0408c` | `ArmArchTimerLib.c(34): TimerFreq != 0` | BEFORE pre-heap timer init (SaveAndSetDebugTimerInterrupt path) |
| AFTER | `0x9fc043e0` | `Hob.c(574): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc0443c` | `Hob.c(273): HobStart != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc04514` | `Hob.c(503): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc04554` | `Hob.c(835): (((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| AFTER | `0x9fc045b8` | `Hob.c(838): Hob != ((void *) 0)` | AFTER step1-8 Hob builders (HobConstructor/MemoryPeim/PlatformPeim/FwVol) |
| BEFORE | `0x9fc046dc` | `ZeroMemWrapper.c(47): Buffer != ((void *) 0)` | BEFORE ClearFrameBuffer ZeroMem (Sec.c:33-35); dual-use AFTER |
| BEFORE | `0x9fc04700` | `ZeroMemWrapper.c(48): Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)` | BEFORE ClearFrameBuffer ZeroMem (Sec.c:33-35); dual-use AFTER |
| BEFORE | `0x9fc04800` | `String.c(655): Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength` | BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER |
| BEFORE | `0x9fc04838` | `String.c(647): String != ((void *) 0)` | BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER |
| BEFORE | `0x9fc04888` | `String.c(825): AsciiStrSize (FirstString)` | BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER |
| BEFORE | `0x9fc048ac` | `String.c(826): AsciiStrSize (SecondString)` | BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER |
| AFTER | `0x9fc04978` | `SetMemWrapper.c(48): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | AFTER (first traced caller post-heap) |
| AFTER | `0x9fc04a24` | `IoLibNoIo.c(547): (Address & 3) == 0` | AFTER (first traced Mmio32 caller post-heap) |
| AFTER | `0x9fc04a68` | `IoLibNoIo.c(581): (Address & 3) == 0` | AFTER (first traced Mmio32 caller post-heap) |
| AFTER | `0x9fc04c18` | `CopyMemWrapper.c(51): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)` | AFTER (first traced caller post-heap FwVol/Hob/PrePiLib mem ops) |
| AFTER | `0x9fc04c38` | `CopyMemWrapper.c(52): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)` | AFTER (first traced caller post-heap FwVol/Hob/PrePiLib mem ops) |
| AFTER | `0x9fc056c4` | `BasePeCoff.c(2021): ReadSize != ((void *) 0)` | AFTER step8 LoadPeCoff (LoadDxeCoreFromFv) |
| AFTER | `0x9fc056e0` | `BasePeCoff.c(2022): FileHandle != ((void *) 0)` | AFTER step8 LoadPeCoff (LoadDxeCoreFromFv) |
| AFTER | `0x9fc056fc` | `BasePeCoff.c(2023): Buffer != ((void *) 0)` | AFTER step8 LoadPeCoff (LoadDxeCoreFromFv) |
| AFTER | `0x9fc05a68` | `ArmMmuLibCore.c(305): ((RegionStart | RegionEnd) & 0xFFF) == 0` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc05b9c` | `ArmMmuLibCore.c(345): Level < 3` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc05de0` | `ArmMmuLibCore.c(226): Level <= 3` | AFTER step2 ArmConfigureMmu (MemoryPeim) |
| AFTER | `0x9fc05fa4` | `LzmaDecompress.c(146): SourceSize >= (5 + 8)` | AFTER step7 LZMA decode |
| AFTER | `0x9fc05fd4` | `GuidedSectionExtraction.c(55): InputSection != ((void *) 0)` | AFTER step7 guided-section extract |
| AFTER | `0x9fc05ff0` | `GuidedSectionExtraction.c(56): OutputBufferSize != ((void *) 0)` | AFTER step7 guided-section extract |
| AFTER | `0x9fc0600c` | `GuidedSectionExtraction.c(57): ScratchBufferSize != ((void *) 0)` | AFTER step7 guided-section extract |
| AFTER | `0x9fc06028` | `GuidedSectionExtraction.c(58): SectionAttribute != ((void *) 0)` | AFTER step7 guided-section extract |
| AFTER | `0x9fc06164` | `GuidedSectionExtraction.c(139): OutputBuffer != ((void *) 0)` | AFTER step7 guided-section extract |
| AFTER | `0x9fc06180` | `GuidedSectionExtraction.c(140): InputSection != ((void *) 0)` | AFTER step7 guided-section extract |
| AFTER | `0x9fc06268` | `FwVol.c(517): SectionLength != 0` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc06314` | `FwVol.c(343): Section->Type == 0x01` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc06464` | `BaseUefiDecompressLib.c(687): Source != ((void *) 0)` | AFTER step7 decompress |
| AFTER | `0x9fc06484` | `Unaligned.c(144): Buffer != ((void *) 0)` | AFTER (FwVol/BasePeCoff unaligned reads post-heap) |
| AFTER | `0x9fc06578` | `BaseUefiDecompressLib.c(751): Source != ((void *) 0)` | AFTER step7 decompress |
| AFTER | `0x9fc06a74` | `FwVol.c(279): (((EFI_COMMON_SECTION_HEADER2 *) (UINTN) Section)->ExtendedSize) > 0x00FFFFFF` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc06ad4` | `FwVol.c(321): Section->Type == 0x01` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc06dbc` | `FwVol.c(222): ((BOOLEAN)(0==1))` | AFTER step7 DecompressFirstFv |
| AFTER | `0x9fc06e88` | `PrintLibInternal.c(633): (AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` | AFTER first masked-in ERROR/INFO print (WARN pre-heap prints masked out FD10) |
| AFTER | `0x9fc079c8` | `PrintLibInternal.c(599): (Format != ((void *) 0))` | AFTER first masked-in ERROR/INFO print (WARN pre-heap prints masked out FD10) |
| AFTER | `0x9fc07bc0` | `Unaligned.c(195): Buffer != ((void *) 0)` | AFTER (FwVol/BasePeCoff unaligned reads post-heap) |
| AFTER | `0x9fc07c40` | `Unaligned.c(222): Buffer != ((void *) 0)` | AFTER (FwVol/BasePeCoff unaligned reads post-heap) |
| AFTER | `0x9fc07cf0` | `UefiConfig.c(20): PlatformType != "NULL"` | AFTER step6 constructors |
| AFTER | `0x9fc07fc0` | `LShiftU64.c(33): Count < 64` | AFTER (first masked-in 64-bit print / arith post-heap) |
| AFTER | `0x9fc07ffc` | `LzmaDecompress.c(47): ((BOOLEAN)(0==1))` | AFTER step7 LZMA decode |
| AFTER | `0x9fc089e8` | `QuickSort.c(48): BufferToSort != ((void *) 0)` | AFTER step2 ValidateMemoryMap sort (MemoryPeim) |
| AFTER | `0x9fc08a00` | `QuickSort.c(50): BufferOneElement != ((void *) 0)` | AFTER step2 ValidateMemoryMap sort (MemoryPeim) |
| AFTER | `0x9fc09b04` | `SetMem16Wrapper.c(55): (((Length) & ((sizeof (Value)) - 1U)) == 0U)` | AFTER (first traced caller post-heap) |
| AFTER | `0x9fc09b44` | `SetMem16Wrapper.c(53): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | AFTER (first traced caller post-heap) |
| AFTER | `0x9fc09b60` | `SetMem16Wrapper.c(54): ((((UINTN) (Buffer)) & ((sizeof (Value)) - 1U)) == 0U)` | AFTER (first traced caller post-heap) |

BEFORE set (8 sites + 1 string-only):

- `DebugLib.c(110): Format != ((void *) 0)` — BEFORE DebugPrint internal check; dual-use AFTER (every DEBUG print). Reachability: Dead (BEFORE+AFTER): Format is a string literal at every DebugPrint call; never NULL.
- `ArmArchTimerLib.c(34): TimerFreq != 0` — BEFORE pre-heap timer init (SaveAndSetDebugTimerInterrupt path). Reachability: Dead FD10: CNTFRQ non-zero on silicon (GetPlatformTimerFreq).
- `ZeroMemWrapper.c(47): Buffer != ((void *) 0)` — BEFORE ClearFrameBuffer ZeroMem (Sec.c:33-35); dual-use AFTER. Reachability: Dead FD10: ClearFrameBuffer guards Address/Length!=0 (Sec.c:33) before ZeroMem; AFTER callers pass valid buffers.
- `ZeroMemWrapper.c(48): Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)` — BEFORE ClearFrameBuffer ZeroMem (Sec.c:33-35); dual-use AFTER. Reachability: Dead FD10: ClearFrameBuffer guards Address/Length!=0 (Sec.c:33) before ZeroMem; AFTER callers pass valid buffers.
- `String.c(655): Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength` — BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER. Reachability: Dead FD10: region-name/format strings are literals ('DXE Heap'/'DXE_Heap'), lengths << PCD maximum.
- `String.c(647): String != ((void *) 0)` — BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER. Reachability: Dead FD10: region-name/format strings are literals ('DXE Heap'/'DXE_Heap'), lengths << PCD maximum.
- `String.c(825): AsciiStrSize (FirstString)` — BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER. Reachability: Dead FD10: region-name/format strings are literals ('DXE Heap'/'DXE_Heap'), lengths << PCD maximum.
- `String.c(826): AsciiStrSize (SecondString)` — BEFORE LocateMemoryRegionByName AsciiStriCmp/AsciiStrSize (MemoryMapHelper.c:23); dual-use AFTER. Reachability: Dead FD10: region-name/format strings are literals ('DXE Heap'/'DXE_Heap'), lengths << PCD maximum.
- `Sec.c(177): ((UINTN)SecVectorTable & ((1 << 11)-1)) == 0` — BEFORE
  (`SecEntry`, pre-heap, SECMAIN S0). String-only: no DA reference in TE;
  dead/modelled (link-time alignment).

AFTER count: **67 sites** (Hob/ArmMmu/QuickSort step2,
AutoGen/UefiConfig step6, FwVol/Lzma/Guided/BaseUefiDecompress step7,
BasePeCoff/PrePiLib step8, PrintLibInternal/IoLib/wrappers/Unaligned/
LShiftU64 first traced post-heap).

## 3. FD10 reachability — AFTER set (1 line each)

| Site | FD10 reachability |
|---|---|
| `Hob.c(169): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `ArmMmuLibCore.c(728): ArmReadCurrentEL () < 0xC` | Dead FD10: SEC at EL<0xC (AARCH64_EL3 encoding); ArmReadCurrentEL passes. |
| `ArmMmuLibCore.c(566): ((CcaProtectionAttribute & (CcaProtectionAttribute - 1)) == 0)` | Dead FD10: CcaProtectionAttribute single-bit as built for FD10 regions. |
| `ArmMmuLibCore.c(97): 0` | Modelled-dead: ASSERT(0) invalid-attribute branch not taken on FD10 descriptors. |
| `ArmMmuLibCore.c(167): RootTableLevel >= 0 || ArmLpa2Enabled ()` | Dead FD10: RootTableLevel>=0 by construction; LPA2 alt path not taken. |
| `Hob.c(754): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `Hob.c(713): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `AutoGen.c(387): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: library constructors return SUCCESS (SECMain step6); ASSERT_RETURN_ERROR passes. |
| `FwVol.c(932): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: FV discovery valid — outer/inner FV headers pass FD10FV exact walk (SECMain §3); FfsGetVolumeInfo succeeds. |
| `FwVol.c(964): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: FV discovery valid — outer/inner FV headers pass FD10FV exact walk (SECMain §3); FfsGetVolumeInfo succeeds. |
| `Hob.c(609): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `Hob.c(654): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `PrePiLib.c(76): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: LoadPeCoff FV discovery/decompress/DxeCore load succeed on as-built DxeCore.efi 216112 B (FD10FV §2, SECPHIT §4c). |
| `PrePiLib.c(51): ((BOOLEAN)(0==1))` | Modelled-dead: PE32-not-found ASSERT(FALSE) branch not taken — DxeCore FFS present FD10FV §2. |
| `PrePiLib.c(82): Buffer != 0` | Dead FD10: image buffer non-NULL (heap headroom HOBPOOL joint margin 0x966088). |
| `ArmMmuLibCore.c(784): 0` | Modelled-dead: ASSERT(0) >48/52-bit branch not taken (FD10 PA width within 48-bit). |
| `PrePiLib.c(90): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: LoadPeCoff FV discovery/decompress/DxeCore load succeed on as-built DxeCore.efi 216112 B (FD10FV §2, SECPHIT §4c). |
| `PrePiLib.c(96): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: LoadPeCoff FV discovery/decompress/DxeCore load succeed on as-built DxeCore.efi 216112 B (FD10FV §2, SECPHIT §4c). |
| `PrePiLib.c(141): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: LoadPeCoff FV discovery/decompress/DxeCore load succeed on as-built DxeCore.efi 216112 B (FD10FV §2, SECPHIT §4c). |
| `PrePiLib.c(147): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | Dead FD10: LoadPeCoff FV discovery/decompress/DxeCore load succeed on as-built DxeCore.efi 216112 B (FD10FV §2, SECPHIT §4c). |
| `Hob.c(448): (((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)` | Dead FD10: module/base+length page-aligned as built (SECMain S6); HOB pool demand 0x1618 B (HOBPOOL). |
| `Hob.c(451): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `PrePiLib.c(187): ((BOOLEAN)(0==1))` | Dead FD10: DxeCore entry never returns (jump PrePiLib.c:157); ASSERT(FALSE) unreachable. |
| `BasePeCoff.c(1211): (UINTN)FixupData <= (UINTN)ImageContext->FixupData + ImageContext->FixupDataSize` | Dead FD10: DxeCore PE fixup range valid as built (relocation succeeds SECMain S10). |
| `Hob.c(574): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `Hob.c(273): HobStart != ((void *) 0)` | Dead FD10: HobStart is the PHIT list base (non-NULL by HobConstructor); HOBPOOL margin applies. |
| `Hob.c(503): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `Hob.c(835): (((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)` | Dead FD10: module/base+length page-aligned as built (SECMain S6); HOB pool demand 0x1618 B (HOBPOOL). |
| `Hob.c(838): Hob != ((void *) 0)` | Dead FD10: pool margin 0x12E79E8 list-only / 0x966088 joint (HOBPOOL §2); CreateHob guard Hob.c:123-127 never trips at 0x1618 B demand. |
| `SetMemWrapper.c(48): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | Dead FD10: internal buffer/length args valid, no UINTN wrap at FD10 sizes (max blob 9093128 B FD10FV). |
| `IoLibNoIo.c(547): (Address & 3) == 0` | Dead FD10: Mmio32 callers pass literal page-aligned addresses (Address & 3)==0. |
| `IoLibNoIo.c(581): (Address & 3) == 0` | Dead FD10: Mmio32 callers pass literal page-aligned addresses (Address & 3)==0. |
| `CopyMemWrapper.c(51): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)` | Dead FD10: internal buffer/length args valid, no UINTN wrap at FD10 sizes (max blob 9093128 B FD10FV). |
| `CopyMemWrapper.c(52): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)` | Dead FD10: internal buffer/length args valid, no UINTN wrap at FD10 sizes (max blob 9093128 B FD10FV). |
| `BasePeCoff.c(2021): ReadSize != ((void *) 0)` | Dead FD10: LoadPeCoff internal read handle/buffer non-NULL on FD10 DxeCore load path. |
| `BasePeCoff.c(2022): FileHandle != ((void *) 0)` | Dead FD10: LoadPeCoff internal read handle/buffer non-NULL on FD10 DxeCore load path. |
| `BasePeCoff.c(2023): Buffer != ((void *) 0)` | Dead FD10: LoadPeCoff internal read handle/buffer non-NULL on FD10 DxeCore load path. |
| `ArmMmuLibCore.c(305): ((RegionStart | RegionEnd) & 0xFFF) == 0` | Dead FD10: region start/end page-aligned 89/89 descriptors (CAP128/HOBPOOL). |
| `ArmMmuLibCore.c(345): Level < 3` | Dead FD10: MMU table level <3 for FD10 PA configuration. |
| `ArmMmuLibCore.c(226): Level <= 3` | Dead FD10: MMU table level <=3 for FD10 PA configuration. |
| `LzmaDecompress.c(146): SourceSize >= (5 + 8)` | Dead FD10: decompress buffer/source valid — LZMA blob 1107375 B >= (5+8) (FD10FV §2); dst+scratch fit SECPHIT §4c. |
| `GuidedSectionExtraction.c(55): InputSection != ((void *) 0)` | Dead FD10: internal section/buffer params non-NULL on FD10 FwVol decompress path. |
| `GuidedSectionExtraction.c(56): OutputBufferSize != ((void *) 0)` | Dead FD10: internal section/buffer params non-NULL on FD10 FwVol decompress path. |
| `GuidedSectionExtraction.c(57): ScratchBufferSize != ((void *) 0)` | Dead FD10: internal section/buffer params non-NULL on FD10 FwVol decompress path. |
| `GuidedSectionExtraction.c(58): SectionAttribute != ((void *) 0)` | Dead FD10: internal section/buffer params non-NULL on FD10 FwVol decompress path. |
| `GuidedSectionExtraction.c(139): OutputBuffer != ((void *) 0)` | Dead FD10: internal section/buffer params non-NULL on FD10 FwVol decompress path. |
| `GuidedSectionExtraction.c(140): InputSection != ((void *) 0)` | Dead FD10: internal section/buffer params non-NULL on FD10 FwVol decompress path. |
| `FwVol.c(517): SectionLength != 0` | Dead FD10: section lengths non-zero in FD10 FV (FD10FV §2). |
| `FwVol.c(343): Section->Type == 0x01` | Modelled-dead: section-type mismatch branch not taken — FV_IMAGE/guided (EE4E5898) types as built FD10FV. |
| `BaseUefiDecompressLib.c(687): Source != ((void *) 0)` | Dead FD10: decompress source valid on FD10 LZMA path (buffer fits SECPHIT §4c). |
| `Unaligned.c(144): Buffer != ((void *) 0)` | Dead FD10: unaligned-read buffers valid on FwVol/BasePeCoff post-heap paths. |
| `BaseUefiDecompressLib.c(751): Source != ((void *) 0)` | Dead FD10: decompress source valid on FD10 LZMA path (buffer fits SECPHIT §4c). |
| `FwVol.c(279): (((EFI_COMMON_SECTION_HEADER2 *) (UINTN) Section)->ExtendedSize) > 0x00FFFFFF` | Dead FD10: section sizes <0x1000000 as built (FD10FV §2). |
| `FwVol.c(321): Section->Type == 0x01` | Modelled-dead: section-type mismatch branch not taken — FV_IMAGE/guided (EE4E5898) types as built FD10FV. |
| `FwVol.c(222): ((BOOLEAN)(0==1))` | Dead FD10: FFS header checksums valid as built (GenFv; FD10FV exact size walk, SECMain §3). |
| `PrintLibInternal.c(633): (AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` | Dead FD10: Format/buffer args are literals/internal buffers on masked-in prints; length PCD-bounded. |
| `PrintLibInternal.c(599): (Format != ((void *) 0))` | Dead FD10: Format/buffer args are literals/internal buffers on masked-in prints; length PCD-bounded. |
| `Unaligned.c(195): Buffer != ((void *) 0)` | Dead FD10: unaligned-read buffers valid on FwVol/BasePeCoff post-heap paths. |
| `Unaligned.c(222): Buffer != ((void *) 0)` | Dead FD10: unaligned-read buffers valid on FwVol/BasePeCoff post-heap paths. |
| `UefiConfig.c(20): PlatformType != "NULL"` | Dead FD10: PlatformType PCD string != "NULL" as built. |
| `LShiftU64.c(33): Count < 64` | Dead FD10: shift counts compile-time <64 at call sites. |
| `LzmaDecompress.c(47): ((BOOLEAN)(0==1))` | Modelled-dead: ASSERT(FALSE) default case unreachable on valid FORMAT_ALONE blob FD10FV. |
| `QuickSort.c(48): BufferToSort != ((void *) 0)` | Dead FD10: ValidateMemoryMap sort buffers valid, count 89 < 128 cap (CAP128 §1-3). |
| `QuickSort.c(50): BufferOneElement != ((void *) 0)` | Dead FD10: ValidateMemoryMap sort buffers valid, count 89 < 128 cap (CAP128 §1-3). |
| `SetMem16Wrapper.c(55): (((Length) & ((sizeof (Value)) - 1U)) == 0U)` | Dead FD10: internal buffer/length args valid, no UINTN wrap at FD10 sizes (max blob 9093128 B FD10FV). |
| `SetMem16Wrapper.c(53): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | Dead FD10: internal buffer/length args valid, no UINTN wrap at FD10 sizes (max blob 9093128 B FD10FV). |
| `SetMem16Wrapper.c(54): ((((UINTN) (Buffer)) & ((sizeof (Value)) - 1U)) == 0U)` | Dead FD10: internal buffer/length args valid, no UINTN wrap at FD10 sizes (max blob 9093128 B FD10FV). |

Cap row (source-only, no binary site): `MemoryInitPei.c(50)` cap ASSERT
— dead FD10: 89 < 128 (CAP128 §1-3) and constant-folded out of the TE
(§Verdict); sentinel-safe ceiling 127 (CAP128 §1). Hob pool rows dead
per HOBPOOL §2/§4 (margin `0x12E79E8`/`0x966088`). FV discovery rows
(FwVol signature/checksum/section) dead per FD10FV exact walk +
SECMain §3. Decompress-buffer rows (Lzma/Guided/BaseUefiDecompress)
dead: blob/dst/scratch fit (FD10FV §2, SECPHIT §4c via SECMain §3).
DxeCore-load rows (PrePiLib/BasePeCoff) dead/modelled: DxeCore FFS
present, PE valid as built (FD10FV §2).

## 4. Photo-match rows — AFTER reachable-or-modelled set

Exact screen line = `ASSERT [Sec] file(line): expr` (binary verbatim).
Predecessor = last SEC DEBUG line before the site on the modelled
path. All AFTER sites are modelled (path executes or branch modelled);
none fires on FD10 inputs (§3). **Top candidate: Hob.c(169)** — first
post-heap assert executed (MemoryPeim step2, first resource HOB),
silent predecessor.

| Screen line | Predecessor |
|---|---|
| `ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(728): ArmReadCurrentEL () < 0xC` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(566): ((CcaProtectionAttribute & (CcaProtectionAttribute - 1)) == 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(97): 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(167): RootTableLevel >= 0 || ArmLpa2Enabled ()` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(754): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(713): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] AutoGen.c(387): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(932): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(964): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(609): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(654): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(76): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(51): ((BOOLEAN)(0==1))` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(82): Buffer != 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(784): 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(90): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(96): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(141): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(147): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(448): (((MemoryAllocationModule) & ((0x00001000) - 1U)) == 0U) && (((ModuleLength) & ((0x00001000) - 1U)) == 0U)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(451): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrePiLib.c(187): ((BOOLEAN)(0==1))` | `DxeCore returned` ERROR (PrePiLib.c:186) immediately before |
| `ASSERT [Sec] BasePeCoff.c(1211): (UINTN)FixupData <= (UINTN)ImageContext->FixupData + ImageContext->FixupDataSize` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(574): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(273): HobStart != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(503): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(835): (((BaseAddress) & ((0x00001000) - 1U)) == 0U) && (((Length) & ((0x00001000) - 1U)) == 0U)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Hob.c(838): Hob != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] SetMemWrapper.c(48): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] IoLibNoIo.c(547): (Address & 3) == 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] IoLibNoIo.c(581): (Address & 3) == 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] CopyMemWrapper.c(51): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] CopyMemWrapper.c(52): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] BasePeCoff.c(2021): ReadSize != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] BasePeCoff.c(2022): FileHandle != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] BasePeCoff.c(2023): Buffer != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(305): ((RegionStart | RegionEnd) & 0xFFF) == 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(345): Level < 3` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] ArmMmuLibCore.c(226): Level <= 3` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] LzmaDecompress.c(146): SourceSize >= (5 + 8)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] GuidedSectionExtraction.c(55): InputSection != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] GuidedSectionExtraction.c(56): OutputBufferSize != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] GuidedSectionExtraction.c(57): ScratchBufferSize != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] GuidedSectionExtraction.c(58): SectionAttribute != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] GuidedSectionExtraction.c(139): OutputBuffer != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] GuidedSectionExtraction.c(140): InputSection != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(517): SectionLength != 0` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(343): Section->Type == 0x01` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] BaseUefiDecompressLib.c(687): Source != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Unaligned.c(144): Buffer != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] BaseUefiDecompressLib.c(751): Source != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(279): (((EFI_COMMON_SECTION_HEADER2 *) (UINTN) Section)->ExtendedSize) > 0x00FFFFFF` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(321): Section->Type == 0x01` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] FwVol.c(222): ((BOOLEAN)(0==1))` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrintLibInternal.c(633): (AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] PrintLibInternal.c(599): (Format != ((void *) 0))` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Unaligned.c(195): Buffer != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] Unaligned.c(222): Buffer != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] UefiConfig.c(20): PlatformType != "NULL"` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] LShiftU64.c(33): Count < 64` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] LzmaDecompress.c(47): ((BOOLEAN)(0==1))` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] QuickSort.c(48): BufferToSort != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] QuickSort.c(50): BufferOneElement != ((void *) 0)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] SetMem16Wrapper.c(55): (((Length) & ((sizeof (Value)) - 1U)) == 0U)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] SetMem16Wrapper.c(53): (Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |
| `ASSERT [Sec] SetMem16Wrapper.c(54): ((((UINTN) (Buffer)) & ((sizeof (Value)) - 1U)) == 0U)` | silent — no SEC DEBUG line since (silent) heap locate; happy path prints nothing in this window (SECMain §2) |

Discriminator (SECMain §4): a `[Sec]` Hob/FwVol/PrePiLib assert above
names its branch; `Loading DxeCore at 0x… EntryPoint=0x…` last ⇒ hang
is DxeCore-side; no assert text ⇒ silent success window, not SEC.

## 5. Excluded / string-only (not DA sites)

| Item | Why excluded | Screen form if ever printed |
|---|---|---|
| `((UINTN)SecVectorTable & ((1 << 11)-1)) == 0` (`Sec.c:177`) | String x1, zero DA refs (disasm5 search); BEFORE modelled | `ASSERT [Sec] Sec.c(177): ((UINTN)SecVectorTable & ((1 << 11)-1)) == 0` |
| `(DestMax > SourceLen)`, `(DestMax != 0)`, `(DestMax <= (_gPcd_…))` | `SAFE_STRING_CONSTRAINT_CHECK` prints via DebugPrint (0x9fc03f54), not DebugAssert; returns error, no deadloop | `<full SafeString.c path>(1815/1821/1827) AsciiStrCpyS: SAFE_STRING_CONSTRAINT_CHECK(<expr>) failed.  Return %r` |
| `MemoryInitPei.c(50)` cap expr | Absent from TE (constant-folded, §Verdict); source-only per CAP128 | (source form in CAP128 §1; cannot appear verbatim FD10) |
| 5 garbage `.text` runs + 3 `<null *>` | cmp-token false positives in raw bytes | — |
| `DebugLib.c(110)` site | **Included** in 75 (in census above): DebugPrint-internal `Format != ((void *) 0)` check | `ASSERT [Sec] DebugLib.c(110): Format != ((void *) 0)` |

## 6. Harness / seed / logs

- `scripts/test-secassert.py` — stdlib only. Live-reads FD10, extracts
  SEC TE via outer-FV first-FFS walk, asserts sha/size, TE identity,
  `[Sec]`×1/`[Pei]`×0, fmt×1, 585 strings, 58/56 assert-like embedded
  set, cap/VsVector/DestMax presence-absence rows, and all 75 embedded
  (file,line,expr) literals present in TE (pairing provenance: capstone
  disasm logs §1). PASS live + post-cleanup.
- Seed `--seed`: copies FD to `tmp/phase-secassert/seed.fd`, flips
  `Hob !=` `!`→`?` byte in tmp copy → sha/expr asserts FAIL rc1
  (seed copy removed by harness).
- Logs: `logs/phase-secassert-probe.log`, `-disasm*.log` (capstone
  pairing evidence), `-harness.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-secassert/`; deleted before finish, verified
absent, harness re-run PASS post-cleanup. No device ops, no Mu edits,
no git. Deliverables only this audit, `scripts/test-secassert.py`,
and `logs/phase-secassert-*.log`.

