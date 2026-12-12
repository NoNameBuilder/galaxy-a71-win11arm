# GOPMODE1 audit — GOP QueryMode semantics: `{4096,1080}` fields, DisplayDxe binary tokens, PcdFrameBuffer branch

Lane GOPMODE1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib grep/strings/source-read only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-gopmode1/` (seed copy, self-cleaned + verified absent every run). Read-only trees + FD17 img (hash spot, harness re-hashes). Read first: `GOP1-AUDIT.md` (§3 QueryMode pin, §4 FD17 DisplayDxe row), `FD17BIN1-AUDIT.md` (FD17 embedded extraction method).

**VERDICT: GOPMODE-FIELDS-NAMED** — `{4096,1080}` = `{HorizontalResolution, VerticalResolution}` of `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION` (§1), pinned by name in `a71.dsc:116-117`. Provenance quirk (comment-sourced, §1): those slots receive the DisplayDxe internal entry's stride/width fields via a +1-slot memcpy shift, so `PixelFormat` receives height `2400`. Binary strings confirm embedded `1080x2400` panel data but contain no `4096`/`QueryMode`/`MaxMode` text (§2); mode-list cardinality inside the binary is therefore comment-sourced only under these caps (§5 residual, does not block field mapping).

Machine tokens (harness re-counts live):
`BIN_1080=12 BIN_2400=16 BIN_4096_TEXT=0 BIN_QUERYMODE=0 BIN_SETMODE=4 BIN_MAXMODE=0 BIN_HORIZONTALACTIVE=13 BIN_VERTICALACTIVE=13 SRC_C_H=0 FD17_PE_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`

## 1. Struct definition and the `{4096,1080}` mapping

Header `/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h`, `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION` (:58-86), field order with types verbatim:

| # | Offset* | Field (line) | Type |
|---|---|---|---|
| 1 | +0 | `Version` (:63) | `UINT32` |
| 2 | +4 | `HorizontalResolution` (:67) | `UINT32` |
| 3 | +8 | `VerticalResolution` (:71) | `UINT32` |
| 4 | +12 | `PixelFormat` (:76) | `EFI_GRAPHICS_PIXEL_FORMAT` |
| 5 | +16 | `PixelInformation` (:81) | `EFI_PIXEL_BITMASK` (Red/Green/Blue/ReservedMask, :20-25) |
| 6 | +32 | `PixelsPerScanLine` (:85) | `UINT32` |

*Offsets derived from field order/types above (4×UINT32 scalars then 16 B bitmask). `QueryMode` typedef (:102-109) returns `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION **Info` per ModeNumber. Container structs: `EFI_GRAPHICS_OUTPUT_PROTOCOL_MODE` (:223-250) = `MaxMode` (:227), `Mode` (:231), `*Info` (:235), `SizeOfInfo` (:239), `FrameBufferBase` (:244), `FrameBufferSize` (:249); `EFI_GRAPHICS_OUTPUT_PROTOCOL` (:257-265) = `QueryMode` (:258), `SetMode` (:259), `Blt` (:260), `*Mode` (:264).

Mapping (`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:116-117`, verbatim names):

```
gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096
gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080
```

So `4096 → HorizontalResolution`, `1080 → VerticalResolution`. The naive first-two-fields reading (`Version=4096, HRes=1080`) is wrong per the PCD names and the comment at `a71.dsc:101-114` (key lines verbatim):

```
# Stock DisplayDxe leaves MaxMode == 0xFFFFFFFF (its only MaxMode store,
# entry stur -1 @0x18e4), so that branch spins ~4B QueryMode calls and
# hangs DXE before BDS. Pinning takes the CheckModeSupported branch,
# which breaks only on an exact QueryMode match (else it also loops to
# MaxMode). The values must equal what DisplayDxe QueryMode(0) reports,
# NOT the panel's native 1080x2400: the driver's internal mode entry is
# {+0x58: 4096 stride field, +0x5c: width, +0x60: height, +0x64: PF=1,
# +0x68: masks, +0x78: PPL} (populate FUN_1ad4; SetMode FB size and Blt
# bounds/PPL read the +0x5c/+0x60/+0x78 slots), but QueryMode and the
# SetMode Info copy both memcpy from entry+0x58, so external consumers
# see HRes=4096, VRes=width(1080), PixelFormat=height(2400). For this
# panel (embedded XML HorizontalActive 1080 / VerticalActive 2400, no
# rotation: 1080*2400 < table[0] 4096*2160) QueryMode(0) = {4096,1080}.
```

Shift consequence (from that quote): internal `+0x58` stride slot lands in `HorizontalResolution`, `+0x5c` width in `VerticalResolution`, `+0x60` height in `PixelFormat` (2400, outside the enum at header :27-56: `PixelRedGreenBlueReserved8BitPerColor`=0, `PixelBlueGreenRedReserved8BitPerColor`=1, `PixelBitMask`=2, `PixelBltOnly`=3, `PixelFormatMax`=4). Canonical `Version` (+0) is displaced in this view. `{4096,1080}` shorthand = the `{HRes,VRes}` pair QueryMode(0) reports.

## 2. Mode tokens in the DisplayDxe binary (tree `.efi` == FD17 embedded PE)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`, 323584 B, sha256 `d4c6d9b0…c1dde6` (full token above). FD17 side: `out/Mu-hakios-fd17.img` sha `f155fde3…8892d56`, FD sha `1521ec9d…775c`, inner FV 9232392 B sha `060d51b0…bcfbc` (method §4); DisplayDxe FFS GUID `4138022F-06C7-4F79-9C94-7E33B511A4E7` type 0x07 size 323770, DEPEX(0x13) 126 B + PE32(0x10) 323584 B + UI(0x15) 22 B; embedded PE byte-identical to tree `.efi` (harness asserts `pe == efi`). All counts below identical both sides.

