# HAKISHIM1 audit — HakiShim role (orig-only 55348 B, removed in FD2 by R03/R04)

Lane HAKISHIM1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/strings only, `nice -n 10`, ≤45s/run. Scratch only
`tmp/phase-hakishim1/` (deleted at end, verified absent). Logs:
`logs/phase-hakishim1-*.log`. Trees/`out/*.img` read-only (img shas
pinned in harness before/after seed).

## Verdict

`HAKISHIM-ROLE-NAMED` — HakiShim is the **HakiOS/XNU payload loader
shim**, a BDS-launched `UEFI_APPLICATION` (not a display/console/DT
driver, not early SEC/PEI/DXE): it takes the XNUP payload (BootShim
copy at `0xF0000000`, else `\EFI\HakiOS\haki.payload` from a volume),
extracts `loader.efi`, manually maps that PE at fixed `0xC0000000`
(avoiding `gBS->LoadImage`, which its source says hangs on this
phone), and calls the loader entry directly. It was registered as
BootOrder[0] by a71's `DeviceBootManagerLib`. Removed in FD2
**intentionally as the Windows variant** (R03 DSC component + R04 FDF
INF, patch comment verbatim below) — no conflict/DEPEX/side-effect
evidence in any R03/R04 line. It has no DEPEX section (0 GUIDs) and
is absent from APRIORI (71 GUIDs both sides), so its absence cannot
gate DisplayDxe dispatch; boot-priority-wise it runs only when BDS
launches BootOrder[0], after DxeCore memory-services init, so the
orig-reboot-loop/FD2-display contrast is not a pre-DxeCore
HakiShim effect (static class only; runtime reach unresolved, below).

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

Walk logic reused verbatim from `scripts/test-fd2bin1.py`
(`embedded`/`fv_start`/`walk`/`inner_of`/`depex_guids`) in
`scripts/test-hakishim1.py`. Live re-extraction MATCHes FD2BIN1 row 8
(orig-only, type 0x09, 55348 B) and FD2MODADD1 pins exactly.

## Task 1 — source hunt (SOURCE-PRESENT, not binary-only)

Scoped `HakiShim` text grep (skip `.efi/.img/.bin/.aml/.o/.a`, `.git`):

| scope | hits/files | note |
|---|---|---|
| live `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg` | **29 / 8** | harness-live actual (see below) |
| feed `/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg` | 29 / 8 | INF/C sha-identical to live |
| clone `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg` | 29 / 8 | INF/C sha-identical to live |
| `/home/signalss/a71/UniXNU/out/feeds` (filename scan only) | 0 `*HakiShim*` names | no source copy there; PDB path in PE points at a build-time tmp feed copy |
| project `patches/` | 15 / 7 files | removal/step records (Task 3) |

The 8 live files: `a71.dsc`, `a71.fdf`, `Application/HakiShim/{HakiShim.inf,HakiShim.c}`,
`Library/DeviceBootManagerLib/{DeviceBootManagerLib.c,.inf}`,
`Library/MemoryMapLib/MemoryMapLib.c`, `RawFiles/uefipil.cfg`.

Role tokens quoted (live tree, sha-pinned in harness:
`HakiShim.inf` `b1762e86379cf32e289bc0e2c947aeb62ce8df5c48545d3e0724eaf2b83d0c15`,
`HakiShim.c` `d651109ce13d4c39b463476aef0bd62bab366c0841711b7d088f23708497a7a5`):

