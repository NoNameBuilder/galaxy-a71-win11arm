# IMGATTR-AUDIT — `SetUefiImageMemoryAttributes` failure path (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no Mu edits, no git. Scratch only
`tmp/phase-imgattr/` (deleted at end). Logs `logs/phase-imgattr-*.log`.
Sources (snapshot-first, read-only): Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`MdeModulePkg/Core/Dxe/Image/Image.c`, `Dispatcher/Dispatcher.c`,
`Misc/MemoryProtection.c`, `Misc/MemoryProtectionSupport.c`,
`Gcd/Gcd.c`, `ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c`,
`UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c`,
`MdeModulePkg/Library/ImagePropertiesRecordLib/ImagePropertiesRecordLib.c`,
`MdeModulePkg/Library/MemoryProtectionHobLib/DxeMemoryProtectionHobLib.c`,
`MdePkg/Include/AArch64/ProcessorBind.h`); Silicium DSC
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc`;
FD10 binary `out/SILICIUM_UEFI-windows10.fd` (95 FFS, FD10FV) parsed live
in harness. Prior lanes read: PAGETBL §4 (screen-text premise),
MEMPROT3 §3 (image-split floored claim), DXEPOST (AP1–AP8 order),
PAGEASSERT §1 (FD10 PE facts), CPUDXE §STEP18 (FD10 policy zero).
`acpi/EFIERR-AUDIT.md` (DxeMain sibling) **absent at snapshot** (glob
0 hits) — this lane owns the image-load attribute path only.

## Verdict

- **Failure modelled-unreachable on FD10.** The `:339` assert needs a
  `CoreSetMemorySpaceAttributes`/`gCpu->SetMemoryAttributes` error; every
  operand on the FD10 path is page-aligned, caps already cover the final
  attributes, the GCD range always exists, and the only remaining codes
  are pool/table OOM (conventional-memory margin >7.5 MB, PAGETBL §4).
- **Pre-CpuArch images (AP0–AP6) never call it on FD10.** Settings HOB
  absent ⇒ `gDxeMps` zeroed ⇒ policy `DO_NOT_PROTECT` ⇒
  `ClearAccessAttributesFromMemoryRange` returns `EFI_NOT_READY`
  (ignored). Not deferred: both notify-time applies are inert at
  policy 0. **AP7+ images do call it once per load** (attributes 0).
- **Alignment gate never runs on FD10** (same DO_NOT branch returns
  before `CreateImagePropertiesRecord`), and would pass anyway:
  FD10 SA = `0x1000` (BS/EnvDxe) / `0x10000` (RT trio), all ≥ compiled
  required `0x1000`. No GenFv constant sets PE SA — DSC linker
  `/ALIGN` flags do (§3).

## 1. Call chain (per driver load during dispatch, W0+)

```
CoreDispatcher (Dispatcher.c:400)
  scheduled-queue drain (:441-496)
    DEBUG_INFO "Loading driver %g\n" (:455)
    CoreLoadImage (FALSE, gDxeCoreImageHandle, FvFileDevicePath,...) (:456-463)
      -> CoreLoadImageCommon (Image.c:1582 -> :1173)
           CoreLoadPeImage (:1420)
             NumberOfPages = EFI_SIZE_TO_PAGES (Size)            (Image.c:693)
             ImageAddress = align_up(ImageAddress, SA)           (Image.c:778-780)
             PeCoffLoaderLoadImage / RelocateImage               (Image.c:786,809)
             DEBUG_INFO|LOAD "Loading driver at 0x.. EntryPoint=0x.. <Pdb>.efi\n"
                                                                 (Image.c:867-913)
           install LoadedImageDevicePath                         (Image.c:1476-1481)
           ProtectUefiImage (&Image->Info, LoadedImageDevicePath)  (Image.c:1501)
             error -> goto Done -> CoreUnloadAndCloseImage        (Image.c:1502-1504,1527-1531)
    CoreStartImage (ImageHandle)  -- entry runs AFTER protection (Dispatcher.c:520)
