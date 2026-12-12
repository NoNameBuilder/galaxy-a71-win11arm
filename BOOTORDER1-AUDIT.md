# BOOTORDER1 audit — BootOrder[0] identity per build (orig/FD2/FD16/FD17)

Lane BOOTORDER1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/strings only, `nice -n 10`, ≤45s/run. Scratch only
`tmp/phase-bootorder1/` (deleted at end, verified absent). Logs:
`logs/phase-bootorder1-*.log`. Trees/`out/*.img` read-only (img shas
pinned in harness).

## Verdict

`BOOTORDER-SUCCESSOR-NAMED` (static registration order; runtime NVRAM
cell unresolved below) —

| build | BootOrder[0] (fresh variable store, static source+binary) |
|---|---|
| orig | **HakiShim** `64478724-56DA-44F8-A2D8-0ADCE48D4F4D`, description `HakiOS`, prepended by a71 `DeviceBootManagerLib` (`NewOrder[0] = Number`) |
| FD2 | **MsBootPolicy `Internal Storage`** `50670071-478F-4BE7-AD13-8754F379C62F`, optional data `SSD` — first default registered (`Position=(UINTN)-1` append onto empty BootOrder), no prepend after R02 |
| FD16 | same MsBootPolicy `Internal Storage` (R02 still in effect; UiApp present but not hook-registered) |
| FD17 | same MsBootPolicy `Internal Storage` (FD17HAKIOS1 mapping applies `windows-acpi` R02 + `mu-sister-sync`) |

BootOrder is a runtime NVRAM variable, not stored in the FD; identity
below is the registration order the linked BdsDxe code executes on
`PlatformBootManagerBeforeConsole()`. Next entries FD2+: same
MsBootPolicy GUID as `USB Storage`/`USB`, then hidden FFU/MassStorage;
BootManagerMenuApp is **not** in BootOrder (`PcdBootManagerInBootOrder
|FALSE`).

## Method (FD2BIN1/APRIORI1 reused, quoted)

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

Walk logic (`embedded`/`fv_start`/`walk`/`inner_of`) reused verbatim
from `scripts/test-fd2bin1.py` in `scripts/test-bootorder1.py`.
APRIORI context (APRIORI1-AUDIT.md:10-14,122-127): APRIORI 71/71/73
GUIDs orig/FD2/FD17, UiApp FD16/FD17-only and not APRIORI-listed,
HakiShim in no APRIORI list — BootOrder identity is BDS-variable
registration, not DXE dispatch priority.

## Task 1 — source BootOrder config (orig/hakios vs Windows-variant)

Scoped grep `BootOrder|DeviceBootManager|PlatformBootManager` over
a71Pkg DSC/FDF/DEC + BDS policy sources. Live tree
`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg` and hakios feed
`/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg`
(and the hakios clone copy) are the **orig/hakios state**: `a71.dsc`
and `DeviceBootManagerLib.c` sha-identical live==feed (harness-pinned;
`a71.dec` is empty, 0 hits; `a71.fdf` 0 `BootOrder` hits).

Orig state (quoted):

- `a71.dsc:139-143`: "# Boot order: register HakiShim (the HakiOS loader start) as the first boot option." + `DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf`
- `Library/DeviceBootManagerLib/DeviceBootManagerLib.c:2-3` "register HakiShim, the start of the HakiOS loader, as the first boot option"; `:38` `mHakiShimFile = { 0x64478724, 0x56DA, 0x44F8, { 0xA2, 0xD8, 0x0A, 0xDC, 0xE4, 0x8D, 0x4F, 0x4D } }`; `:39` `mDescription[] = L"HakiOS"`; `:219` `NewOrder[0] = Number;` with `:211` "// BootOrder = Number, then everything else in its old order."; `:227` `gRT->SetVariable (EFI_BOOT_ORDER_VARIABLE_NAME, …)`; `:240-249` `DeviceBootManagerBeforeConsole()` → `RegisterHakishimBootOption()` → `"DeviceBootManager: HakiShim boot option: %r\n"`.
- `a71.dsc:48` "# booting BootOrder[0]. 0 skips the wait loop entirely" — the **only** `BootOrder` token in a71Pkg DSC/FDF/DEC; no static BootOrder PCD value exists in any tree state.

Windows-variant (patch-applied) state — R02 in
`patches/a71pkg-windows-acpi.patch:11-14,24`:

> `+  # Windows variant (phase 3): SecLogSerialPortLib and DeviceBootManagerLib`
> `+  # overrides removed — … DeviceBootManagerLib only registered HakiShim first. Defaults from`
> `+  # SiliciumPkg.dsc.inc apply, as on a52q/surya.`
> `-  DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf`

FD17HAKIOS1 mapping (FD17HAKIOS1-AUDIT.md:52-53,65-66): `windows-acpi`
+ `mu-sister-sync` + `xhci-input` + `dwc3-host` APPLIES on the hakios
clone; FD16BUILD-AUDIT.md:31 lists the same `windows-acpi` +
`mu-sister-sync` in the canonical stack. No later patch re-adds an a71
`DeviceBootManagerLib` override (grep of `patches/*.patch`:
`a71pkg-fv-trim.patch:24`, `a71pkg-mu-perfect2.patch:34-35` only record
HakiShim/DeviceBootManagerLib as already removed/inert).