ASCII byte counts in PE (UTF-16LE `1080`/`4096` = 0):

| Token | Count | Token | Count |
|---|---|---|---|
| `1080` | 12 | `2400` | 16 |
| `4096` (text) | 0 | `2160` | 0 |
| `QueryMode` | 0 | `SetMode` | 4 |
| `MaxMode` | 0 | `PixelsPerScanLine` | 0 |
| `HorizontalResolution` | 1 | `VerticalResolution` | 1 |
| `PixelFormat` | 5 | `GraphicsOutput` | 1 |
| `HorizontalActive` | 13 | `VerticalActive` | 13 |
| `S6E3FA9` | 14 | `24bpp` | 6 |

Strings census (printable ≥4 ASCII): 1773 strings. Mode-relevant exact strings: `(HorizontalResolution != 0) && (VerticalResolution !=0)` ×1; `DisplayDxe: Mode Select, Number=%d width=%d height=%d refresh=%x`; `DisplayDxe: Resolution %dx%d (%d intf)`; `DisplayDxe: Invalid mode detected for panel id %i!`; `DisplayUtils: Cannot locate GraphicsOutput.`; `DisplayUtils: Locate Protocol or Get Resolution failed!`. The 4 `SetMode` hits are internal driver names, not GOP symbol names: `DisplayDxe: MDPSetMode() failed!`, `DisplayDxe: MDPSetModeExt() failed!`, `DixplayDxe: DSIDriver_SetMode() Incorrect Lane remap parameter, defalting to 0`, `DixplayDxe: DSIDriver_SetMode() failed` (spelling as in binary). `PixelFormat` ×5 and `HorizontalActive`/`VerticalActive` ×13 live inside embedded panel-XML blobs (`…<InterfaceColorFormat units="QDI_PixelFormatType">3</…>`, `<HorizontalActive …>1080</…>`), including the a71 panel: `<PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription>` with `HorizontalActive 1080` / `VerticalActive 2400`.

Answer to “actual mode list logic in the binary” at strings level: internal mode selection exists (`Mode Select…width=%d height=%d`, `MDPSetMode*`, panel-XML active timings), but the GOP protocol list itself is **not text-visible**: no `QueryMode`, no `MaxMode`, no `PixelsPerScanLine`, no `4096` text. Cardinality/`MaxMode==0xFFFFFFFF` and the `entry+0x58` memcpy offset are sourced only from the `a71.dsc:101-114` comment quote (§1), not re-provable by strings under the no-disassembler cap (§5).

## 3. Branch: dead `PcdFrameBuffer`/XML vs live `USE_CUSTOM` branch

Driver selection `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/DXE.inc:66-70` (identical shape `APRIORI.inc:81-85`):

```
!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf
!else
  INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf
!endif
```

