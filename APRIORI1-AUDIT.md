# APRIORI1 audit — APRIORI DXE dispatch priority list orig vs FD2 vs FD17

Lane APRIORI1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib
only, `nice -n 10`, ≤45s/run. Scratch only `tmp/phase-apriori1/` (deleted
at end, verified absent). Logs: `logs/phase-apriori1-*.log`.
`out/*.img` read-only (hash spot-checked in harness / before-after).

## Verdict

`APRIORI-DELTA-NAMED` — orig and FD2 APRIORI lists are byte-identical
(71 GUIDs, same order), so APRIORI presort cannot explain FD2-shows-display
vs orig-reboot-loop. FD17 differs only by +2 inserted XHCI GUIDs
(73 GUIDs, R20/`a71pkg-dwc3-host`); common-71 relative order unchanged
everywhere (`moved-count=0`). Unmapped GUIDs: `unmapped=0` all sides.
UNKNOWN attribution: `UNKNOWN=0` for every set/order delta below.

## Baseline quoted (DEPEX1-AUDIT.md:77-86, FD2BIN1-AUDIT.md:20-23,35-44)

> live parse (FD2BIN1 extraction method) of inner FV in both `out/`
> images: APRIORI file `FC510EE7-FFDC-11D4-BD41-0080C73C8881` present
> orig and FD2 (1164 B, RAW 1136 B = 71 GUIDs), DisplayDxe GUID
> `4138022F-…` in the list both sides. `Dispatcher.c:1434-1441`:
> APRIORI entry sets `DriverEntry->Dependent = FALSE;`
> `DriverEntry->Scheduled = TRUE;` — DEPEX never evaluated.

> Extraction method (quoted from MEMMAP1/MEMMAPFD2 audits): Android boot
> header v1, kernel size at img+8, kernel at offset 2048, gzip via
> `zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim +
> 3145728 B FD; unused tail 388050 B (DTB) both sides.

> Primary: FV/FFS header parse (stdlib), structures quoted from tree
> headers: `PiFirmwareVolume.h:87-150` (`EFI_FIRMWARE_VOLUME_HEADER`:
> FvLength@+0x20, Signature@+0x28=`_FVH`, HeaderLength@+0x30,
> ExtHeaderOffset@+0x34; ext-header size @+16) and
> `PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
> Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
> APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
> (PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
> GUID_DEFINED DataOffset@+20, lines 363-380). Walk pattern follows prior
> project scripts `test-rtc513uefi.py` (inner-FV walk + LZMA
> `FORMAT_ALONE` decompress) and `test-secassert.py` (outer-FV
> first-FFS/SEC-TE walk).

GUID-list format (DEPEX1 harness `test-depex1.py:97-100`, reused here):
single RAW section (0x19) payload split in 16 B chunks, each chunk
`uuid.UUID(bytes_le=chunk)` upper-case — no opcodes, no terminator.
`MdePkg/Include/Guid/Apriori.h` semantics (DEPEX1:81-82): "list of FV
filenames that the DXE dispatcher will schedule regardless of the
dependency grammar".

## Task 1 — locate + parse per FD (live verified, actuals govern)

Method: FD2BIN1 extraction above → find inner-FV GUID
(`9E21FD93-9C72-4C15-8C4B-E77F1DB2D792`, GUID_DEFINED LZMA) → LZMA
`FORMAT_ALONE` decompress → inner-FV FFS walk from FV header (ext-header
size @+16) → FFS GUID `FC510EE7-FFDC-11D4-BD41-0080C73C8881`, type 0x02
FREEFORM, first FFS in inner FV (idx0, inner off 128) all sides → its
single RAW section parsed as 16 B GUID list. Module names: UI section
(0x15, UTF-16LE) of each inner FFS (FD2BIN1 module-map method).

