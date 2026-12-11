# MEMPROT-AUDIT — `MemoryProtectionSupport.c:529` length assert (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no git ops. Basecore snapshot
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (cited as
snapshot below); FD10 tree `tmp/phase-fd10/uefi/` (cited as FD10 tree).
`MemoryProtectionSupport.c` is byte-identical in snapshot and FD10 tree
(verified `diff` clean), so all snapshot line numbers below are also the
FD10-tree numbers. Prior lanes read: `acpi/BINSIZE-AUDIT.md` (Minimal
ruled out), `acpi/HOBZERO-AUDIT.md` (zero-length ruled out, descriptor
table), `acpi/DEBUGCAP-AUDIT.md` (assert print format), `acpi/SECPHIT-AUDIT.md`
(PHIT fields), `acpi/MMUALLOC-AUDIT.md` (MMU margin, via HOBZERO).

## Verdict

**UNREACHABLE — all-aligned by construction with FD10 inputs.** The
execution path itself is live (it runs even though the effective
protection policy is OFF, §2), but every value ever passed as `*Length`
to the asserting helper is a difference of two page-aligned endpoints
(§3 proof table). The only theoretical sources are envelope breaches
outside the FD10 HOB inputs (§3, caveat) — no such source exists in the
descriptor/HOB state. If a device photo nonetheless shows this exact
assert line, the live GCD/EFI state differed from the modelled HOB
state; §3 ranks the fix spec for the GCD lane (no patch delivered here,
per lane split).

## 1. Function at :529, callers, chain from DxeCore entry

### The asserting function

`STATIC UINT64 GetOverlappingMemorySpaceRegion(...)`,
`MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c:507-557`:

```c
IN  EFI_GCD_MEMORY_SPACE_DESCRIPTOR  *MemorySpaceMap,        // :510
IN  CONST UINTN                      *NumberOfDescriptors,   // :511
IN  CONST EFI_PHYSICAL_ADDRESS       *PhysicalStart,         // :512
IN  CONST UINT64                     *Length,                // :513
OUT EFI_GCD_MEMORY_TYPE              *Type                   // :514
...
ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);              // :528
ASSERT ((*Length & EFI_PAGE_MASK) == 0);                     // :529  <-- this assert
AlignedPhysicalStart = ALIGN_VALUE (*PhysicalStart, EFI_PAGE_SIZE);  // :530
AlignedLength        = ALIGN_VALUE (*Length, EFI_PAGE_SIZE);         // :531
```

The asserts are preconditions only: immediately after them the callee
`ALIGN_VALUE`-rounds both inputs up (`:530-532`) and also aligns each
GCD map entry's start/end (`:539-540`) before computing the covering
entry and the aligned `RemainingLength` return (`:543-551`). So GCD map
*entry* alignment never reaches the assert — only the caller's
`*PhysicalStart`/`*Length` pair does.

### Callers (complete, snapshot `Core/Dxe` grep)

Only caller is `FillInMemoryMap` (`MemoryProtectionSupport.c:592-754`),
at exactly three gap sites, each passing `&OverlapLength`:

| Site | `*PhysicalStart` | `*Length` |
|---|---|---|
| `:649-656` (leading gap) | `&StartOfAddressSpace` | `OverlapLength = MemoryMapCurrent->PhysicalStart - StartOfAddressSpace` (`:649`) |
| `:684-691` (middle gap) | `&LastEntryEnd` | `OverlapLength = NextEntryStart - LastEntryEnd` (`:684`) |
| `:720-727` (tail gap) | `&LastEntryEnd` | `OverlapLength = EndOfAddressSpace - LastEntryEnd` (`:720`) |

**Not** fed by image info or stack guard: image splitting
(`SplitTable`, STEP 12, `:1513-1519`) runs *after* both `FillInMemoryMap`
calls and never re-enters this helper; the stack-guard HOB search runs
*after* `GetMemoryMapWithPopulatedAccessAttributes` returns
(`InitializePageAttributesForMemoryProtectionPolicy`, `:1715-1741`;
its own separate base assert is at `:1732`). `SetUefiImageProtectionPolicy`/
`InitializeMemoryProtection` do not call this helper at all.

### Chain to DxeCore entry (each hop file:line)

