# EXITBS1 audit — ExitBootServices callback registrations in FD2 BdsDxe (orig comparison)

Lane EXITBS1. LIGHT: no builds, no device/flash, no QEMU/network, no
disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s/run.
Scratch only `tmp/phase-exitbs1/` (deleted at end, verified absent).
Logs: `logs/phase-exitbs1-*.log`. `out/*.img` read-only (img/FD/inner/
PE shas pinned in harness).

## Verdict

`EXITBS-CALLBACKS-NAMED` — in FD2 BdsDxe the ExitBootServices
registration cluster is the DEBUG-string block around SCM phrase
`Failed to Locate SCM Protocol` @PE `0x569a4` (run @`0x569a0`): SFS
@`0x56940`, GOP @`0x56970`, SCM @`0x569a0`, FV2 @`0x569d0`, then
`%a: Failed to Call Exit Boot Services Callback! Status = %r`
@`0x56a00` (MATCH SCM1, live re-measured). The callback itself is
named only outside this window: `ExitBootServicesCallback` symbol
@`0x54d88`, `RegisterEBSCallback` @`0x54dd0`, and the contiguous
`ExitBootServices` token ×2 whole-PE (second @`0x566cd` in the
Create-ExitBootServices-Event DEBUG string). Inside the window the
contiguous token count is 0; the spaced string at `0x56a00` is the
in-window evidence. The handler name `ScmExitBootServicesHandler`
never appears in the PE (×0 whole PE); its identity rests on
`PlatformBootManager.c:91` + the SCM GUID + the `%a` DEBUG string
at `:93`. Orig BdsDxe has none of the EBS/SCM consumer strings
(whole-PE ×0); its SFS/GOP/FV2 cluster sits 0xae0 lower
(`0x55e60`/`0x55e90`/`0x55ec0`, SFS phrase @`0x55e64`).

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
`scripts/test-scm1.py` (itself from `test-bootorder1.py` /
`test-fd2bin1.py`) in `scripts/test-exitbs1.py`, with the SCMDXE1
call-site pins. BdsDxe `6D33944A-EC75-4855-A54D-809C75241F6C` type
0x07: orig PE 415744 B / `99f91cc5…ee2`, FD2 PE 435200 B /
`3c9e77fb…f894` (MATCH SCM1/BOOTORDER1 tables, harness-pinned).
Window FD2: PE `[0x567a4:0x56da4)` = anchor `0x569a4` −512 B ..
+1024 B; printable runs = ascii `[\x20-\x7e]{4,}` file-order.

## Task 1 — FD2 window runs (29, file-order; first/last edge-truncated)

```
0x567a4 A 'o Create a New FV Boot Option! Status = %r'            (trunc. left)
0x567d0 A '%a: Failed to Initialize Boot Load Option! Status = %r'
0x56808 A '%a: Failed to Modify RFS Protection! Status = %r'
0x56840 A '[KEP] Failed to Unprotect Winload .text Section! Status = %r'
0x56880 A '[KEP] Failed to Reprotect Winload .text Section! Status = %r'
0x568c0 A '%a: Failed to get Device Path of EFI Application! Status = %r'
0x56900 A '%a: Failed to Locate Loaded Image Protocol! Status = %r'
0x56940 A '%a: Failed to get SFS Protocol! Status = %r'
0x56970 A '%a: Failed to Locate GOP Protocol! Status = %r'
0x569a0 A '%a: Failed to Locate SCM Protocol! Status = %r'
0x569d0 A '%a: Failed to Locate FV2 Protocol! Status = %r'
0x56a00 A '%a: Failed to Call Exit Boot Services Callback! Status = %r'
0x56a40 A '%a: Failed to Locate STI Device Path! Status = %r'
0x56a78 A '%a: Failed to Open FS Volume! Status = %r'
0x56aa8 A '%a: Failed to Close FS Volume! Status = %r'
0x56ad8 A '%a: Failed to get ACPI SDT Protocol from Handle! Status = %r'
0x56b18 A '%a: Failed to Locate GOP Protocol from Handle! Status = %r'
0x56b58 A '%a: Failed to get STI Protocol from Handle! Status = %r'
0x56b98 A '%a: Failed to Locate ACPI SDT Protocol Handle! Status = %r'
0x56bd8 A '%a: Failed to Add New Boot Load Option Variable! Status = %r'
0x56c18 A '%a: Failed to Reset STI Device! Status = %r'
0x56c48 A '%a: Failed to Init Boot Option for %a! Status = %r'
0x56c80 A '%a: Failed to Get Application Name of %a! Status = %r'
0x56cb8 A '%a: Failed to Open "SiPolicy.p7b"! Status = %r'
0x56ce8 A '%a: Failed to Delete "SiPolicy.p7b"! Status = %r'
0x56d20 A 'GetPlatformBootGraphic Status: %r'
0x56d48 A '[%a %a:%d] error: %r'
0x56d60 A "[%a %a:%d] can't draw. Error: %r"
0x56d88 A "[%a %a:%d] we aren't setup t"                            (trunc. right)
```

