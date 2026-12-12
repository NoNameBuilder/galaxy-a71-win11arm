# KEPHAND1 audit — KernelErrataPatcherLib handler list (live read)

Lane KEPHAND1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-kephand1/` (deleted at end, verified absent). Logs:
`logs/phase-kephand1-*.log`. LIVE tree read-only (hash spots pinned in
harness). Prior anchors: RFSPROT1-AUDIT.md (KEP source quotes: `[KEP]`
×5, handlers :62/:112, impl `MemoryAttribute.c:28`) + RFS1-AUDIT.md
(BdsDxe PE KEP strings: `[KEP] Failed to Unprotect Winload .text
Section! Status = %r` @`0x56840`, `[KEP] Failed to Reprotect Win…`
(trunc.) @`0x56880`, window `[0x5679d:0x5689d]`).

Lib dir (exact, LIVE = `/home/signalss/a71/uefi`, 6 files):
`Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/`
`KernelErrataPatcherLib.c` (199 lines, 5243 B),
`MemoryAttribute.c` (55 lines, 1445 B),
`KernelErrataPatcherLib.inf` (40 lines, 916 B),
`KernelErrataPatcherLib.h` (40 lines, 686 B), `Winload.c`, `Winload.h`.

## Verdict

`KEPHAND-HANDLERS-NAMED` — two gBS hooks in `KernelErrataPatcherLib.c`:
`KepAllocatePagesHook (` :62 (AllocatePages intercept, Winload-detect →
unprotect/patch `ApplyPlatformErrataPatches`/reprotect) and
`KepExitBootServicesHook (` :112 (ExitBootServices intercept, zero-range/
shellcode guards → unprotect/patch `PatchWinloadTransferToKernel`/
reprotect → original EBS). Both call `SetWinloadProtection`
(`MemoryAttribute.c:28`, `Enable ? SetMemoryAttributes(…EFI_MEMORY_RO) :
ClearMemoryAttributes(…EFI_MEMORY_RO)` :44-45 over `mWinloadBase`..
`mWinloadEnd`). No protocol is installed (`InstallProtocol` ×0 lib-wide):
the INF constructor (below) registers a ReadyToBoot event whose handler
assigns the gBS function pointers directly (:170-171).

## Task 1 — handler table (:62 / :112, live quoted)

Helper `KepParseAllocatedMemory` (:32-58), used only by :62 handler:
`if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES)`
:43 records the range; returns TRUE iff any saved range satisfies
`IsWinloadMemory (LoaderBase[i], LoaderEnd[i])` :52.

`KepAllocatePagesHook` — `EFI_STATUS` :60, `EFIAPI` :61, name :62,
params :63-66 (`Type`/`MemoryType`/`Pages`/`*Memory`), close `}` :108.
Conditions/flow (18 quoted lines):

```
71:   Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);
72:   if (EFI_ERROR (Status)) {
73:     return Status;
77:   if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType)) {
78:     return EFI_SUCCESS;
82:   gBS->AllocatePages = mOrigAllocatePages;
85:   gBS->Hdr.CRC32 = 0;
86:   gBS->CalculateCrc32 (gBS, sizeof (EFI_BOOT_SERVICES), &gBS->Hdr.CRC32);
89:   DEBUG ((EFI_D_WARN, "[KEP] Winload .text Memory Range = 0x%p - 0x%p\n", mWinloadBase, mWinloadEnd));
92:   Status = SetWinloadProtection (FALSE);
93:   if (EFI_ERROR (Status)) {
94:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
95:     return EFI_SUCCESS;
99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);
102:   Status = SetWinloadProtection (TRUE);
104:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
107:   return EFI_SUCCESS;
```

`KepExitBootServicesHook` — `EFI_STATUS` :110, `EFIAPI` :111, name :112,
params :113-114 (`ImageHandle`/`MapKey`), close `}` :157. Conditions:

```
121:   gBS->ExitBootServices = mOrigExitBootServices;
124:   gBS->Hdr.CRC32 = 0;
125:   gBS->CalculateCrc32 (gBS, sizeof (EFI_BOOT_SERVICES), &gBS->Hdr.CRC32);
128:   if (mWinloadBase == 0 || mWinloadEnd == 0) {
129:     goto exit;
133:   GetPlatformShellCode (&ShellCode, &ShellCodeSize);
134:   if (ShellCode == NULL || ShellCodeSize == 0) {
135:     goto exit;
139:   Status = SetWinloadProtection (FALSE);
140:   if (EFI_ERROR (Status)) {
141:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
142:     goto exit;
146:   PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);
149:   Status = SetWinloadProtection (TRUE);
151:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
154: exit:
156:   return gBS->ExitBootServices (ImageHandle, MapKey);
```

Asymmetry: :62 unprotect-failure returns `EFI_SUCCESS` without patching
(:95); :112 unprotect-failure `goto exit` skips patch, still delegates
original EBS (:142→:156). Reprotect failure in both is DEBUG-only,
flow continues to success/delegate.

## Task 2 — `SetWinloadProtection` impl + token counts

`MemoryAttribute.c:28 SetWinloadProtection (IN BOOLEAN Enable)` (±20:
:8-48). Guards: `mMemoryAttributeProtocol == NULL` → `return
EFI_SUCCESS;` silent no-op (:31-33); `mWinloadBase == 0 ||
mWinloadEnd == 0` → `EFI_INVALID_PARAMETER` (:36-38). Length:
`UINTN WinloadLength = ALIGN_VALUE ((mWinloadEnd - mWinloadBase),
EFI_PAGE_SIZE);` :41. Core:

```
44:   return Enable ? mMemoryAttributeProtocol->SetMemoryAttributes   (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO)
45:                 : mMemoryAttributeProtocol->ClearMemoryAttributes (mMemoryAttributeProtocol, mWinloadBase, WinloadLength, EFI_MEMORY_RO);
```

So `TRUE`=reprotect (set RO), `FALSE`=unprotect (clear RO).
`LocateMemoryAttributeProtocol()` :49-55 does
`gBS->LocateProtocol (&gEfiMemoryAttributeProtocolGuid, NULL,
(VOID *)&mMemoryAttributeProtocol);` :52 — consumed, not installed.

Token counts (substring occurrences, live actuals; `[KEP]` lines listed):

| token | KernelErrataPatcherLib.c | MemoryAttribute.c |
|---|---|---|
| `[KEP]` | **5** (:89,:94,:104,:141,:151) | 0 |
| `KEP` | 5 (same) | 0 |
| `Unprotect` | **4** (:91,:94,:138,:141) | 0 |
| `Reprotect` | **4** (:101,:104,:148,:151) | 0 |
| `Unprotect Winload` | 4 | 0 |
| `Reprotect Winload` | 4 | 0 |
| `Winload` | **27** (23 lines :25…:151) | **14** (9 lines :22…:45) |
| `SetWinloadProtection` | 4 (:92,:102,:139,:149) | 1 (def :28) |
| `InstallProtocol` | 0 | 0 |

KEP-token lines exist only in `KernelErrataPatcherLib.c`; the impl file
has no `[KEP]`/`Unprotect`/`Reprotect` string at all (its RO semantics
are `Set/ClearMemoryAttributes` :44-45). PE pairing (RFS1): source has
2 identical Unprotect DEBUG literals (:94,:141) + 2 Reprotect (:104,:151);
FD2 BdsDxe PE shows ×1 each @`0x56840`/`0x56880` — string-merge inferred
from counts only, no disassembly (CAPS).

## Task 3 — registration (INF + constructor, no InstallProtocol)

`KernelErrataPatcherLib.inf` (live):

```
10:   BASE_NAME                      = KernelErrataPatcherLib
14:   LIBRARY_CLASS                  = KernelErrataPatcherLib|DXE_DRIVER
15:   CONSTRUCTOR                    = KernelErrataPatcherLibConstructor
18:   KernelErrataPatcherLib.c
19:   MemoryAttribute.c
20:   Winload.c
36:   gEfiMemoryAttributeProtocolGuid
```

Constructor def `KernelErrataPatcherLibConstructor (` (`.c`:183),
params :184-185. It creates the ReadyToBoot signal event:

```
191:   Status = gBS->CreateEventEx (EVT_NOTIFY_SIGNAL, TPL_CALLBACK, ReadyToBootHandler, NULL, &gEfiEventReadyToBootGuid, &ReadyToBootEvent);
192:   if (EFI_ERROR (Status)) {
193:     DEBUG ((EFI_D_ERROR, "%a: Failed to Create Ready To Boot Event! Status = %r\n", __FUNCTION__, Status));
194:     return EFI_SUCCESS;
198:   return LocateMemoryAttributeProtocol ();
```

`ReadyToBootHandler (` :161 saves originals (:166-167) then installs
hooks by direct gBS assignment (not protocol):
`gBS->AllocatePages = KepAllocatePagesHook;` :170,
`gBS->ExitBootServices = KepExitBootServicesHook;` :171, CRC32 fixup
:174-175, `CloseEvent` :178. `InstallProtocol` /
`InstallMultipleProtocolInterfaces` ×0 across all 6 lib files (live
grep). NO-CONSTRUCTOR does **not** apply: INF :15 names it explicitly.

Boot-priority read: constructor runs at DXE lib init; hooks arm only at
ReadyToBoot (end of BDS, pre-OS). The AllocatePages hook is one-shot —
it restores `gBS->AllocatePages` (:82) before patching, so only the
first Winload-matching `EfiLoaderCode` allocation triggers it. The EBS
hook restores EBS first (:121) then delegates (:156) after patching the
Winload→kernel transfer. Neither is a BootOrder actor; both intercept
boot-services calls that Windows boot relies on, at ReadyToBoot/EBS
priority — later than BdsDxe entry-time RFS protect (RFSPROT1 PBM:122).

## UNRESOLVED / gaps

- Runtime reach: whether either hook fired on hardware (Winload match,
  shellcode present, `SetWinloadProtection` protocol non-NULL) — no
  device log in scope, no disassembly (CAPS). Strings + source only.
- `IsWinloadMemory`/`ApplyPlatformErrataPatches`/
  `PatchWinloadTransferToKernel` bodies (Winload.c / ErrataPatchesLib)
  not chased; only call-site conditions quoted here.
- PE dedup (source ×2 literals/handlers → PE ×1 each @`0x56840`/
  `0x56880`) rests on counts (RFS1 window vs live source); merge
  mechanism not proven.
- Whether the lib is linked into any given DXE driver/BdsDxe image
  beyond the PE string adjacency (RFS1) — consumer linkage not chased.

## Harness

`scripts/test-kephand1.py` (stdlib): pinned sha+len+lines for
KernelErrataPatcherLib.c/MemoryAttribute.c/.inf/.h; live asserts
handler sigs :60-66/:110-114 + closes :108/:157, helper :43/:52, all
guard/restore/CRC/unprotect/patch/reprotect lines above, KEP/Winload
token counts per file (actuals), MemoryAttribute.c :28 fn + :31-38
guards + :41 length + :44-45 RO ternary + :52 LocateProtocol, INF
:10/:14/:15/:18-20/:36, constructor :183/:191/:198, ReadyToBootHandler
:166-171/:178, `InstallProtocol` ×0 lib-wide, audit tokens (incl. RFS1
PE offsets `0x56840`/`0x56880`). `--seed` flips `K` of
`KepAllocatePagesHook` in a tmp copy (`tmp/phase-kephand1/seed-kep.c`,
removed by harness) → pinned sha FAIL rc1, production untouched.
Exit 0/1/2. Runs: `logs/phase-kephand1-harness.log` (PASS rc0),
`logs/phase-kephand1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-kephand1/` deleted after runs and verified absent
(`logs/phase-kephand1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-kephand1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-kephand1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
