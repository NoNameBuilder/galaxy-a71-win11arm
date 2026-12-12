# RFSPROT1 audit — RfsProtection.c ProtectRfsSharedArea call chain (live read)

Lane RFSPROT1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/probe. Scratch only
`tmp/phase-rfsprot1/` (deleted at end, verified absent). Logs:
`logs/phase-rfsprot1-*.log`. LIVE tree read-only (hash spots pinned in
harness). Prior anchors: RFS1-AUDIT.md (FD2 BdsDxe tokens
`RFS1`/`Rfs2`/`Modify1`, orig 0/0/0, window `[0x5679d:0x5689d]`
Modify-RFS @`0x56808`) + EXITBS1-AUDIT.md (same window, KEP
Unprotect/Reprotect Winload cluster @`0x56840`/`0x56880`).

Paths (LIVE = `/home/signalss/a71/uefi`):

- `Silicon/Qualcomm/QcomPkg/Library/RfsProtectionLib/RfsProtection.c` (155 lines)
- `Silicon/Qualcomm/QcomPkg/Include/Library/RfsProtectionLib.h` (7 lines)
- `Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c` (126 lines) — "PBM"
- `Silicon/Qualcomm/QcomPkg/Include/Protocol/scm_sip_interface.h` (5806 lines)
- `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c` (199 lines) — KEP, wider hunt only

## Verdict

`RFSPROT-CALLCHAIN-NAMED` — sole caller `DeviceBootManagerBdsEntry()`
(PBM:119) calls `ProtectRfsSharedArea();` (PBM:122) unconditionally,
return discarded, before `RegisterEBSCallback();` (PBM:125).
`ProtectRfsSharedArea()` (RfsProtection.c:37-106) sends
`ScmSipSysCall(mScmProtocol, HYP_MEM_PROTECT_ASSIGN, HYP_MEM_PROTECT_ASSIGN_PARAM_ID, ParameterArray, Results)`
(:91) over region `MpssEfsRegion` (`Address`/`Length` → `IpaInfo` :66-67);
failure is DEBUG-only (:93, the PE Modify-RFS string), fallthrough to
`exit:`/`return Status` (:96-105), no abort. KEP tokens are absent
from the PBM/QcomPkg vicinity (scoped ×0, binary-only there) but
source-present wider in `KernelErrataPatcherLib.c` (`[KEP]` ×5,
Unprotect/Reprotect Winload handlers :62/:112, impl
`MemoryAttribute.c:28` `SetWinloadProtection`).

## Task 1 — ProtectRfsSharedArea, full span 37-106 (live)

Span: `EFI_STATUS` :37, `ProtectRfsSharedArea ()` :38, closing `}` :106
(70 lines inclusive). Signature has no parameters; region/state are
file-scope globals (`MpssEfsRegion` :14, `mScmProtocol` :15,
`DestinationVmList`/`DestinationVmListSize` :16-17).

Syscall table:

| element | live line |
|---|---|
| call | `Status = mScmProtocol->ScmSipSysCall (mScmProtocol, HYP_MEM_PROTECT_ASSIGN, HYP_MEM_PROTECT_ASSIGN_PARAM_ID, ParameterArray, Results);` :91 |
| syscall name/id | `HYP_MEM_PROTECT_ASSIGN` — `#define` scm_sip_interface.h:2810-2811 `TZ_SYSCALL_CREATE_SMC_ID (TZ_OWNER_SIP, TZ_SVC_MEMORY_PROTECTION, 0x16)`; doc `@smc_id 0x02000C16` :2796 |
| param id | `HYP_MEM_PROTECT_ASSIGN_PARAM_ID` :91 arg3; `#define` :2813-2818 (7 `TZ_SYSCALL_PARAM_TYPE_*`); doc `@param_id 0x00001117` :2799 |
| arg1 proto | `mScmProtocol` (STATIC global :15, set by `PrepareRfsProtection` LocateProtocol `gQcomScmProtocolGuid` :118) |
| arg4 buffer | `ParameterArray[SCM_MAX_NUM_PARAMETERS]` :42, cast `Assign = (hyp_memprot_assign_t *)ParameterArray` :52 |
| arg5 results | `Results[SCM_MAX_NUM_RESULTS]` :43 |

Region base/size arguments (packed into `ParameterArray` via `Data` pool):

