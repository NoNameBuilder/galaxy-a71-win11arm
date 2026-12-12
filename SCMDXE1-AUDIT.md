# SCMDXE1 audit — ScmDxe module census across orig/FD2/FD16/FD17

Lane SCMDXE1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/strings only, `nice -n 10`, ≤45s/run. Scratch only
`tmp/phase-scmdxe1/` (deleted at end, verified absent). Logs:
`logs/phase-scmdxe1-*.log`. Trees/`out/*.img` read-only (img/FD/inner/
PE shas pinned in harness; spot-checked unchanged).

## Verdict

`SCMDXE-PRODUCER-NAMED` — `ScmDxe`
`2D7A83E3-E343-4FFB-9109-631F2EE11694` (FFS type 0x07 DRIVER, UI name
`ScmDxe`) is **PRESENT in all four FDs, FFS 49222 B, PE32 49152 B,
byte-identical in every FD** (FFS-raw sha256
`4c49248a3e1e55b8b4ec3b5f023e9303d541b24e1466027fbaa1d8e9454d6639`,
PE sha256
`0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f`,
PE32 header offset `0xe58`). Its PE contains the SCM protocol GUID
`77ED108D-8524-4B8B-9D2E-34987AECB9C1` (`gQcomScmProtocolGuid`,
Secure Channel Messaging, MATCH SCM1 live re-read below) as
`bytes_le` ×1 @PE `0xa040` in all four FDs — the producer-side GUID
reference. BdsDxe (consumer) contains the same GUID `bytes_le` ×0 in
orig, ×1 in FD2/FD16/FD17 (MATCH SCM1), so SCM *production* never
changed; only the BdsDxe *consumer* appeared FD2+ (R02 fallback, SCM1/
BOOTORDER1). Gap: GUID-byte presence alone does not prove the
`InstallProtocolInterface` call site or the handler's internal
semantics (prebuilt PE, no disassembly under CAPS) — see UNRESOLVED.

## Method (FD2BIN1/FD17BIN1 reused, quoted)

> Extraction method (quoted from MEMMAP1/MEMMAPFD2 audits): Android boot
> header v1, kernel size at img+8, kernel at offset 2048, gzip via
> `zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim +
> 3145728 B FD; unused tail 388050 B (DTB) both sides.
> (FD2BIN1-AUDIT.md:20-23; FD17BIN1-AUDIT.md:22-25 same)

> Primary: FV/FFS header parse (stdlib), structures quoted from tree
> headers: `PiFirmwareVolume.h:87-150` (`EFI_FIRMWARE_VOLUME_HEADER`:
> FvLength@+0x20, Signature@+0x28=`_FVH`, HeaderLength@+0x30,
> ExtHeaderOffset@+0x34; ext-header size @+16) and
> `PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
> Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
> APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
> (PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
> GUID_DEFINED DataOffset@+20, lines 363-380).
> (FD2BIN1-AUDIT.md:35-44; FD17BIN1-AUDIT.md:37-45 same)

Walk logic (`embedded`/`fv_start`/`walk`/`inner_of`) reused from
`scripts/test-scm1.py` (itself from `test-bootorder1.py` /
`test-fd2bin1.py`) in `scripts/test-scmdxe1.py`. ScmDxe rows in prior
censuses: FD2BIN1-AUDIT.md:76 "Unchanged 49 = prebuilt Qualcomm
binaries (41 PE with peoff 0xe58/3 sections, e.g. ScmDxe/TzDxe
byte-identical)"; FD17BIN1-AUDIT.md:66-67 "Identical 52 = 43 prebuilt
PE (peoff 0xe58; incl. … ScmDxe/TzDxe byte-identical)"; SCM1-AUDIT.md:
67-70 producer row all builds 49222 B. This lane re-measures live.

GUID byte-search method (stated): protocol GUID from
`uuid.UUID("77ED108D-8524-4B8B-9D2E-34987AECB9C1")`, searched as
`bytes_le` = `<IHH8B` little-endian fields = hex
`8d10ed7724858b4b9d2e34987aecb9c1` (16 B) in the extracted PE32 blob
(section 0x10 payload concatenated, FD2BIN1/SCM1 method). Big-endian
`bytes` form searched too: ×0 in both ScmDxe and BdsDxe PEs, all FDs
(le-only hit, as expected for EFI_GUID in PE `.data`).