1. `DxeMain()` entry, `DxeMain/DxeMain.c:235`; GCD/memory init happens
   early: `CoreInitializeMemoryServices` (`:275`),
   `CoreInitializeGcdServices` (`:297`).
2. `CoreInitializeMemoryProtection()` called `DxeMain.c:475` →
   `Misc/MemoryProtection.c:1386`. It only *registers* a protocol
   notify: `CoreCreateEvent(..., MemoryProtectionCpuArchProtocolNotify, ...)`
   at `MemoryProtection.c:1416-1422` (TPL `TPL_CALLBACK-1`, `:1418`),
   `CoreRegisterProtocolNotify(&gEfiCpuArchProtocolGuid, ...)` at
   `:1428-1432`.
3. Dispatcher loads `ArmPkg/Drivers/CpuDxe/CpuDxe.inf` (FD10 component
   `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:401`; FD10
   `APRIORI.inc:10`). `CpuDxe` installs the CPU Arch protocol
   (`Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuDxe.c:435`,
   `&gEfiCpuArchProtocolGuid` arg), which synchronously signals the
   registered notifies. Core's own arch-protocol entry
   (`DxeMain/DxeProtocolNotify.c:23`, `{&gEfiCpuArchProtocolGuid, (VOID**)&gCpu, ...}`)
   fills `gCpu` in `GenericProtocolNotify` (`:143-145`); its event is
   TPL_CALLBACK (`:221-227`, registered by
   `CoreNotifyOnProtocolInstallation` `DxeMain.c:525`), one notch above
   the MemoryProtection event, so `gCpu` is set before step 4 runs.
4. `MemoryProtectionCpuArchProtocolNotify` (`MemoryProtection.c:1104`):
   `if (gCpu == NULL) goto Done;` (`:1131-1133`), then
   `InitializePageAttributesForMemoryProtectionPolicy();` (`:1135`) —
   **unconditional on policy** (no `NxProtectionPolicy.Data`/PCD gate;
   the old `PcdGet64(PcdDxeNxMemoryProtectionPolicy)` branch is inside
   the commented-out MU block `:1116-1129`).
5. `InitializePageAttributesForMemoryProtectionPolicy`
   (`MemoryProtectionSupport.c:1682`) → first statement
   `GetMemoryMapWithPopulatedAccessAttributes(...)` (`:1700-1704`).
6. `GetMemoryMapWithPopulatedAccessAttributes` (`:1233`): STEP 3
   `FillInMemoryMap(..., DetermineSize=TRUE)` (`:1320-1330`, GCD map
   from STEP 2 `CoreGetMemorySpaceMap` `:1307`), STEP 10
   `FillInMemoryMap(..., FALSE)` (`:1473-1483`). Both funnel into the
   three `:650/:685/:721` calls above. Policy attributes are only
   applied much later (STEP 18 `SetAccessAttributesInMemoryMap`
   `:1599`, `GetPermissionAttributeForMemoryType` per EFI type) — the
   assert fires (or not) in the gap-fill mechanics, independent of
   which types the policy marks XP/RO/RW.

## 2. Policy: no PCD in a71.dsc; effective policy is all-zero (path still runs)

There is **no** `PcdMemoryProtectionPolicy` (or
`PcdDxeNxMemoryProtectionPolicy`) override in the FD10
`a71.dsc` (`Platforms/Samsung/a71Pkg/a71.dsc`, 156 lines;
`[PcdsFixedAtBuild]` `:37-106` contains none) nor anywhere in its
include chain (`MooreaPkg.dsc.inc` → `QcomPkg.dsc.inc` →
`SiliciumPkg.dsc.inc`; the chain's only protection token is the library
mapping `SiliciumPkg.dsc.inc:180`
`DxeMemoryProtectionHobLib|MdeModulePkg/Library/MemoryProtectionHobLib/DxeMemoryProtectionHobLib.inf`).
The MU PCD itself is commented out in the dec:
`Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1717`
`# gEfiMdeModulePkgTokenSpaceGuid.PcdDxeNxMemoryProtectionPolicy|0x0000000|UINT64|0x00001048`,
and `DxeMain.inf:196` CONSUMES line is likewise commented.