```

DxeCore itself: `ProtectUefiImage (&Image->Info, ...)` at `Image.c:279`
(before dispatch), `EFI_NOT_READY` mapped to `EFI_SUCCESS` (`:282`).

Protection internals (`ProtectUefiImage`, `MemoryProtection.c:491-639`,
live MU path from `:566`; `:501-565` is commented-out legacy):

- Entry DEBUG_INFO `"%a - 0x%x\n"` + `"  - 0x%016lx - 0x%016lx\n"`
  (`:566-567`, LoadedImage ptr, base, size).
- `DO_NOT_PROTECT` (`:571-577`, the FD10 branch): `ClearAccessAttributes-
  FromMemoryRange (base & ~EFI_PAGE_MASK, ALIGN_VALUE(size, EFI_PAGE_SIZE))`
  (`MemoryProtectionSupport.c:1801-1831`) → if `gCpu==NULL` return
  `EFI_NOT_READY` (`:1809-1811`, caller ignores) else
  `CoreGetMemorySpaceDescriptor` + `SetUefiImageMemoryAttributes (..., 0)`
  (`:1823-1827`); then `CreateNonProtectedImagePropertiesRecord` (`:576`).
- Policy-on (`:592-622`): `CreateImagePropertiesRecord (..., &RequiredAlignment, ...)`
  (`:595`) → insert (`:599-608`) → **`if (gCpu != NULL)`
  `SetUefiImageProtectionAttributes (ImageRecord)`** (`:617-619`) →
  `SetUefiImageProtectionAttributes` (`:373-439`): data = `EFI_MEMORY_XP`
  (`:405-409`, tail `:431-435`), code = `EFI_MEMORY_RO` (`:415-419`), each a
  `SetUefiImageMemoryAttributes` call. Alignment-failure fallback
  (`PROTECT_IF_ALIGNED_ELSE_ALLOW`): Clear + NonProtected + SUCCESS
  (`:629-636`); `PROTECT_ELSE_RAISE_ERROR`: return error (`:638`).

`SetUefiImageMemoryAttributes` (`MemoryProtection.c:249-365`) loop
(`while (CurrentAddress < BaseAddress + Length)`, `:269`): per GCD
descriptor, `CurrentLength = min(ImageEnd, DescEnd) - CurrentAddress`
(`:287-291`); `FinalAttributes = (Desc.Attributes & ~EFI_MEMORY_ACCESS_MASK)
| (Attributes & EFI_MEMORY_ATTRIBUTE_MASK)` (`:294`).

## 2. Pre-CpuArch behaviour + failure conditions

### Pre-CpuArch (AP0 DxeCore, AP1 PcdDxe, AP2 EnvDxe, AP3 RSC-RT,
AP4 StatusHandler, AP5 RuntimeDxe, AP6 ArmCpuDxe itself — its load
precedes its entry installing CpuArch at `CpuDxe.c:433-440`, DXEPOST §AP6)

Header design (`MemoryProtection.c:15-18`): *"If the CpuArch protocol is
not installed yet, the DxeCore enqueues the protection request. Once the
CpuArch is installed, the DxeCore dequeues…"*. Mechanism in code:
record inserted at load (`:599-608`), apply skipped by the `gCpu != NULL`
guard (`:617`); at CpuArch install, `GenericProtocolNotify` sets `gCpu`
(`DxeProtocolNotify.c:23,143-145`) and
`MemoryProtectionCpuArchProtocolNotify` (`:1104`, registered `:1416-1433`)
runs `InitializePageAttributesForMemoryProtectionPolicy` (`:1135`;
`MemoryProtectionSupport.c:1682`, populated-map apply loop
`SetUefiImageMemoryAttributes` at `:1759-1763`), then — only if
`ImageProtectionPolicy.Data != 0` (`:1144-1147`) — re-calls
`ProtectUefiImage` for every LoadedImage handle (`:1160-1180`).

**On FD10 both deferred applies are inert**, so pre-Cpu images are
skipped outright: policy is `DO_NOT_PROTECT` for every image (HOB
absent → `ZeroMem (&gDxeMps, ...)` `DxeMemoryProtectionHobLib.c:298` →
`GetProtectionPolicyFromImageType` returns DO_NOT `:155-165`;
`IsEnhancedMemoryProtectionActive` is TRUE (`MPSupport.c:24` `= TRUE`)
but gates nothing here). The DO_NOT branch's Clear returns
`EFI_NOT_READY` before any `SetUefiImageMemoryAttributes`; at notify,
STEP18 attributes are 0 for every type (CPUDXE §STEP18) so the
populated-map loop skips (`Attribute == 0`, `MPSupport.c:1758`), and
the per-image loop is gated off (`:1144`). AP7+ (ArmGicDxe onward)
reach `SetUefiImageMemoryAttributes(..., 0)` once per load via Clear.

### Failure conditions inside `SetUefiImageMemoryAttributes` (`:249-365`)

| # | Site | Return codes (source) | FD10 reachability |
|---|---|---|---|
| 1 | `CoreGetMemorySpaceDescriptor` fail → DEBUG `:274` + ASSERT `:279`, **return** | `EFI_NOT_FOUND` (`Gcd.c:1670-1671`) | **No.** GCD partitions `[0, 2^bits)` (template, PAGEASSERT §2); image pages are allocated SystemMemory — descriptor always exists |
| 2 | Caps insufficient → `CoreSetMemorySpaceCapabilities` (`:300`) fail → DEBUG `:310` + ASSERT `:317`, **continues** | `INVALID_PARAMETER` (len0 `:765`, unaligned `:881`), `UNSUPPORTED` (search `:787`, caps⊉attrs `:890`), `OUT_OF_RESOURCES` (top/bottom pool `:904-906`) | **No.** `FinalAttributes` (cache kept, access cleared, attr-mask ∅ for Clear path) ⊆ descriptor attrs ⊆ caps ⇒ branch `:299` normally skipped; lengths aligned |
| 3 | `CoreSetMemorySpaceAttributes` (`:323`) fail → DEBUG **failed-on** `:332` + ASSERT **`:339`** ← target photo | `INVALID_PARAMETER` (len0, RUNTIME+unaligned `Gcd.c:864-868`), `UNSUPPORTED` (search `:787`, caps⊉Final `:871-874`), `OUT_OF_RESOURCES` (`:906`), `EFI_NOT_AVAILABLE_YET` (`gCpu==NULL` `:936-937`), downstream `gCpu->SetMemoryAttributes` codes | **No** (modelled). Aligned base/length (see §3 + GCD-clipped `CurrentLength` aligned on FD10); caps covered by #2; `NOT_AVAILABLE_YET` gated out (all per-load callers are `gCpu`-gated; Clear returns earlier); Cpu side below |
| 3a | └ `CpuSetMemoryAttributes` (`CpuMmuCommon.c:246`), via `CoreConvertSpace` (`Gcd.c:939-944`) | `UNSUPPORTED` base unaligned `SIZE_4KB` (`:264-267`); length unaligned only warns in SetGcd path (`:105-111`) | **No.** `CurrentAddress` = page alloc base + descriptor-clipped advances, aligned |
| 3b | └ └ `ArmSetMemoryAttributes` → `UpdateRegionMapping` (`ArmMmuLibCore.c:661,504`) | `INVALID_PARAMETER` `(RegionStart\|RegionLength) & MASK` (`:517-525`), attr-mask combos (`:686,696`, mask=0 here); `OUT_OF_RESOURCES` table `AllocatePages(1)` NULL (`:362-365`, DXE `UefiMemoryAllocationLib` = all conventional memory) | **No** absent OOM (PAGETBL margin). Sole realistic code if memory were exhausted |
| 4 | Zero-attr direct `gCpu->SetMemoryAttributes(...,0)` (`:347`, only when Final access+cache == 0) fail → DEBUG `:351` + ASSERT `:357` | same Cpu/Arm codes as 3a/3b | **No.** Image SystemMemory descriptors carry WB cache bits ⇒ `FinalAttributes != 0` ⇒ branch `:342` not taken on FD10 image ranges |
| 5 | Alignment gate (separate path, policy-on only): `CreateImagePropertiesRecord` SA check (`IPRLib.c:1081`) → `EFI_ABORTED` (`:1089`) | aligned-fallback → SUCCESS (`MP:629-636`); raise-error → load aborted/unloaded (`MP:638`, `Image.c:1501-1531`) | **Gate never executes on FD10** (DO_NOT returns at `:577` before `:595`); would pass anyway (§3) |

Overlap: not a failure source — the loop clips to each descriptor
(`:287-291`) and advances (`:363`); adjacent/overlapping GCD entries
just iterate. Misaligned section: handled by gate #5 (policy-on) or
ignored (FD10 DO_NOT); loader itself imposes no 4K floor (§3).

## 3. FD10 image alignment evidence

**No GenFv constant sets PE `SectionAlignment`.** SA is a linker
property of the built `.efi`: Silicium DSC ClangPDB `/ALIGN` flags
(`SiliciumPkg.dsc.inc:17-20`) — `DXE_CORE, DXE_DRIVER, UEFI_DRIVER,
UEFI_APPLICATION: /ALIGN:0x1000`; `DXE_RUNTIME_DRIVER: /ALIGN:0x10000`;
SEC/MM: `/ALIGN:0x1000 /FILEALIGN:0x1000`. GenFds only *reads* the
built PE SA to set FFS file alignment (`FfsInfStatement.py:811-816`);
GenFv host code mirrors SA align-up (`GenFvInternalLib.c:3690`) and
checks SA==FileAlignment (`:3575`). Kernel of truth in the "GenFv 4K"
premise: those `/ALIGN` flags, not GenFv.

**Loader handling (no floor):** `BasePeCoff` copies SA from the PE
header (`BasePeCoff.c:314` PE32 / `:436` PE32+); `Image.c` adds SA
slack to the allocation only if `SA > EFI_PAGE_SIZE` (`:687-691`),
`NumberOfPages = EFI_SIZE_TO_PAGES (Size)` (`:693`), then
`ImageAddress = align_up(ImageAddress, SA)` (`:778-780`, non-TE).
The 4K floor lives one layer up: `CreateImagePropertiesRecord`
requires `SA & (RequiredAlignment - 1) == 0` (`IPRLib.c:1081`),
`CodeSegmentSize = ALIGN_VALUE(VirtualSize, SA)` (`:1137`),
`ImageSize = ALIGN_VALUE(ImageSize, EFI_PAGE_SIZE)` (`:1161`).

**Required alignment** (`GetMemoryProtectionSectionAlignment`,
`MP:451-479`): BSCode/LoaderCode → `EFI_PAGE_SIZE` (`:469,474`);
RTCode → `RUNTIME_PAGE_ALLOCATION_GRANULARITY` (`:461`) = **`0x1000`
compiled on FD10** (DSC `:14` `-D __DEPRECATED_AARCH64_4K_RUNTIME_
GRANULARITY` + `ProcessorBind.h:166`) vs `0x10000` header default
(`:168`).

**Measured FD10 PE32** (harness live parse; SA/BOC/SoI/subsys;
subsys 11=BS_DRIVER, 12=RT_DRIVER, `PeImage.h:25-26`):

| Image (AP) | SA | BaseOfCode | SizeOfImage | Subsys | Default-RT-req (0x10000) pass? |
|---|---|---|---|---|---|
| DxeCore (AP0) | 0x1000 | 0x2000 | 0x94000 | 11 | n/a (BS req 0x1000) |
| PcdDxe (AP1) | 0x1000 | 0x2000 | 0x71000 | 11 | n/a |
| EnvDxe (AP2) | 0x1000 | 0x1000 | 0x10000 | **12 (RT)** | **No** — would `EFI_ABORTED` under default req; passes compiled 0x1000, and gate never runs (policy 0) |
| RSC-RT (AP3) | 0x10000 | 0x10000 | 0x6A0000 | 12 | Yes |
| StatusHandler (AP4) | 0x10000 | 0x10000 | 0x690000 | 12 | Yes |
| RuntimeDxe (AP5) | 0x10000 | 0x10000 | 0x6A0000 | 12 | Yes |
| ArmCpuDxe (AP6) | 0x1000 | 0x2000 | 0x77000 | 11 | n/a |
| ArmGicDxe (AP7) | 0x1000 | 0x2000 | 0x88000 | 11 | n/a |
| MetronomeDxe (AP8) | 0x1000 | 0x2000 | 0x6D000 | 11 | n/a |

All section VAs 4K-aligned, all code-section VAs SA-aligned,
`ALIGN(VirtualSize, SA)` page-aligned (harness, live).

**MEMPROT3 floored claim — verified on this path.** MEMPROT3 §3:
STEP12 `SplitTable` runs after STEP10 FillIn; PE code-segment size is
`ALIGN_VALUE(VirtualSize, SectionAlignment)`, ImageSize page-rounded,
split points page-rounded. Here the same records drive
`SetUefiImageProtectionAttributes`: `CodeSegmentBase = ImageBase + VA`
(`IPRLib.c:1134`) with measured VA SA-aligned, size
`ALIGN_VALUE(VirtualSize, SA)` (`:1137`) page-aligned iff SA is a
page multiple — true for all 9 FD10 images above. The flooring is in
the IPRLib record layer, not the loader (loader align-up is to raw
SA, `:778-780`).

## 4. Screen text exact (both lines) + predecessors

Line 1 — DEBUG_ERROR (`MemoryProtection.c:330-338`), format
`"%a failed on %llx of length %llx with attributes %llx - %r\n"`
(`__func__` = `SetUefiImageMemoryAttributes`):

```
SetUefiImageMemoryAttributes failed on <addr> of length <len> with attributes <attr> - <Status>
```

Line 2 — `ASSERT_EFI_ERROR (Status);` (`:339`):

```
ASSERT [DxeCore] MemoryProtection.c(339): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
```

No `Length` expression in line 2 — `length` in line 1 is a printed
operand. Both FD10 DxeCore PE strings verified exactly once by
harness: failed-on format @PE+0x1FB08, assert expr (dedup-shared
with `:279/:317/:357`; the `(339)` line distinguishes). Sibling
discriminators in the same function: GetDescriptor format (`:274`,
ASSERT `:279`), caps format @PE+0x22140 (`:310`, ASSERT `:317`,
continues), page-table format (`:351`, ASSERT `:357`).

Predecessors, in order, per load (all DEBUG_INFO; FD10 mask includes INFO):

1. `Loading driver <FFS-GUID>` — Dispatcher `:455`
   (`"Loading driver %g\n"`, PE @0x1FC98).
2. `Loading driver at 0x<base> EntryPoint=0x<entry> <PdbName>.efi` —
   loader `Image.c:867-913` (format `"Loading driver at 0x%11p
   EntryPoint=0x%11p "`, PE @0x1EB10; PDB-derived `.efi` name `:910`).
   **This is the image-name print**; it fires inside
   `CoreLoadPeImage`, before `ProtectUefiImage` (`Image.c:1501`).