## Task 1 — ScmDxe presence per FD (live actuals)

Inner FV counts (FD2BIN1 method): orig 92, FD2 94, FD16/FD17 97 FFS
(MATCH SCM1/BOOTORDER1/FD17BIN1).

| FD | ScmDxe | FFS GUID | type | FFS off (inner) | FFS size | PE32 len | PE sha256 |
|---|---|---|---|---|---|---|---|
| orig | PRESENT | `2D7A83E3-E343-4FFB-9109-631F2EE11694` | 0x07 | 376160 | 49222 | 49152 | `0888b0f9…8d84f` |
| FD2 | PRESENT | same | 0x07 | 568672 | 49222 | 49152 | `0888b0f9…8d84f` |
| FD16 | PRESENT | same | 0x07 | 575360 | 49222 | 49152 | `0888b0f9…8d84f` |
| FD17 | PRESENT | same | 0x07 | 575360 | 49222 | 49152 | `0888b0f9…8d84f` |

Full PE/FFS shas (harness-pinned, identical all FDs):
PE `0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f`,
FFS-raw `4c49248a3e1e55b8b4ec3b5f023e9303d541b24e1466027fbaa1d8e9454d6639`.
Sections all FDs: `[0x13 DXE_DEPEX 18 B, 0x10 PE32 49152 B, 0x15
USER_INTERFACE 14 B]` (`ScmDxe\0` UTF-16). PE tokens (contrast):
ascii `Scm` ×5, `ScmDxe` ×3, ascii `SCM` ×0, all FDs.
**PRESENT-ABSENT table: PRESENT ×4, ABSENT ×0.** No FD lacks the
producer; orig included (consumer absent there, Task 2 — producer
precedes/exists independent of the R02 consumer swap).

## Task 2 — Protocol GUID (EFIScm.h live re-read, MATCH SCM1)

Live tree `/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIScm.h`:

```
:57  extern EFI_GUID gQcomScmProtocolGuid;
:197   Interface for sending a command to the SCM DXE.
:372   Qualcomm Technologies Inc Secure Channel Messaging (SCM) Protocol interface.
:377 struct _QCOM_SCM_PROTOCOL {
:384   QCOM_SCM_EXIT_BOOT_SERVICES ScmExitBootServicesHandler;
```

Line 372 verbatim = SCM1-AUDIT.md:14-15 / `:135-136` quote — **MATCH,
no drift**. GUID value live
`Silicon/Qualcomm/QcomPkg/QcomPkg.dec:66`:

```
gQcomScmProtocolGuid = { 0x77ED108D, 0x8524, 0x4B8B, { 0x9D, 0x2E, 0x34, 0x98, 0x7A, 0xEC, 0xB9, 0xC1 } }
```

i.e. `77ED108D-8524-4B8B-9D2E-34987AECB9C1` = SCM1. Distinct
`gQcomScmModeSwithProtocolGuid` (dec:81, SCM1) is not this GUID.

GUID `bytes_le` presence in extracted PEs (live actuals):

| PE | orig | FD2 | FD16 | FD17 |
|---|---|---|---|---|
| ScmDxe (49152 B) | ×1 @`0xa040` | ×1 @`0xa040` | ×1 @`0xa040` | ×1 @`0xa040` |
| BdsDxe | ×0 | ×1 @`0x5d070` | ×1 @`0x5d980` | ×1 @`0x5d980` |

BdsDxe offsets MATCH SCM1-AUDIT.md:101-102 (FD2 `0x5d070`, 48 B after
MsBootPolicy GUID) and SCM1 harness pins (`0x5D070`/`0x5D980`). ScmDxe
raw-FFS offset of the same hit: FFS+`0xa074` all FDs (FFS header 24 B
+ DEPEX section 18+pad + section header 4). **GUID match: YES** —
producer and (FD2+) consumer contain the identical 16-byte
`bytes_le` GUID; orig BdsDxe ×0 consistent with SCM phrase ×0 there
(orig phrase `0x569a4` FD2 / `0x56dfc` FD16+ per SCM1/BOOTORDER1,
re-asserted in harness as consumer-side sanity).

