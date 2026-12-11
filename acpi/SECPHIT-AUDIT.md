# FD10 SEC PHIT/HOB trace — SEC side only (SECPHIT lane)

## Verdict

**NEGATIVE — no SEC-side defect.** SEC sets PHIT
`EfiFreeMemoryBottom..EfiFreeMemoryTop` to exactly the segment named
`DXE Heap`/`DXE_Heap`, minus the HOB list built at its low end and the
top-down allocations (decompressed FVMAIN, DxeCore image, MMU tables)
before DxeCore entry.

- Pristine: GCD fallback length ≈ `0x3C0C000`.
- FD10: GCD fallback length ≈ `0x9F5000` (before MMU-table pages).
- `MinimalMemorySizeNeeded` ≈ `0x1E0000` (conservative, §5).

FD10 still passes by ≈ `0x815000` of headroom for MMU tables and other
symbolic top allocations. The FD10 segment is smaller (tail rename),
but on SEC numbers alone it does not fall below any plausible Minimal
while pristine passes. The GCD assert cause must be discharged by the
GCD lane (actual `Length/Minimal` device values, PhitResourceHob
selection, or a larger-than-modelled top allocation) — not by a Sec.c
change. No project patch touches `Sec.c`, `MemoryInitPei.c` or
`PrePiHobLib/Hob.c` (§6).

Fix delivered: `patches/secphit-note.patch` — comment-only, applies
rc=0 (`logs/phase-secphit-patch.log`, stripped == original).

## Scope / sources

Host-only, no device ops, no git ops. Mu tree read-only; copies in
`tmp/phase-secphit/` (deleted at end, verified empty). Sources:

- SEC: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
  (also `Sec.inf:11-13` BASE_NAME=`Sec`, `MODULE_TYPE = SEC`).
- MemoryInitPei consumer:
  `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`.
- PHIT constructor (Basecore feed
  `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`):
  `EmbeddedPkg/Library/PrePiHobLib/Hob.c` (`HobConstructor`),
  `MdePkg/Include/Pi/PiHob.h` (struct sizes).
- PlatformPei (linked into SEC, `Sec.inf:44`):
  `Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c`.
- PrePi allocations: `EmbeddedPkg/Library/PrePiMemoryAllocationLib/MemoryAllocationLib.c`,
  `EmbeddedPkg/Library/PrePiLib/{PrePiLib,FwVol}.c`.
- GCD consumer (for formulas only):
  `MdeModulePkg/Core/Dxe/Gcd/Gcd.c`, `.../Mem/MemoryBin.c`.
- Descriptors: pristine live Mu
  `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
  (71, hakios) vs FD10 snapshot
  `tmp/phase-fd10/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
  (89, heap-fix rename at `:109`).

## 1. SEC: DXE Heap lookup -> PHIT

`Sec.c:53-89` (`InitializeMemory`), call site `:117-121`:

```c
LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);   // Sec.c:62
LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);   // Sec.c:63
UINTN UefiMemoryBase = UefiMemoryRegion.Address;            // :66
UINTN UefiMemorySize = UefiMemoryRegion.Length;             // :67
if (UefiMemoryBase == 0 && UefiMemorySize == 0) {           // :70
  DEBUG ((EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n")); // :71
  return EFI_NOT_FOUND; }                                   // :72
HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize,
  (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize)); // :76
PrePeiSetHobList (HobList);                                 // :77
Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);       // :80
BuildStackHob (FixedPcdGet64 (PcdCPUCoresStackBase),
               FixedPcdGet32 (PcdCPUCorePrimaryStackSize)); // :86
```

Then `SecMain`: `BuildCpuHob` (`:124`), `PlatformPeim()` (`:130`),
`BuildGuidDataHob(&gSiliciumEntryArgHobGuid,…)` (`:142`),
`DecompressFirstFv()` (`:145`), `LoadDxeCoreFromFv(NULL, 0)` (`:152`).

PHIT fills are **not** in Sec.c. `HobConstructor`
(`PrePiHobLib/Hob.c:66-98`), called with
`(Begin, Length, FreeBottom=Begin, FreeTop=Begin+Length)`:

```c
Hob->EfiMemoryTop        = (UINTN)EfiMemoryBegin + EfiMemoryLength;   // Hob.c:91
Hob->EfiMemoryBottom     = (UINTN)EfiMemoryBegin;                     // :92
Hob->EfiFreeMemoryTop    = (UINTN)EfiFreeMemoryTop;                   // :93
Hob->EfiFreeMemoryBottom = (EFI_PHYSICAL_ADDRESS)(UINTN)(HobEnd+1);   // :94
Hob->EfiEndOfHobList     = (EFI_PHYSICAL_ADDRESS)(UINTN)HobEnd;       // :95
```

(`EFI_HOB_HANDOFF_INFO_TABLE`, `PiHob.h:60-97`: Header 8 + Version 4 +
BootMode 4 + 5×8 = 48 B; `HobEnd = Hob+1` at `:78`, so initial
`EfiFreeMemoryBottom = base+56`.)

`CreateHob` (`Hob.c:100-143`) grows the list from
`EfiEndOfHobList`: each hob advances `EfiFreeMemoryBottom` by its
8-aligned length (`:140`), and refuses when
`EfiFreeMemoryTop - EfiFreeMemoryBottom < HobLength` (`:122-126`).

## 2. MemoryPeim: descriptor -> resource / allocation HOBs

`MemoryInitPei.c:86-100` (`AddHob`), called for every descriptor after
`ValidateMemoryMap` sorts by base (`:53`, `:120-128`):

```c
if (HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting) {
  BuildResourceDescriptorHob (MemoryRegion.ResourceType,     // -> ResourceType
    MemoryRegion.ResourceAttribute,                          // -> ResourceAttribute
    MemoryRegion.Address, MemoryRegion.Length); }            // -> PhysicalStart/Length (:93)
if (MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY
    || MemoryRegion.MemoryType == EfiRuntimeServicesData) {
  BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length,
                            MemoryRegion.MemoryType); }      // :97-99
```

`BuildResourceDescriptorHob` (`Hob.c:159-178`) copies the four fields
verbatim (`:174-177`). `SYS_MEM` = `EFI_RESOURCE_SYSTEM_MEMORY`
(`MemoryMapLib.h:62`); `SYS_MEM_CAP` =
`SYSTEM_MEMORY_RESOURCE_ATTR_CAPABILITIES` (`MemoryMapLib.h:71`, def
`:17-25`) includes `EFI_RESOURCE_ATTRIBUTE_TESTED` (`:19`). So a
`SYS_MEM`+`SYS_MEM_CAP` descriptor passes GCD's tested filter:
`(ResourceAttribute & MEMORY_ATTRIBUTE_MASK) == TESTED_MEMORY_ATTRIBUTES`
(`Gcd.c:19-34`, `:2342`) — the mask keeps only
Present|Initialized|Tested|…Protected bits; SYS_MEM_CAP's
`…_PROTECTABLE` capability bits are outside the mask.

HOB sizes (`PiHob.h`): ResourceDescriptor 48 B (Hdr 8 + Owner GUID 16 +
Type 4 + Attr 4 + Start 8 + Len 8, `:305-334`); MemoryAllocation 48 B
(Hdr 8 + GUID 16 + Base 8 + Len 8 + Type 4 + Res 4, `:104-158`).

## 3. PHIT table: pristine vs FD10

| Field | Pristine hakios (71 desc) | FD10 (89 desc) |
|---|---|---|
| Named segment | `DXE Heap 0x97700000+0x4500000` AddMem/SYS_MEM/SYS_MEM_CAP/Conv (`MemoryMapLib.c:48`) | `DXE Heap 0x9A917000+0x12E9000` AddMem/SYS_MEM/SYS_MEM_CAP/Conv (`…:109`, renamed tail) |
| `EfiMemoryBottom` | `0x97700000` | `0x9A917000` |
| `EfiMemoryTop` (= FreeTop init) | `0x9BC00000` | `0x9BC00000` |
| Resource HOBs (AddMem/AddDev/HobOnly) | 69 × 48 B | 87 × 48 B |
| Allocation HOBs (SYS_MEM or RtData) | 14 × 48 B | 19 × 48 B |
| Other fixed SEC HOBs (§4) | 504 B (`0x1F8`) | 504 B (same) |
| HOB list consumed (56 + above) | `0x11C0` | `0x1610` |
| `EfiFreeMemoryBottom` at DxeCore | ≈`0x977011C0` | ≈`0x9A918610` |
| `EfiFreeMemoryTop` at DxeCore (modelled, §4) | ≈`0x9B30E000` | ≈`0x9B30E000` |
| GCD fallback Length (`Gcd.c:2400-2401`) | `0x3C0C000` | `0x9F5000` |