- `HakiShim.inf:2` "#  Copy the HakiOS payload to its reserved address and start the loader."
- `HakiShim.inf:11` `FILE_GUID = 64478724-56DA-44F8-A2D8-0ADCE48D4F4D`
- `HakiShim.inf:12` `MODULE_TYPE = UEFI_APPLICATION`; `:14` `ENTRY_POINT = HakiShimEntry`; `:17` `HakiShim.c`
- `HakiShim.inf:33-34` `[Protocols]` / `gEfiSimpleFileSystemProtocolGuid ## CONSUMES` — **consumes only, no `PRODUCES` anywhere in the INF**; `[Guids]` `:37` `gEfiFileInfoGuid`. Libraries `:22-31`: BaseLib, CacheMaintenanceLib, BaseMemoryLib, MemoryAllocationLib, PrintLib, SerialPortLib, UefiApplicationEntryPoint, UefiBootServicesTableLib, UefiLib — no GOP/Console/DT class.
- `HakiShim.c:2` "Start HakiOS from the UniXNU boot menu."; `:4-7` payload "at a fixed physical address, copied there by the firmware before the loader runs. This application does that copy and then starts the loader"; `:12-17` no second volume read, no `gBS->LoadImage` ("never returns, so StartLoaderMapped maps the PE by hand and calls its entry point directly").
- `HakiShim.c:52-55` `#define HAKIOS_PAYLOAD_BASE (0xF0000000ULL)`, `HAKIOS_PAYLOAD_MAX (0x04000000ULL)`, `HAKIOS_PAYLOAD_PATH L"\\EFI\\HakiOS\\haki.payload"`.
- Consumed at runtime (source): `gBS->LocateHandleBuffer (ByProtocol, &gEfiSimpleFileSystemProtocolGuid, …)` (`:106`), `gBS->AllocatePages (AllocateAnyPages, EfiLoaderData, …)` (`:201`, temp staging buffer only), `CopyMem` to `HAKIOS_PAYLOAD_BASE` (`:242`), fixed loader map `Base = 0xC0000000ULL` + `gBS->AllocatePages (AllocateAddress, EfiLoaderCode, …)` (`:397-399`), DIR64 relocs (`:474`), `InvalidateInstructionCacheRange` + direct `Entry (ImageHandle, gST)` (`:497-501`), then frees own loader pages (`:509`). Produces **no protocol**; its only output is starting the loader in-place.
- Entry dispatch (`HakiShim.c:590-604`): `PayloadFromShim` first (BootShim copy at `0xF0000000`, no volume needed, `:538-546`), else `FindHakiosVolume`+`ReadPayload`, then `StartLoader`→`FindPayloadEntry (…, "loader.efi", …)` (`:525`).
- Boot registration (separate producer, linked into BdsDxe): `a71.dsc:139-143` "# Boot order: register HakiShim (the HakiOS loader start) as the first boot option." + `DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf`; `DeviceBootManagerLib.c:2-3` "register HakiShim, the start of the HakiOS loader, as the first boot option", `:38` `mHakiShimFile = { 0x64478724, 0x56DA, 0x44F8, … }`, `:159` `"DeviceBootManager: HakiShim %g not found in any FV\n"`, `:249` `"DeviceBootManager: HakiShim boot option: %r\n"`, `:219-227` writes it first in `BootOrder` (`NewOrder[0] = Number`). `a71.dsc:49` "so HakiShim boots at once" (with `PcdPlatformBootTimeOut|0`, `:52`), `a71.dsc:153` component, `a71.fdf:87` `INF a71Pkg/Application/HakiShim/HakiShim.inf` (comment `:86` "copies EFI/HakiOS/haki.payload to 0xF0000000 and starts loader.efi").
- Reserved payload window it reads: `MemoryMapLib.c:37-42` "The boot shim copies the XNUP payload here before the firmware starts … Reserved, not Conventional: DXE must not allocate over the copy before HakiShim claims it by reading it." + `{"Payload", 0xF0000000, 0x04000000, … Reserv …}`.

## Task 2 — binary census (orig FD, FD2BIN1 method, live actuals)

| side | row |
|---|---|
| orig | `64478724-56DA-44F8-A2D8-0ADCE48D4F4D` idx78 inner-off 4711464, type 0x09 APPLICATION, FFS 55348 B sha `77b28ec8b9fc27aba70136ba27ff35e940bfabeb59672f7e1aa2647e76aea122`; sections `[0x15 UI 18 B, 0x10 PE32 55296 B sha 89a57af6cc24a405196deea56e6eb7a607ddb45802925ff728ee71bf85333c45]` |
| FD2 | absent by GUID and by UI name; only-orig set = {HakiShim}, common = 91, FD2-only = 3 ACPI modules (FD2BIN1:71-74, FD2MODADD1:61) |