| side | img size / sha256 | FD sha256 | inner len / modules | APRIORI FFS | RAW payload | GUID count |
|---|---|---|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | 1488896 / `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | 6664200 / 92 | 1164 B, sha256 `405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28` | 1136 B, sha256 `73d25a1a95f2e775702b59494e2426185bbddb40a23e55f19ce0fb6bea381688` | **71** |
| FD2 `out/Mu-a71-boot-bisect.img` | 1517568 / `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | 8896520 / 94 | 1164 B, sha256 `405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28` | 1136 B, sha256 `73d25a1a95f2e775702b59494e2426185bbddb40a23e55f19ce0fb6bea381688` | **71** |
| FD17 `out/Mu-hakios-fd17.img` | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 9232392 / 97 | 1196 B, sha256 `5774e2d884179800e0d804ae41b32a7f3fd0801eeb4240025765156021c14157` | 1168 B, sha256 `0d6c56a5e8715d77bb9d0d1b010212bb969b42afa7a2fbb9be4d81482fde69f0` | **73** |

Counts: `71/71/73` (orig/FD2/FD17). BootShim 464 B sha
`3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` and
gzip EOF + 388050 B unused tail all sides. FD17 img/FD shas match
FD17DESC1-AUDIT.md pins (`f155fde3…` / `1521ec9d…`); orig/FD2 match
MEMMAPFD2/FD2BIN1 pins (`b908c665…` / `0c30ac8a…`). No duplicates in any
list. Full named lists: harness parses live; probe order excerpt in
Task 2 / early-core table below.

## Task 2 — GUID→name map, set + order diffs

Name map = FD2BIN1 inventories extended live to FD17 (same UI-section
method): orig 92 modules, FD2 94, FD17 97. Every APRIORI GUID resolves
to a UI name on its own side: mapped 71/71/71-73, `unmapped=0` all sides.

| class | GUIDs (name) | count |
|---|---|---|
| only-orig | — | 0 |
| only-FD2 | — | 0 |
| only-FD17 | `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1` (XhciPciEmulation), `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` (XhciDxe) | 2 |
| common (all 3) | remaining 71 GUIDs (DxeCore … GraphicsConsoleDxe, incl. DisplayDxe `4138022F-06C7-4F79-9C94-7E33B511A4E7`) | 71 |

Pairwise: orig−FD2 = FD2−orig = ∅ (lists identical, RAW/FFS shas equal);
FD17−orig = FD17−FD2 = the XHCI pair; orig−FD17 = FD2−FD17 = ∅.

Order among common GUIDs: relative sequences identical in all 3 pairwise
comparisons — `moved-count=0` (orig→FD2, orig→FD17, FD2→FD17), no
divergent common position to list (first-10 divergent: none). The only
positional effect is FD17 insertion at absolute idx53-54
(XhciPciEmulation idx53, XhciDxe idx54, between UsbfnDwc3Dxe idx52 and
UsbBusDxe); every common GUID after idx52 shifts absolute position +2
(e.g. DisplayDxe orig idx61 / FD2 idx61 / FD17 idx63), relative order
unchanged. Before the insertion point (idx0..52) absolute positions are
identical all sides.

Boot-behaviour read (static only): orig vs FD2 presort is provably
identical, so the FD2-display vs orig-reboot-loop split is NOT an
APRIORI set/order effect — consistent with DEPEX1 (DisplayDxe
APRIORI-scheduled both sides, DEPEX bypassed via `Dispatcher.c:1434`
`Dependent=FALSE`). FD17's +2 APRIORI entries schedule the DWC3 host
pair before UsbBusDxe in FD17 only; no device claim made here.

## Task 3 — attribution + early-DXE-core flag