Count: 29 ascii runs ≥4 chars, utf16 runs ≥4 ×0 in window. Callback/
handler/protocol-relevant runs: SCM @`0x569a0` (phrase @`0x569a4`,
`SCM` @`0x569b5`), Call-Exit-Boot-Services-Callback @`0x56a00`
(spaced `Exit Boot Services` @`0x56a13`, `Callback` @`0x56a26`),
Modify-RFS @`0x56808` (the `ProtectRfsSharedArea` family string,
FD2-only per Task 3). Rest are adjacent locate/init DEBUG literals
of the same linked cluster.

## Task 2 — token census in window (actual byte counts)

| token | FD2 window | orig analogous* | orig same-offset† | FD2 whole PE | orig whole PE |
|---|---|---|---|---|---|
| `ExitBootServices` | 0 | 0 | 0 | **2** @`0x54d88`,`0x566cd` | 0 |
| `Callback` | **1** @`0x56a26` | 1 @`0x55c65` (edge‡) | 0 | 10 | 7 |
| `Handler` | 0 | 0 | 0 | 0 | 0 |
| `Scm` | 0 | 0 | 0 | 0 | 0 |
| `SCM` | **1** @`0x569b5` | 0 | 0 | 1 | 0 |
| `Exit Boot Services` (spaced) | 1 @`0x56a13` | 0 | 0 | 1 | 0 |
| `ScmExitBootServicesHandler` | 0 | 0 | 0 | 0 | 0 |
| `GOP` | 2 @`0x56985`,`0x56b2d` | 2 @`0x55ea5`,`0x55fdd` | 0 | 5 | 5 |
| `SFS` | 1 @`0x56952` | 1 @`0x55e72` | 0 | 1 | 1 |
| `FV2` | 1 @`0x569e5` | 1 @`0x55ed5` | 0 | 1 | 1 |

\* orig analogous = `[0x55c64:0x56264)` (its SFS phrase `0x55e64`
−512..+1024). † orig same PE offsets `[0x567a4:0x56da4)`. ‡ orig
analogous `Callback` @`0x55c65` is the left-edge-truncated
` Callback Event! Status = %r` run (Create-Callback-Event DEBUG),
not an ExitBootServices string. utf16 `ExitBootServices`/`Callback`/
`Handler`/`Scm` ×0 in both whole PEs.

Whole-PE `Callback` accounting: orig 7 = BdsDxe-core names
(UnregisterKey/FileSystem/Acpi/BmHotkey/Create+Register Callback
Event); FD2 10 = same 7 + `ExitBootServicesCallback` @`0x54d88` +
`RegisterEBSCallback` @`0x54dd0` + in-window `…Call Exit Boot
Services Callback!…` @`0x56a26` (each pinned by harness). Second
contiguous `ExitBootServices` @`0x566cd` sits in
`%a: Failed to Create ExitBootServices Event! Status = %r`
(source `PlatformBootManager.c:111`) — the registration-failure
string, ~0x2d7 before the window start.

Protocol-fragment classification (adjacent runs quoted in Task 1):
SFS @`0x56940` and GOP @`0x56970` (+ second GOP-from-Handle
@`0x56b18`) and FV2 @`0x569d0` are pre-existing locate-DEBUG
literals present in orig too (shifted, Task 3) — generic
protocol-locate failures `%a: Failed to get/Locate <P> Protocol!`,
not callback registrations. SCM @`0x569a0` is FD2-only, inserted
in the GOP→FV2 sequence (48 B slot `0x569a0..0x569cf` before FV2
@`0x569d0`; orig FV2 follows GOP directly — shift grows
0xae0→0xb10 across the slot, Δ0x30). The @`0x56a00`
Call-Exit-Boot-Services-Callback run is FD2-only and source-paired
with the SCM run (:86/:93, same function).

## Task 3 — orig comparison (offsets actual)

**Same-offset spot:** orig `[0x567a4:0x56da4)` = 39 ascii runs ≥4,
all census tokens ×0 in-window (table above). This is a different
region, not the cluster: it contains `DeviceBootManager: HakiShim
%g not found in any FV` @`0x567c0` and `DEVICE_STATE_*` names — the
orig PE is shifted (−0xae0 at the cluster), so same-offset ≠
same-region.

**Analogous spot:** orig cluster anchored at its SFS phrase
@`0x55e64` (window `[0x55c64:0x56264)`) = 30 runs; SFS run
@`0x55e60`, GOP @`0x55e90`, FV2 @`0x55ec0` (phrases @`0x55e64`/
`0x55e94`/`0x55ec4`), no SCM slot, no Call-EBS run. Top diffs
(≤10 quoted): FD2-only interior strings vs orig-analogous —

