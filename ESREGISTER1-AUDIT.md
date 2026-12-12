# ESREGISTER1 audit — ScmExitBootServicesHandler declaration, call, registration

Lane ESREGISTER1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤45s/run. Scratch only
`tmp/phase-esregister1/` (deleted at end, verified absent). Logs:
`logs/phase-esregister1-*.log`. Trees read-only (hash spot-pinned in
harness, unchanged).

Read first: `EXITBS1-AUDIT.md` (FD2 BdsDxe PE: `ScmExitBootServicesHandler`
×0 whole PE, contiguous `ExitBootServices` ×2, `Callback` ×10; callback
named at PE `0x54d88`, `RegisterEBSCallback` @`0x54dd0`),
`SCMDXE1-AUDIT.md` (`PlatformBootManager.c:90-91` comment+call, failure
DEBUG+return only), `SCM1-AUDIT.md` (`EFIScm.h:372` Secure Channel
Messaging, struct field `:384`).

## Verdict

`ESREGISTER-DIRECTCALL-ONLY` — the SCM handler pointer itself has
**no registration site in tree source**: `NO-REGISTRATION-FOUND` for
`ScmExitBootServicesHandler` (no `RegisterProtocolNotify`, no
`CreateEventEx` naming it, in any searched vicinity file, Task 2). It
is a field of the produced `QCOM_SCM_PROTOCOL` struct (declared
`EFIScm.h:384`, typedef `EFIScm.h:318`), and the consumer *calls it
directly* at `PlatformBootManager.c:91` inside its own event callback.
That wrapper callback **is** event-registered:
`ExitBootServicesCallback` via `CreateEventEx(...,
&gEfiEventExitBootServicesGuid, ...)` at `PlatformBootManager.c:109`
(from `RegisterEBSCallback` `:103`, called `:125`). Classification:
event-registered wrapper (`EVT_NOTIFY_SIGNAL`/`TPL_CALLBACK`) →
`LocateProtocol(&gQcomScmProtocolGuid)` (`:84`) → direct synchronous
handler call (`:91`). Gap: `NO-HANDLER-BODY-IN-TREE` — no function
body for the handler exists in tree source (Task 1); the producer is
the prebuilt binary `ScmDxe.efi` (`ScmDxeLA.inf:9-11`, no `[Sources]`).
What the handler body does first is therefore not source-provable
here; the consumer-side first steps are `:84` locate, then `:91` call.

## Task 1 — `ScmExitBootServicesHandler` scoped grep (live actuals)

Scope: `/home/signalss/a71/uefi`, extensions `.c/.h/.inf/.dec/.dsc/
.fdf/.inc` (SCM1 set), `Build/`+`.git` excluded, 11071 files scanned.

| scope | lines | occ | files searched | hit files |
|---|---|---|---|---|
| `Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib` | 1 | 1 | 2 | `PlatformBootManager.c` |
| `Silicon/Qualcomm/QcomPkg/Include/Protocol` | 1 | 1 | 35 | `EFIScm.h` |
| `Silicon/Qualcomm/QcomPkg` | 2 | 2 | 82 | both above |
| `Silicon/Silicium` | 0 | 0 | 2556 | — |
| `Mu_Basecore/MdeModulePkg/Universal/BdsDxe` | 0 | 0 | 7 | — |
| uefi whole | **2** | **2** | **11071** | `EFIScm.h:384`, `PlatformBootManager.c:91` |

Only two hits in the whole tree. Neither is a body:

Declaration 1 — typedef (`EFIScm.h:307-319`, ±10 around body-start
candidate; there is no body, this is the signature):

```
307 /* QCOM_SCM_EXIT_BOOT_SERVICES */
308 /** @ingroup efi_scm_exit_boot_services
309   @par Summary
310   Callback registered for ExitBootServices.
311
312   @param[in]  This  Pointer to the QCOM_SCM_PROTOCOL instance.
313
314   @return
315   EFI_SUCCESS  -- Function completed successfully. \n
316   Other values -- Failure.
317 */
318 typedef EFI_STATUS (EFIAPI *QCOM_SCM_EXIT_BOOT_SERVICES) (
319     IN QCOM_SCM_PROTOCOL *This);
```

Declaration 2 — struct field (`EFIScm.h:374-389`, `:384` ±10):

```
374   @inputprotoparams{scm_proto_params.tex}
375 */
377 struct _QCOM_SCM_PROTOCOL {
378   UINT64 Revision;
379   QCOM_SCM_SYS_CALL ScmSysCall;
380   QCOM_SCM_FAST_CALL_2 ScmFastCall2;
381   QCOM_SCM_GET_VERSION ScmGetVersion;
382   QCOM_SCM_REGISTER_CALLBACK ScmRegisterCallback;
383   QCOM_SCM_SEND_COMMAND ScmSendCommand;
384   QCOM_SCM_EXIT_BOOT_SERVICES ScmExitBootServicesHandler;
385   QCOM_SCM_SIP_SYS_CALL ScmSipSysCall;
386   QCOM_SCM_DEREGISTER_CALLBACK ScmDeRegisterCallback;
387   QCOM_SCM_GET_CLIENT_ENV ScmGetClientEnv;
388   QCOM_SCM_QSEE_SYS_CALL ScmQseeSysCall;
389 };
```

