# EFIRT audit — EFI runtime services producer census in FD11 (host-only static)

Lane EFIRT. Sources (read-only): `acpi/RTCUEFI-AUDIT.md` (RealTimeClock
Null lib; (b) Windows time source **UNKNOWN**, EFI survival unproven),
`acpi/BDSWIN-AUDIT.md` (BootOrder RAM store, MsBootPolicy SSD discovery),
`acpi/DXEPOST-AUDIT.md` (§1 FV/APRIORI tables),
`acpi/APCENSUS-AUDIT.md` §3 AP5 snapshot; live FV parse of
`out/SILICIUM_UEFI-windows11.fd` (FD11) this lane
(`logs/phase-efirt-census.log`); Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` source tokens
(snapshot-first by the harness into scratch, §5). No device ops, no Mu
edits, no git ops. Scratch `tmp/phase-efirt/` only, removed at lane end.
Harness `scripts/test-efirt.py` (stdlib); logs `logs/phase-efirt-*.log`.

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| 1 | Runtime producers in FD11 / table installer | **8 runtime drivers PRESENT** (§1 table). Table installer = **DxeCore itself** (`mEfiRuntimeServicesTableTemplate`/`gDxeCoreRT`, `DxeMain.c:145/:307/:310`); the prompt token ``gEfiRuntimeServicesTable`` occurs **0×** in `DxeMain.c` — actual symbols quoted §1 | §1 |
| 2 | `SetVirtualAddressMap` (SVAM) capability | **Implemented in FV**: `RuntimeDxe` present AP5, `RuntimeDriverSetVirtualAddressMap` + `RuntimeDriverConvertPointer` full bodies (not stubs), assigned `Runtime.c:421-422`; client lib `UefiRuntimeLib` wrappers present. On-device/OS-invoked success: **UNKNOWN** (no device test) | §2 |
| 3 | Windows loader needs runtime services? | **UNKNOWN plainly** — repo evidence only: BDSWIN tokens for `RuntimeServices`/`SetVirtualAddressMap`/`ConvertPointer`/`ExitBootServices` all **0**, and no BOOTMGR audit file exists in-repo (§3) | §3 |
| 4 | Capsule/update runtime (fwupd) in scope? | **1 line (§4):** `CapsuleRuntimeDxe` PRESENT (AP42) but `fwupd` tokens **0** in `acpi/*.md` — no in-repo fwupd consumer; out of scope here | §4 |

## 1. FV census — runtime producers PRESENT in FD11

Live parse this lane (`logs/phase-efirt-census.log`; outer FV → GUIDED
LZMA `EE4E5898-3914-4259-9D6E-DC7BD79403CF` inner FVMAIN → FFS walk;
same method as DXEPOST/RTCUEFI). FD11: 3,145,728 B, sha256
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`;
inner FV 97 FFS (`0x07` DXE_DRIVER 82, `0x02` RAW 8, `0x09` APPLICATION
6, `0x05` DXE_CORE 1), `FvLength` 9,232,384, APRIORI 73 GUIDs.

| UI name (verbatim) | FILE_GUID (verbatim) | FFS idx / type / size / PE32 | AP | RT slot(s) filled (source token) |
|---|---|---|---:|---|
| `RuntimeDxe` | `B601F8C4-43B7-4784-95B1-F4226CB40CEE` | 4 / `0x07` / 75,854 B / 75,776 B | AP5 | `SetVirtualAddressMap`, `ConvertPointer` (+ BS `CalculateCrc32`) — `Runtime.c:420-422` |
| `CapsuleRuntimeDxe` | `42857F0A-13F2-4B21-8A23-53D3F714B840` | 9 / `0x07` / 75,372 B / 75,264 B | AP42 | `UpdateCapsule`, `QueryCapsuleCapabilities` — `CapsuleService.c:460-461` |
| `ReportStatusCodeRouterRuntimeDxe` | `D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C` | 10 / `0x07` / 61,562 B / 61,440 B | AP3 | none (installs RscHandler protocol; DXE_RUNTIME_DRIVER) |
| `StatusCodeHandlerRuntimeDxe` | `6C2004EF-4E0E-4BE4-B14C-340EB4AA5891` | 11 / `0x07` / 74,880 B / 74,752 B | AP4 | none (registers status-code worker; DXE_RUNTIME_DRIVER) |
| `VariableRuntimeDxe` | `CBD2E4D5-7068-4FF5-B462-9822B4AD8D60` | 12 / `0x07` / 117,342 B / 117,248 B | AP31 | `GetVariable`/`GetNextVariableName`/`SetVariable`/`QueryVariableInfo` — `VariableDxe.c:608-611` |
| `EmbeddedMonotonicCounter` | `FCABE6A7-7953-4A84-B7EC-D29E89B62E87` | 13 / `0x07` / 72,298 B / 72,192 B | AP38 | `GetNextHighMonotonicCount` — `EmbeddedMonotonicCounter.c:66` (`gRT->GetNextHighMonotonicCount = GetNextHighMonotonicCount;`) |
| `ResetSystemRuntimeDxe` | `4B28E4C7-FF36-4E10-93CF-A82159E777C5` | 15 / `0x07` / 77,924 B / 77,824 B | AP34 | `ResetSystem` — `ResetSystem.c:187` (`gRT->ResetSystem = RuntimeServiceResetSystem;`) |
| `RealTimeClock` | `B336F62D-4135-4A55-AE4E-4971BBF0885D` | 16 / `0x07` / 73,828 B / 73,728 B | AP39 | `GetTime`/`SetTime`/`GetWakeupTime`/`SetWakeupTime` → Null lib (RTCUEFI §2) |
| `DxeCore` | `D6A2CB7F-6A18-4E2F-B43B-9920A733700A` | 1 / `0x05` DXE_CORE / 216,112 B | AP0 | **installs the table itself** (below) |

Snapshot corroboration: DXEPOST first-20 list #3 `RuntimeDxe`
(`B601F8C4-…`), #8 `CapsuleRuntimeDxe` (`42857F0A-…`), #9–#12/#14/#15
rows above; DXEPOST APRIORI table AP5 `RuntimeDxe`, AP42
`CapsuleRuntimeDxe`, AP31 `VariableRuntimeDxe`, AP3/AP4 status-code
runtime pair; APCENSUS §3 AP5: "`RuntimeDxe`: `HandleProtocol(LoadedImage)`
→ patch `gBS->CalculateCrc32`, `gRT->SetVirtualAddressMap/ConvertPointer`
→ install RuntimeArch". `RuntimeDxe` DEPEX (FD bytes, DXEPOST): `PUSH(Pcd) END`
(18 B section; bypassed at runtime — AP5 is APRIORI-queued).

PE32 strings (live, census log): `RuntimeDxe` PE carries ASCII
`RuntimeDxe`, `Runtime.c`, `UefiRuntimeServicesTableLib.c` and pdb
`…/MdeModulePkg/Core/RuntimeDxe/RuntimeDxe/DEBUG/RuntimeDxe.pdb`;
`CapsuleRuntimeDxe` PE carries `CapsuleService.c`, `RuntimeLib.c`,
`Capsule Interface Locked`. No other `*Runtime*`-named UI module in
either FV table beyond the 8 rows above (`EmbeddedMonotonicCounter`
has no "Runtime" in its UI name but is `DXE_RUNTIME_DRIVER` per its
`.inf` and fills an RT slot).

### Who installs `EFI_RUNTIME_SERVICES_TABLE`? DxeCore — quoted

Basecore `MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c` (snapshot-first):

- `:145` `EFI_RUNTIME_SERVICES  mEfiRuntimeServicesTableTemplate = {`
  — template defaults every slot to `CoreEfiNotAvailableYetArgN`,
  incl. `:157` `(EFI_SET_VIRTUAL_ADDRESS_MAP)CoreEfiNotAvailableYetArg4,        // SetVirtualAddressMap`
  and `:158` `(EFI_CONVERT_POINTER)CoreEfiNotAvailableYetArg2,                // ConvertPointer`.
- `:201` `EFI_RUNTIME_SERVICES  *gDxeCoreRT         = &mEfiRuntimeServicesTableTemplate;`
- `:307` `gDxeCoreRT = AllocateRuntimeCopyPool (sizeof (EFI_RUNTIME_SERVICES), &mEfiRuntimeServicesTableTemplate);`
- `:310` `gDxeCoreST->RuntimeServices = gDxeCoreRT;`

So the prompt's guessed token ``gEfiRuntimeServicesTable`` is **not**
the DxeMain symbol (0 hits in the file); the installer is DxeCore via
`mEfiRuntimeServicesTableTemplate` → runtime-pool copy `gDxeCoreRT` →
`SystemTable->RuntimeServices`. RuntimeDxe (AP5) does **not** create
the table — it patches two slots in the already-installed table and
installs `gEfiRuntimeArchProtocolGuid` (`RuntimeDxe.inf:53`
`## PRODUCES`; `Runtime.c:427-432`).

## 2. SetVirtualAddressMap capability — PRESENT, implemented, not a stub

- Producer present: `RuntimeDxe` `B601F8C4-43B7-4784-95B1-F4226CB40CEE`
  AP5 (§1). INF (`MdeModulePkg/Core/RuntimeDxe/RuntimeDxe.inf:18-24`):
  `BASE_NAME = RuntimeDxe`, `MODULE_TYPE = DXE_RUNTIME_DRIVER`,
  `ENTRY_POINT = RuntimeDriverInitialize`.
- Slot patch (`Runtime.c:420-422`, verbatim):
  `gBS->CalculateCrc32       = RuntimeDriverCalculateCrc32;`
  `gRT->SetVirtualAddressMap = RuntimeDriverSetVirtualAddressMap;`
  `gRT->ConvertPointer       = RuntimeDriverConvertPointer;`
- `RuntimeDriverConvertPointer` (`Runtime.c:130-190`): real body —
  NULL/`EFI_OPTIONAL_PTR` handling (`:143-161`), walks `mVirtualMap`
  over `EFI_MEMORY_RUNTIME` descriptors (`:163-187`), rewrites
  `*ConvertAddress` (`:180`), else `EFI_NOT_FOUND` (`:189`).
- `RuntimeDriverSetVirtualAddressMap` (`Runtime.c:242-380`): real
  body — one-shot guard `if (!mRuntime.AtRuntime || mRuntime.VirtualMode) return EFI_UNSUPPORTED;`
  (`:259-261`), descriptor validation (`:266-268`), signals all
  `EVT_SIGNAL_VIRTUAL_ADDRESS_CHANGE` events (`:297-313`), relocates
  runtime images (`:318-337`), converts every RT slot except
  SVAM/ConvertPointer themselves (`:340` comment, `:343-354`
  incl. `(&gRT->UpdateCapsule)`/`(&gRT->QueryCapsuleCapabilities)`),
  converts SystemTable fields (`:364-367`), `return EFI_SUCCESS;` (`:379`).
- Client side (snapshot-first Basecore runtime lib — actual path
  `MdePkg/Library/UefiRuntimeLib/RuntimeLib.c`; there is **no**
  `MdeModulePkg/Library/RuntimeLib` in this feed): `EfiConvertPointer`
  (`:564-570`) `return gRT->ConvertPointer (DebugDisposition, Address);`
  and `EfiSetVirtualAddressMap` (`:689-702`) forwards to
  `mInternalRT->SetVirtualAddressMap (...)`; virtual-notify fixup
  `RuntimeLibVirtualNotifyEvent` (`:57-68`) calls
  `EfiConvertPointer (0, (VOID **)&mInternalRT);` (`:65`).

Capability verdict: **SVAM + ConvertPointer implemented and linked in
FD11** (producer + slot patch + lib wrappers, all token-proven).
Whether any OS loader actually calls SVAM on device, and whether it
succeeds there: **UNKNOWN** — no device test in this lane, and §3.

## 3. Windows loader requirement — UNKNOWN (repo evidence only)

- `acpi/BDSWIN-AUDIT.md` (this lane grep, harness-asserted):
  `RuntimeServices` **0**, `SetVirtualAddressMap` **0**,
  `ConvertPointer` **0**, `ExitBootServices` **0**, `runtime service`
  **0** (its 4 `RuntimeDxe` substring hits are all
  `VariableRuntimeDxe`). BDSWIN traces `BOOTAA64.EFI` → Windows Boot
  Manager → BCD → winload (§1.3/§4) and the emulated-RAM BootOrder
  store (§3, MsBootPolicy) with **no** EFI runtime-services mention.
- No BOOTMGR audit file exists in-repo: glob `**/*BOOTMGR*` = **0 files**
  (RTCUEFI §3 states the same). RTCUEFI §3 likewise: EFI time-service
  survival into Windows **UNKNOWN**, 0 repo tokens.
- Therefore: **whether the Windows loader/OS requires, preserves, or
  calls EFI runtime services (incl. SVAM) on A71 is UNKNOWN** from
  repo evidence. No external claim made. (Inference-flagged only:
  §1–§2 prove pre-OS installation of RT pointers; OS-side use is not
  token-proven anywhere in this repo.)

Repo audit token counts (this lane, `acpi/*.md` substring occurrences,
pre-EFIRT snapshot; `RuntimeDxe` substring includes `*RuntimeDxe`
names): `RuntimeDxe` **95 occ / 15 files**, `SetVirtualAddressMap`
**1 occ / 1 file** (`APCENSUS-AUDIT.md:278`), `Capsule` **5 occ / 4
files**, `ConvertPointer` **1 occ / 1 file**, `fwupd` **0 / 0**.
Repo-wide `*.md` counts identical (all hits live under `acpi/`).
The harness recomputes these excluding this file.

## 4. Capsule / fwupd scope (1 line)

`CapsuleRuntimeDxe` PRESENT (AP42, §1) fills `UpdateCapsule`/`QueryCapsuleCapabilities` (`CapsuleService.c:460-461`; `PcdSupportUpdateCapsuleReset|TRUE` per MUPERFECT) — but `fwupd` has 0 repo tokens, so fwupd-as-consumer is **out of scope / unproven in-repo**; nothing here asserts a capsule update path is exercised.

## 5. Harness

`python3 scripts/test-efirt.py` (stdlib, host-only): live FD11 FV
parse (size, sha256 ∈ {current `b6444567…`, DXEPOST-era `5989059b…`},
97 FFS, `FvLength` 9232384, DxeCore idx1/`0x05`/`D6A2CB7F-…`, the §1
8-row producer table idx/GUID/type/size/AP + `RuntimeDxe` DEPEX
`PUSH(Pcd) END`, PE32 strings `Runtime.c`/`CapsuleService.c` + pdb
paths); snapshot-first source asserts (copies into
`tmp/phase-efirt/src/`, deletes after: `DxeMain.c` template/`gDxeCoreRT`
quotes + ``gEfiRuntimeServicesTable`` 0× negative, `Runtime.c`
SVAM/ConvertPointer bodies + `:421-422` patch, `RuntimeDxe.inf`
defines, `UefiRuntimeLib/RuntimeLib.c` wrappers, `CapsuleService.c:460-461`,
`VariableDxe.c:608-611`, `ResetSystem.c:187`,
`EmbeddedMonotonicCounter.c:66`); repo-token asserts (BDSWIN §3
zero-counts, BOOTMGR glob 0, §3 counts excluding this file) and
audit-token asserts on this file. Seed: tmp FD copy under
`tmp/phase-efirt/` with the `RuntimeDxe` UI module-name token flipped
(`RuntimeDxe`→`RuntimeXxe`) in the decompressed inner FV,
recompressed and spliced — the module-name check must FAIL (normal
run asserts this discriminator and self-cleans; `--seed-only` exits
1, expected). Scratch self-removed; post-cleanup rerun PASSes. Logs:
`logs/phase-efirt-census.log`, `phase-efirt-harness.log`,
`phase-efirt-seed.log`, `phase-efirt-harness-postcleanup.log`,
`phase-efirt-seed-postcleanup.log`, `phase-efirt-final-check.log`.