DEPEX: **0 sections, 0 GUIDs** — no 0x13 section in the FFS walk
(`depex_guids(b"") == []` live), so class is MODULE-ONLY: it is never
DXE-dispatcher-scheduled; BDS launches it via the Boot#### option
above. APRIORI cross-check: APRIORI FFS
`FC510EE7-FFDC-11D4-BD41-0080C73C8881` 1164 B sha
`405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28`,
71 GUIDs, byte-identical lists orig/FD2 (APRIORI1-AUDIT.md:10-14;
live here both sides) and `64478724…` absent both sides —
APRIORI1-AUDIT.md:125-126: "FD2/FD17-only AcpiTables/AcpiTableDxe/AcpiPlatform
and orig-only HakiShim are likewise absent from every APRIORI list."

PE strings (extractor: ascii ≥6 → 208 hits; UTF-16LE ≥4 → 9 hits).
20 quoted role tokens (≤25 budget):

1. `\EFI\HakiOS\haki.payload` 2. `loader.efi` (byte count ×2)
3. `HAKISHIM: ` (×1) 4. `payload: shim copy %u bytes at %x`
5. `payload: shim copy has bad size %u` 6. `payload: allocate %u pages`
7. `loader: AllocateAddressPages %u at %x begin`
8. `loader: AllocatePages %u returned %r at %x`
9. `loader: PE entry=%x image=%x size=%x` 10. `loader: sections copied`
11. `loader: %u DIR64 relocations applied`
12. `loader: icache flushed, calling entry` 13. `loader: entry returned %r`
14. `loader: no loader.efi in the payload: %r`
15. `loader: %u bytes in the payload at %x` 16. `volume found`
17. `payload: read ok` 18. `HakiShim: payload %u bytes at %x`
19. `HakiShim: loader returned %r` 20. `HakiShim: no volume with %s: %r`

Byte counts pinned live: `payload: ` ×16, `loader: ` ×18,
`AllocatePages` ×1, `AllocateAddressPages` ×1. UTF-16 set = the
payload path + 8 `HakiShim: …` prints (exact set in harness).
Negative groups, all **0** byte hits in PE: display (`Display`,
`display`, `framebuffer`, `Framebuffer`, `GraphicsConsole`, `GOP`,
`ConSplitter`), DT (`DeviceTree`, `Fdt`, `DTB`), `LoadImage`.
The only console-adjacent ascii hit is the assert macro string
`Console != ((void *) 0)` (DebugLib assert, not a console driver);
output sink in source is `SerialPortWrite` + `gST->ConOut` Print
(`HakiShim.c:81-85`) — log tracing, no framebuffer setup.

BdsDxe linkage (orig PE vs FD2 PE, live): orig contains
`DeviceBootManager: HakiShim boot option: %r` and
`DeviceBootManager: HakiShim %g not found in any FV` (byte count
`HakiShim` = 2, FD2BIN1 row 5 / :113-114); FD2 count = 0 both strings
— the registrar (R02) and the app (R03/R04) went together.

## Task 3 — removal basis (R03/R04, intentional Windows variant)

HAKIOSDIFF-AUDIT.md rows verbatim:

> | R03 | FD2 | `a71pkg-windows-acpi` DSC [Components] | `a71.dsc:150` `#a71/AcpiTables.inf`, `:153` `a71Pkg/Application/HakiShim/HakiShim.inf` | HakiShim component removed; `a71/AcpiTables.inf` enabled | driver/application dropped + ACPI component added | (:46)
> | R04 | FD2 | `a71pkg-windows-acpi` FDF HakiShim | `a71.fdf:87` `INF a71Pkg/Application/HakiShim/HakiShim.inf` | INF line removed (comment only) | driver/application dropped (never packaged) | (:47)

Build-step patch `patches/a71pkg-windows-acpi.patch` (sha
`ce60346abdc8709cf97e85901acb4e33d088b0cea3d5a58f5da63100e79949e2`, live):