## Task 2 — FD binary evidence (live actuals, FD2BIN1 method)

| build | img sha256 | FD sha256 | inner len/sha256 | FFS | BdsDxe PE len/sha256 |
|---|---|---|---|---|---|
| orig | `82aad9fb…07188` | `b908c665…e721` | 6664200 / `665ba6c7…d8a6` | 92 | 415744 / `99f91cc5…ee2` |
| FD2 | `c4ff708b…5c82` | `0c30ac8a…c82f` | 8896520 / `3e985b62…179c9c` | 94 | 435200 / `3c9e77fb…f894` |
| FD16 | `daf48e92…c398a` | `1b12a6d2…6e36d` | 9232392 / `a6a29c24…c270` | 97 | 437760 / `ff25c031…bdff4c` |
| FD17 | `f155fde3…892d56` | `1521ec9d…407775c` | 9232392 / `060d51b0…bcfbc` | 97 | 437760 / `b07c33a0…f7f21` |

Module census (UI names): HakiShim GUID present **orig only** (type
0x09, 55348 B, HAKISHIM1/FD2BIN1 row 8); MsBootPolicy
`50670071-478F-4BE7-AD13-8754F379C62F` (PcBdsPkg.dec:78 `gMsBootPolicyFileGuid = {0x50670071, 0x478f, 0x4be7, …}`) present all 4,
type 0x09; BootManagerMenuApp present all 4; UiApp
`462CAA21-7614-4503-836E-8AB6F4662331` present FD16/FD17 only.

BdsDxe PE token census (≤20 quoted, counts actual):

| token | orig | FD2 | FD16 | FD17 |
|---|---|---|---|---|
| ascii `HakiShim` | 2 | 0 | 0 | 0 |
| ascii `DeviceBootManager` | 4 | 1 | 1 | 1 |
| ascii `Failed to Locate SCM Protocol` | 0 | 1 | 1 | 1 |
| ascii `Failed to Create SD Card Init Event` | 0 | 1 | 1 | 1 |
| utf16 `Internal Storage` | 1 | 1 | 1 | 1 |
| utf16 `USB Storage` | 1 | 1 | 1 | 1 |
| utf16 `BootOrder` | 1 | 1 | 1 | 1 |
| utf16 `bootmgfw` / `\EFI\BOOT` | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |

Orig-only BdsDxe ascii hits: `DeviceBootManager: HakiShim boot option: %r`,
`DeviceBootManager: HakiShim %g not found in any FV`,
`DeviceBootManager: Boot%04x first in BootOrder: %r` (FD2BIN1 row 5).
FD2/FD16/FD17 sole `DeviceBootManager`-class ascii hit is the Qcom
symbol `DeviceBootManagerAfterConsole` — the Qcom DeviceBootManagerLib
is the linked fallback (see Task 3), binary-confirmed all 3 builds.
Inner-FV ascii `HakiShim`: orig ×7, FD2/FD16/FD17 ×1 each, the FD2+
sole hit inside RAW `uefipil.cfg` comment ("register the HakiShim boot
option") — data residue, no code/GUID.

## Task 3 — fallback chain in FD2/FD16/FD17 (source, quoted)

DSC mapping chain (live tree, include order):

- `a71.dsc:35` `!include MooreaPkg/MooreaPkg.dsc.inc` → `MooreaPkg.dsc.inc:25` `!include QcomPkg/QcomPkg.dsc.inc` → `QcomPkg.dsc.inc:10` `!include SiliciumPkg/SiliciumPkg.dsc.inc`, then `QcomPkg.dsc.inc:36` `DeviceBootManagerLib|QcomPkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf`.
- `SiliciumPkg.dsc.inc:236-239`: `MsBootOptionsLib|SiliciumPkg/Library/MsBootOptionsLib/MsBootOptionsLib.inf`, `DeviceBootManagerLib|SiliciumNullPkg/Library/PlatformBootManagerLibNull/…`, `PlatformBootManagerLib|SiliciumPkg/Library/BootManagerLib/BootManagerLib.inf`, `PlatformBootOptionsLib|SiliciumNullPkg/Library/PlatformBootOptionsLibNull/…`; `:91` `PcdBootManagerInBootOrder|FALSE`.
- Orig `a71.dsc:143` (after the includes) overrides DeviceBootManagerLib with the a71 HakiShim registrar. R02 deletes exactly that line → next mapping in the flattened DSC is Qcom's (binary census above confirms Qcom linked in FD2/FD16/FD17, SiliciumNull superseded).

Execution (`Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c`):

- `:48` `MsBootOptionsLibRegisterDefaultBootOptions ();` then `:57` `DeviceBootManagerBeforeConsole (NULL, NULL);` — defaults register **before** the device hook in every build.
- `MsBootOptionsLib.c:246-249`: `RegisterFvBootOption (&gMsBootPolicyFileGuid, L"Internal Storage", (UINTN)-1, LOAD_OPTION_ACTIVE, "SSD")` **first**, then `L"USB Storage", …, "USB"`, then hidden FFU/MassStorage; `:252-257` `GetPlatformBootOptions` loop appends after. `PlatformBootOptionsNull.c:9-10` sets `*BootOption = NULL; *BootOptionCount = 0;` — no platform extras follow.
- Append semantics: `BmLoadOption.c:353` `Position = MIN (Position, OptionOrderSize / sizeof (UINT16));`, `:367` `NewOptionOrder[Position] = OptionNumber;` — `(UINTN)-1` clamps to end; on an empty BootOrder the first registration lands at index 0.
- Qcom fallback hook (`QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c:18-23`): `DeviceBootManagerBeforeConsole` is `return NULL;` (no BootOrder write); `:62-65` `DeviceBootManagerPriorityBoot` returns `EFI_SUCCESS` no-op. Its only actions are SD-init event (AfterConsole) and SCM/RFS strings seen in the census.
- BootManagerMenu exclusion: `BmBoot.c:2770-2771` adds the menu option to BootOrder only `if (… PcdGetBool (PcdBootManagerInBootOrder))` — FALSE above, both eras.
- UiApp (FD16/FD17): `patches/a71pkg-xhci-input.patch:83` packages `INF MdeModulePkg/Application/UiApp/UiApp.inf`; header `:35-39` "Mu BdsDxe BdsEntry.c has no FrontPage path, UefiBootManagerLib registers BootManagerMenuApp only, QcomPkg PlatformBootManagerLib has no UiApp/FrontPage ref" — packaged only, never BootOrder-registered.
- Patch self-naming of the fallback: `patches/a71pkg-mu-sister-sync.patch` "+  # Manager\" for 3 s before booting BootOrder[0] (MsBootOptionsLib" / "+  # Internal/USB Storage)."

Boot-priority read: SEC → DxeCore → DXE dispatch (APRIORI/DEPEX) →
BdsDxe `PlatformBootManagerBeforeConsole` registers defaults →
(orig only: HakiShim prepend) → BDS walks BootOrder. FD2+ therefore
boots MsBootPolicy first, which itself then selects the SSD/USB
Windows boot file (`BOOTAA64`/`bootmgfw` tokens present in BdsDxe PE
×1 utf16 all builds, `BOOTAA64` also in MsBootPolicy/BootManagerMenuApp
PEs). No fallback search found any other prepend/registration between
`MsBootOptionsLibRegisterDefaultBootOptions()` and the BDS walk in the
scoped sources (BootManager.c full read; BdsEntry.c:927
`PlatformBootManagerBeforeConsole ();`).

## UNRESOLVED

- **Device NVRAM contents are not in any FD** (runtime variable
  store): on a fresh store BootOrder[0] = Internal Storage (FD2+) /
  HakiShim (orig) per above; on a store persisted from another boot,
  `RegisterFvBootOption` reuses an existing option without moving it
  (`MsBootOptionsLib.c:226-228` "Update Boot Option Number" branch),
  so a stale HakiShim Boot#### could still sit at [0] and fail-to-load
  before BDS falls through. No device/NVRAM dump in this lane's scope.
- Runtime reach (MsBootPolicy actually launching bootmgfw on hardware,
  orig HakiShim launch) — static class/source only, no device claim.

## Harness

`scripts/test-bootorder1.py` (stdlib): live re-extraction of all 4
imgs read-only — pinned img/FD/inner/BdsDxe-PE shas, counts 92/94/97/97,
HakiShim GUID orig-only (0x09/55348), MsBootPolicy GUID all sides,
UiApp FD16/FD17 only, BdsDxe PE census per build (orig HakiShim×2/
DeviceBootManager×4/SCM×0; FD2/FD16/FD17 HakiShim×0/SCM×1/SD×1;
utf16 Internal/USB/BootOrder ×1 all), inner HakiShim 7/1/1/1 with
FD2+ hit confined to uefipil.cfg, live==feed source shas, a71 DSC/FDF/
DEC + DeviceBootManagerLib + Silicium/Qcom/Moorea DSC chain +
BootManagerLib/MsBootOptionsLib/Qcom/BmLoadOption/BmBoot source lines,
windows-acpi R02 + mu-sister-sync + xhci-input patch tokens, audit
tokens. `--seed`: flips one byte at MsBootPolicy FFS+100 in a tmp copy
of FD2 inner FV (`tmp/phase-bootorder1/seed-inner.bin`, removed by
harness) → pinned FD2 inner sha FAIL rc1, production img untouched.
Exit 0/1/2. Runs: `logs/phase-bootorder1-harness.log` (PASS rc0),
`logs/phase-bootorder1-seed.log` (FAIL rc1).

## Cleanup

Scratch `tmp/phase-bootorder1/` deleted after runs and verified
absent (`logs/phase-bootorder1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-bootorder1-harness-postclean.log`) + `--seed` FAIL
rc1 (`logs/phase-bootorder1-seed-postclean.log`); `out/` img shas
unchanged (harness pins).