Effective policy instead comes from the settings HOB consumed by
`DxeMemoryProtectionHobLibConstructor`
(`MdeModulePkg/Library/MemoryProtectionHobLib/DxeMemoryProtectionHobLib.c:261-302`).
No producer exists in the FD10 platform tree: no
`BuildGuidDataHob(&gDxeMemoryProtectionSettingsGuid, ...)` and no
`DXE_MEMORY_PROTECTION_SETTINGS_DEBUG/SHIP_MODE` use under
`Silicon/`/`Platforms/` (the PEI GuidHobs in
`Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c:93-120`
and `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:142` are other GUIDs).
HOB absent ⇒ constructor zeroes everything
(`DxeMemoryProtectionHobLib.c:292-298`): **`gDxeMps.NxProtectionPolicy.Data == 0x00`**
(equivalent OFF mask for every memory type; `GetPermissionAttributeForMemoryType`,
`MemoryProtection.c:748-780`, therefore always returns 0). This does
**not** gate the assert path — step 4 above runs regardless — it only
means no XP/RO attributes are ever applied afterwards.

## 3. FD10 inputs: alignment proof

`FillInMemoryMap` gap-fills the EFI memory map from the full GCD map
(`CoreGetMemorySpaceMap`, `Gcd/Gcd.c:1767`, list-order iteration
`:1806-1812`). GCD map provenance relevant here:

- Initial entry: one `EfiGcdMemoryTypeNonExistent` entry, base 0,
  `EndAddress = (1 << SizeOfMemorySpace) - 1` (`Gcd.c:2624-2632`;
  `SizeOfMemorySpace` from `BuildCpuHob(ArmGetPhysicalAddressBits(), ...)`
  FD10 `SiliciumPkg/Sec/Sec.c:124`). Its length is `1<<bits` — aligned
  for any bits ≥ 12.
- Resource HOBs primed **raw**: `CoreInternalAddMemorySpace(GcdMemoryType,
  ResourceHob->PhysicalStart, ResourceHob->ResourceLength, ...)`
  (`Gcd.c:2724-2729`). FD10 descriptor table (HOBZERO §1, 89 entries):
  **every base and every size 4K-aligned**, min size `0x1000`, max end
  exactly `0x1FCB00000`. The heap segment `DXE Heap 0x9A917000+0x12E9000`
  ends at `0x9BC00000` — aligned both ends.
- PHIT range: `EfiMemoryTop` = segment top `0x9BC00000` (SECPHIT §3);
  GCD computes `BaseAddress = PageAlignAddress(EfiMemoryTop)`,
  `Length = PageAlignLength(top - BaseAddress)` (`Gcd.c:2386-2391`;
  `PageAlignLength` floors, `AlignValue(...,FALSE)` `Gcd.c:389-394`,
  fallbacks `:2400-2411` likewise). That `Length` only sizes the DXE
  Core memory bin (`CoreAllocateMemorySpace` at `Gcd.c:2751-2759`) —
  aligned by construction, and it never enters the GCD map raw.
- EFI-map endpoints (`PhysicalStart`, `PhysicalStart + NumberOfPages<<12`):
  system-memory descriptors are added page-aligned
  (`PageAlignAddress`/`PageAlignLength` at `Gcd.c:2837-2838`,
  `:2898-2899`, `:1522-1523`); allocation-HOB descriptors use the raw
  HOB base but `RShiftU64(Length, EFI_PAGE_SHIFT)` pages (`:2785-2789`),
  and `BuildMemoryAllocationHob` asserts page alignment of base/length
  (`EmbeddedPkg/Library/PrePiHobLib/Hob.c:832-835`, HOBZERO §2).
  Descriptor-derived allocation HOBs are aligned per the table above.
- Splits: GCD entries split only at allocation/descriptor boundaries
  (all aligned, above); interior ends are additionally
  `ALIGN_VALUE`-rounded inside the callee (`:539-540`) before use.

