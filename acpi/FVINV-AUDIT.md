# FD7 firmware-volume inventory audit (Mu-Silicium DXE completeness)

Host-only, no device/flashing. Lane CP.
Artifact: `out/SILICIUM_UEFI-windows7.fd`, 3145728 B,
sha256 `9080675802a59a5fd880a5a6f95fc2fa71bdf5273235e788bf84e494221b1d54`
(FD7-REPORT.md).
Method: stdlib LZMA decompress of FVMAIN_COMPACT GUIDED section
(FV_IMAGE `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792`, LZMA
`EE4E5898-3914-4259-9D6E-DC7BD79403CF`, method of `scripts/test-fd7.py`
re-implemented in `scripts/test-fvinv.py`), FFS walk of inner FVMAIN and
outer FVMAIN_COMPACT, UI-section (0x15) name decode, PE32/DEPEX sizes.
Cross-checks read-only: `scripts/fd-build-windows7.sh`,
`scripts/extract-stock-drivers.py` DRIVERS table (42 stock drivers),
`patches/a71pkg-windows-acpi.patch`, pristine source tree
`/home/signalss/a71/uefi` (a71Pkg + suryaPkg FDF/DSC/Include chains),
FD2-REPORT.md. Harness `scripts/test-fvinv.py`: PASS exit 0 on FD7
(`logs/phase-fvinv-harness.log`), FAIL exit 1 on `--seed`
(`logs/phase-fvinv-harness-seed.log`).

## Result — categorized inventory (inner FVMAIN, decompressed)

| Category | Count | FFS bytes | Share of inner FFS bytes |
|---|---|---|---|
| WINDOWS-NEEDED (generic EDK2/Silicium source-built, on boot/storage/input/GOP/ACPI/console chain) | 47 | 4580295 | 51% |
| STOCK-XBL-EXTRACTED (stock XBL DXE binaries via extract-stock-drivers.py) | 42 | 3088150 | 34% |
| UNUSED-BLOAT (present, no role in Windows ESP boot path) | 5 | 1282624 | 14% |
| DARWIN-LEFTOVER | 0 | 0 | 0% |
| **Inner FVMAIN total** | **94** | **8951069** | 100% |
| Outer FVMAIN_COMPACT (SEC + FV_IMAGE, see below) | 2 | 1592153* | — |

\* Outer FFS sizes are uncompressed-file sizes in the FD (SEC 499640 +
FV_IMAGE 1092513); FV_IMAGE payload is LZMA-compressed
(1092489 B at FD offset 0x7a000) inside the 3 MB FD.

Type mix (inner): FREEFORM 8, DXE_CORE 1, DRIVER 80, APPLICATION 5.
No PEIM/PEI_CORE/SMM FFS exists in either FV (type counts asserted by
harness): the Silicium SEC does PrePi memory-init internally, there is
no separate PEI phase/FV.

## Size budget vs 3 MB FD cap

| Level | Value | Source |
|---|---|---|
| FD size / cap | 3145728 B (0x300000), exactly full container | FD7-REPORT.md |
| FVMAIN_COMPACT used in FD | 1596328 / 3145728 B | FD7-REPORT.md |
| Compressed headroom before FD cap | 3145728 − 1596328 = **1549400 B** | arithmetic on above |
| Inner FVMAIN length (decompressed) | 8953856 B | FV header FvLength @ decompress |
| Inner FFS bytes (94 files, aligned sum) | 8951069 B; header/APRIORI/alignment remainder 2787 B | this audit/harness |
| GenFv report (FD7-REPORT.md) | FVMAIN used 8951472/8953856, free 2384 B | FD7-REPORT.md (accounting differs by pad bytes only) |
| UNUSED-BLOAT reclaimable (if a follow-up lane trims it) | 1282624 B decompressed (~14.3% of inner FFS bytes); compressed saving unknown pre-rebuild | this audit |

Reading: the *decompressed* FVMAIN is essentially full (2.4 KB free by
GenFv accounting), but FVMAIN has `NumBlocks = 0` (auto-sized to
content), so the binding cap is the *compressed* FD: 1549400 B of
headroom remains. Adding DisplayReEnablerDxe (one small source driver,
see patch) fits that headroom by inspection; exact compressed delta is
only knowable at rebuild time (no build in this lane).

## STOCK-XBL-EXTRACTED (42)

Every entry of `scripts/extract-stock-drivers.py` DRIVERS (42 stock UI
names written to `Binaries/a71/QcomPkg/Drivers/<dir>/<base>.efi` with a
generated INF whose FILE_GUID is the stock FFS GUID and which
`fd-build-windows7.sh` regenerates from `A71_STOCK_XBL` on every build)
is present in FD7 FV. All 42 FILE_GUIDs in the checked-in
`Binaries/a71/QcomPkg/Drivers/*/*.inf` set match the FV GUIDs exactly
(audit cross-check, per-ID list in appendix). This includes the
boot-critical UFS/SD/display stack: `UFSDxe`
(`0D35CD8E-97EA-4F9A-96AF-0F0D89F76567`), `SdccDxe`, `DisplayDxe`, plus
`TzDxe/ScmDxeLA`, `ClockDxe`, `HALIOMMUDxe`, `SPMIDxe`, `TLMMDxe`,
`GpiDxe`, `I2CDxe`, charger/PMIC/USB-function drivers and `PILDxe`.
Stock ≠ bloat: most are required; the only stock driver with no
Windows-boot role is `Vib` (vibrator motor, 32848 B, kept in the STOCK
category by origin; noted here, not double-counted in bloat). No
SDHCI-named driver exists anywhere in the chain — `SdccDxe` is the
Qualcomm SD/eMMC host driver on this SoC.