`a71.dsc:26` `USE_CUSTOM_DISPLAY_DRIVER      = 1` → DisplayDxe branch live, SimpleFbDxe dead on a71.

- **Dead branch values (live re-quote)** `a71.dsc:88-90`: `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080`, `…PcdFrameBufferHeight|2400`, `…PcdFrameBufferColorDepth|32`. Dead consumer `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c`: `:107-109` `*Width = FixedPcdGet32 (PcdFrameBufferWidth);` (etc. Height/ColorDepth), `:164` `mFrameBuffer.Mode->MaxMode = 1;`, `:172` `Info->Version = 0;`, `:175-177` `HorizontalResolution = Width; VerticalResolution = Height; PixelsPerScanLine = Width;`, `:182` 32bpp → `PixelBlueGreenRedReserved8BitPerColor`. In that dead logic the mapping would be native `1080x2400`.
- **Tree Panel XML** `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml`: `:2` `<PanelDescription>ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>`, `:11` `<HorizontalActive>1080</HorizontalActive>`, `:18` `<VerticalActive>2400</VerticalActive>`; `RAW.inc` has no `Panel` line (not packaged as RAW, per GOP1 §2, harness re-asserts). The a71 timings also exist embedded in the DisplayDxe binary (§2); the on-disk XML is not the live GOP mode source.
- **Live branch mode source**: driver source = none (`DisplayDxe` dir `.c`/`.h` = 0 files, `SRC_C_H=0`) → **NO-MODE-SOURCE** in the driver, and no mode token in its strings for `4096`/`QueryMode` (§2). Platform-level live source token = `a71.dsc:116-117` `PcdVideoHorizontalResolution|4096` / `PcdVideoVerticalResolution|1080` with the `:99-114` comment (GraphicsConsole pin takes the exact-match `CheckModeSupported` branch). So live values come from the PCD pin matching the binary's reported QueryMode(0), not from any driver source line.

## 4. FD17 extraction method (quoted from FD17BIN1/GOP1)

Android boot header v1: kernel size at img+8, kernel at offset 2048, gzip via `zlib.decompressobj(31)` to gzip EOF; plain = 464 B BootShim + 3145728 B FD; inner FV = LZMA `FORMAT_ALONE` decompress of FV_IMAGE section (GUID `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792`), FFS walk from inner base 8, UI name from 0x15 sections. Harness reuses GOP1/FD17BIN1 walk logic read-only; results in §2.

## 5. Gaps / residuals (none blocks the field mapping)

- Binary-internal mode-list cardinality, the `MaxMode == 0xFFFFFFFF` store, `FUN_1ad4` populate offsets and the `entry+0x58` memcpy shift are known here only from the `a71.dsc:101-114` in-tree comment. Strings census (§2) can neither confirm nor refute them (tokens absent); no disassembler was used per caps. Upgrading that claim needs disassembly (out of lane scope).
- `4096` appears 0× as text in the PE; its presence as a stride/table value is comment-sourced (`table[0] 4096*2160`, `a71.dsc:107,113`), not strings-sourced.
- Scope limit: counts cover the named header, `a71.dsc`/`DXE.inc`/XML/SimpleFb sources, tree `DisplayDxe.efi` and FD17 embedded PE32 only. No claim about other boards' DisplayDxe binaries or Windows DXKM runtime.

## 6. Harness

`scripts/test-gopmode1.py` (stdlib only, ≤30s): live re-grep asserts header field order (MODE_INFORMATION 6 fields, PROTOCOL_MODE 6, PROTOCOL 4, QueryMode typedef), `a71.dsc:26/88-90/101-114/116-117` lines, `DXE.inc:66-70` branch, Panel XML lines + `RAW.inc` no-Panel, SimpleFb dead-branch PCD→Mode lines, DisplayDxe `.c/.h`=0, tree `.efi` size/sha + byte/token counts (§2 table) + UTF-16LE zero counts + exact mode strings + embedded AMB667UM06 XML, FD17 img/FD/inner shas + DisplayDxe FFS row (DEPEX 126, PE sha, `pe == efi`, token counts), audit machine tokens. `--seed` flips `GOPMODE-FIELDS-NAMED`→`GOPMODE-SEEDFLIP` in a scratch copy under `tmp/phase-gopmode1/` → token check FAILs, rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-gopmode1-harness.log`, `logs/phase-gopmode1-seed.log`, `logs/phase-gopmode1-harness-postclean.log`.