```
'%a: Failed to Locate SCM Protocol! Status = %r'                 (FD2 @0x569a0)
'%a: Failed to Call Exit Boot Services Callback! Status = %r'    (FD2 @0x56a00)
'%a: Failed to Modify RFS Protection! Status = %r'               (FD2 @0x56808)
```

plus 2 window-edge artifacts (FD2 truncated
`o Create a New FV Boot Option!…` / `…we aren't setup t`, whose
full texts exist in orig). Orig-only interior strings in its
analogous window: `'%a: Failed to Display Boot Logo!…'`,
`'%a: Failed to Display No Boot OS Logo!…'`,
`'DeviceBootManager: cannot write %s: %r'` (window-alignment
epiphenomena of the −512 anchor, whole-PE presence not claimed).
**FD2-only callback strings list:** the Call-EBS-Callback DEBUG
string @`0x56a00` (in-window) + whole-PE `ExitBootServicesCallback`
@`0x54d88`, `RegisterEBSCallback` @`0x54dd0`, contiguous
`ExitBootServices` @`0x566cd` — all ×0 in orig whole PE.

Source linkage (live `PlatformBootManager.c`, SCMDXE1 pins):
`:76` `ExitBootServicesCallback`, `:84` `LocateProtocol
(&gQcomScmProtocolGuid,…)`, `:86-87` locate-failure DEBUG+`return`,
`:90` `// Call Exit Boot Services Callback`, `:91`
`ScmProtocol->ScmExitBootServicesHandler(ScmProtocol)`, `:93-94`
handler-failure DEBUG+`return` (prompt shorthand `:90-91` =
comment+call), `:103` `RegisterEBSCallback`, `:109`
`CreateEventEx(…, ExitBootServicesCallback, …, 
&gEfiEventExitBootServicesGuid, …)`, `:111` Create-EBS-Event
DEBUG, `:119-125` `DeviceBootManagerBdsEntry()` →
`ProtectRfsSharedArea(); RegisterEBSCallback();`.

Boot-priority read: BDS entry registers the EBS event
(`DeviceBootManagerBdsEntry:119-125`, FD2+ Qcom fallback) →
BootOrder walk/boot selection (BOOTORDER1) → chosen loader calls
ExitBootServices → callback locates SCM (`:84`) then calls its
handler (`:91`). Post-selection exit notification, not a
BootOrder actor; either failure step is DEBUG + `return` only,
no boot abort. Orig a71 `DeviceBootManagerLib` links no such
consumer (all tokens ×0).

## UNRESOLVED

- Handler literal gap: `ScmExitBootServicesHandler` ×0 and `Scm`
  ×0 in FD2 whole PE — the PE names the callback function and
  DEBUG strings, never the handler field; handler identity is
  source `:91` + GUID bytes (FD2 BdsDxe SCM GUID @`0x5d070`,
  SCMDXE1) only. Call site not disassembled (CAPS).
- Runtime reach: whether LocateProtocol succeeded / handler ran
  on hardware — no device log in scope (carried from SCM1).
- SCM1 dedup question unchanged: 1 PE SCM phrase for 2 identical
  source literals (`PlatformBootManager.c:86`, `RfsProtection.c:120`).

## Harness

`scripts/test-exitbs1.py` (stdlib): live re-extraction of orig+FD2
read-only — pinned img/FD/inner/BdsDxe-PE shas, FFS 92/94, SCM
anchors MATCH SCM1 (phrase `0x569a4`/`0x569b5`, neighbor runs
`0x56940`/`0x56970`/`0x569a0`/`0x569d0`/`0x56a00`), FD2 window
`[0x567a4:0x56da4)` 29 runs + edge truncations + token census
(window and whole-PE, ascii+utf16), orig same-offset 39 runs ×0
tokens + HakiShim marker @`0x567c0`, orig analogous
`[0x55c64:0x56264)` 30 runs + tokens + FD2-only interior set
equality, `PlatformBootManager.c` exact lines 76/84/86/90/91/93/
103/109/111/119/122/125, audit tokens. `--seed` flips the `S` of
SCM in a tmp copy of FD2 inner FV (`tmp/phase-exitbs1/seed-inner.bin`,
removed by harness) → pinned inner sha FAIL rc1, production img
untouched. Exit 0/1/2. Runs: `logs/phase-exitbs1-harness.log`
(PASS rc0), `logs/phase-exitbs1-seed.log` (FAIL rc1), plus
post-cleanup pair.

## Cleanup

Scratch `tmp/phase-exitbs1/` deleted after runs and verified absent
(`logs/phase-exitbs1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-exitbs1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-exitbs1-seed-postclean.log`); `out/` img shas unchanged
(harness pins).