## Task 3 — Consumer call site (PlatformBootManager.c:86 ±10, live)

Live `Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c`
lines 76-96 (`:86` ±10, verbatim):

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
```

Purpose from comments/adjacent lines only: on ExitBootServices event,
locate `gQcomScmProtocolGuid`, then invoke its
`ScmExitBootServicesHandler` (`// Call Exit Boot Services Callback`,
:90-91) — i.e. notify the SCM (Secure Channel Messaging) DXE that
boot services are exiting / give it its exit-boot-services callback.
Failure at either step is DEBUG + `return` only (:86-87, :93-94); no
boot abort. Registered via `CreateEventEx(...,
&gEfiEventExitBootServicesGuid, ...)` (`:109`, `RegisterEBSCallback`
:103) from `DeviceBootManagerBdsEntry()` (`:119-125`, SCM1/BOOTORDER1
chain). Internal semantics of the handler in the prebuilt ScmDxe PE
(e.g. secure-channel teardown vs notification payload) are **not**
in source scope here and are not claimed.

Boot-priority placement: SEC → DxeCore → DXE dispatch (ScmDxe
producer present/dispatched as a normal DXE driver, all FDs) →
BdsDxe BDS entry registers the EBS callback (FD2+ Qcom fallback;
orig a71 `DeviceBootManagerLib` has no SCM locate) → BootOrder walk
already done by then (BOOTORDER1: MsBootPolicy `Internal Storage`
first FD2+, HakiShim orig) → chosen loader calls ExitBootServices →
callback locates SCM + calls handler. SCM is therefore a
post-boot-selection exit notification, not a BootOrder actor.

## UNRESOLVED

- Install proof: `bytes_le` ×1 in ScmDxe PE @`0xa040` shows the
  producer references the identical GUID; the
  `InstallProtocolInterface` call site inside the prebuilt PE is not
  disassembled (CAPS: grep/strings only). Producer naming rests on
  module name + GUID presence + SCM1's source-side protocol
  definition, not on a traced install.
- Handler semantics: what `ScmExitBootServicesHandler` does inside
  prebuilt ScmDxe (notify vs channel close vs other) — comments at
  the call site say only "Call Exit Boot Services Callback".
- Runtime reach: whether ScmDxe dispatched / protocol installed /
  locate succeeded on hardware — no device log in scope (carried
  from SCM1 UNRESOLVED).
- SCM1's identical-literal count question (1 PE phrase for 2 source
  literals) unchanged, not in this lane's scope.

## Harness

`scripts/test-scmdxe1.py` (stdlib, `nice -n 10` ≤30s class runs):
live re-extraction of all 4 imgs read-only — pinned img/FD/inner
shas, FFS counts 92/94/97/97, ScmDxe row per FD (GUID/type/name/
offset/FFS 49222/PE 49152/PE+FFS shas/sections/tokens), SCM GUID
`bytes_le` ×1 @`0xa040` in ScmDxe PE all FDs (+ raw FFS `0xa074`,
big-endian ×0), BdsDxe PE shas + GUID `bytes_le` 0/`0x5d070`/
`0x5d980`/`0x5d980` + phrase sanity (FD2 `0x569a4`, SCM `0x569b5`),
EFIScm.h live line-number pins (:57/:197/:372/:377/:384 exact-index),
QcomPkg.dec:66 GUID fields, PlatformBootManager.c:76-96 exact-index
context (:83 comment, :84 locate, :86 debug, :90 comment, :91
handler), audit tokens. `--seed`: flips first GUID byte in a tmp
copy of FD2 inner FV at the ScmDxe hit (`tmp/phase-scmdxe1/
seed-inner.bin`, removed by harness) → pinned inner sha + ScmDxe
GUID-count checks FAIL rc1, production img untouched. Exit 0/1/2.
Runs: `logs/phase-scmdxe1-harness.log` (PASS rc0),
`logs/phase-scmdxe1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-scmdxe1/` deleted after runs and verified absent
(`logs/phase-scmdxe1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-scmdxe1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-scmdxe1-seed-postclean.log`); `out/` img shas unchanged
(harness pins).
