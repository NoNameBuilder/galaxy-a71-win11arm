# WINLOADPROT1 audit — SetWinloadProtection region source (live read)

Lane WINLOADPROT1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-winloadprot1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-winloadprot1-*.log`.
LIVE trees read-only (hash spots pinned in harness).

Paths (LIVE = `/home/signalss/a71/uefi`):
- `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/MemoryAttribute.c` (55 lines) — impl
- `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c` (199 lines) — hook callers
- `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.h` (40 lines) — decl :32
- `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c` (223 lines) — region globals def/assign
- `Mu_Basecore/MdePkg/Include/Protocol/MemoryAttribute.h` (139 lines) — protocol typedefs/struct
- `Mu_Basecore/ArmPkg/Drivers/CpuDxe/MemoryAttribute.c` (272 lines) — protocol producer defs
- `Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuDxe.c` (497 lines) — conditional install :447-453

## Verdict

`WINLOADPROT-REGION-NAMED` — `SetWinloadProtection (IN BOOLEAN Enable)`
(MemoryAttribute.c:27-46; name :28) applies `EFI_MEMORY_RO` over
**file-scope extern globals** `mWinloadBase`..`mWinloadEnd`
(MemoryAttribute.c:24-25; defined Winload.c:22-23, assigned Winload.c:42-43
from PE `.text` section), size derived in-function at :41. No local
region, no locate call for the region (locate is only for the protocol
pointer, :52). Both hooks call it `FALSE` (unprotect) then `TRUE`
(reprotect): KepAllocatePagesHook:92/:102, KepExitBootServicesHook:139/:149.
`Set/ClearMemoryAttributes` have **no body in the KEP lib** (call-only
:44-45); producer defs are ArmPkg CpuDxe `MemoryAttribute.c:146/:210`
-> `ArmSetMemoryAttributes` :175/:265, struct :268-272, installed only
conditionally (CpuDxe.c:447-453).

Function + caller table:

| site | span | arg | between |
|---|---|---|---|
| `MemoryAttribute.c:28 SetWinloadProtection` | :27-46 | `Enable ? Set…RO` :44 / `: Clear…RO` :45 | — |
| `KernelErrataPatcherLib.c:62 KepAllocatePagesHook` | :60-108 | `FALSE` :92 → `TRUE` :102 | `ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);` :99 |
| `KernelErrataPatcherLib.c:112 KepExitBootServicesHook` | :110-157 | `FALSE` :139 → `TRUE` :149 | `PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);` :146 |

## Task 1 — SetWinloadProtection full span :27-46 (live)

Span: `EFI_STATUS` :27, name :28, `{` :29, `}` :46 (20 lines).
Region source kind: **extern globals, not params/locals/locate**.
Protocol pointer is the only located global (`STATIC … *mMemoryAttributeProtocol;` :19,
`LocateMemoryAttributeProtocol` :49-55, call :52).

```
19: STATIC EFI_MEMORY_ATTRIBUTE_PROTOCOL *mMemoryAttributeProtocol;
24: extern EFI_PHYSICAL_ADDRESS mWinloadBase;
25: extern EFI_PHYSICAL_ADDRESS mWinloadEnd;
27: EFI_STATUS
28: SetWinloadProtection (IN BOOLEAN Enable)
29: {
41:   UINTN WinloadLength = ALIGN_VALUE ((mWinloadEnd - mWinloadBase), EFI_PAGE_SIZE);
44:   return Enable ? mMemoryAttributeProtocol->SetMemoryAttributes   (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO)
45:                 : mMemoryAttributeProtocol->ClearMemoryAttributes (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO);
46: }
```

Base = `mWinloadBase` (arg2 both branches :44-45); size = `WinloadLength`
:41 = `ALIGN_VALUE ((mWinloadEnd - mWinloadBase), EFI_PAGE_SIZE)` — end
exclusive, page-aligned up. No other region arithmetic in function.

Guards / branches (live):

```
31:   if (mMemoryAttributeProtocol == NULL) {
32:     return EFI_SUCCESS;
36:   if (mWinloadBase == 0 || mWinloadEnd == 0) {
37:     return EFI_INVALID_PARAMETER;
```

- `Enable==TRUE` → :44 `SetMemoryAttributes(…, mWinloadBase, WinloadLength, EFI_MEMORY_RO)` = reprotect/RO-on.
- `Enable==FALSE` → :45 `ClearMemoryAttributes(…, mWinloadBase, WinloadLength, EFI_MEMORY_RO)` = unprotect/RO-off.
- Single ternary `return` :44-45; status propagated verbatim to caller.
- NULL protocol → silent `EFI_SUCCESS` no-op :31-33; zero range → `EFI_INVALID_PARAMETER` :36-38.

Upstream assignment of the globals (Winload.c, same lib):

```
22: EFI_PHYSICAL_ADDRESS mWinloadBase = 0;
23: EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;
37:     if (AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text", EFI_IMAGE_SIZEOF_SHORT_NAME) != 0) {
42:     mWinloadBase = Base + SectionHeader[i].VirtualAddress;
43:     mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;
163:   if (AsciiStriCmp (EntryExportName, "winload.sys") == 0) {
165:     return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;
```

So region = Winload PE image base + `.text` section `VirtualAddress`,
length `SizeOfRawData` (GetTextMemory :27-49); set only on
`IsWinloadMemory` export-name match :163-165. Declared in header:
`SetWinloadProtection (IN BOOLEAN Enable);` KernelErrataPatcherLib.h:32.

## Task 2 — hook callers (live)

`KepExitBootServicesHook` span :110-157 (`EFI_STATUS` :110, `EFIAPI` :111,
name :112, params :113-114, `exit:` :154, close :157). Calls
`SetWinloadProtection (FALSE)` :139 then `(TRUE)` :149:

```
128:   if (mWinloadBase == 0 || mWinloadEnd == 0) {
139:   Status = SetWinloadProtection (FALSE);
141:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
142:     goto exit;
146:   PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);
149:   Status = SetWinloadProtection (TRUE);
151:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
156:   return gBS->ExitBootServices (ImageHandle, MapKey);
```

`KepAllocatePagesHook` span :60-108 (name :62, params :63-66, close :108).
Winload token lines (≤10 quoted):

```
89:   DEBUG ((EFI_D_WARN, "[KEP] Winload .text Memory Range = 0x%p - 0x%p\n", mWinloadBase, mWinloadEnd));
91:   // Unprotect Winload .text Section
92:   Status = SetWinloadProtection (FALSE);
94:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);
101:  // Reprotect Winload .text Section
102:  Status = SetWinloadProtection (TRUE);
104:    DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
```

Token literals are `FALSE`/`TRUE` directly (no variable) at all four
sites (:92/:102, :139/:149). AllocatePages hook enters only after
`KepParseAllocatedMemory` TRUE (:77-79, helper :32-58 records
`EfiLoaderCode` ranges :43, `IsWinloadMemory` :52) — which is what sets
the globals above before :89 prints them.

## Task 3 — Set/ClearMemoryAttributes definitions (scoped grep)

Scopes: KEP lib dir (6 files) — only hits MemoryAttribute.c:44-45
(protocol-pointer calls, no def body there); protocol header
`Mu_Basecore/MdePkg/Include/Protocol/MemoryAttribute.h`; producer dir
`Mu_Basecore/ArmPkg/Drivers/CpuDxe/`. Defs **found** (not NO-DEF-IN-TREE
in producer scope; `NO-DEF-IN-KEPLIB` only):

Protocol decl (MemoryAttribute.h):

```
53: (EFIAPI *EFI_SET_MEMORY_ATTRIBUTES)(
92: (EFIAPI *EFI_CLEAR_MEMORY_ATTRIBUTES)(
135:   EFI_SET_MEMORY_ATTRIBUTES      SetMemoryAttributes;
136:   EFI_CLEAR_MEMORY_ATTRIBUTES    ClearMemoryAttributes;
```

Producer bodies (ArmPkg CpuDxe/MemoryAttribute.c) — RO application ≤10:

```
146: SetMemoryAttributes (
162:   if ((Length == 0) ||
163:       ((Attributes & ~(EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP)) != 0))
175:   return ArmSetMemoryAttributes (BaseAddress, Length, Attributes, Attributes);
210: ClearMemoryAttributes (
231:   if ((Length == 0) ||
232:       ((Attributes & ~(EFI_MEMORY_RO | EFI_MEMORY_RP | EFI_MEMORY_XP)) != 0))
265:   return ArmSetMemoryAttributes (BaseAddress, Length, 0, Attributes);
268: EFI_MEMORY_ATTRIBUTE_PROTOCOL  mMemoryAttribute = {
270:   SetMemoryAttributes,
271:   ClearMemoryAttributes
```

Set passes `(Attrs,Attrs)` (set-mask, clear-mask) :175; Clear passes
`(0,Attributes)` :265 — so `EFI_MEMORY_RO` from :44 sets RO bit,
from :45 clears RO bit, via `ArmSetMemoryAttributes`. Both validate
Length!=0 + attrs ⊆ RO|RP|XP :162-163/:231-232, `EFI_INVALID_PARAMETER`.

Install is policy-gated (CpuDxe.c):

```
437:                   // &gEfiMemoryAttributeProtocolGuid, // MU_CHANGE - Only install Memory Attributes on policy
447:   if (gDxeMps.InstallMemoryAttributeProtocol) {
450:                     &gEfiMemoryAttributeProtocolGuid,
451:                     &mMemoryAttribute,
```

Unconditional install commented out :437-438; real install :448-453
only if `InstallMemoryAttributeProtocol`. If unset, KEP locate (:52)
leaves pointer NULL → SetWinloadProtection silent SUCCESS no-op :31-33.

Boot priority: producer CpuDxe installs (when policy) at DXE driver
init, long before KEP ReadyToBoot hooks arm (KEPHAND1); hooks then
unprotect/patch/reprotect around Winload allocation / ExitBootServices.

## UNRESOLVED / gaps

- Runtime: `InstallMemoryAttributeProtocol` policy value in built
  image, whether protocol present when hooks fire, whether globals
  non-zero — no device log/Pcd dump in scope (CAPS). Source only.
- `ArmSetMemoryAttributes` body (AArch64 MMU bit programming) not
  chased; only protocol-layer validation/application quoted.
- Other `EFI_MEMORY_ATTRIBUTE_PROTOCOL` producers outside scoped dirs
  not enumerated; ArmPkg CpuDxe is the in-tree producer found scoped.

## Harness

`scripts/test-winloadprot1.py` (stdlib): pinned sha+len+lines for
MemoryAttribute.c/KernelErrataPatcherLib.c/.h/Winload.c/MemoryAttribute.h/
CpuDxe MemoryAttribute.c/CpuDxe.c; live asserts :24-25 externs, :28 sig,
:31-38 guards, :41 length, :44-45 RO ternary, :52 locate, Winload.c
:22-23/:42-43/:163-165, hook sigs/closes + FALSE/TRUE sites :92/:102/
:139/:149 + patch lines :99/:146, protocol :53/:92/:135-136, producer
:146/:162-163/:175/:210/:231-232/:265/:268-271, install :437/:447-451,
audit tokens. `--seed` flips `S` of `SetWinloadProtection` in tmp copy
(`tmp/phase-winloadprot1/seed-ma.c`, removed by harness) → pinned sha
FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-winloadprot1-harness.log` (PASS rc0),
`logs/phase-winloadprot1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-winloadprot1/` deleted after runs and verified absent
(`logs/phase-winloadprot1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-winloadprot1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-winloadprot1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