Attribution of the only delta (FD17-only XHCI pair): `a71pkg-dwc3-host`
patch (`patches/a71pkg-dwc3-host.patch`: adds XhciPciEmulationDxe +
XhciDxe INF lines to `DXE.inc` and `APRIORI.inc` after UsbfnDwc3Dxe,
before UsbBusDxe — exactly the live idx53-54 insertion point; "packaged
exactly like 49 sister platforms … a52qPkg DXE.inc/APRIORI.inc"), applied
in FD17 build per FD17HAKIOS1-AUDIT.md mapping table (`dwc3-host …
APRIORI.inc … APPLIES`, DWC3 vendor step copies XhciDxe/XhciPciEmulation
binaries byte-equal, mapping2 grep `XhciDxe/XhciPciEmulationDxe in
DXE/APRIORI`). HAKIOSDIFF-AUDIT.md row R20 names the same step
(`a71pkg-dwc3-host … adds XhciPciEmulationDxe.inf + XhciDxe.inf to
DXE.inc + APRIORI.inc`). FD2-era steps (R01–R07 per HAKIOSDIFF/FD2BIN1)
touch no APRIORI line — hence orig=FD2 identity. Module-set context
(not APRIORI): FD17-only vs FD2 modules UiApp (`462CAA21-7614-4503-836E-8AB6F4662331`,
R17/`a71pkg-xhci-input`, UEFI_APPLICATION dispatched on demand,
deliberately NOT in APRIORI.inc per patch header) + the XHCI pair;
FD2/FD17-only AcpiTables/AcpiTableDxe/AcpiPlatform and orig-only
HakiShim are likewise absent from every APRIORI list. No other
adds/removes/orders exist to attribute: `UNKNOWN=0`.

Early-DXE-core modules (DxeCore-adjacent/GCD/memory first-10 APRIORI
slots), identical presence+order all 3 sides:

| idx | GUID | name | orig | FD2 | FD17 |
|---|---|---|---|---|---|
| 0 | `D6A2CB7F-6A18-4E2F-B43B-9920A733700A` | DxeCore | ✓0 | ✓0 | ✓0 |
| 1 | `80CF7257-87AB-47F9-A3FE-D50B76D89541` | PcdDxe | ✓1 | ✓1 | ✓1 |
| 2 | `90A49AFD-422F-08AE-9611-E788D3804845` | EnvDxe | ✓2 | ✓2 | ✓2 |
| 3 | `D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C` | ReportStatusCodeRouterRuntimeDxe | ✓3 | ✓3 | ✓3 |
| 4 | `6C2004EF-4E0E-4BE4-B14C-7362…` (full `6C2004EF-4E0E-4BE4-B14C-340EB4AA5891`) | StatusCodeHandlerRuntimeDxe | ✓4 | ✓4 | ✓4 |
| 5 | `B601F8C4-43B7-4784-95B1-F4226CB40CEE` | RuntimeDxe | ✓5 | ✓5 | ✓5 |
| 6 | `B8D9777E-D72A-451F-9BDB-BAFB52A68415` | ArmCpuDxe | ✓6 | ✓6 | ✓6 |
| 7 | `DE371F7C-DEC4-4D21-ADF1-593ABCC15882` | ArmGicDxe | ✓7 | ✓7 | ✓7 |
| 8 | `4C6E0267-C77D-410D-8100-1495911A989D` | MetronomeDxe | ✓8 | ✓8 | ✓8 |
| 9 | `49EA041E-6752-42CA-B0B1-7344FE2546B7` | ArmTimerDxe | ✓9 | ✓9 | ✓9 |

No GCD/MemoryMap-named DXE driver appears in APRIORI at all (memory-map
services are SEC/DxeCore-internal per FD2BIN1/MEMMAPFD2 — absence is
identical all sides, not a delta). DisplayDxe `4138022F-06C7-4F79-9C94-7E33B511A4E7`
present all sides (idx61/61/63 per Task 2).

## Harness

`scripts/test-apriori1.py` (stdlib only): live re-extraction + re-parse
of all 3 imgs read-only — pinned img/FD/inner shas+sizes, inner module
counts 92/94/97, APRIORI FFS 1164/1164/1196 B + RAW/FFS shas + counts
71/71/73, no-dup, `unmapped=0`, set diffs (only_fd17 = XHCI pair,
common=71), `moved-count=0` all pairs, FD17 insert idx53-54,
DisplayDxe 61/61/63, DxeCore idx0 + first-10 identical, UiApp absent
from APRIORI, module-set context, audit tokens, in-run img hash
stability. `--seed`: flips `B7F50E91…` token in tmp audit copy
(`tmp/phase-apriori1/seed-AUDIT.md`, removed by harness) → FAIL rc1,
production audit untouched. Exit 0/1/2. Runs in
`logs/phase-apriori1-harness.log` / `-seed.log`.

## Cleanup

Scratch `tmp/phase-apriori1/` deleted after runs and verified absent
(`logs/phase-apriori1-cleanup.log`); post-cleanup harness PASS +
`--seed` FAIL rc1 (`logs/phase-apriori1-harness-postcleanup.log`,
`logs/phase-apriori1-seed-postcleanup.log`); `out/` img shas unchanged
(harness in-run stability + spot hash log).