## DARWIN-LEFTOVER: 0 (FD2 claim verified, with textual residue noted)

Pristine a71Pkg Darwin surface (source tree): exactly one FFS module is
Darwin-only — `HakiShim` (`64478724-56DA-44F8-A2D8-0ADCE48D4F4D`,
`a71Pkg/Application/HakiShim/`, packaged by a71.fdf:87 and componented
by a71.dsc:153, registering the HakiOS loader as BootOrder[0] via the
`DeviceBootManagerLib` DSC override). `DecompressDxe`
(`8A71DEC0-3D7E-4A11-9C1E-6F0E2D5B7C41`) exists in a71Pkg/Drivers but is
in no FDF/DSC chain (orphan, built for a UniXNURamDiskDxe that is not
packaged). Library-class Darwin surface (not FFS): `SecLogSerialPortLib`
and `DeviceBootManagerLib` DSC Overrides.

FD7 verdict (harness-asserted): **zero** Darwin FFS modules.
`patches/a71pkg-windows-acpi.patch` (in the FD7 build stack) already
removed HakiShim from a71.dsc [Components] and a71.fdf, enabled generic
ACPI, and dropped the SecLog/DeviceBootManagerLib overrides; the FD7
build therefore never packaged it. Harness asserts both Darwin GUIDs
absent and no inner-FV UI name matches `haki|xnu|darwin|apple`.
FD2-REPORT.md's HakiShim-absence chain (via the windows patch) holds in
FD7.