- `:37` `-  a71Pkg/Application/HakiShim/HakiShim.inf` (DSC component removed)
- `:45` `-  INF a71Pkg/Application/HakiShim/HakiShim.inf`
- `:46` `+  # Windows variant (phase 3): HakiShim removed (HakiOS/XNU loader).`
- `:11-14 (+ R02 same patch)` "# Windows variant (phase 3): SecLogSerialPortLib and DeviceBootManagerLib overrides removed — … DeviceBootManagerLib only registered HakiShim first. Defaults from SiliciumPkg.dsc.inc apply, as on a52q/surya."
- Corroboration: `patches/a71pkg-fv-trim.patch:23-25` "The only Darwin-only FFS in pristine a71Pkg is HakiShim (64478724-…, a71.fdf + a71.dsc), already removed by patches/a71pkg-windows-acpi.patch"; `patches/a71pkg-mu-perfect2.patch:12` "REMOVE HakiShim DSC+FDF (a71pkg-windows-acpi)", `:34-36` "Darwin leftovers are inert source residue (HakiShim source…: 0 active DSC/FDF refs, GUIDs absent from FD binary)".
- HAKIOSDIFF-AUDIT.md:97 class: "the only true pristine-only FFS module dropped at/before FD2 … Dropped by R03/R04 (FD2). UEFI_APPLICATIONs are launched by BDS after DxeCore memory-services init → **cannot run before DxeCore-end**, exonerated for the Length hang on timing."

**Class: intentional** — a named Windows-variant removal of the
HakiOS/XNU loader path (app + its boot-option registrar), stated in
the patch itself. No conflict evidence exists in the R03/R04 lines:
no duplicate-GUID, DEPEX-gate, size, or error token; GUID is unique
(only-orig set size 1), DEPEX is empty, and later patches treat the
removal as already-decided ("deliberately NOT patched", fv-trim:22).
Not a build side-effect: both DSC build inclusion and FDF packaging
were edited, and the registrar override that launched it was removed
in the same patch (R02).

Boot-priority read (static only): SEC → DxeCore → DXE drivers
(DisplayDxe etc., APRIORI/DEPEX dispatched) → BDS → BootOrder[0]
launch of this APPLICATION. Removing it changes what BDS boots
*after* the display stack is up; it does not install/remove any
display code. Consistent with that, FD2's display-shown outcome must
be explained by FD2-era display-path deltas in other lanes
(e.g. DisplayDxe DEPEX, FD2BIN1 row 3), not by HakiShim's absence.

## UNRESOLVED

- Runtime reach on orig hardware (did BDS actually launch
  HakiShimEntry, did the manual map/reloc succeed or hang, was the
  BootShim payload copy present in the orig img): no device log in
  this lane's scope — source comments report phone hangs in
  `LoadImage`/any-pages paths that this code was written to avoid
  (`HakiShim.c:12-17,311-318,390-394`), but that is author comment,
  not a measured orig-boot trace.
- Whether removing HakiShim's `SerialPortWrite` tracing changed any
  visible output on orig: trace sink is sec_log + ConOut Print only;
  no framebuffer token exists to support a display effect either way.

## Harness

`scripts/test-hakishim1.py` (stdlib): live re-extraction of both
imgs read-only — pinned img/FD/inner shas, counts 92/94, only-orig
={HakiShim}/common=91, HakiShim type/size/off/FFS+PE shas, sections
`[0x15,0x10]` + DEPEX 0 GUIDs, FD2 absence, APRIORI 71 both +
GUID absent, PE ascii=208/uni=9 exact uni set, zero-token byte
counts (display/dt/LoadImage all 0), present-token counts
(`loader.efi`×2, `HAKISHIM: `×1, `payload: `×16, `loader: `×18),
BdsDxe HakiShim strings orig=2/FD2=0, live a71Pkg grep hits=29
files=8, INF/C/DSC/FDF/DeviceBootManagerLib/patch line tokens +
shas, audit tokens. `--seed`: flips one PE byte of HakiShim in a
tmp copy of orig inner FV (`tmp/phase-hakishim1/seed-inner.bin`,
removed by harness) → pinned FFS sha FAIL rc1, production imgs
untouched (re-hashed). Exit 0/1/2.
Runs: `logs/phase-hakishim1-harness.log` (PASS rc0),
`logs/phase-hakishim1-seed.log` (FAIL rc1).

## Cleanup

Scratch `tmp/phase-hakishim1/` deleted after runs and verified
absent (`logs/phase-hakishim1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-hakishim1-harness-postclean.log`) + `--seed` FAIL
rc1 (`logs/phase-hakishim1-seed-postclean.log`); `out/` img shas
unchanged (harness pins + seed untouched check).