```
66:   IpaInfo.IPAaddr = MpssEfsRegion.Address;
67:   IpaInfo.IPAsize = MpssEfsRegion.Length;
70:   Assign->IPAinfolist     = (UINT64)Data;
71:   Assign->IPAinfolistsize = sizeof (hyp_memprot_ipa_info_t);
74:   CopyMem ((VOID *)Assign->IPAinfolist, &IpaInfo, Assign->IPAinfolistsize);
55:   UINT32 SourceVm = AC_VM_HLOS;
77:   Assign->sourceVMlist  = (UINT64)Data + Assign->IPAinfolistsize;
78:   Assign->srcVMlistsize = sizeof (SourceVm);
81:   CopyMem ((VOID *)Assign->sourceVMlist, &SourceVm, Assign->srcVMlistsize);
84:   Assign->destVMlist     = (UINT64)Data + Assign->IPAinfolistsize + Assign->srcVMlistsize + 4;
85:   Assign->destVMlistsize = DestinationVmListSize;
88:   CopyMem ((VOID *)Assign->destVMlist, DestinationVmList, DestinationVmListSize);
58:   Data = AllocateZeroPool (sizeof (hyp_memprot_ipa_info_t) + sizeof (SourceVm) + DestinationVmListSize + 4);
```

`DestinationVmList[3]` table :22-35 = `AC_VM_HLOS`,
`AC_VM_MSS_MSA`, `AC_VM_MSS_NAV`, each `VM_PERM_R | VM_PERM_W`.
Region source (init context, same file): `LocateMemoryRegionByName
("MPSS EFS", &MpssEfsRegion);` :125 and `("MPSS_EFS", ...)` :126 in
`PrepareRfsProtection()` (:110).

Failure / success paths (live):

```
47:   if (DestinationVmList == NULL) {
48:     return EFI_NOT_READY;
59:   if (Data == NULL) {
60:     DEBUG ((EFI_D_ERROR, "%a: Failed to Allocate Memory for the Assign Data!\n", __FUNCTION__));
61:     Status = EFI_OUT_OF_RESOURCES;
62:     goto exit;
92:   if (EFI_ERROR (Status)) {
93:     DEBUG ((EFI_D_ERROR, "%a: Failed to Modify RFS Protection! Status = %r\n", __FUNCTION__, Status));
94:   }
96: exit:
98:   FreePool (DestinationVmList);
101:  if (Data != NULL) {
102:    FreePool (Data);
105:  return Status;
```

Success path: no success DEBUG, no branch — syscall success falls
through :94 → `exit:` :96, same frees (`DestinationVmList` :98,
`Data` if non-NULL :101-102), `return Status` :105. Failure path is
identical except the :93 DEBUG. Note both paths free the global
`DestinationVmList`. Early exits: no dest list → `EFI_NOT_READY`
(no DEBUG); alloc fail → :60 DEBUG + `EFI_OUT_OF_RESOURCES` + `goto exit`.

## Task 2 — call chain (live, PBM:122 ±10)

Caller vicinity PBM:112-126, live:

```
112:   }
113: 
114:   return;
115: }
116: 
117: VOID
118: EFIAPI
119: DeviceBootManagerBdsEntry ()
120: {
121:   // Protect Shared RFS Area
122:   ProtectRfsSharedArea ();
123: 
124:   // Register EBS Callback
125:   RegisterEBSCallback ();
126: }
```

Caller function: `DeviceBootManagerBdsEntry()` (PBM:117-126).
Guard: **none** — bare unconditional call :122, no `if` on
:120-122, return value discarded (VOID caller), immediately followed
by `RegisterEBSCallback();` :125.

Other callers (scoped grep, token `ProtectRfsSharedArea`):

| scope | files | hits |
|---|---|---|
| `Silicon/Qualcomm/QcomPkg` (`.c/.h/.inf/.dec/.dsc`) | 80 | **3**: decl `Include/Library/RfsProtectionLib.h:5`, def `Library/RfsProtectionLib/RfsProtection.c:38`, sole call `Library/PlatformBootManagerLib/PlatformBootManager.c:122` |

Wider one-off probe (not harness-pinned): whole LIVE excl `Build/`,
10302 `.c/.h/.inf` files → same 3 hits. Sole call site in tree.

## Task 3 — KEP / Unprotect / Reprotect / Winload source hunt

Scopes quoted, in order:

| scope | result |
|---|---|
| PBM dir `Library/PlatformBootManagerLib/` (2 files: `.c`+`.inf`) | `KEP`/`Unprotect`/`Reprotect`/`Winload` ×0 each |
| `Silicon/Qualcomm/QcomPkg` (80 files) | `[KEP]` ×0, `KEP` ×0 — **BINARY-ONLY within PBM/Bds vicinity** (no other `*Bds*`/`*BootManager*` dir under QcomPkg) |
| whole LIVE `*.c/*.h` probe (8869 files, one-off) | source-**present**: `Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c` |

Definition/handler lines (live, `KernelErrataPatcherLib.c`):