Textual residue only (not modules, no action): (1) the ASCII string
`HakiShim` occurs once in the decompressed FV, inside the
`uefipil.cfg` FREEFORM comment text ("…before BDS can register the
HakiShim boot option", FV offset ≈0x61be26) — a config comment shipped
as data; (2) 10 `UniXNU` hits are Mu feed build-path strings
(`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-*/…SafeString.c`)
embedded by ASSERT in generic EDK2 PEs (e.g. PcdDxe), i.e. the upstream
feed directory name, not XNU code. No `darwin`/`apple` string occurs
in either case/encoding, and no UTF-16 (`haki|xnu|darwin` in any case)
occurs at all.

## Missing vs sister (suryaPkg, Platforms/Xiaomi/suryaPkg — same SM7150/Moorea family)

Normalized DXE.inc diff (board-prefix stripped): surya-only =
`QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf`; a71-only
= PILDxe, Vib, A71KeysDxe (all present in FD7 FV). FDF-level chains are
otherwise identical (both !include QcomPkg/Extra → SiliciumPkg/Extra).

| Item | surya FDF chain | a71 FDF chain (pristine → FD7 via windows patch) | In FD7 FV? | Verdict |
|---|---|---|---|---|
| DisplayReEnablerDxe `BB137A47-96F3-4A7B-BFA3-BDBFF9678076` | DXE.inc:61 + APRIORI.inc:80 (inside USE_CUSTOM_DISPLAY_DRIVER==1) | absent in DXE.inc/APRIORI.inc; **already a DSC component** via QcomPkg.dsc.inc [Components] (Moorea chain) | **No** | **CONFIRMED sister-missing packaging gap → patch adds it** (source-buildable; panel necessity unproven, see caveat in patch header) |
| UsbKbDxe | DXE.inc + APRIORI | present | Yes (`2D2E62CF-…`, 89650 B) | Not missing (but see USB-host note in verdict: no HCI/XHCI driver in either sister) |
| ConSplitterDxe | DXE.inc + APRIORI | present | Yes (93758 B) | Not missing |
| GraphicsConsoleDxe | DXE.inc + APRIORI | present | Yes (88134 B) | Not missing |
| BootManagerMenuApp | SiliciumPkg/Extra.fdf.inc | same shared include | Yes (148580 B) | Not missing |
| EnglishDxe | DXE.inc + APRIORI | present | Yes (73782 B) | Not missing |
| XhciDxe (+XhciPciEmulationDxe) | **absent** | **absent**; no Binaries/a71 XhciDxe.inf, no extract-stock entry | No | Absent in *both* sisters → not sister-confirmed. Present only in 8-series Samsung pkgs (e.g. a52qPkg) via per-board stock binaries unavailable for a71; generic MdeModulePkg XhciDxe is PCI-based (no PCIe XHCI on SM7150). No patch. |
| UiApp | **absent** | **absent** (no platform FDF/DXE.inc in tree packages it; only Mu_Basecore MdeModulePkg.dsc generically) | No | Absent in both; sisters boot via BdsDxe+MsBootPolicy+BootManagerMenuApp. No patch. |
| EmmcDxe / SdDxe / DtPlatformDxe | absent from FDF | absent from FDF (SiliciumPkg.dsc.inc DSC-only entries) | No | Neither FDF packages them; SdccDxe (stock) is the SD host. No patch. |
| Panel XML RAW (surya: Panel_huaxing/tianma; a71 equiv. Panel_boe_amoled_fhd_plus_dsc_cmd.xml in Binaries/a71/QcomPkg/RawFiles/) | RAW.inc under USE_CUSTOM_DISPLAY_DRIVER==1 | a71 RAW.inc has no panel entry | No panel FREEFORM in FV | Sister RAW diff, **not a DXE**; out of patch scope. a71 DisplayDxe runs on built-in defaults — flagged as display-path risk note for a follow-up lane. |

Also checked, no diff: SetupBrowser/BootGraphicsResourceTableDxe/
MsBootPolicy/UFP apps/BMPs arrive identically to both boards via the
shared `SiliciumPkg/Extra.fdf.inc` (QcomPkg/Extra) include.

## UNUSED-BLOAT (5 files, 1282624 B decompressed)

Present in FD7 FV but with no role on the Windows ESP boot path
(BootShim→SEC→DXE→BDS→ESP). All arrive via the shared
`SiliciumPkg/Extra.fdf.inc` chain, so trimming them is an
Extra.fdf.inc decision affecting every board, not an a71Pkg-local edit
— therefore **not** in `patches/a71pkg-fv-trim.patch` (this lane's
patch scope: confirmed Darwin removals + confirmed sister additions
only). Follow-up candidate, quantified here:

| GUID | UI name | FFS size | Why unused for Windows ESP boot |
|---|---|---|---|
| `EBF342FE-B1D3-4EF8-957C-8048606FF671` | SetupBrowser | 162438 | HII Setup-browser driver; its only consumers are UEFI Setup pages (UiApp-class). No UiApp in either sister FV and BootManagerMenuApp builds its own pages via HiiDatabase+HiiLib (no SetupBrowser protocol in its INF). Orphaned in this FV. |
| `CC680C97-94CE-4C09-A377-4BED5E6E9CB9` | UFPLoader | 75316 | Silicium UFP (USB flash-programming) recovery app; alternate boot mode, not ESP boot. |
| `643D4788-63C8-40D2-BD7A-6842E66850D1` | ufpdevicefw | 443974 | UFP device-firmware app (largest single bloat file). Same alternate-mode role. |
| `FB14ECD8-9432-48B8-A692-AE4BC19D568B` | MassStorage | 349752 | UFP mass-storage-mode app. Same alternate-mode role. |
| `1201F964-E3D0-C840-AED1-C46C3391DC43` | MassStorage.bmp | 251144 | BMP consumed only by the MassStorage app above. |

Excluded from bloat (deliberately conservative, sister-identical and/or
runtime-path): CapsuleRuntimeDxe, WatchdogTimer, SecurityStubDxe,
ReportStatusCode/StatusCodeHandler/PrintDxe/SimpleTextInOutSerial
(debug/runtime plumbing every Silicium board ships), BootLogo.bmp
(BootGraphicsResourceTableDxe splash), NoBootOS.bmp (MsBootPolicy
no-boot fallback UI), Vib (stock-origin, noted above).

## Patch: patches/a71pkg-fv-trim.patch

PROPOSED FDF diffs vs pristine source tree (apply after
`a71pkg-windows-acpi.patch`; disjoint files, also applies rc0 pristine —
harness-proven). No build run in this lane.

- ADD `INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf`
  to `Platforms/Samsung/a71Pkg/Include/DXE.inc` and
  `Include/APRIORI.inc`, inside `USE_CUSTOM_DISPLAY_DRIVER==1` after
  DisplayDxe (mirror surya DXE.inc:61/APRIORI.inc:80). Citation: sister
  packages it, a71 omits it, DSC already builds it (QcomPkg.dsc.inc
  [Components] via MooreaPkg.dsc.inc ← a71.dsc), GUID absent from FD7 FV.
- REMOVE: none (NEGATIVE — zero confirmed Darwin-only DXEs remain to
  remove; HakiShim was already removed by the windows patch in the FD7
  stack). XhciDxe/UiApp/EmmcDxe/SdDxe additions deliberately excluded
  (absent in both sisters / no buildable binary), bloat trims excluded
  (shared Extra.fdf.inc scope, follow-up), panel-XML RAW excluded
  (not a DXE). Each negative is cited in the patch header.

Harness patch asserts: rc0 apply on pristine tmp copies; added INF
present in both patched .inc texts; no HakiShim/DecompressDxe INF text;
patch body removes zero INF lines; exactly two `+INF DisplayReEnabler`
lines.

## Boot-path verdict: does FD7 have a complete host-evidence module chain?

Chain (task order BootShim→SEC→PEI→DXE→BDS→UiApp/ESP boot), per-link
host evidence from this audit (module presence only; nothing flashed):

| Link | Modules in FD7 | State |
|---|---|---|
| BootShim | External to FD (BootShim.elf/bin built by fd-build, loads FD at 0x9FC00000); not an FFS in this artifact | Out of FV scope; FD is the payload it loads |
| SEC | Outer FV: `Sec` `9AFFB503-E643-4141-8B90-17E8588B1D35` type SECURITY_CORE 499640 B + FV_IMAGE 1092513 B | Present |
| PEI | No PEI FV/FFS exists (no PEIM/PEI_CORE types); SEC links PrePiLib/MemoryInitPeiLib/PlatformPeiLib and hands off internally (Silicium design, same in surya) | Absent by design, sister-identical |
| DXE core + dispatch | DxeCore (216112 B), PcdDxe, APRIORI FREEFORM `FC510EE7-…` (1164 B) listing dispatch order; ArmCpu/ArmGic/ArmTimer present | Present |
| DXE platform/storage/input/GOP | Stock stack (Clock/SPMI/TLMM/IOMMU/GPIO/I2C/UFS/Sdcc/Display/Buttons/PMIC/charger/PIL…) + DiskIo/Partition/Fat/English + ConPlatform/ConSplitter/GraphicsConsole + A71KeysDxe + UsbBus/UsbKb/UsbMassStorage | Present (see weakest link for USB host caveat) |
| ACPI | AcpiTableDxe + AcpiPlatform + AcpiTables FREEFORM (9 tables; FD7-REPORT) | Present |
| BDS | BdsDxe (436878 B), BootGraphicsResourceTableDxe, MsBootPolicy (408124 B, registers ESP fallback boot options), BootManagerMenuApp | Present |
| UiApp/ESP boot | No UiApp (both sisters); ESP boot = BootOrder/default via Silicium PlatformBootManagerLib + MsBootPolicy enumeration (`\EFI\BOOT\BOOTAA64.EFI` / Windows Boot Manager paths), PcdPlatformBootTimeOut=0, no custom DeviceBootManagerLib (removed by windows patch with HakiShim) | Present by fallback design, no Setup UI |

**Verdict:** Host evidence shows a *complete* module chain for
automatic boot to ESP — every required link has its modules present,
zero Darwin modules remain, and the only sister-confirmed packaging
gap (DisplayReEnablerDxe) is non-blocking (display toggle workaround,
DSC-built). On module evidence alone FD7 should reach BDS and attempt
ESP fallback boot. This is not boot proof (no device run in this lane).

**Weakest link: BDS-stage interactive input / boot-option repair.**
`UsbKbDxe` is present but no USB host-controller driver (XHCI/HCI) exists
in *either* sister's FV (Qualcomm DWC3 host binary not extracted for
a71; generic XhciDxe is PCI-based), so an external USB keyboard is dead
in pre-boot UI. BootManagerMenu navigation therefore depends solely on
`A71KeysDxe` phone-key input, and with no UiApp there is no Setup screen
to repair a wrong BootOrder if MsBootPolicy enumeration misses the ESP.
Automatic ESP boot does not need either — interactive recovery does.
Second watch item (mitigated, in-DSC): stock DisplayDxe
QueryMode(0)={4096,1080} / MaxMode=0xFFFFFFFF quirk, worked around by
a71.dsc `PcdVideoHorizontal/VerticalResolution` pinning (present,
untouched by FD7 stack) plus the missing panel-XML RAW noted above.

