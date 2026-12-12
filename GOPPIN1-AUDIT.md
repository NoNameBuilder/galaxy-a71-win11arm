# GOPPIN1 audit — exact `{4096,1080}` pin literal: source site, struct context, header alignment

Lane GOPPIN1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/read only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-goppin1/` (seed copy, self-cleaned + verified absent every run). Read-only trees (hash spot §4, harness re-hashes). Read first: `GOPMODE1-AUDIT.md` (§1 `GraphicsOutput.h:67,71` field map, `a71.dsc:116-117` pin, `PixelFormat=2400` quirk), `GOP1-AUDIT.md` §3 (pin QueryMode `{4096,1080}` cite), `PANELMODE1-AUDIT.md` §2 (dtsi `1080x2400` cmd-mode compare).

**VERDICT: GOPPIN-SITE-NAMED (comment+PCD pin site; no C struct-initializer site in scopes)** — the exact brace literal `{4096,1080}` occurs once in tree text, at `a71.dsc:113` inside the explanatory comment (§1); the executable pin is the adjacent PCD pair `a71.dsc:116-117` (§2). No C `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION {...}` initializer containing `4096,1080` exists in any scoped tree (§1 broad sweep = 0). The binary-only alternative is refuted: `DisplayDxe.efi` ASCII `4096`=0, `{4096,1080}`=0, `QueryMode`=0 (§4).

Machine tokens (harness re-counts live):
`BRACE_FEED=1 BRACE_HAKIOS=1 BRACE_PLATFORMS=1 BRACE_SILICON=0 BRACE_MU=0 SAME_FEED=2 ML_FEED=2 PIN_LINE=113 PIN_PCD_H=116 PIN_PCD_V=117 BIN_4096=0 BIN_BRACE=0 BIN_1080=12 BIN_2400=16 DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53 HDR_SHA=1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092 EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`

## 1. Literal hunt — scoped counts (method stated)

Method: walk each root excluding `Build`/`__pycache__`/`.git` dirs. Small scopes: every walked file read as text (`errors="ignore"`). Broad Mu scopes (`Silicon`, `Mu_Basecore`): only `.c/.h/.dsc/.inc/.dec/.inf/.fdf/.xml/.py` files ≤3,000,000 B read, `scanned` counts those. Patterns, ordered as in the literal:

- `brace`: same-line regex `\{\s*4096\s*,\s*1080\s*\}`
- `same`: same-line regex `4096.{0,40}1080`
- `ml`: a line containing `4096` with a line containing `1080` within the next ≤3 lines (distance 1–3)

| Scope | Root | Walk/scanned | brace | same | ml |
|---|---|---|---|---|---|
| feed a71Pkg | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg` | 25/25 | **1** | 2 | 2 |
| hakios a71Pkg | `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg` | 24/24 | **1** | 2 | 2 |
| feed Platforms (superset) | `/home/signalss/a71/uefi/Platforms` | 1014/1014 | **1** | 2 | 2 |
| Mu Qcom drivers | `/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/Drivers` | 4/4 | 0 | 0 | 0 |
| SimpleFbDxe | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe` | 2/2 | 0 | 0 | 0 |
| GraphicsConsoleDxe | `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe` | 7/7 | 0 | 0 | 0 |
| DisplayDxe bin dir | `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe` | 3/3 | 0 | 0 | 0 |
| Protocol headers dir | `/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol` | 252/252 | 0 | 0 | 0 |
| Silicon (broad, ext-filtered) | `/home/signalss/a71/uefi/Silicon` | 6786/3036 | 0 | 0 | 0 |
| Mu_Basecore (broad, ext-filtered) | `/home/signalss/a71/uefi/Mu_Basecore` | 8826/6536 | 0 | 0 | 0 |

All hits (≤10 per scope; feed and hakios `a71.dsc` are byte-identical, §4):

```
/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:111  # see HRes=4096, VRes=width(1080), PixelFormat=height(2400). For this   [same]
/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:113  # rotation: 1080*2400 < table[0] 4096*2160) QueryMode(0) = {4096,1080}.   [brace+same]
ml pairs (4096-line -> 1080-line): 111->112, 116->117
/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:111,113,116-117  identical lines
```

Negative proof, scoped: no `{4096,1080,2400}` third-element brace form anywhere in the scopes above, and no brace hit in any `.c`/`.h` file (broad Mu/Silicon brace=0). The only brace site is the DSC comment.

## 2. Struct context at the top hit (`a71.dsc:113`, ±15 lines read: 98–128)

Verbatim relevant span `a71.dsc:99-117` (section header `[PcdsDynamicDefault]` at :97):

```
  # GraphicsConsole Start takes its "highest resolution" branch when these
  # are 0 (SiliciumPkg.dsc.inc default) and loops ModeIndex < GOP MaxMode.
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
  # Pin exactly that: match at mode 0 -> SetMode(0) -> break iteration 0.
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080
```

Findings from that window:

- **Struct type name:** none in the DSC window. No `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION` token, no C initializer syntax (`= {`, field names, `;`). The struct is implied only: `QueryMode(0)` returns that type per the header typedef (§3).
- **Field initializers in order (comment prose, internal entry → external view):** internal `{+0x58: 4096 stride, +0x5c: width, +0x60: height, +0x64: PF=1, +0x68: masks, +0x78: PPL}` (:107-108); external `HRes=4096, VRes=width(1080), PixelFormat=height(2400)` (:111); brace `{4096,1080}` (:113) — **no third brace element**; `2400` appears as the displaced `PixelFormat` value in prose (:111), not inside the braces.
- **Assignment target:** `[PcdsDynamicDefault]` PCDs (:116 `PcdVideoHorizontalResolution|4096`, :117 `PcdVideoVerticalResolution|1080`), overriding the `|0`/`|0` defaults at `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:108-109`. No `Mode`/`MaxMode` assignment in the DSC (both named only in comment prose :100-105).
- **Live consumer:** `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c:417-418` `HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);` / `VerticalResolution = PcdGet32 (PcdVideoVerticalResolution);`, then `:433-438` `Private->GraphicsOutput->QueryMode (...)` loop and `:440-444` `Info->HorizontalResolution`/`Info->VerticalResolution` compare. That is the exact-match `CheckModeSupported` branch the comment describes.

## 3. Header field map vs literal order (live re-quote)

Header `/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h`, `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION` (:58-86), `QueryMode` typedef (:102-109, `OUT EFI_GRAPHICS_OUTPUT_MODE_INFORMATION **Info` :108):

| # | Field (header line) | Type | Literal / pin value | Alignment |
|---|---|---|---|---|
| 1 | `Version` (:63) | `UINT32` | — (displaced by +1-slot memcpy shift, §2) | brace[0] does **not** land here |
| 2 | `HorizontalResolution` (:67) | `UINT32` | `4096` brace[0], PCD :116 | **aligned** |
| 3 | `VerticalResolution` (:71) | `UINT32` | `1080` brace[1], PCD :117 | **aligned** |
| 4 | `PixelFormat` (:76) | `EFI_GRAPHICS_PIXEL_FORMAT` | `2400` (prose :111 only; enum is 0–3, header :35,43,47,51,55) | outside brace |
| 5 | `PixelInformation` (:81) | `EFI_PIXEL_BITMASK` (:20-25) | internal masks `+0x68` (:108), no pin value | no literal value |
| 6 | `PixelsPerScanLine` (:85) | `UINT32` | internal PPL `+0x78` (:108), no pin value | no literal value |

Alignment verdict: the brace pair `{4096,1080}` maps to header fields #2/#3 (`HorizontalResolution`/`VerticalResolution`), **skipping #1 `Version`** — positional brace→field alignment is shifted by one slot because `QueryMode`/`SetMode` copy from internal entry `+0x58` (§2). This matches GOPMODE1 §1 and PANELMODE1 §2: GOP `VRes=1080` = dtsi width, GOP `PixelFormat=2400` = dtsi height, GOP `HRes=4096` = internal stride with no dtsi counterpart (panel dtsi native `1080x2400`, cmd-mode).

## 4. Hash spot (read-only trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `…/Platforms/Samsung/a71Pkg/a71.dsc` (feed) | 5712 | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `…/a71Pkg/a71.dsc` (hakios nested) | 5712 | identical bytes to feed (sha above) |
| `…/MdePkg/Include/Protocol/GraphicsOutput.h` | 10368 | `1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092` |
| `…/DisplayDxe/DisplayDxe.efi` | 323584 | `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` |

Binary ASCII counts in `DisplayDxe.efi`: `4096`=0, `{4096,1080}`=0, `QueryMode`=0, `1080`=12, `2400`=16 (GOPMODE1 §2 census retained). So the success values are **not** a binary-only text token; the in-tree DSC comment+PCD is the named site.

## 5. Residuals (none blocks the site naming)

- The brace literal itself is comment text; the executable pin is the PCD pair. No C struct initializer for `QueryMode(0)` exists in tree source because DisplayDxe ships as binary only (`.c/.h`=0, GOP1/GOPMODE1). Topology beyond the comment (entry `+0x58` memcpy, `MaxMode==0xFFFFFFFF` store) remains comment-sourced per GOPMODE1 §5.
- Broad Mu/Silicon sweep covers text extensions ≤3 MB only (§1 method); no claim about other binary blobs or DXKM runtime.

## 6. Harness

`scripts/test-goppin1.py` (stdlib only, ≤30s): live re-grep asserts §1 scope walk/scanned + brace/same/ml counts, exact hit lines/pairs in feed+hakios `a71.dsc`, ±15 context tokens (no third brace element, no struct token in window), PCD pin lines + `SiliciumPkg.dsc.inc:108-109` defaults, GraphicsConsole consumer lines, header field order/types/lines (:63,67,71,76,81,85; typedef :108), hash spot (§4) + binary token counts, audit machine tokens. `--seed` flips `GOPPIN-SITE-NAMED`→`GOPPIN-SEEDFLIP` in a scratch copy under `tmp/phase-goppin1/` → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-goppin1-harness.log`, `logs/phase-goppin1-seed.log`, `logs/phase-goppin1-harness-postclean.log`.
