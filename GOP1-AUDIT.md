# GOP1 audit — UEFI GOP display path in tree/FD evidence

Lane GOP1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/strings only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-gop1/` (harness-created, deleted + verified absent every run). Read-only trees + `out/*.img` (hash spot, §4). Read first: `DISPLAY1-AUDIT.md` (§4 GOP claim), `DISPLAYIDS1-AUDIT.md` (§3 DXKM counts DSI 105 / mdss 65 / S6E3FA9 0), `FD2BIN1-AUDIT.md` (DisplayDxe FFS row, FD extract method), `FD17HAKIOS1-AUDIT.md` (FD17 FD/img ids), `acpi/DISPDXE-AUDIT.md` (§4 a71 DisplayDxe).

**VERDICT: GOP-PATH-NAMED** — producer = stock binary `DisplayDxe` (taken a71 branch, §1); init-class = **panel-init** (embedded panel XML `DSIInitSequence` replay + MDP/DSI inside the binary, §2), not blit-only. Blit-only GOP source producer `SimpleFbDxe` exists in tree but is the dead `!else` branch on a71 (§1). Residuals (none changes producer/init-class): DisplayDxe has no `.c/.h` source on disk (install call not source-visible), GOP QueryMode is the `{4096,1080}` quirk not native `1080x2400` (§3), framebuffer base inside the binary is descriptor-name evidence only (§3).

Machine tokens (harness re-counts live):
`FEED_A71PKG_WALK=25 FEED_A71PKG_SCANNED=24 FEED_S6E3FA9=2 FEED_GRAPHICSOUTPUT=0`
`HAKIOS_A71PKG_WALK=24 HAKIOS_A71PKG_SCANNED=23 HAKIOS_A71PKG_S6E3FA9=2`
`QCOM_DRIVERS_SCANNED=4 QCOM_S6E3FA9=0 QCOM_GRAPHICSOUTPUT=0`
`SIMPLEFB_SCANNED=2 SIMPLEFB_GRAPHICSOUTPUT=2 SIMPLEFB_GOPGUID=2 SIMPLEFB_INSTALLMULTIPLE=1 SIMPLEFB_S6E3FA9=0`
`DISPLAYDXE_BIN_WALK=3 DISPLAYDXE_BIN_SCANNED=2 DISPLAYDXE_S6E3FA9=14 DISPLAYDXE_GRAPHICSOUTPUT=1 DISPLAYDXE_DSIINITSEQUENCE=14`
`GRAPHICSCONSOLE_SCANNED=5 GRAPHICSCONSOLE_GRAPHICSOUTPUT=71 GRAPHICSCONSOLE_S6E3FA9=0`
`HAKIOS_BOARD_WALK=120 HAKIOS_BOARD_SCANNED=119 HAKIOS_BOARD_S6E3FA9=19 HAKIOS_BOARD_DCS_LOWER=43`
`FD_ORIG_S6E3FA9_RAWFD=0 FD_ORIG_S6E3FA9_INNER=14 FD17_S6E3FA9_RAWFD=0 FD17_S6E3FA9_INNER=14`
`DISPLAYDXE_SOURCE_C_H=0 DISPLAYDXE_PE32_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`

## 1. GOP producer in source trees

Scope count method: walk dir (excl `__pycache__`/`Build`), scan `.c/.h/.inf/.dsc/.inc/.fdf/.dec/.xml/.py` (+ `.efi` where present), byte-count tokens. Unscanned: feed `uefipil.cfg` (`.cfg`), GraphicsConsole `.uni` ×2, hakios_board `Kconfig` (no suffix), DisplayDxe `.depex` (binary GUID blob).

| Scope | Walk/scanned | `GraphicsOutput` | `gEfiGraphicsOutputProtocolGuid` | `EFI_GRAPHICS_OUTPUT_PROTOCOL` | Install |
|---|---|---|---|---|---|
| feed `a71Pkg` `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg` | 25/24 | 0 | 0 | 0 | `InstallMultipleProtocolInterfaces` ×2, both non-display (`A71KeysDxe.c`, `DecompressDxe.c`) |
| hakios nested `a71Pkg` `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg` | 24/23 | 0 | 0 | 0 | same ×2; common files byte-identical to feed (feed-only extras: `DeviceBuild.py`, `__pycache__/*.pyc`) |
| Mu Qcom drivers `/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/Drivers` (DisplayReEnablerDxe + IortDtDxe) | 4/4 | 0 | 0 | 0 | 0 |
| `SimpleFbDxe` `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe` | 2/2 | 2 (`.c` 1, `.inf` 1) | 2 | 6 (`.c`) | `InstallMultipleProtocolInterfaces` ×1 |
| `DisplayDxe` bin dir `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe` | 3/2 | 1 (`.efi` only) | 0 | 0 | 0 source-visible |
| `GraphicsConsoleDxe` (consumer) `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe` | 7/5 | 71 (`.c` 66, `.h` 4, `.inf` 1) | 6 | 10 | consumer: `.inf:55` `gEfiGraphicsOutputProtocolGuid ## TO_START` |

Producer taken on a71 — packaging quotes (`a71Pkg/Include/DXE.inc:66-70`, identical shape `APRIORI.inc:81-85`):
```
!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf
!else
  INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf
!endif
```
`a71Pkg/a71.dsc:26` `USE_CUSTOM_DISPLAY_DRIVER = 1` → DisplayDxe branch taken, SimpleFbDxe dead on a71. GOP therefore produced (in tree evidence) by the stock XBL binary, consumed by GraphicsConsoleDxe (packaged `DXE.inc:24`).

DisplayDxe module (`Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf`, complete Protocols-relevant content — no `[Protocols]` section):
```
BASE_NAME = DisplayDxe
FILE_GUID = 4138022F-06C7-4F79-9C94-7E33B511A4E7
MODULE_TYPE = DXE_DRIVER
ENTRY_POINT = EfiEntry
[Binaries.AARCH64]
  DXE_DEPEX|DisplayDxe.depex|*
  PE32|DisplayDxe.efi|*
[Depex]
  TRUE
```
DEPEX file = 126 B binary GUID blob; in-FD DEPEX section 126 B both FDs (§4). FD2bisect 162 B DEPEX (+2 publisher-less GUIDs, FD2BIN1 row 3) is out of scope here; orig/FD17 keep 126 B.

Blit-only alternate producer in source (`SimpleFbDxe.inf`): `ENTRY_POINT = RegisterFrameBuffer`, `[Protocols] gEfiGraphicsOutputProtocolGuid` + `gEfiDevicePathProtocolGuid`, `[Depex] TRUE`. Install quote `SimpleFb.c:293`: `gBS->InstallMultipleProtocolInterfaces (&ImageHandle, &gEfiDevicePathProtocolGuid, &DisplayDevicePath, &gEfiGraphicsOutputProtocolGuid, &mFrameBuffer, NULL);` with `STATIC EFI_GRAPHICS_OUTPUT_PROTOCOL mFrameBuffer` (:80) and `FrameBufferBlt` (:72). This module inits nothing: no `DSI`/`S6E3FA9`/`DSIInitSequence` tokens (0, table §2), it blits a located framebuffer region (§3). Not taken on a71.

## 2. Panel init evidence — S6E3FA9 census + DSI token groups

S6E3FA9 byte counts (ASCII; UTF-16LE 0 in FD inner + `.efi` where checked):

| Source | Count | Where |
|---|---|---|
| feed `a71Pkg` scanned | 2 | `RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml` only (name + description) |
| hakios nested `a71Pkg` scanned | 2 | same XML, byte-identical |
| Mu Qcom drivers | 0 | — |
| SimpleFbDxe | 0 | — |
| DisplayDxe bin dir | 14 | all in `DisplayDxe.efi` (323584 B); `.inf`/`.depex` 0 |
| GraphicsConsoleDxe | 0 | — |
| hakios `drivers/board` (non-UEFI OS tree) | 19 (`panel_s6e3fa9_init.inc` 8, `.h` 4, `board.h` 3, `.c` 2, `panel_s6e3fa9_dcs.c` 1, `drivers.c` 1); lowercase `s6e3fa9` 106 in same scope | hakios panel driver files |
| orig FD (`Mu-hakios-orig.img`) | raw FD 0, inner FV 14 | §4; inner = DisplayDxe PE32 |
| FD17 FD (`Mu-hakios-fd17.img`) | raw FD 0, inner FV 14 | §4; PE32 sha identical to orig/tree `.efi` |

DSI init token groups in DisplayDxe **source if present**: dir has `.c/.h` = 0 files — NO SOURCE. Binary-string groups in `DisplayDxe.efi` (strings ≥4 printable, byte counts): FOUND `samsung_panel` ×3 (`samsung_panel_reset`, `samsung_panel_power_up`, `samsung_panel_select_xml_data`), `DSIInitSequence` ×14 bytes, `DSITermSequence` ×10, `ss_dsi_panel_S6E3FA9` ×3, `display_panel_power_up_S6E3FA9_AMB667UM06` ×1, `check_support_panel_S6E3FA9_AMB667UM06` ×1, `S6E3FA9_AMB667UM06_FHD_cmd` ×1, `S6E3FA9_AMB667UM06_FHD_octa_init` ×1, `DSIDriver` ×17 / `DSIDriver_Write` ×2, `MDPPanelInit` ×1 (`DisplayDxe: MDPPanelInit Failed!`), `MDP init` ×1 (`DisplayDxe: MDP init failed!`), `HorizontalActive` ×13; NONE `write_cmd` 0, `panel_init` (lowercase) 0. All 14 S6E strings: `S6E3FA9_AMS667UK01_FHD_cmd`, `ss_dsi_panel_S6E3FA9_AMS667UK01_FHD:`, `S6E3FA9_AMB667UM06_FHD_cmd`, `ss_dsi_panel_S6E3FA9_AMB667UM06_FHD:`, `S6E3FA9_AMB667UM07_FHD_cmd`, `ss_dsi_panel_S6E3FA9_AMB667UM07_FHD:`, `S6E3FA9_AMB667UM06_FHD_octa_init`, `display_panel_power_up_S6E3FA9_AMB667UM06`, `display_panel_power_down_S6E3FA9_AMB667UM06`, `check_support_panel_S6E3FA9_AMB667UM06`, `S6E3FA9_AMS667UK01_FHD_octa_init`, `display_panel_power_up_S6E3FA9_AMS667UK01`, `display_panel_power_down_S6E3FA9_AMS667UK01`, `check_support_panel_S6E3FA9_AMS667UK01`.

Panel XML on disk (feed/hakios `a71Pkg`, not packaged as RAW — `RAW.inc` has 3 FREEFORM, 0 Panel lines): `:2` `<PanelDescription>ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>`, `:11` `HorizontalActive 1080`, `:18` `VerticalActive 2400`, `:35` `DSIBitClockFrequency 1176500000`, `:39` `DSITrafficMode 1`, `:41` `DSILanes 4`, `:56-75` `<DSIInitSequence>`, `:76-81` `<DSITermSequence>`, `:83-84` `BacklightType 3` / `BacklightPmicControlType 2`. DSIInitSequence in a71Pkg scope ×2 = open+close tags of this XML only.

Hakios (Darwin/OS, not UEFI) panel-init for contrast: `drivers/board/panel_s6e3fa9_init.inc:30` `struct s6e3fa9_dcs_cmd {`, `:38` `s6e3fa9_tx_on[]`, `:57` `s6e3fa9_tx_off[]`; `panel_s6e3fa9.h:23-25` DCS tables `hakios_panel_tx_on_cmds/hakios_panel_tx_off_cmds`; board scope `dcs` lowercase ×43, `DCS` ×49, `write_cmd` 0, `panel_init` 0. This proves a DCS table exists in the hakios OS tree; it is not the UEFI producer.

Init-class: **panel-init inside DisplayDxe binary** (embedded panel XMLs incl. AMB667UM06 cmd + octa_init, `samsung_panel_select_xml_data`, MDP/DSI driver strings). Not blit-only (that is SimpleFbDxe, dead branch). Mode of replay (exact DCS byte programming path) is binary-internal — no source to quote.

## 3. Framebuffer path — mode/resolution/base tokens

DisplayDxe source mode token: **NO-MODE-TOKEN** (no source; `.c/.h` 0 files). a71Pkg source tokens quoted:

- Native panel (XML above): `1080` ×9 / `2400` ×9 bytes in feed a71Pkg scanned scope (`a71.dsc` 7/5, XML 2/4).
- Dead-branch SimpleFb PCDs `a71.dsc:88-90`: `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080`, `…PcdFrameBufferHeight|2400`, `…PcdFrameBufferColorDepth|32` (SimpleFb driver dead per §1; values still defined).
- Actual GOP pin `a71.dsc:116-117`: `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096`, `…PcdVideoVerticalResolution|1080`, with comment `:101-113` gist verbatim tokens: `Stock DisplayDxe leaves MaxMode == 0xFFFFFFFF`, `QueryMode(0) = {4096,1080}`, `NOT the panel's native 1080x2400`, entry `{+0x58: 4096 stride field, +0x5c: width, +0x60: height…}`. So GraphicsConsole is pinned to DisplayDxe QueryMode(0) `{4096,1080}`, not a native-token GOP mode in source.

FB address source: memmap descriptor name quoted — `a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:50`: `{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN}` (1× `9C000000`, 1× `Display Reserved` in a71Pkg scope). SimpleFb path consumes it by name: `SimpleFb.c:97-98` `LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion); LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);`, `:120` `*BaseAddress = FrameBufferRegion.Address;`, `:168` `mFrameBuffer.Mode->FrameBufferBase = BaseAddress;`. DisplayDxe binary contains the same descriptor string ×1 (`Display Reserved` in `.efi`, adjacent `DisplayDxe: MDPSetMode() failed!`) — consistent with binary consuming the same region; binary-internal base assignment not source-quotable → FB-base-in-DisplayDxe = UNKNOWN beyond descriptor-name string. `GraphicsOutput` string ×1 in `.efi` is `DisplayUtils: Cannot locate GraphicsOutput.` (locate-side message; install is inferred from taken-branch packaging + §4 FFS presence + DISPLAY1 `hakios DisplayDxe GOP exercised`, not from a source install call).

## 4. FD evidence (orig + FD17)

Extract method quoted from FD2BIN1/FD17HAKIOS1 audits: Android boot header v1, kernel size at img+8, kernel at offset 2048, gzip via `zlib.decompressobj(31)` to gzip EOF; plain = 464 B BootShim + 3145728 B FD; inner FV = LZMA `FORMAT_ALONE` decompress of FV_IMAGE section (GUID `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792`), FFS walk from inner base 8 (`test-fd2bin1.py` `inner_of`/`walk`).

| Side | img sha256 (size) | FD sha256 | Inner FV len/sha256 | S6E rawFD/inner |
|---|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` (1488896) | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | 6664200 / `665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6` | 0 / 14 |
| FD17 `out/Mu-hakios-fd17.img` | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` (1564672) | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 9232392 / `060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc` | 0 / 14 |

DisplayDxe FFS row both FDs (inner walk, UI name `DisplayDxe`): GUID `4138022F-06C7-4F79-9C94-7E33B511A4E7`, type `0x07`, size 323770, sections DEPEX(0x13) 126 B + PE32(0x10) 323584 B + UI(0x15) 22 B; PE32 sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` = tree `DisplayDxe.efi` sha, S6E3FA9 ×14, `GraphicsOutput` ×1. Hash spot: both img shas re-hashed live this lane, match FD2BIN1/FD17HAKIOS1 tokens; harness re-hashes read-only.

## 5. Negative proofs (scoped counts, not absence beyond scope)

- DisplayDxe source: searched its dir (3 walk / 2 scanned `.inf`+`.efi`); `.c` 0, `.h` 0. No install/mode/FB-base source line exists there to quote.
- feed+hals nested a71Pkg scanned (24 / 23): `GraphicsOutput` 0, `gEfiGraphicsOutputProtocolGuid` 0, `write_cmd` 0, `panel_init` 0, `dcs`/`DCS` 0 — no GOP producer source, no DCS source in a71Pkg.
- Mu Qcom drivers scanned 4: all display tokens 0 (`GraphicsOutput`, `S6E3FA9`, `DSIInitSequence`, `dcs`, `write_cmd`, `panel_init`).
- SimpleFbDxe scanned 2: `S6E3FA9` 0, `DSIInitSequence` 0, `DSI` init tokens none — blit-only in searched scope.
- DisplayDxe `.efi`: `write_cmd` 0, lowercase `panel_init` 0 (token-group negatives; `PanelInit` camel ×1 found §2).
- Scope limit: counts cover named dirs/files above only. No claim about uefi-tree files outside listed scopes, other boards' DisplayDxe binaries, or DXKM Windows runtime (DISPLAYIDS1: DXKM `DSI` ×105, `mdss` ×65, `S6E3FA9` 0 — separate path).

## 6. Harness

`scripts/test-gop1.py` (stdlib only, ≤45s): live re-grep/re-count asserts §1–§5 actuals — scope walk/scanned counts, token counts per scope, quoted lines (DXE/APRIORI condition, a71.dsc 26/88-90/116-117 + QueryMode comment tokens, MemoryMapLib:50, Panel XML lines, SimpleFb install + Display Reserved lines, DisplayDxe/SimpleFb INF lines), `.efi` size/sha + string counts, FD orig/FD17 img/FD/inner shas + DisplayDxe FFS row (DEPEX 126, PE32 sha) + S6E raw/inner counts, audit machine tokens. `--seed` flips `GOP-PATH-NAMED`→`GOP-PATH-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-gop1/` self-cleaned + verified absent every run. Logs: `logs/phase-gop1-harness.log`, `logs/phase-gop1-seed.log`, `logs/phase-gop1-harness-postclean.log`.