## Files

- `acpi/FVINV-AUDIT.md` — this file
- `patches/a71pkg-fv-trim.patch` — proposed FDF diffs (adds only; see above)
- `scripts/test-fvinv.py` — stdlib harness (PASS FD7 / FAIL --seed)
- `logs/phase-fvinv-harness.log`, `logs/phase-fvinv-harness-seed.log`,
  `logs/phase-fvinv-enum.log` (raw enum), `logs/phase-fvinv-patchgen.log`

Scratch `tmp/phase-fvinv/` removed at lane end; harness re-creates its
tmp patch-test copies on demand. Source tree `/home/signalss/a71/uefi`
untouched (read-only; copies to tmp only).

## Appendix — full FFS inventory (inner FVMAIN, FV offset order)

Outer FVMAIN_COMPACT (in FD, uncompressed): #1 SEC
`9AFFB503-E643-4141-8B90-17E8588B1D35` type 0x03 SECURITY_CORE size
499640 (UI: none — TE+PE32 sections); #2 FV_IMAGE
`9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` type 0x0b FV_IMAGE size 1092513
(LZMA GUIDED section 1092489 B decompressing to the table below).

| # | FV offset | GUID | Type | FFS size | PE32 | DEPEX | UI name | Category |
|---|---|---|---|---|---|---|---|---|
| 1 | 0x000080 | `FC510EE7-FFDC-11D4-BD41-0080C73C8881` | 0x02 FREEFORM | 1164 | 0 | 0 | (none) | WINDOWS-NEEDED |
| 2 | 0x000510 | `D6A2CB7F-6A18-4E2F-B43B-9920A733700A` | 0x05 DXE_CORE | 216112 | 216064 | 0 | DxeCore | WINDOWS-NEEDED |
| 3 | 0x035140 | `80CF7257-87AB-47F9-A3FE-D50B76D89541` | 0x07 DRIVER | 91426 | 91136 | 18 | PcdDxe | WINDOWS-NEEDED |
| 4 | 0x04b668 | `B8D9777E-D72A-451F-9BDB-BAFB52A68415` | 0x07 DRIVER | 97356 | 97280 | 18 | ArmCpuDxe | WINDOWS-NEEDED |
| 5 | 0x0632b8 | `B601F8C4-43B7-4784-95B1-F4226CB40CEE` | 0x07 DRIVER | 75854 | 75776 | 18 | RuntimeDxe | WINDOWS-NEEDED |
| 6 | 0x075b08 | `F80697E9-7FD6-4665-8646-88E33EF71DFC` | 0x07 DRIVER | 93272 | 93184 | 18 | SecurityStubDxe | WINDOWS-NEEDED |
| 7 | 0x08c760 | `2D7A83E3-E343-4FFB-9109-631F2EE11694` | 0x07 DRIVER | 49222 | 49152 | 18 | ScmDxe | STOCK-XBL-EXTRACTED |
| 8 | 0x0987a8 | `6925FAD3-E243-4B69-AD61-3F978C8ABC60` | 0x07 DRIVER | 61508 | 61440 | 18 | TzDxe | STOCK-XBL-EXTRACTED |
| 9 | 0x0a77f0 | `F099D67F-71AE-4C36-B2A3-DCEB0EB2B7D8` | 0x07 DRIVER | 73316 | 73216 | 36 | WatchdogTimer | WINDOWS-NEEDED |
| 10 | 0x0b9658 | `42857F0A-13F2-4B21-8A23-53D3F714B840` | 0x07 DRIVER | 75372 | 75264 | 36 | CapsuleRuntimeDxe | WINDOWS-NEEDED |
| 11 | 0x0cbcc8 | `D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C` | 0x07 DRIVER | 61562 | 61440 | 18 | ReportStatusCodeRouterRuntimeDxe | WINDOWS-NEEDED |
| 12 | 0x0dad48 | `6C2004EF-4E0E-4BE4-B14C-340EB4AA5891` | 0x07 DRIVER | 74880 | 74752 | 36 | StatusCodeHandlerRuntimeDxe | WINDOWS-NEEDED |
| 13 | 0x0ed1c8 | `CBD2E4D5-7068-4FF5-B462-9822B4AD8D60` | 0x07 DRIVER | 117342 | 117248 | 18 | VariableRuntimeDxe | WINDOWS-NEEDED |
| 14 | 0x109c28 | `FCABE6A7-7953-4A84-B7EC-D29E89B62E87` | 0x07 DRIVER | 72298 | 72192 | 18 | EmbeddedMonotonicCounter | WINDOWS-NEEDED |
| 15 | 0x11b698 | `6696936D-3637-467C-87CB-14EA8248948C` | 0x07 DRIVER | 75364 | 75264 | 18 | SimpleTextInOutSerial | WINDOWS-NEEDED |
| 16 | 0x12dd00 | `4B28E4C7-FF36-4E10-93CF-A82159E777C5` | 0x07 DRIVER | 77924 | 77824 | 18 | ResetSystemRuntimeDxe | WINDOWS-NEEDED |
| 17 | 0x140d68 | `B336F62D-4135-4A55-AE4E-4971BBF0885D` | 0x07 DRIVER | 73828 | 73728 | 36 | RealTimeClock | WINDOWS-NEEDED |
| 18 | 0x152dd0 | `4C6E0267-C77D-410D-8100-1495911A989D` | 0x07 DRIVER | 72786 | 72704 | 18 | MetronomeDxe | WINDOWS-NEEDED |
| 19 | 0x164a28 | `79E4A61C-ED73-4312-94FE-E3E7563362A9` | 0x07 DRIVER | 77386 | 77312 | 18 | PrintDxe | WINDOWS-NEEDED |
| 20 | 0x177878 | `9B680FCE-AD6B-4F3A-B60B-F59899003443` | 0x07 DRIVER | 116308 | 116224 | 18 | DevicePathDxe | WINDOWS-NEEDED |
| 21 | 0x193ed0 | `51CCF399-4FDF-4E55-A45B-E123F84D456A` | 0x07 DRIVER | 84030 | 83968 | 0 | ConPlatformDxe | WINDOWS-NEEDED |
| 22 | 0x1a8710 | `408EDCEC-CF6D-477C-A5A8-B4844E3DE281` | 0x07 DRIVER | 93758 | 93696 | 0 | ConSplitterDxe | WINDOWS-NEEDED |
| 23 | 0x1bf550 | `CCCB0C28-4B24-11D5-9A5A-0090273FC14D` | 0x07 DRIVER | 88134 | 88064 | 0 | GraphicsConsoleDxe | WINDOWS-NEEDED |
| 24 | 0x1d4d98 | `348C4D62-BFBD-4882-9ECE-C80BB1C4783B` | 0x07 DRIVER | 178256 | 178176 | 18 | HiiDatabase | WINDOWS-NEEDED |
| 25 | 0x2005e8 | `90A49AFD-422F-08AE-9611-E788D3804845` | 0x07 DRIVER | 65590 | 65536 | 2 | EnvDxe | STOCK-XBL-EXTRACTED |
| 26 | 0x210620 | `DE371F7C-DEC4-4D21-ADF1-593ABCC15882` | 0x07 DRIVER | 96860 | 96768 | 36 | ArmGicDxe | WINDOWS-NEEDED |
| 27 | 0x228080 | `49EA041E-6752-42CA-B0B1-7344FE2546B7` | 0x07 DRIVER | 73824 | 73728 | 36 | ArmTimerDxe | WINDOWS-NEEDED |
| 28 | 0x23a0e0 | `10E193DF-9966-44E7-B17C-59DD831E20FC` | 0x07 DRIVER | 45152 | 45056 | 36 | ChipInfoDxe | STOCK-XBL-EXTRACTED |
| 29 | 0x245140 | `F541D663-4A48-40AA-AABF-FF158CCAE34C` | 0x07 DRIVER | 36920 | 36864 | 2 | SmemDxe | STOCK-XBL-EXTRACTED |
| 30 | 0x24e178 | `E43128A8-8692-42B6-8AFA-676158578D18` | 0x07 DRIVER | 77880 | 77824 | 2 | ULogDxe | STOCK-XBL-EXTRACTED |
| 31 | 0x2611b0 | `CB29F4D1-7F37-4692-A416-93E82E219711` | 0x07 DRIVER | 77878 | 77824 | 2 | NpaDxe | STOCK-XBL-EXTRACTED |
| 32 | 0x2741e8 | `ABA01FF8-2CCB-4E12-8B2E-CD3F4A742993` | 0x07 DRIVER | 32826 | 32768 | 2 | CmdDbDxe | STOCK-XBL-EXTRACTED |
| 33 | 0x27c228 | `CB29F4D1-7F37-4692-A416-93E82E219766` | 0x07 DRIVER | 65608 | 65536 | 18 | RpmhDxe | STOCK-XBL-EXTRACTED |
| 34 | 0x28c270 | `B43C22DB-6333-490C-872D-0A73439059FD` | 0x07 DRIVER | 36918 | 36864 | 2 | PdcDxe | STOCK-XBL-EXTRACTED |
| 35 | 0x2952a8 | `6B38F7B4-AD98-40E9-9093-ACA2B5A253C4` | 0x07 DRIVER | 83508 | 83456 | 0 | DiskIoDxe | WINDOWS-NEEDED |
| 36 | 0x2a98e0 | `1FA1F39E-FEFF-4AAE-BD7B-38A070A3B609` | 0x07 DRIVER | 90170 | 90112 | 0 | PartitionDxe | WINDOWS-NEEDED |
| 37 | 0x2bf920 | `961578FE-B6B7-44C3-AF35-6BC705CD2B1F` | 0x07 DRIVER | 107048 | 107008 | 0 | Fat | WINDOWS-NEEDED |
| 38 | 0x2d9b48 | `CD3BAFB6-50FB-4FE8-8E4E-AB74D2C1A600` | 0x07 DRIVER | 73782 | 73728 | 0 | EnglishDxe | WINDOWS-NEEDED |
| 39 | 0x2ebb80 | `8E9BD160-B184-11DF-94E2-0800200C9A66` | 0x07 DRIVER | 270412 | 270336 | 18 | DALSYSDxe | STOCK-XBL-EXTRACTED |
| 40 | 0x32dbd0 | `4DB5DEA6-5302-4D1A-8A82-677A683B0D29` | 0x07 DRIVER | 278618 | 278528 | 36 | ClockDxe | STOCK-XBL-EXTRACTED |
| 41 | 0x371c30 | `1B52138D-3FA3-4E50-B958-20887353F809` | 0x07 DRIVER | 61510 | 61440 | 18 | CPRDxe | STOCK-XBL-EXTRACTED |
| 42 | 0x380c78 | `9A00771F-36D4-4DD5-8916-C48ED9B16B86` | 0x07 DRIVER | 45332 | 45056 | 216 | HALIOMMUDxe | STOCK-XBL-EXTRACTED |
| 43 | 0x38bd90 | `AF9763A2-033B-4109-8E17-56A98D380C92` | 0x07 DRIVER | 32840 | 32768 | 18 | HWIODxe | STOCK-XBL-EXTRACTED |
| 44 | 0x393dd8 | `569EA0DE-B557-4043-84CF-01103FE516E5` | 0x07 DRIVER | 86282 | 86016 | 216 | GpiDxe | STOCK-XBL-EXTRACTED |
| 45 | 0x3a8ee8 | `04DE8591-D2B3-4077-BBBE-B12070094EB6` | 0x07 DRIVER | 36986 | 36864 | 72 | I2CDxe | STOCK-XBL-EXTRACTED |
| 46 | 0x3b1f68 | `2A7B4BEF-80CD-49E1-B473-374BA4D673FC` | 0x07 DRIVER | 45112 | 45056 | 2 | SPMIDxe | STOCK-XBL-EXTRACTED |
| 47 | 0x3bcfa0 | `F10F76DB-42C1-533F-34A8-69BE24653110` | 0x07 DRIVER | 110680 | 110592 | 36 | SdccDxe | STOCK-XBL-EXTRACTED |
| 48 | 0x3d7ff8 | `0D35CD8E-97EA-4F9A-96AF-0F0D89F76567` | 0x07 DRIVER | 114758 | 114688 | 18 | UFSDxe | STOCK-XBL-EXTRACTED |
| 49 | 0x3f4040 | `8681CC5A-0DF6-441E-B4B8-E915C538F067` | 0x07 DRIVER | 36936 | 36864 | 18 | TLMMDxe | STOCK-XBL-EXTRACTED |
| 50 | 0x3fd088 | `AA2E776D-8C9C-4268-998A-8B0A13BF0501` | 0x07 DRIVER | 32848 | 32768 | 36 | Vib | STOCK-XBL-EXTRACTED |
| 51 | 0x4050d8 | `4138022F-06C7-4F79-9C94-7E33B511A4E7` | 0x07 DRIVER | 323806 | 323584 | 162 | DisplayDxe | STOCK-XBL-EXTRACTED |
| 52 | 0x4541b8 | `B105211B-BBBD-4ADD-A3B0-D1CF4A52154C` | 0x07 DRIVER | 32856 | 32768 | 18 | PlatformInfoDxe | STOCK-XBL-EXTRACTED |
| 53 | 0x45c210 | `5BD181DB-0487-4F1A-AE73-820E165611B3` | 0x07 DRIVER | 41090 | 40960 | 72 | ButtonsDxe | STOCK-XBL-EXTRACTED |
| 54 | 0x466298 | `5776232E-082D-4B75-9A0E-FE1D13F7A5D9` | 0x07 DRIVER | 143448 | 143360 | 36 | PmicDxe | STOCK-XBL-EXTRACTED |
| 55 | 0x4892f0 | `6F2A4C11-9D3B-4E77-B0A5-2D6E8C41F3B7` | 0x07 DRIVER | 76366 | 76288 | 18 | A71KeysDxe | WINDOWS-NEEDED |
| 56 | 0x49bd40 | `2E3042F3-2BB9-463F-8866-56D75B7C4AB0` | 0x07 DRIVER | 36930 | 36864 | 2 | ChargerExDxe | STOCK-XBL-EXTRACTED |
| 57 | 0x4a4d88 | `4BCE7F36-428E-4393-99E3-7E0844404DBA` | 0x07 DRIVER | 32842 | 32768 | 2 | QcomChargerDxeLA | STOCK-XBL-EXTRACTED |
| 58 | 0x4acdd8 | `11FAED4C-B21F-4D88-8E48-C4C28A1E50DF` | 0x07 DRIVER | 36932 | 36864 | 2 | UsbPwrCtrlDxe | STOCK-XBL-EXTRACTED |
| 59 | 0x4b5e20 | `5A5CB8CA-9382-4E0C-B383-77FB517CD9EB` | 0x07 DRIVER | 41046 | 40960 | 36 | AdcDxe | STOCK-XBL-EXTRACTED |
| 60 | 0x4bfe78 | `F09AD92E-485C-9CDB-3E05-3385C38F94CC` | 0x07 DRIVER | 32842 | 32768 | 18 | TsensDxe | STOCK-XBL-EXTRACTED |
| 61 | 0x4c7ec8 | `F09AD92E-4E91-490F-AB99-E69939B840B2` | 0x07 DRIVER | 49204 | 49152 | 0 | LimitsDxe | STOCK-XBL-EXTRACTED |
| 62 | 0x4d3f00 | `7DB0793A-4402-4BE1-906E-D0FABAD2707E` | 0x07 DRIVER | 41022 | 40960 | 2 | DDRInfoDxe | STOCK-XBL-EXTRACTED |
| 63 | 0x4ddf40 | `94F8A6A7-DC34-4101-88C1-99179CCEAE83` | 0x07 DRIVER | 110942 | 110592 | 288 | UsbfnDwc3Dxe | STOCK-XBL-EXTRACTED |
| 64 | 0x4f90a0 | `240612B7-A063-11D4-9A3A-0090273FC14D` | 0x07 DRIVER | 106036 | 105984 | 0 | UsbBusDxe | WINDOWS-NEEDED |
| 65 | 0x512ed8 | `2D2E62CF-9ECF-43B7-8219-94E7FC713DFE` | 0x07 DRIVER | 89650 | 89600 | 0 | UsbKbDxe | WINDOWS-NEEDED |
| 66 | 0x528d10 | `9FB4B4A7-42C0-4BCD-8540-9BCC6711F83E` | 0x07 DRIVER | 89156 | 89088 | 0 | UsbMassStorageDxe | WINDOWS-NEEDED |
| 67 | 0x53e958 | `5AF77F10-90DF-4E7E-8325-A17EC09D5443` | 0x07 DRIVER | 53308 | 53248 | 2 | UsbMsdDxe | STOCK-XBL-EXTRACTED |
| 68 | 0x54b998 | `3299A266-15F0-4346-8318-716336736D3E` | 0x07 DRIVER | 53314 | 53248 | 2 | UsbDeviceDxe | STOCK-XBL-EXTRACTED |
| 69 | 0x5589e0 | `CD823A4D-7DEC-4531-AE5D-4134FA4127B8` | 0x07 DRIVER | 65654 | 65536 | 54 | UsbConfigDxe | STOCK-XBL-EXTRACTED |
| 70 | 0x568a58 | `3ADF8DDA-1850-44C5-8C63-BB991849BC6F` | 0x07 DRIVER | 57392 | 57344 | 0 | HashDxe | STOCK-XBL-EXTRACTED |
| 71 | 0x576a88 | `5F0937CD-73F9-445E-B320-BB6FD5D3CBDE` | 0x07 DRIVER | 53300 | 53248 | 0 | CipherDxe | STOCK-XBL-EXTRACTED |
| 72 | 0x583ac0 | `B0D3689E-11F8-43C6-8ECE-023A29CEC35B` | 0x07 DRIVER | 32814 | 32768 | 0 | RngDxe | STOCK-XBL-EXTRACTED |
| 73 | 0x58baf0 | `6D33944A-EC75-4855-A54D-809C75241F6C` | 0x07 DRIVER | 436878 | 436736 | 90 | BdsDxe | WINDOWS-NEEDED |
| 74 | 0x5f6580 | `1D317734-4083-47C6-83EA-E3A42F2A6BFF` | 0x07 DRIVER | 106566 | 106496 | 18 | PILDxe | STOCK-XBL-EXTRACTED |
| 75 | 0x6105c8 | `9C1EB71F-DD6C-4ED5-9F6A-5CC0CA789F16` | 0x07 DRIVER | 41026 | 40960 | 2 | ShmBridgeDxe | STOCK-XBL-EXTRACTED |
| 76 | 0x61a610 | `A1E235DE-E825-4591-9623-C43175811826` | 0x02 FREEFORM | 4728 | 0 | 0 | SecParti.cfg | WINDOWS-NEEDED |
| 77 | 0x61b888 | `21E9BDD9-6C3F-4F10-84A5-BBEC322741F1` | 0x02 FREEFORM | 2627 | 0 | 0 | uefipil.cfg | WINDOWS-NEEDED |
| 78 | 0x61c2d0 | `45FE4B7C-150C-45DA-A021-4BEB2048EC6F` | 0x02 FREEFORM | 12664 | 0 | 0 | QcomChargerCfg.cfg | WINDOWS-NEEDED |
| 79 | 0x61f448 | `F4C010C0-96F1-4B49-BFDA-E982B807F44E` | 0x07 DRIVER | 80468 | 80384 | 18 | RamManagerDxe | WINDOWS-NEEDED |
| 80 | 0x632ea0 | `F9D88642-0737-49BC-81B5-6889CD57D9EA` | 0x07 DRIVER | 84556 | 84480 | 18 | SmbiosDxe | WINDOWS-NEEDED |
| 81 | 0x6478f0 | `50A15B6F-E3A9-4192-9640-369CB367C4DE` | 0x07 DRIVER | 80982 | 80896 | 18 | SmBiosTableDxe | WINDOWS-NEEDED |
| 82 | 0x65b548 | `9622E42C-8E38-4A08-9E8F-54F784652F6B` | 0x07 DRIVER | 97362 | 97280 | 18 | AcpiTableDxe | WINDOWS-NEEDED |
| 83 | 0x6731a0 | `CB933912-DF8F-4305-B1F9-7B44FA11395C` | 0x07 DRIVER | 72802 | 72704 | 36 | AcpiPlatform | WINDOWS-NEEDED |
| 84 | 0x684e08 | `7E374E25-8E01-4FEE-87F2-390C23C606CD` | 0x02 FREEFORM | 18254 | 0 | 0 | AcpiTables | WINDOWS-NEEDED |
| 85 | 0x689558 | `B8E62775-BB0A-43F0-A843-5BE8B14F8CCD` | 0x07 DRIVER | 75866 | 75776 | 0 | BootGraphicsResourceTableDxe | WINDOWS-NEEDED |
| 86 | 0x69bdb8 | `EBF342FE-B1D3-4EF8-957C-8048606FF671` | 0x07 DRIVER | 162438 | 162304 | 72 | SetupBrowser | UNUSED-BLOAT |
| 87 | 0x6c3840 | `EEC25BDC-67F2-4D95-B1D5-F81B2039D11D` | 0x09 APPLICATION | 148580 | 148480 | 0 | BootManagerMenuApp | WINDOWS-NEEDED |
| 88 | 0x6e7ca8 | `50670071-478F-4BE7-AD13-8754F379C62F` | 0x09 APPLICATION | 408124 | 408064 | 0 | MsBootPolicy | WINDOWS-NEEDED |
| 89 | 0x74b6e8 | `CC680C97-94CE-4C09-A377-4BED5E6E9CB9` | 0x09 APPLICATION | 75316 | 75264 | 0 | UFPLoader | UNUSED-BLOAT |
| 90 | 0x75dd20 | `643D4788-63C8-40D2-BD7A-6842E66850D1` | 0x09 APPLICATION | 443974 | 443904 | 0 | ufpdevicefw | UNUSED-BLOAT |
| 91 | 0x7ca368 | `FB14ECD8-9432-48B8-A692-AE4BC19D568B` | 0x09 APPLICATION | 349752 | 349696 | 0 | MassStorage | UNUSED-BLOAT |
| 92 | 0x81f9a0 | `7BB28B99-61BB-11D5-9A5D-0090273FC14D` | 0x02 FREEFORM | 91138 | 0 | 0 | BootLogo.bmp | WINDOWS-NEEDED |
| 93 | 0x835da8 | `1554FBBE-A3E6-7C40-97B3-9DAF603A0250` | 0x02 FREEFORM | 91138 | 0 | 0 | NoBootOS.bmp | WINDOWS-NEEDED |
| 94 | 0x84c1b0 | `1201F964-E3D0-C840-AED1-C46C3391DC43` | 0x02 FREEFORM | 251144 | 0 | 0 | MassStorage.bmp | UNUSED-BLOAT |
