# CPUDXE-AUDIT — ArmCpuDxe memory-attributes lane (FD11 AP6, FD10 inputs)

Host-only static + binary-string audit. No device ops, no build, no git.
Basecore snapshot `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`ArmPkg/Drivers/CpuDxe/`, `UefiCpuPkg/Library/ArmMmuLib/`,
`MdeModulePkg/Core/Dxe/Misc/`). FD11 binary `out/SILICIUM_UEFI-windows11.fd`
(3,145,728 B; sha256 `b6444567…132a82` current build, `5989059b…50da1` the
DXEPOST build — FD was rebuilt mid-lane 2026-12-11 22:15 EET; ArmCpuDxe PE32
strings verified identical across both, §3). FD10 descriptor table from
HOBZERO/BINSIZE/MEMPROT lanes (89 entries, all base/size 4K-aligned).

Lane split: MEMPROT2 owns `FillInMemoryMap` gap-loop internals and the
populated-map entry count. This lane owns the ArmCpuDxe side: entry sources,
attribute translation tables, SyncCacheConfig runs, install-point ordering,
and this module's own DEBUG/assert strings. `FillInMemoryMap` is cited, not
re-derived.

## Verdict

- **Entries 1:1 with GCD? No — split (and merged) both ways.** The populated
  map starts from the EFI map (`CoreGetMemoryMap`, STEP 1/9), gap-fills from
  GCD (STEP 3/10), splits by loaded images (STEP 12 `SplitTable`), then the
  caller merges contiguous same-attribute entries
  (`MergeMemoryMapByAttribute`, `MemoryProtectionSupport.c:1711`). A GCD
  segment wholly inside an EFI entry produces no new entry; a gap spanning
  several GCD segments produces one entry per overlapped segment
  (`MemoryProtectionSupport.c:657-673,692-707,728-743` — MEMPROT2 territory).
- **Unaligned (non-4K) boundary introduced by ArmCpuDxe on FD10 inputs? No.**
  Every boundary-generating site in this module's path is aligned: FD10
  descriptors (all bases/sizes 4K, HOBZERO §1), GCD baseline segments
  (136 segments, §2), TT runs (47, §2), `SetGcdMemorySpaceAttributes`
  overlap endpoints (max/min of aligned pairs, `CpuMmuCommon.c:139-149`),
  `RemapUnusedMemoryNx` (EFI pages `<<12`), and the ArmMmuLib
  `UpdateRegionMapping` guard rejects unaligned input with
  `DEBUG_ERROR` + `EFI_INVALID_PARAMETER` — never an assert
  (`ArmMmuLibCore.c:517-526`). There is no `PcdMmuDescriptors` in the
  Silicium tree (grep: 0 hits); the MMU table is `MemoryMapLib.c`'s
  `gMemoryDescriptor[]` copied by `MemoryPeim` (`MemoryInitPei.c:136-146`).
- **DEBUG lines:** FD11 ArmCpuDxe PE32 contains **10 non-assert Length
  strings** (14 Length strings total; the other 4 are linked-in BaseLib
  boilerplate asserts). **None fires in a normal FD10 boot** (§3 table).
  Print level is `0x80000040` (ERROR+INFO only, DEBUGCAP §1), so the
  WARN/PAGE/GCD/VERBOSE lines are invisible even if triggered, and the
  ERROR/INFO lines' triggers do not occur on aligned FD10 inputs.
- **`:529` assert cannot originate in ArmCpuDxe:** the module contains
  neither `(*Length & 0xFFF) == 0` nor `MemoryProtectionSupport.c`
  (harness-asserted). Its only alignment assert is ArmMmuLibCore `:305`,
  unreachable-unaligned behind the `:517` guard (§4).

## 1. `GetMemoryMapWithPopulatedAccessAttributes` — impl trace, attribute tables

`MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c:1233-1648`. Entry
sources (both, in order):

| Step | Source | Code |
|---|---|---|
| 1 | EFI memory map (sizes the work) | `CoreGetMemoryMap` `:1263-1291` |
| 2 | GCD memory space map (gap-fill source + address-space width) | `CoreGetMemorySpaceMap (&NumMemorySpaceMapDescriptors, &MemorySpaceMap)` `:1307` |
| 3 | size-only gap fill | `FillInMemoryMap(..., TRUE)` `:1320-1330` |
| 9 | EFI map re-fetched after allocations freeze | `CoreGetMemoryMap` `:1457-1463` |
| 10 | real gap fill | `FillInMemoryMap(..., FALSE)` `:1473-1483` |
| 11 | strip non-access attributes | `FilterMemoryMapAttributes` `:1494` → `Attribute &= EFI_MEMORY_ACCESS_MASK` (`:971`) |
| 12 | split by loaded images | `SplitTable` `:1513-1519` (code sections → RO, data → XP, `:1508-1510`) |
| 17 | clear attrs on non-protected images | `RemoveAttributesOfNonProtectedImageRanges` `:1580-1591` |
| 18 | policy attrs for the rest | `SetAccessAttributesInMemoryMap` `:1599` → `GetPermissionAttributeForMemoryType(Type)` (`:1060`) |

Caller `InitializePageAttributesForMemoryProtectionPolicy` (`:1682-1785`)
then merges by attribute (`:1711`) and applies **only** entries with
`Attribute != 0` and page-aligned `PhysicalStart` (`:1758`), each clipped
to GCD-descriptor bounds by `SetUefiImageMemoryAttributes`
(`MemoryProtection.c:287-291`: `CurrentLength = min(ImageEnd, DescEnd) -
CurrentAddress`).

### Attribute assignment per memory type

DxeCore side (populated map): cache types never survive STEP 11.
`EFI_MEMORY_ACCESS_MASK = EFI_MEMORY_RP|EFI_MEMORY_XP|EFI_MEMORY_RO`
(`UefiSpec.h:141` = `0x2000|0x4000|0x20000`). What remains, per entry:

| Entry origin | Type | Attribute output |
|---|---|---|
| EFI-map entry | its `EfiMemoryType` | access bits kept from GCD priming, then STEP12 image RO/XP if inside a loaded image (cleared if non-protected, STEP17), else STEP18 policy |
| Gap entry | `GcdTypeToEfiType`: MMIO→`EfiMemoryMappedIO`, Persistent→`EfiPersistentMemory`, Reserved→`EfiReservedMemoryType`, default→`EfiConventionalMemory` (`:482-491`) | `0` at birth (`POPULATE_MEMORY_DESCRIPTOR_ENTRY`, `MemoryProtectionSupport.h:49`), then STEP18 policy |
| STEP18 policy (all types) | any | `EFI_MEMORY_XP` iff enhanced protection active **and** policy bit for that type set, else `0` (`MemoryProtection.c:771-777`). FD10: settings HOB absent ⇒ `gDxeMps` zeroed (`DxeMemoryProtectionHobLib.c:298`, MEMPROT §2) ⇒ **0 for every type** |

ArmCpuDxe side (page-table ↔ GCD translation, the masks this lane owns):

`PageAttributeToGcdAttribute` (`AArch64/Mmu.c:71-113`, used by `SyncCacheConfig`):

| TT_ATTR_INDX | GCD mask |
|---|---|
| `DEVICE_MEMORY` | `EFI_MEMORY_UC` (0x1) |
| `MEMORY_NON_CACHEABLE` | `EFI_MEMORY_WC` (0x2) |
| `MEMORY_WRITE_THROUGH` | `EFI_MEMORY_WT` (0x4) |
| `MEMORY_WRITE_BACK` | `EFI_MEMORY_WB` (0x8) |
| anything else | `DEBUG_ERROR` + `ASSERT(0)` (`:85-90`), returns 0 |
| `TT_AF == 0` | `\|= EFI_MEMORY_RP` (0x2000) |
| AP = `NO_RO` or `RO_RO` | `\|= EFI_MEMORY_RO` (0x20000) |
| `TT_PXN_MASK\|TT_UXN_MASK` set | `\|= EFI_MEMORY_XP` (0x4000) |

`GcdAttributeToPageAttribute` (`ArmMmuLibCore.c:588-624`, used by
`ArmSetMemoryAttributes` — the actual page-table write path):
UC→`DEVICE`, WC→`NON_CACHEABLE`, WT→`WT|SH_INNER`, WB→`WB|SH_INNER`,
default→`TT_ATTR_INDX_MASK`; `|XN` (or `UXN|PXN` dual-regime) if XP **or
UC**; `|AP_NO_RO` if RO; `|AF` if not RP.

`EfiAttributeToArmAttribute` (`AArch64/Mmu.c:376-413`, compare-only in
`CpuSetMemoryAttributes`): UC→`DEVICE|(EL2?XN:UXN|PXN)`, WC→`NON_CACHEABLE`,
WT→`WT|SH`, WB→`WB|SH`, default→`TT_ATTR_INDX_MASK`; `|AF` if not RP,
`|AP_NO_RO` if RO, `|PXN` if XP.

`SetGcdMemorySpaceAttributes` (`CpuMmuCommon.c:153,185`) forces
`Capabilities |= EFI_MEMORY_RO|EFI_MEMORY_RP|EFI_MEMORY_XP` and writes GCD
attributes as `(old & ~EFI_MEMORY_CACHETYPE_MASK) | (new & Capabilities)` —
cache-type bits from the TT walk, access bits preserved from GCD.

SEC side (FD10 tokens → TT, `ArmMemoryAttributeToPageAttribute`
`ArmMmuLibCore.c:55-100` + `|TT_AF` at `:571`): `NS_DEVICE`→DEVICE(+XN),
`UNCACHED_UNBUFFERED_XN`→NON_CACHEABLE, `WRITE_BACK[_XN]`→WB|SH,
`WRITE_THROUGH_XN`→WT|SH. The `_XN` suffixes are **no-ops** in Silicium
`MemoryMapLib.h:101-110` (same enum as plain) — token-distinct runs merge
in the page tables (matters in §2).

`MemoryAttribute` protocol getters (installed only if policy on — FD10:
**not installed**, §4): `GetMemoryAttributes` collapses a range to
`*Attributes = RegionAttributeToGcdAttribute(Union) & (RP|RO|XP)`
(`MemoryAttribute.c:109-110`); Set/Clear validate
`Attributes & ~(RO|RP|XP) == 0` (`:163,232`).

## 2. FD10-concrete: GCD entries → attribute runs

Descriptors: 89 in `gMemoryDescriptor[]` (FD10 snapshot == HOBZERO/MEMPROT
table). `MemoryPeim` sorts by base, emits 87 resource HOBs (41 AddMem +
46 AddDev; 2 NoHob get none) and 19 allocation HOBs (HOBZERO §2), and
copies **all 89** (none is `HobOnlyNoCacheSetting`) into the MMU
`MemoryTable` (`MemoryInitPei.c:131-139`) → `ArmConfigureMmu` →
`FillTranslationTable` per region. No `PcdMmuDescriptors` anywhere.

Alignments (HOBZERO §1, BINSIZE §1, MEMPROT §3): every base and size
4K-aligned, min size `0x1000`, max end `0x1FCB00000`, DXE Heap
`0x9A917000+0x12E9000` ends `0x9BC00000`. ArmAttr tokens: NS_DEVICE 48,
WRITE_BACK_XN 33, UNCACHED_UNBUFFERED_XN 5, WRITE_BACK 2,
WRITE_THROUGH_XN 1.

GCD baseline (this lane's sim, `logs/phase-cpudxe-analyze.log`): split
`[0, 2^bits)` at the 87 resource intervals' boundaries (allocation HOBs
reuse the same boundaries; count is bits-independent for bits ≥ 12):

- **136 segments = 90 covered + 46 NonExistent**, every boundary 4K-aligned.
- Caveat: the DXE-core memory bin (MEMPROT §3, PageAlign* boundaries) and
  AP1–AP5 allocations split segments further before AP6 — live count > 136,
  but every such boundary is page-aligned by construction (allocator /
  `PageAlignAddress|Length`). Exact live count is not statically derivable;
  the alignment verdict does not depend on it.

`SyncCacheConfig` TT walk (`AArch64/Mmu.c:284-360`, called at install,
§4): walks the page tables from 0, merging consecutive entries with equal
TT attributes (`GetNextEntryAttribute:221-238`), and calls
`SetGcdMemorySpaceAttributes` once per maximal run (plus the tail call
`:348-354`). Baseline from the 89 descriptors (token runs merged by TT
attribute, since `_XN` is a no-op — 51 token runs → **47 TT runs**):

| TT key | runs | → GCD (Sync) |
|---|---|---|
| DEVICE\|UXN\|PXN\|AF | 39 | UC\|XP |
| NONCACHEABLE\|AF | 4 | WC |
| WB\|SH\|AF | 3 | WB |
| WT\|SH\|AF | 1 | WT |

E.g. the WB stretch `0x9F800000..0xA1400000` (FV Region→Info Blk→Kernel
High, contiguous) and the top run `0xA1C01000..0x1FCB00000` (Kernel Top
base leaves a 4K hole at `0xA1C00000`, unmapped). **All 47 run starts and
lengths 4K-aligned** (full list in the analyze log). Each run's
`SetGcdMemorySpaceAttributes` then iterates the GCD segments it overlaps
(`SearchGcdMemorySpaces`, `CpuMmuCommon.c:116-201`), skipping NonExistent:
90 covered-segment incidences baseline, each issuing one
`SetMemorySpaceCapabilities` + one `SetMemorySpaceAttributes` — with
`RegionStart/RegionLength` = overlap of two aligned ranges ⇒ aligned.

Populated-map output count is **not** stated here — it is MEMPROT2's
(FillIn splits + SplitTable over the AP6 EFI map, which depends on AP1–AP5
allocations). ArmCpuDxe-side consumption is bounded: applied entries are
exactly those with nonzero attribute (policy 0 in FD10 ⇒ only STEP12
image RO/XP entries survive STEP17/18 filtering), each applied with
`Length = NumberOfPages<<12` or a GCD-clipped aligned difference (§1).

**Boundary verdict: no site in ArmCpuDxe/ArmMmuLib introduces a non-4K
boundary on FD10 inputs.** The only unaligned-input handling is rejection:
`CpuSetMemoryAttributes` base check (`CpuMmuCommon.c:264-268`,
DEBUG_PAGE + `EFI_UNSUPPORTED`), ArmMmuLib guard (`ArmMmuLibCore.c:517-526`,
DEBUG_ERROR + `EFI_INVALID_PARAMETER`), and `SetGcdMemorySpaceAttributes`'s
WARN-only length check (`CpuMmuCommon.c:105-111`, proceeds anyway).

## 3. FD11 ArmCpuDxe DEBUG/assert strings (PE32 extraction)

Method: DXEPOST's own (GUIDED LZMA inner FV → FFS walk; ArmCpuDxe
`B8D9777E-D72A-451F-9BDB-BAFB52A68415` @FFS idx3, type `0x07`, 97,356 B;
PE32 97,280 B), re-run and logged (`logs/phase-cpudxe-analyze.log`).
Print level `0x80000040` = DEBUG_ERROR + DEBUG_INFO visible (DEBUGCAP §1);
WARN/PAGE/GCD/VERBOSE/DISPATCH lines do not reach the photo.

Exact 14 Length strings in the PE32 — 4 assert-like (all linked BaseLib
boilerplate, no `%`): `(Length - 1) <= …SourceBuffer)`,
`Length <= …Buffer + 1)`, `(Length - 1) <= …DestinationBuffer)`,
`(AsciiStrnLenS (Format, …) <= …)`. Plus `Length < _gPcd_…AsciiStringLength`
(boilerplate, counts in the 10 below). The **10 non-assert** Length strings:

| # | Exact string (FD11 PE32) | Source | Level | Fires in normal FD10 boot? |
|---|---|---|---|---|
| 1 | `%a: BaseAddress == 0x%lx, Length == 0x%lx` | `MemoryAttribute.c:61` | VERBOSE | No — level off; protocol not installed (§4) |
| 2 | `%a: RegionAddress == 0x%lx, RegionLength == 0x%lx, RegionAttributes == 0x%lx` | `MemoryAttribute.c:82` | VERBOSE | No — as #1 |
| 3 | `%a: BaseAddress == 0x%lx, Length == 0x%lx, Attributes == 0x%lx` | `MemoryAttribute.c:155` (Set) / `:224` (Clear) | INFO | No — protocol not installed |
| 4 | `%a - failed to update GCD attributes: 0x%llx on memory region: 0x%llx length: 0x%llx Status: %r` | `CpuMmuCommon.c:191` | ERROR | No — only if `gDS->SetMemorySpaceAttributes` fails in Sync; then `ASSERT_EFI_ERROR` follows (`:199`) |
| 5 | `%a - failed to update GCD capabilities: 0x%llx on memory region: 0x%llx length: 0x%llx Status: %r` | `CpuMmuCommon.c:166` | ERROR | No — as #4 (`ASSERT_EFI_ERROR` at `:176`) |
| 6 | `%a: BaseAddress 0x%llx Length is zero or Attributes (0x%llx) is invalid` | `MemoryAttribute.c:167` / `:236` | ERROR | No — protocol absent |
| 7 | `%a: BaseAddress 0x%llx Length 0x%llx is zero or Attributes is NULL` | `MemoryAttribute.c:51` | ERROR | No — protocol absent |
| 8 | `Warning: We do not support smaller granularity than 4KB on ARM Architecture (passed length: 0x%lX).` | `CpuMmuCommon.c:108` | WARN | No — level off (`0x80000040` has no WARN bit); and Sync lengths aligned (§2) |
| 9 | `%a RegionStart: 0x%llx or RegionLength: 0x%llx are not page aligned!` | `ArmMmuLibCore.c:520` (`UpdateRegionMapping`) | ERROR | No — guard never trips on aligned inputs; if seen in a photo, the hang is the caller's downstream `ASSERT_EFI_ERROR`, not this line (it returns `EFI_INVALID_PARAMETER`) |
| 10 | `Length < _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength` | PrintLib boilerplate | — | No — string-length guard, unreachable in this path |

Related non-Length strings also extracted (all silent in normal FD10 boot):
`SetGcdMemorySpaceAttributes[0x%lX; 0x%lX] = 0x%lX` (DEBUG_GCD, `CpuMmuCommon.c:98` —
47× per Sync if the level were on; it is not),
`CpuSetMemoryAttributes(%lx, %lx, %lx): Minimum granularity is SIZE_4KB`
(DEBUG_PAGE, `:266`), `%a: Union == %lx, Intersection == %lx` (VERBOSE,
`MemoryAttribute.c:99`), `PageAttributeToGcdAttribute: PageAttributes:0x%lX
not supported.` (ERROR, `Mmu.c:87` — FD10 TT INDX values are only the four
handled cases), `Failed to install Memory Attribute Protocol!` (ERROR,
`CpuDxe.c:455` — gate false, §4), and the assert string
`((RegionStart | RegionEnd) & 0xFFF) == 0` (`ArmMmuLibCore.c:305` — the
one alignment assert linked into this module; dead-unaligned behind the
`:517` guard, since `UpdateRegionMappingRecursive:305` is only reached
with `RegionStart, RegionStart+RegionLength` both page-aligned).

Photo-match: the only module lines a normal-boot photo could even
theoretically show at AP6 are the ERROR lines #4/#5/#9 (and
`PageAttributeToGcdAttribute`), each immediately followed by an
`ASSERT_EFI_ERROR`/`ASSERT(0)` hang in this module — distinguishable from
the DxeCore `:529` line by file/line in the ASSERT itself (MEMPROT §4).
Absence of all of them = ArmCpuDxe install completed the Sync step.

## 4. Install point vs notify; ArmCpuDxe's own SetMemoryAttributes calls

`CpuDxeInitialize` (`CpuDxe.c:403-497`) timeline:

1. `:412-415` interrupts off, `InitializeExceptions()`, `InitializeDma()`.
2. `:427-429` `RemapUnusedMemoryNx()` if `PcdRemapUnusedMemoryNx`
   (build default TRUE, `ArmPkg.dec:134`; no Silicium/a71 override found).
   **Inert on FD10**: the function returns immediately when
   `gDxeMps.NxProtectionPolicy.Fields.EfiConventionalMemory == 0`
   (`CpuDxe.c:319-322`) — policy HOB absent ⇒ 0 (MEMPROT §2). Zero
   `ArmSetMemoryAttributes` calls. (If it ran: per ConventionalMemory EFI
   entry, `ArmSetMemoryAttributes(PhysicalStart, NumberOfPages<<12, XP, XP)`
   `:356-361` — page-aligned by EFI-map construction; ArmMmuLib guard
   would reject, not assert, on any misalignment.)
3. `:433-440` `InstallMultipleProtocolInterfaces(&CpuHandle,
   &gEfiCpuArchProtocolGuid, &mCpu, NULL)`. **This synchronously signals
   the registered CpuArch notifies** (MEMPROT §1 step 3): DxeCore fills
   `gCpu`, then `MemoryProtectionCpuArchProtocolNotify` runs
   `InitializePageAttributesForMemoryProtectionPolicy` →
   `GetMemoryMapWithPopulatedAccessAttributes` (§1) → apply loop →
   `SetUefiImageMemoryAttributes` → `CoreSetMemorySpaceAttributes` →
   `CpuArch.SetMemoryAttributes` = `CpuSetMemoryAttributes`
   (`mIsFlushingGCD` still FALSE) → `ArmSetMemoryAttributes` →
   ArmMmuLib guard. All of this happens **inside** step 3, before steps
   4–5 below. Applied lengths here are `NumberOfPages<<12` or GCD-clipped
   aligned diffs (§1); unaligned base → DEBUG_PAGE + `EFI_UNSUPPORTED`
   (`CpuMmuCommon.c:264-268`), unaligned length → ArmMmuLib
   `DEBUG_ERROR` + `EFI_INVALID_PARAMETER` — either propagated error hits
   `ASSERT_EFI_ERROR` in DxeCore (`MemoryProtection.c:339`), i.e. a
   DxeCore-module assert, not a Length-expression assert.
4. `:447-457` MemoryAttribute protocol sub-install, gated on
   `gDxeMps.InstallMemoryAttributeProtocol` — FALSE on FD10 (zeroed
   settings, MEMPROT §2), so the protocol is **not** installed and the
   `:455` ERROR line cannot fire. (DXEPOST's "only conditional entry
   DEBUG" is therefore dead code on FD10.)
5. `:466-468` `mIsFlushingGCD = TRUE; SyncCacheConfig(&mCpu);
   mIsFlushingGCD = FALSE;` — the §2 TT walk. Its
   `SetGcdMemorySpaceAttributes` → `gDS->SetMemorySpace{Capabilities,
   Attributes}` → GCD (`CoreConvertSpace`, Length==0 returns
   `EFI_INVALID_PARAMETER` at `Gcd.c:765`, no alignment assert) →
   `CpuSetMemoryAttributes`, which returns `EFI_SUCCESS` immediately
   under `mIsFlushingGCD` (`CpuMmuCommon.c:260-262`): page tables are
   **not** touched, no alignment check runs. Failures in the gDS calls
   print ERROR #4/#5 then `ASSERT_EFI_ERROR` (`CpuMmuCommon.c:176,199`).

Asserts in this module that could fire at install (none on Length):
`Mmu.c:52` RootTableLevel, `:90` `ASSERT(0)` unknown TT attr, `:206`
TableLevel ≤ 3, `:241` TableLevel < 3, `:302` `ArmMmuEnabled`,
`ArmMmuLibCore.c:305` (above), `:566` CCA single-bit (FD10 Virtual ==
Physical ⇒ 0, passes), `:694` `AttributeMask == 0` (all ArmCpuDxe callers
pass mask 0 for cache-type sets, or XP-only permissions sets — passes),
`CpuDxe.c:442,481` install/create-event status asserts. A photo showing
`ASSERT [ArmCpuDxe] …` with a Length expression does not match any string
in the FD11 PE32.

## 5. Harness / seeds / logs / cleanup

- `scripts/test-cpudxe.py` — stdlib only. Live-source token checks
  (install order indices, mask tokens incl. the seed target
  `*Attributes &= EFI_MEMORY_RP | EFI_MEMORY_RO | EFI_MEMORY_XP;`,
  TT↔GCD case tokens, ArmMmuLib guard/assert, STEP tokens; labelled
  embedded fallback per file when the feed is absent), FD11 binary checks
  (sha ∈ {DXEPOST build, current build}, ArmCpuDxe GUID/idx/FFS/PE32
  sizes, exact 14-string Length set, 4 assert-like / 10 non-assert counts,
  extra GCD strings, absence of both DxeCore `:529` literals), FD10 checks
  (snapshot parsed == embedded 89 when present, alignments, DXE Heap,
  GCD baseline 136 = 90+46, 47 TT runs embedded==computed, all aligned).
- PASS: `logs/phase-cpudxe-harness.log` (58 checks, rc=0).
- Seed: `--seed` flips `EFI_MEMORY_RP → EFI_MEMORY_WB` in the mask token
  of a copy at `tmp/phase-cpudxe/seed/MemoryAttribute.c` only →
  FAIL rc=1, exactly the mask-token check
  (`logs/phase-cpudxe-seed.log`).
- Analysis log: `logs/phase-cpudxe-analyze.log` (FD11 strings + source
  mapping + FD10 descriptor/GCD/TT-run simulation).
- Post-cleanup rerun PASS and scratch cleanup:
  `logs/phase-cpudxe-harness-postclean.log`,
  `logs/phase-cpudxe-cleanup.log`. Scratch lived only in
  `tmp/phase-cpudxe/`, deleted before finish; harness re-run PASSes
  without it (embedded FD10 fallback + live feed + FD11 in `out/`).