(`EFIScm.h:372` verbatim expansion quoted in SCM1/SCMDXE1: "Qualcomm
Technologies Inc Secure Channel Messaging (SCM) Protocol interface.")

Consumer call (the only other hit, `PlatformBootManager.c:91`): quoted
in Task 2. Producer evidence for the missing body —
`Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf:1-14`: FILE_GUID
`2D7A83E3-E343-4FFB-9109-631F2EE11694` (`:4`), `MODULE_TYPE =
DXE_DRIVER`, and `:9-11` `[Binaries.AARCH64]` / `PE32|ScmDxe.efi|*`
with **no `[Sources]` section anywhere in the file**. The linked
`ScmDxe.efi` (49152 B, sha256 `0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f`
= SCMDXE1 PE pin, all FDs) is the handler implementation; its
internals are out of source/CAPS scope. So "what handler does first"
in source terms = documented signature only (`This` in, `EFI_STATUS`
out, `:312-319`); first *consumer* token lines are locate `:84`, call
`:91` (Task 2).

## Task 2 — registration search + class (live lines)

Searched vicinity files (all `RegisterProtocolNotify` ×0 in each):
`PlatformBootManager.c`, `PlatformBootManagerLib.inf`,
`Include/Protocol/EFIScm.h`, `Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`.
`CreateEventEx` in `PlatformBootManager.c` ×2 lines (`:33` SD-card
`DummyNotify` event, `:109` EBS event). `ScmRegisterCallback` (a
*different* protocol member, `EFIScm.h:382`) — ×0 in
`PlatformBootManager.c`, not a registration of this handler.
**NO-REGISTRATION-FOUND for the SCM handler pointer; registration
found for the wrapper callback only.**

Wrapper body + call site ±15 (`PlatformBootManager.c:76-98`, verbatim):

```
76 ExitBootServicesCallback (
77   IN EFI_EVENT Event,
78   IN VOID     *Context)
79 {
80   EFI_STATUS Status;
81   QCOM_SCM_PROTOCOL *ScmProtocol;
82
83   // Locate SCM Protocol
84   Status = gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID *)&ScmProtocol);
85   if (EFI_ERROR (Status)) {
86     DEBUG ((EFI_D_ERROR, "%a: Failed to Locate SCM Protocol! Status = %r\n", __FUNCTION__, Status));
87     return;
88   }
89
90   // Call Exit Boot Services Callback
91   Status = ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);
92   if (EFI_ERROR (Status)) {
93     DEBUG ((EFI_D_ERROR, "%a: Failed to Call Exit Boot Services Callback! Status = %r\n", __FUNCTION__, Status));
94     return;
95   }
96
97   return;
98 }
```

Registration + entry (`PlatformBootManager.c:100-126`, verbatim):

```
103 RegisterEBSCallback ()
104 {
105   EFI_STATUS Status;
106   EFI_EVENT  EBSEvent;
107
108   // Create Exit Boot Services Event
109   Status = gBS->CreateEventEx (EVT_NOTIFY_SIGNAL, TPL_CALLBACK, ExitBootServicesCallback, NULL, &gEfiEventExitBootServicesGuid, &EBSEvent);
110   if (EFI_ERROR (Status)) {
111     DEBUG ((EFI_D_ERROR, "%a: Failed to Create ExitBootServices Event! Status = %r\n", __FUNCTION__, Status));
112   }
113
114   return;
115 }
116
117 VOID
118 EFIAPI
119 DeviceBootManagerBdsEntry ()
120 {
121   // Protect Shared RFS Area
122   ProtectRfsSharedArea ();
123
124   // Register EBS Callback
125   RegisterEBSCallback ();
126 }
```

Class from lines: **event-callback wrapper with a direct call inside**
— not a direct call from BDS entry (`:125` only registers the event),
and not a protocol-notify registration of the SCM handler (`:84`
locates it afresh at event time, `:91` invokes the struct field
synchronously). Event/protocol GUID tokens: `&gEfiEventExitBootServicesGuid`
(`:109`; also `PlatformBootManagerLib.inf:25` `[Guids]`), and
`&gQcomScmProtocolGuid` (`:84`; `PlatformBootManagerLib.inf:28`
`[Protocols]`). That inf's `[Sources]` (`:9-10`) lists only
`PlatformBootManager.c` — single-file vicinity complete.

Boot-priority placement: DXE dispatch of prebuilt `ScmDxe` (producer,
all FDs per SCMDXE1) → BDS entry `DeviceBootManagerBdsEntry` only
*registers* the EBS event (`:119-125`) → BootOrder walk/selection
(BOOTORDER1/SCM1 chain, already done) → chosen loader calls
ExitBootServices → event fires → SCM locate (`:84`) + handler call
(`:91`). Post-selection exit notification, not a BootOrder actor;
either failure step is DEBUG + `return` only (`:86-87`, `:93-94`),
create-event failure DEBUG only (`:110-112`). No boot abort path.

## Task 3 — all `ExitBootServices` hits in `PlatformBootManager.c`

4 lines, 5 substring occurrences (live):

| line | text (stripped) |
|---|---|
| 76 | `ExitBootServicesCallback (` |
| 91 | `Status = ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);` |
| 109 | `Status = gBS->CreateEventEx (EVT_NOTIFY_SIGNAL, TPL_CALLBACK, ExitBootServicesCallback, NULL, &gEfiEventExitBootServicesGuid, &EBSEvent);` |
| 111 | `DEBUG ((EFI_D_ERROR, "%a: Failed to Create ExitBootServices Event! Status = %r\n", __FUNCTION__, Status));` |

Handler names in this hit set: **`ExitBootServicesCallback`**
(consumer wrapper, defined `:76`, registered `:109`) and
**`ScmExitBootServicesHandler`** (SCM protocol field, called `:91`).
Other tokens are not handlers: `gEfiEventExitBootServicesGuid` is the
event GUID (`:109`), `:111` is a DEBUG string. **Other EBS handler
names besides the SCM one: 1** (`ExitBootServicesCallback`).

## Hash spot (read-only trees, live)

| file | bytes | sha256 |
|---|---|---|
| `Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c` | 2731 | `d3a035e55c890bd19c5d89b0db12e1159d5fcd5dfcfa627f7e981374c6a9303e` |
| `Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIScm.h` | 14496 | `aff2ad4a55e9837b7a9b487f586ecd210c1b4980abf029c7dbc908e58f853f40` |
| `.../PlatformBootManagerLib/PlatformBootManagerLib.inf` | 683 | `b51a0df5f4dabccb47c8ff94bcdb9f340a6d6a1c68f17a9f2dfacf53d499388d` |
| `Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf` | 382 | `0309d5161d96214e736cd2988bc86c53034f9f541402f297eeba3e4825b9e5a1` |
| `Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxe.efi` | 49152 | `0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f` |

## UNRESOLVED

- Handler body: implementation inside prebuilt `ScmDxe.efi` only
  (binary-only inf, `ScmDxeLA.inf:9-11`); first action / internal
  semantics (channel teardown vs notification) not in tree source,
  not disassembled under CAPS. `EFIScm.h:310` "Callback registered
  for ExitBootServices" documents intent producer-side; no in-tree
  code registers the pointer.
- Runtime reach: whether `LocateProtocol` (`:84`) succeeded and the
  handler ran on hardware — no device log in scope (carried SCM1/
  SCMDXE1/EXITBS1).
- EXITBS1 PE gap unchanged: name ×0 in FD2 BdsDxe PE; source identity
  rests on `:91` + SCM GUID + DEBUG strings.

## Harness

`scripts/test-esregister1.py` (stdlib, `nice -n 10`): live re-grep —
sha256 pins above, `PlatformBootManager.c` exact lines
76/84/86/90/91/93/103/109/111/119/122/125, `ExitBootServices` lines
`[76,91,109,111]` occ 5, `RegisterProtocolNotify` ×0 in the 4 vicinity
files, `CreateEventEx` `[33,109]`, `EFIScm.h` exact lines
307/310/318/319/372/377/384 + typedef occ 3, `ScmRegisterCallback`
distinct-member check, inf lines (`ScmDxeLA.inf:4,11`, no `[Sources]`;
LibInf `:10/:25/:28`), scoped whole-tree counts (11071 files; scopes
2/1/2/0/0 lines as Task 1 table), audit tokens. `--seed` flips
`ScmExitBootServicesHandler`→`Xcm...` in a tmp copy
(`tmp/phase-esregister1/seed-PlatformBootManager.c`, removed by
harness) → exact-line/count checks FAIL rc1, production tree
untouched. Exit 0/1/2. Runs: `logs/phase-esregister1-harness.log`
(PASS rc0), `logs/phase-esregister1-seed.log` (FAIL rc1), plus
post-cleanup pair.

## Cleanup

Scratch `tmp/phase-esregister1/` deleted after runs and verified
absent (`logs/phase-esregister1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-esregister1-harness-postclean.log`) + `--seed` FAIL
rc1 (`logs/phase-esregister1-seed-postclean.log`); tree hash spots
unchanged (harness pins).