| Call site | `*PhysicalStart` source | `*Length` source | Aligned? |
|---|---|---|---|
| `:650` leading | `StartOfAddressSpace = MemorySpaceMap[0].BaseAddress` (`:640`) = lowest GCD base = **0** (initial NonExistent entry; splits at aligned descriptor bases) | first EFI `PhysicalStart` − 0 (`:649`) | both aligned ⇒ diff aligned |
| `:685` middle | `LastEntryEnd` = prev `PhysicalStart + NumberOfPages<<12` (`:678`), updated `:706` | `NextEntryStart − LastEntryEnd` (`:684`) | EFI endpoints aligned ⇒ diff aligned |
| `:721` tail | `LastEntryEnd` as above, updated `:742` | `EndOfAddressSpace − LastEntryEnd` (`:720`); `EndOfAddressSpace` = last GCD `Base+Length` (`:641-642`) = **`1<<SizeOfMemorySpace`** (tail NonExistent entry above `0x1FCB00000`) | `2^bits` aligned, `LastEntryEnd` aligned ⇒ diff aligned |

Iteration invariant: each loop's next `*PhysicalStart`
(`:672`, `:706`, `:742`) is `aligned_endpoint − RemainingLength`, and
`RemainingLength = PhysicalEnd − MapEntryEnd` with both operands
`ALIGN_VALUE(..., EFI_PAGE_SIZE)` (`:530-540`, `:550`) — an aligned
value. Aligned minus aligned stays aligned, so the 2nd+ iterations of
every gap loop are safe given the 1st. (Quirk noted, harmless here:
`SortMemorySpaceMap` is passed the descriptor *count* where its
definition expects a byte size — `FillInMemoryMap:634` vs def
`:431-450` — so the sort window is tiny; GCD list order is already
base-sorted (`CoreInsertGcdMapEntry`, sorted list, `Gcd.c:440-485`),
so `[0]`/`[count-1]` are lowest/highest regardless.)

**Envelope caveat (only theoretical sources):** the assert could fire
only if, at notify time, (a) the highest GCD entry were something
other than the tail NonExistent entry with an unaligned end, or
(b) the lowest GCD base / an EFI endpoint were unaligned. Within the
FD10 HOB inputs neither occurs (§table). Pre-`CpuDxe` APRIORI drivers
(FD10 `APRIORI.inc` before `:10`: PcdDxe, EnvDxe,
ReportStatusCodeRouter, StatusCodeHandler, RuntimeDxe) are core
services; no unaligned GCD add by them is evidenced. Interior GCD
entry ends cannot fire it (callee aligns them post-assert).

### Fix options, ranked (spec only — GCD lane owns any patch)

1. **Defensive floor in `FillInMemoryMap` (recommended spec):** after
   computing `StartOfAddressSpace`/`EndOfAddressSpace` (`:640-642`),
   round start up and end down to `EFI_PAGE_SIZE`
   (`EndOfAddressSpace &= ~EFI_PAGE_MASK;` plus a `End < Start ⇒ End = Start`
   guard). One spot covers the leading+tail gaps; middle gaps are
   EFI-endpoint diffs (already aligned; optionally floor there too).
2. Descriptor alignment: none needed — HOBZERO §1, none bad.
3. SEC PHIT fields: `EfiMemoryTop` is aligned (`0x9BC00000`);
   `EfiFreeMemoryBottom` is unaligned by design (+56 B HOB header…) but
   GCD `PageAlignAddress`es it before any Length use (`Gcd.c:2400`).
   Not a source.
4. Policy PCD/HOB: irrelevant — the path runs with policy `0x00` (§2);
   gating `InitializePageAttributes...` on policy would silence it but
   changes semantics (image/stack protections are coupled to the same
   call). Last resort only.

## 4. Printed text vs the paraphrase

Per DEBUGCAP §1-2, `DebugAssert` prints
`ASSERT [<CallerBaseName>] <FileName>(<Line>): <Expression>` to the
raw framebuffer (`BaseDebugLibSerialPort` over
`FrameBufferSerialPortLib`), then `CpuDeadLoop()`s. For this assert in
the FD10 build (verified `strings` on FD10
`Build/.../MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.efi`:
contains both `MemoryProtectionSupport.c` and the stringified
`(*Length & 0xFFF) == 0`, `EFI_PAGE_MASK` expanded):

```
ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0
```