Delta from our descriptor patches: +18 resource HOBs (+864 B) and
+5 allocation HOBs (+240 B) = +1,104 B of HOB list, plus the segment
shrink `0x4500000 -> 0x12E9000`. The shrink is a descriptor choice
(FD9 splits + heap-fix rename); SEC code consumes whatever segment
the exact-name lookup returns.

## 4. Allocation-HOB inventory

### (a) Per-descriptor (MemoryPeim, §2)

Each SYS_MEM/RtData descriptor gets one MemoryAllocationHOB type =
its `MemoryType`. **Intersecting the PHIT segment: exactly one in
both cases — `DXE Heap` itself, Conv, covering the whole segment**
(FD10 PIL carves are `MEM_RES`/`Reserv`, so no allocation HOB; they
only get resource HOBs). Pristine alloc types: Conv×3 (incl. DXE
Heap), BsData×8, Reserv×1 (`ABOOT FV` is SYS_MEM/Reserv), RtData×3
(`DBI Dump`, `Log Buffer`, `Info Blk`). FD10: Conv×8, BsData×8,
Reserv×1, RtData×3 (same tail entries; extra Conv = split DRAM
Above segments).

Note these descriptor allocation HOBs describe *where descriptor
memory is*, including the whole DXE Heap segment. GCD's first
candidate (`EfiMemoryTop..ResourceTop`, `Gcd.c:2386-2392`) therefore
starts at length 0 (segment top == resource top) in both cases, and
the fallback at `:2400-2401` deliberately uses PHIT free range
without intersecting allocation HOBs ("required to have no memory
allocation inside it", `:2402`).

### (b) Fixed SEC-phase HOBs (in HOB list, low end, counted in 504 B)

| HOB | Call | Size |
|---|---|---|
| Stack (alloc, BsData) | `BuildStackHob(0x9FF90000, 0x40000)` Sec.c:86; PCDs `a71.dsc:73-74`; impl `Hob.c:741-768` (48 B) — matches `UEFI Stack` descriptor, **outside** PHIT segment | 48 |
| MemTypeInfo (guid) | `BuildMemoryTypeInformationHob()` MemoryInitPei.c:153-155 (PCD TRUE, `SiliciumPkg.dsc.inc:121`); `Hob.c:891-912` | 72 |
| CPU | `BuildCpuHob` Sec.c:124; `Hob.c:703-725` | 16 |
| FV (PlatformPei) | `BuildFvHob(PcdFvBaseAddress,PcdFvSize)` PlatformPei.c:133 | 24 |
| Guid: InfoBlk, Shim, Prodmode, EntryArg | PlatformPei.c:93,97,100; Sec.c:142 | 32×4 |
| FV / FV2 / FV3 (extracted FVMAIN) | FwVol.c:961,970,977 (`DecompressFirstFv` Sec.c:145) | 24+56+64 |
| Module (DxeCore image) | `BuildModuleHob` PrePiLib.c:149, BsCode | 72 |

Conditional Guid HOBs (Scheduler/DTB, PlatformPei.c:105,120) excluded
as symbolic — they only grow the low end by ≤64 B.

### (c) Top-down allocations (PrePiMemoryAllocationLib, high end)

`InternalAllocatePages` (`MemoryAllocationLib.c:20-84`) allocates
down from `EfiFreeMemoryTop` (`:72`) and builds a matching
MemoryAllocationHOB (`:77-81`); `AllocatePool` instead carves
MEMORY_POOL HOBs from the low end via `CreateHob` (`:332-354`) —
**the PEI pool/heap sits inside the DXE Heap segment at both ends**:
HOB list + pool at `EfiFreeMemoryBottom`↑, page allocations at
`EfiFreeMemoryTop`↓. (The `SEC Heap`/`UEFI FD`/`MMU PageTables`
descriptors at `0x9FFxxxxx` are fixed-region descriptions, not where
the HOB pool lives.)

Consumers before DxeCore entry, all inside the named segment:

| Consumer | Size | Evidence |
|---|---|---|
| MMU translation tables | `M_mmu` pages, symbolic | `ArmConfigureMmu` MemoryInitPei.c:146; `AllocatePages(1)` per table (`ArmMmuLibCore.c:362,834`); PrePi `FreePages` is a no-op (MemoryAllocationLib.c:275-282) |
| LZMA scratch | `0x10000` | FwVol.c:446; `SCRATCH_BUFFER_REQUEST_SIZE SIZE_64KB` (LzmaDecompress.c:14) |
| Decompressed FVMAIN dst | `0x8AC000+0x1000` | FwVol.c:454 (+1 page); FD10 build `FVMAIN.Fv` = 9,093,120 B. No second copy: FvAlignment=8 (`a71.fdf:65`), dst page-aligned, condition FwVol.c:945 false |
| DxeCore image | `0x35000` | `AllocateCodePages` PrePiLib.c:35,63-94; FD10 `DxeCore.efi` 216,064 B. No stack alloc: `LoadDxeCoreFromFv(NULL,0)` Sec.c:152 → StackSize==0 branch PrePiLib.c:154 |

Modelled top consumption (excl. `M_mmu`): `0x8F2000`. FD10 headroom
for `M_mmu` beyond Minimal (§5): `0x815000` = 2,069 pages — far above
any plausible table count for this map (block mappings for the large
DRAM windows; a few hundred pages at most).

## 5. MinimalMemorySizeNeeded (symbolic)

`Gcd.c:2319`: `Minimal = MINIMUM_INITIAL_MEMORY_SIZE (0x10000, Gcd.c:17)
+ CalculateTotalMemoryBinSizeNeeded` (`MemoryBin.c:61-110`: sum of
`NumberOfPages×0x1000` over the MemoryTypeInformation HOB).
`BuildMemoryTypeInformationHob` (`Hob.c:895-911`) emits only:
ACPIReclaim 0, ACPINVS 0, Reserved 0, RtData `PcdMemoryTypeEfiRuntimeServicesData`
=300 (`SiliciumPkg.dsc.inc:48`), RtCode =150 (`:49`), terminator.
Aligned to runtime granularity `0x10000` (`MemoryBin.c:81-90`):
bins = `0x130000 + 0xA0000 = 0x1D0000`; **Minimal = `0x1E0000`**
(un-aligned variant `0x1D2000` — conservative bound used).

Margins: pristine `0x3C0C000 − 0x1E0000 = 0x3A2C000`;
FD10 `0x9F5000 − 0x1E0000 = 0x815000` (before `M_mmu`).

## 6. Did our patches introduce a SEC defect?

No. Patch target audit (`patches/a71pkg-*.patch` +
`patches/memmap-heap-fix.patch`, `+++ b/` headers):

```
Platforms/Samsung/a71Pkg/Include/APRIORI.inc
Platforms/Samsung/a71Pkg/Include/DXE.inc
Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c
Platforms/Samsung/a71Pkg/a71.dsc
Platforms/Samsung/a71Pkg/a71.fdf
Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf
Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc
```

No `Sec.c`, no `MemoryInitPei.c`, no `PrePiHobLib/Hob.c`. (`Sec.c` is
named only inside a *comment* in `memmap-heap-fix.patch`.) Our
descriptor patches changed *which* segment SEC is given — a
descriptor-lane consequence, already fixed for FD10 by the rename —
not SEC behaviour.

## 7. Harness

`scripts/test-secphit.py` (stdlib, writes nothing): parses live
Sec.c/Hob.c/MemoryInitPei.c (constants fallback labelled), asserts
lookup names/order, `HobConstructor` argument shape, all five PHIT
assignments, AddHob field mapping, embedded pristine/FD10 descriptor
arithmetic (counts, consumed, GCD lengths, margins), and patch-target
absence. Logs: `logs/phase-secphit-test.log` (PASS),
`logs/phase-secphit-seed.log` (seed: `Hob->EfiFreeMemoryTop` flipped
in a tmp Hob.c copy → FAIL exit 1, as required),
`logs/phase-secphit-patch.log` (comment-only patch applies rc=0).