```
62: KepAllocatePagesHook (
89:   DEBUG ((EFI_D_WARN, "[KEP] Winload .text Memory Range = 0x%p - 0x%p\n", mWinloadBase, mWinloadEnd));
91:   // Unprotect Winload .text Section
92:   Status = SetWinloadProtection (FALSE);
94:     DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
99:   ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);
101:  // Reprotect Winload .text Section
102:  Status = SetWinloadProtection (TRUE);
104:    DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
112: KepExitBootServicesHook (
139:  Status = SetWinloadProtection (FALSE);
141:    DEBUG ((EFI_D_ERROR, "[KEP] Failed to Unprotect Winload .text Section! Status = %r\n", Status));
146:  PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);
149:  Status = SetWinloadProtection (TRUE);
151:    DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\n", Status));
183: KernelErrataPatcherLibConstructor (
191:  Status = gBS->CreateEventEx (..., ReadyToBootHandler, ..., &gEfiEventReadyToBootGuid, &ReadyToBootEvent);
```

Counts in that file: `[KEP]` ×5 (:89,:94,:104,:141,:151),
`Unprotect Winload` ×4 substring (2 comments + 2 DEBUG),
`Reprotect Winload` ×4, `SetWinloadProtection (FALSE)` ×2 (:92,:139),
`(TRUE)` ×2 (:102,:149). Handler impl is cross-file, same lib dir:
`MemoryAttribute.c:28 SetWinloadProtection (IN BOOLEAN Enable)`,
:44-45 `SetMemoryAttributes`/`ClearMemoryAttributes(... EFI_MEMORY_RO)`
over `mWinloadBase`..`mWinloadEnd`. `ReadyToBootHandler` (:161-171)
installs both hooks (`gBS->AllocatePages = KepAllocatePagesHook`,
`gBS->ExitBootServices = KepExitBootServicesHook`). PE note: source
has 2 identical Unprotect DEBUG literals (:94,:141) and 2 Reprotect
(:104,:151); EXITBS1 FD2 PE window shows ×1 each @`0x56840`/`0x56880`
— counts only, string-merge inferred from counts, no disassembly (CAPS).

Boot-priority read: RFS protect is BDS-entry setup (PBM:122, pre-EBS-
register :125), synchronous hypervisor assign, never BootOrder; KEP
hooks are ReadyToBoot-installed AllocatePages/ExitBootServices
intercepts that unprotect Winload `.text`, patch, reprotect — the PE
adjacency (Modify-RFS → KEP Unprotect → KEP Reprotect) is linked-BdsDxe
`DEBUG` literal ordering, not a call sequence between them.

## UNRESOLVED / gaps

- Runtime reach: whether the `HYP_MEM_PROTECT_ASSIGN` SysCall ran /
  succeeded, `MPSS EFS` region was present, or :93 ever fired — no
  device log in scope, no disassembly (CAPS). Strings + source only.
- `PrepareRfsProtection()` init path (:110-155: SCM locate :118,
  region locate :125-126, dest-list alloc :143) quoted as context
  only; its own caller/constructor registration not chased here.
- KEP PE dedup (source 2 literals → PE ×1 each) rests on counts
  (EXITBS1 window vs live source); merge mechanism not proven.
- `SetWinloadProtection` guards: NULL protocol → `EFI_SUCCESS`
  (silent no-op, MemoryAttribute.c:31-33) — KEP DEBUG fires only on
  real failure return; runtime state not in scope.

## Harness

`scripts/test-rfsprot1.py` (stdlib): pinned sha+len+lines for
RfsProtection.c/PBM/RfsProtectionLib.h/scm_sip_interface.h/
KernelErrataPatcherLib.c/MemoryAttribute.c; live asserts span
37-106, syscall :91 exact, region :66-67, failure :92-93, fallthrough
:96-105, early exits :47-48/:58-62, Prepare :125-126, scm constants
:2796/:2799/:2810-2811/:2813, PBM :119-126 + no-guard + count==1,
QcomPkg scoped grep hits==3, PBM-dir KEP tokens ×0, QcomPkg `[KEP]`/KEP
×0, KEP file handler lines + counts ([KEP]×5 etc.), MemoryAttribute.c
:28/:44-45, audit tokens. `--seed` flips `H` of `HYP_MEM_PROTECT_ASSIGN`
in a tmp copy (`tmp/phase-rfsprot1/seed-rfs.c`, removed by harness) →
pinned sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-rfsprot1-harness.log` (PASS rc0),
`logs/phase-rfsprot1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-rfsprot1/` deleted after runs and verified absent
(`logs/phase-rfsprot1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-rfsprot1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-rfsprot1-seed-postclean.log`); LIVE tree shas unchanged
(harness pins).