Match to "DxeCore ASSERT mentioning length": **consistent** — but the
GCD Minimal assert matches the paraphrase too
(`ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`,
FD10 numbering; snapshot `:2518`), with two extra DEBUG_INFO lines
above it (`CoreInitializeMemoryServices:` + `BaseAddress - 0x... Length - 0x...`,
`Gcd.c:2512-2513`, DEBUGCAP §2). Distinguishers: filename/line/expression
in the ASSERT line itself; this assert has **no** preceding DEBUG_INFO
line (the FillIn path prints only on NULL input, `:615/:620`) and
fires late (CpuDxe install during dispatch, §1 step 3) rather than
during `CoreInitializeMemoryServices` (`DxeMain.c:275`). The row above
the frozen ASSERT decides.

## 5. Harness / seeds / logs

- `scripts/test-memprot.py` — stdlib, writes nothing. Parses live
  snapshot `MemoryProtectionSupport.c` (embedded fallback labelled):
  Length assert at line 529, `:528` sibling, helper signature, 3 call
  sites + exact gap expressions, 2 `FillInMemoryMap` sites, notify
  chain tokens (`gCpu` gate precedes the call; policy not a gate),
  `PageAlignLength` floor / `PageAlignAddress` up / raw GCD priming
  tokens. Descriptor side: embedded 89-entry (name,base,size) FD10
  table reused from HOBZERO (snapshot parsed instead when present and
  asserted == embedded; `--memmap-c` overrides): all base/size
  4K-aligned, `DXE Heap` segment/end, max end `0x1FCB00000`, all
  endpoint diffs aligned, GCD envelope ends aligned.
- PASS (post-cleanup path): `logs/phase-memprot-test.log` (rc=0).
- Seeds FAIL rc=1 (alignment asserts): `--unalign-size "DXE Heap"`
  (`logs/phase-memprot-seed.log`) and literal tmp copy with size
  `0x012E9000 -> 0x012E9800` (`logs/phase-memprot-seed2.log`).
- Built-binary strings evidence: `logs/phase-memprot-strings.log`.
- Cleanup: `logs/phase-memprot-cleanup.log` (scratch removed, harness
  re-run PASS after cleanup).

## 6. Addendum: DXEPOST / CPUDXE lane split + final ranking

### 6.1 Lane split (binding)

- **DXEPOST** (`acpi/DXEPOST-AUDIT.md`, FD11 binary): AP6 identity is
  cited from there, not re-derived. APRIORI AP1–8 after DxeCore =
  PcdDxe, EnvDxe, ReportStatusCodeRouterRuntimeDxe,
  StatusCodeHandlerRuntimeDxe, RuntimeDxe, **ArmCpuDxe (AP6, GUID
  `B8D9777E-D72A-451F-9BDB-BAFB52A68415`)**, ArmGicDxe, MetronomeDxe;
  ArmCpuDxe's designed DEPEX `PUSH(Pcd) END` is bypassed by APRIORI
  (DXEPOST §DEPEX layers). Consistent with §1 step 3 (FD10
  `APRIORI.inc:10`). DXEPOST length scan: ArmCpuDxe binary has only
  4 assert-like Length strings but 10 GCD-region Length DEBUG strings
  (`CpuMmuCommon.c` region messages) — those belong to CPUDXE below.
- **CPUDXE** (new sibling): owns ArmCpuDxe-internal attribute
  computation — `CpuDxeInitialize` pre-install work
  (`InitializeExceptions` `CpuDxe.c:413`, `InitializeDma` `:415`,
  policy-gated `RemapUnusedMemoryNx` `:427-429`), post-install
  `SyncCacheConfig` `:467`, `CpuSetMemoryAttributes` →
  `CpuMmuCommon.c` GCD-region handling, and the attribute-population
  steps of `GetMemoryMapWithPopulatedAccessAttributes` as consumed/
  produced on the ArmCpuDxe side (STEP 11–19). Correction for the
  record: `GetMemoryMapWithPopulatedAccessAttributes` itself is
  DxeCore code (`MemoryProtectionSupport.c:1233`); CPUDXE audits the
  ArmCpuDxe side of it, this lane keeps the DxeCore gap-fill side.
- **MEMPROT** (this lane): `FillInMemoryMap` split logic (§6.2),
  policy-OFF nuance (§2, §6.1), final 3-candidate ranking (§6.3).
  Descriptor model remains FD10 (§3); DXEPOST is cited for FD11
  dispatch identity only, no FD11 descriptor re-model here.