3. `ProtectUefiImage - 0x<LoadedImage*>` / `  - 0x<base> - 0x<size>` —
   `MemoryProtection.c:566-567`.

Then line 1, then line 2. Nothing else prints between (3) and the
failure except DEBUG_VERBOSE per-descriptor (`:296`, normally off).
For the notify-time variant the same two lines fire during ArmCpuDxe's
entry (CpuArch install signals notify synchronously) — on FD10 that
variant is inert (§2), so an FD10 photo with these lines in-order
after a `Loading driver at …` line implicates the per-load Clear path
(AP7+) with a live GCD/Cpu error outside the modelled state.

## 5. Harness / seed / logs / cleanup

- `scripts/test-imgattr.py` (stdlib only): live-source exact-line
  tokens (§1/§2 sites, HobLib zeroing, ProcBind both branches, DSC
  `/ALIGN` + deprecated macro; labelled fallback per file) + FD10
  binary (DxeCore failure/predecessor strings exactly once at
  recorded offsets; 9 PE headers SA/BOC/SoI/subsys == embedded,
  section/code VA alignment live, compiled-required simulation).
  **139 checks PASS rc=0:** `logs/phase-imgattr-harness.log`.
  Probe logs: `logs/phase-imgattr-probe.log`, `-probe2.log`.
- Seed `--seed`: tmp copy `tmp/phase-imgattr/seed/MemoryProtection.c`,
  alignment constant flipped `SectionAlignment = EFI_PAGE_SIZE;` →
  `= 0x800;` (×2) → **FAIL rc=1**, exactly the required-alignment
  token check (`logs/phase-imgattr-seed.log`). `--mp-c PATH`
  overrides the MP source read.
- Post-cleanup rerun PASS (`logs/phase-imgattr-harness-postclean.log`);
  scratch lived only in `tmp/phase-imgattr/`, deleted before finish
  (`logs/phase-imgattr-cleanup.log`).
