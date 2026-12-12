# SCM1 audit — SCM identity in BdsDxe (orig vs FD2/FD16/FD17)

Lane SCM1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib strings/grep only, `nice -n 10`, ≤45s/run. Scratch only
`tmp/phase-scm1/` (deleted at end, verified absent). Logs:
`logs/phase-scm1-*.log`. Trees/`out/*.img` read-only (img shas pinned
in harness).

## Verdict

`SCM1-IDENTITY-NAMED` — **SCM = Qualcomm Secure Channel Messaging**,
the `QCOM_SCM_PROTOCOL` (`gQcomScmProtocolGuid`
`77ED108D-8524-4B8B-9D2E-34987AECB9C1`) defined in
`QcomPkg/Include/Protocol/EFIScm.h:372` ("Qualcomm Technologies Inc
Secure Channel Messaging (SCM) Protocol interface."). In FD2/FD16/FD17
the sole BdsDxe `SCM` token is a DEBUG literal from the **Qcom
`PlatformBootManagerLib`** linked into BdsDxe after the R02 swap
(`PlatformBootManager.c:86`, in `ExitBootServicesCallback`), whose
protocol is produced by the prebuilt `ScmDxe` module present
unchanged in all four FDs. It is not BdsDxe-core code and not part of
the MsBootPolicy/BootOrder registration: the locate runs in an
ExitBootServices event callback, after boot-option selection.

## Method (FD2BIN1 reused, quoted)

> Extraction method (quoted from MEMMAP1/MEMMAPFD2 audits): Android boot
> header v1, kernel size at img+8, kernel at offset 2048, gzip via
> `zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim +
> 3145728 B FD; unused tail 388050 B (DTB) both sides.
> (FD2BIN1-AUDIT.md:20-23)

> Primary: FV/FFS header parse (stdlib), structures quoted from tree
> headers: `PiFirmwareVolume.h:87-150` (`EFI_FIRMWARE_VOLUME_HEADER`:
> FvLength@+0x20, Signature@+0x28=`_FVH`, HeaderLength@+0x30,
> ExtHeaderOffset@+0x34; ext-header size @+16) and
> `PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
> Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
> APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
> (PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
> GUID_DEFINED DataOffset@+20, lines 363-380).
> (FD2BIN1-AUDIT.md:35-44)

Walk logic (`embedded`/`fv_start`/`walk`/`inner_of`) reused from
`scripts/test-bootorder1.py` (itself verbatim from
`scripts/test-fd2bin1.py`) in `scripts/test-scm1.py`.

## Task 1 — BdsDxe SCM census (live actuals; MATCH BOOTORDER1)

BdsDxe `6D33944A-EC75-4855-A54D-809C75241F6C` type 0x07 all builds.
Counts are byte occurrences in the extracted PE32 blob:

| token | orig | FD2 | FD16 | FD17 |
|---|---|---|---|---|
| ascii `SCM` | 0 | 1 | 1 | 1 |
| utf16 `SCM` | 0 | 0 | 0 | 0 |
| ascii/utf16 `Scm` | 0/0 | 0/0 | 0/0 | 0/0 |
| ascii `Failed to Locate SCM Protocol` | 0 | 1 @`0x569a4` | 1 @`0x56dfc` | 1 @`0x56dfc` |
| `SCM` inside phrase (abs off) | — | `0x569b5` | `0x56e0d` | `0x56e0d` |
| ascii `HakiShim` (contrast) | 2 | 0 | 0 | 0 |

**MATCH BOOTORDER1, no headline mismatch**: BOOTORDER1-AUDIT.md:107
counted the full phrase (orig 0, FD2/FD16/FD17 1); the bare-`SCM`
census gives the same numbers because the sole occurrence sits inside
that phrase. PE len/sha: orig 415744/`99f91cc5…ee2`, FD2
435200/`3c9e77fb…f894`, FD16 437760/`ff25c031…bdff4c`, FD17
437760/`b07c33a0…f7f21` (harness-pinned, = BOOTORDER1 table).
Producer row all builds: `ScmDxe` `2D7A83E3-E343-4FFB-9109-631F2EE11694`
type 0x07, 49222 B (inner off orig 376160, FD2 568672, FD16/FD17
575360) — the prebuilt module FD2BIN1-AUDIT.md:76 lists byte-identical
orig→FD2. SCM *production* never changed; only the BdsDxe *consumer*
string appeared (R02 fallback swap). Function-name fragments in the
PE confirm the consumer family: orig ×0 each, FD2/FD16/FD17 ×1 each —
`ExitBootServicesCallback` (FD2 @`0x54d88`), `RegisterEBSCallback`
(@`0x54dd0`), `DeviceBootManagerAfterConsole` (@`0x54f68`),
`ProtectRfsSharedArea` (@`0x553f0`).

## Task 2 — FD2 ±128 B windows (PE offsets, ≤15 runs)

Window around the SCM hit `0x569b5` = `[0x56935:0x56a35]`; printable
runs ≥4 (5 runs; last truncated by the window edge):

```
0x56940-0x5696b A '%a: Failed to get SFS Protocol! Status = %r'
0x56970-0x5699e A '%a: Failed to Locate GOP Protocol! Status = %r'
0x569a0-0x569ce A '%a: Failed to Locate SCM Protocol! Status = %r'
0x569d0-0x569fe A '%a: Failed to Locate FV2 Protocol! Status = %r'
0x56a00-0x56a35 A '%a: Failed to Call Exit Boot Services Callback! Statu' (truncated)
```

The SCM run is verbatim `PlatformBootManager.c:86`, and the following
run is verbatim `:93` (`Failed to Call Exit Boot Services Callback!`)
— same function, `ExitBootServicesCallback` (`%a` = `__FUNCTION__` in
source, so no function-name literal inside the string itself; the
fragment hits in Task 1 supply the names). Sibling SFS/GOP/FV2 runs
are the adjacent DEBUG-literal cluster of the same linked Qcom
DeviceBootManager family (their source sites were not chased beyond
SCM scope).

MsBootPolicy neighbors (same FD2 PE): literal `MsBootPolicy` count 0
ascii and utf16 — the name never appears in BdsDxe. Its GUID
`50670071-478F-4BE7-AD13-8754F379C62F` (bytes_le) occurs ×1 @`0x5d040`,
48 B before the SCM protocol GUID bytes_le ×1 @`0x5d070` (same .data
GUID region; ±128 B printable runs there are only <5-char junk, no
string context). The registration string utf16 `Internal Storage`
×1 @`0x583e8` sits in a disjoint utf16 string-table region; its
±128 B window runs (11):

```
0x58368-0x58376 U 'XonXoff'        0x583c8-0x583e4 U 'UsbMassStorage'
0x58378-0x5838c U 'Hard Drive'     0x583e8-0x58408 U 'Internal Storage'
0x58390-0x5839a U 'Slave'          0x58410-0x58426 U 'USB Storage'
0x583a0-0x583b0 U 'Hardware'       0x58428-0x58438 U 'UsbImage'
0x583b8-0x583c0 U 'None'           0x58440-0x5844e U 'Foresee'
                                   0x58450-0x58468 U 'Mass Storage'
```

No adjacency (string or function) between the SCM cluster
(`0x569xx`) and the MsBootPolicy GUID/`Internal Storage` data
(`0x583xx`/`0x5d0xx`).

## Task 3 — source hunt (definition sites + scoped counts)

Scoped grep `\bSCM\b` / substring `SCM` over `*.c/.h/.inf/.dec/.dsc/
.fdf/.inc` (Build/.git excluded), live tree `/home/signalss/a71/uefi`:

| scope | substring lines | `\bSCM\b` lines |
|---|---|---|
| `Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib` | 3 (1 file) | 2 |
| `Silicon/Silicium/SiliciumPkg/Library/BootManagerLib` | 0 | 0 |
| `Silicon/Silicium/SiliciumPkg/Library/MsBootOptionsLib` | 0 | 0 |
| `Mu_Basecore/MdeModulePkg/Universal/BdsDxe` (BdsDxe source) | 0 | 0 |

Definition/consumer sites (quoted):

- Expansion: `QcomPkg/Include/Protocol/EFIScm.h:372` "Qualcomm
  Technologies Inc Secure Channel Messaging (SCM) Protocol interface.";
  `:197` "Interface for sending a command to the SCM DXE."; `:57`
  `extern EFI_GUID gQcomScmProtocolGuid;`.
- Protocol struct `EFIScm.h:377-389` `struct _QCOM_SCM_PROTOCOL {
  UINT64 Revision; QCOM_SCM_SYS_CALL ScmSysCall; … QCOM_SCM_EXIT_BOOT_SERVICES
  ScmExitBootServicesHandler; … QCOM_SCM_QSEE_SYS_CALL ScmQseeSysCall; }`.
- GUID: `QcomPkg.dec:66` `gQcomScmProtocolGuid = { 0x77ED108D, 0x8524,
  0x4B8B, { 0x9D, 0x2E, 0x34, 0x98, 0x7A, 0xEC, 0xB9, 0xC1 } }`
  (distinct second GUID `gQcomScmModeSwithProtocolGuid` dec:81 is not
  the one located here).
- Consumer (the FD2 string): `PlatformBootManager.c:5` `#include
  <Protocol/EFIScm.h>`; `:76` `ExitBootServicesCallback (`; `:81`
  `QCOM_SCM_PROTOCOL *ScmProtocol;`; `:83` `// Locate SCM Protocol`;
  `:84` `gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID
  *)&ScmProtocol);`; `:86` `DEBUG ((EFI_D_ERROR, "%a: Failed to Locate
  SCM Protocol! Status = %r\n", __FUNCTION__, Status));` → `return;`
  (:87); `:91` `ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);`.
  Registered at `:103-109` (`RegisterEBSCallback` →
  `CreateEventEx (EVT_NOTIFY_SIGNAL, …, ExitBootServicesCallback, NULL,
  &gEfiEventExitBootServicesGuid, …)`) from `:119-125`
  `DeviceBootManagerBdsEntry ()` (also `ProtectRfsSharedArea ();`).
- Secondary consumer (same protocol/literal): `RfsProtectionLib/
  RfsProtection.c:117-120` (`// Locate SCM Protocol`,
  `LocateProtocol (&gQcomScmProtocolGuid, …, &mScmProtocol)`, same
  DEBUG literal). Source has 2 identical literals (:86 + :120) but the
  PE byte count is 1 — merging/dedup not proven here (see UNRESOLVED).

Boot-priority read: DXE dispatch runs prebuilt `ScmDxe` (producer) →
BDS entry calls `DeviceBootManagerBdsEntry` which only *registers* the
EBS callback → boot options already registered earlier
(`BootManager.c:48` `MsBootOptionsLibRegisterDefaultBootOptions ();`
before the no-op Qcom `DeviceBootManagerBeforeConsole` return-NULL
hook, `PlatformBootManager.c:18-22`; first registration
`MsBootOptionsLib.c:246` `RegisterFvBootOption (&gMsBootPolicyFileGuid,
L"Internal Storage", (UINTN)-1, …, "SSD")` — BOOTORDER1 chain) → BDS
walks BootOrder → chosen loader exits boot services → SCM locate +
`ScmExitBootServicesHandler` fire. Orig never links this consumer
(`a71.dsc:143` a71 `DeviceBootManagerLib` override; PE fragments ×0),
so SCM×1 FD2+ is a marker of the R02 Qcom fallback, not a cause of
BootOrder[0]=MsBootPolicy and not a boot-blocking path (failure is
DEBUG + return only).

## UNRESOLVED

- Runtime reach: whether `LocateProtocol` succeeded on hardware
  (ScmDxe dispatched and protocol installed before ExitBootServices)
  and whether the DEBUG line was ever emitted — no device log in scope.
- Why the PE holds 1 byte occurrence of the phrase for 2 identical
  source literals (`PlatformBootManager.c:86`, `RfsProtection.c:120`):
  identical-literal merging is the obvious candidate but is not proven
  by strings alone (linker behavior not inspected, CAPS: no
  disassemblers).
- Source sites of the sibling SFS/GOP/FV2 DEBUG runs in the same
  binary cluster — attributed only as Qcom DeviceBootManager-family
  linked code; not SCM scope.

## Harness

`scripts/test-scm1.py` (stdlib): live re-extraction of all 4 imgs
read-only — pinned img/FD/inner/BdsDxe-PE shas, FFS counts 92/94/97/97,
SCM census (ascii/utf16 `SCM`, `Scm`, phrase) with pinned offsets
(FD2 phrase `0x569a4`/SCM `0x569b5`; FD16/FD17 `0x56dfc`/`0x56e0d`),
HakiShim contrast 2/0/0/0, Qcom fragment counts, `MsBootPolicy`
literal ×0 + GUID bytes_le ×1 pinned, SCM GUID bytes_le 0/1/1/1,
utf16 `Internal Storage` ×1 pinned, ScmDxe rows, FD2 ±128 B window
runs at pinned offsets, EFIScm.h/QcomPkg.dec/PlatformBootManager.c/
RfsProtection.c source lines, scoped `\bSCM\b` counts 2/0/0/0,
BootManager.c:48 + MsBootOptionsLib.c:246 + a71.dsc:143 lines, audit
tokens. `--seed`: flips the `S` of `SCM` inside the phrase in a tmp
copy of FD2 inner FV (`tmp/phase-scm1/seed-inner.bin`, removed by
harness) → pinned inner sha + phrase-count checks FAIL rc1,
production img untouched. Exit 0/1/2. Runs:
`logs/phase-scm1-harness.log` (PASS rc0),
`logs/phase-scm1-seed.log` (FAIL rc1).

## Cleanup

Scratch `tmp/phase-scm1/` deleted after runs and verified absent
(`logs/phase-scm1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-scm1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-scm1-seed-postclean.log`); `out/` img shas unchanged
(harness pins).