Policy-OFF nuance, restated with the ArmCpuDxe side: with no settings
HOB, `gDxeMps` is all-zero (§2), so `RemapUnusedMemoryNx` early-returns
(`CpuDxe.c:319-322`, conventional-memory NX bit clear) and the
MemoryAttribute protocol is not installed (`CpuDxe.c:447` gate) — yet
the MemProt notify still runs `FillInMemoryMap` (STEP 3 + STEP 10)
unconditionally; policy only makes STEP 18
`SetAccessAttributesInMemoryMap` apply nothing. The `:529` assert is a
precondition of the gap-fill mechanics, not of policy application.
Timing discriminator: the notify fires synchronously inside
`InstallMultipleProtocolInterfaces` (`CpuDxe.c:433-440`), before
`SyncCacheConfig` (`:467`); ArmCpuDxe-internal GCD updates therefore
cannot be inputs to `:529` in this call. GCD/EFI state at `:529` =
DxeCore init + AP1–AP5 drivers only.

### 6.2 `FillInMemoryMap` split logic (this lane)

`FillInMemoryMap` (`MemoryProtectionSupport.c:592-754`) runs twice per
`GetMemoryMapWithPopulatedAccessAttributes`: STEP 3
`DetermineSize=TRUE` (`:1320-1330`) and STEP 10 `FALSE` (`:1473-1483`),
with identical gap expressions — `:529` would fire on the STEP 3 pass
first. It sorts both maps (`:633-634`; GCD sort has the count-as-size
quirk, §3, so envelope trust rests on GCD list order), takes the
envelope unclamped from `MemorySpaceMap[0].BaseAddress` /
last-entry end (`:640-642`), then walks three gap loops, each a
`do { OverlapLength = gapEnd − gapStart; Remaining = GetOverlapping…;
advance start = gapEnd − Remaining } while (Remaining > 0)`:
leading `:648-673`, middle `:683-707`, tail `:719-743` (advance
`:672/:706/:742`). The callee aligns map-entry start/end and the
physical end before computing `RemainingLength` (`:539-550`), so
interior split points are aligned by construction; only each gap's
**first iteration** exposes caller endpoints to `:528/:529`.
NonExistent-GCD gaps emit no descriptor (`:657/:692/:728` type check)
but still advance the loop.

### 6.3 Final 3-candidate ranking

Which gap's first-iteration endpoint was unaligned, if a device photo
shows `:529` despite the §3 model (ranked by exposure to state outside
the 89-descriptor model, then absence of in-code alignment):

| Rank | Site | Why |
|---|---|---|
| 1 | Middle `:685` | Fed by the live EFI map (`CoreGetMemoryMap`, STEP 1/9): prev-end + next-start per descriptor, including AP1–AP5/DxeCore allocations not in the descriptor model; largest endpoint surface. 2nd+ iterations safe (aligned `RemainingLength`, `:706`). |
| 2 | Tail `:721` | Single unclamped value `EndOfAddressSpace` = last GCD entry end (`:641-642`); modelled `1<<SizeOfMemorySpace`, but rests on tail=NonExistent + GCD list order (sort quirk). One bad envelope fires; if the end were unaligned, iteration 2 would trip the `:528` sibling instead (`LastEntryEnd = End − Remaining`, `:742`). §3 fix #1 floors exactly this envelope. |
| 3 | Leading `:650` | `MemorySpaceMap[0].BaseAddress` modelled 0 (initial NonExistent, splits at aligned bases); site skipped entirely when first EFI `PhysicalStart == 0`. Needs lowest-GCD-base or first-EFI-start unaligned — least exposed. |

Overall screen-text ranking ("DxeCore assert mentioning Length"):

1. `[DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0`
   — only AP6-stage path (DXEPOST photo-match S6 neighbours).
2. `[DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` —
   ruled out modelled (GCD lane, margin ≥ `0x794000`); photographed
   DEBUG values above it would settle.
3. `[ArmCpuDxe]` `CpuMmuCommon.c` GCD-region Length DEBUG /
   `Mmu.c:544` pointer-null — CPUDXE lane; wrong base name and DEBUG
   (not DeadLoop ASSERT) form, cannot match the paraphrase.
   (`Gcd.c:463/:633` `Length != 0` already ruled out: absent from
   the FD10 binary, GCD lane.)
