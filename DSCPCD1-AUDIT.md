# DSCPCD1 audit — a71.dsc framebuffer PCD block live: names, values, DEC defaults, branch liveness

Lane DSCPCD1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib read/grep only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-dscpcd1/` (seed copy, self-cleaned + verified absent every run). Read-only trees (hash spot §4, harness re-hashes; no writes outside deliverables + scratch). Read first: `GOPPIN1-AUDIT.md` (comment `{4096,1080}` at `a71.dsc:113`, PCD pin `:116-117`, displaced `PixelFormat=2400` at `:111`, feed/hakios paths), `GOPMODE1-AUDIT.md` (`GraphicsOutput.h:67,71` fields, dead `PcdFrameBuffer` branch, `USE_CUSTOM_DISPLAY_DRIVER` live branch), `SIMPLEFB1-AUDIT.md` (§1-2 branch map, `a71.dsc:26`, `DXE.inc:66-70`/`APRIORI.inc:81-85`), `PANELMODE1-AUDIT.md` §1-2 (panel dtsi `1080`/`2400`/`24bpp`).

**VERDICT: DSCPCD-BLOCK-NAMED** — live verbatim block §1 names 5 executable PCD setters in 2 groups: dead-branch `PcdFrameBufferWidth|1080`/`Height|2400`/`ColorDepth|32` (`:88-90`, `[PcdsFixedAtBuild]`) and live pin `PcdVideoHorizontalResolution|4096`/`PcdVideoVerticalResolution|1080` (`:116-117`, `[PcdsDynamicDefault]`). Feed and hakios copies byte-identical (§4). DEC defaults found for all 5 (§2). Value map vs panel diverges for live pin + color depth; matches for dead width/height (§3).

Machine tokens (harness re-counts live):
`FBW_DSC=1080 FBH_DSC=2400 FBD_DSC=32 VIDEOH_DSC=4096 VIDEOV_DSC=1080 RANGE=85-118 FEED_FILES=25 HAK_FILES=24 FBW_A71=1 FBH_A71=1 FBD_A71=1 VIDEOH_A71=1 VIDEOV_A71=1 FBW_SFB=2 FBH_SFB=2 FBD_SFB=2 VIDEOH_GC=2 VIDEOV_GC=2 FB_GC=0 DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53 HDR_SHA=1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092 SILICIUM_DEC_SHA=e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4 MDE_DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31`

## 1. Live DSC block — verbatim, exact range 85-118 (adjusted from 100-130 so block complete)

Paths (both read live, identical §4):
- feed `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc`
- hakios `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc`

Range stated: **85-118**. Adjustment reason: requested 100-130 starts mid-comment (`:99` GraphicsConsole prose) and includes next section `[LibraryClasses]` (`:119`); complete framebuffer PCD block needs the `Simple Frame Buffer` group `:85-90` above, and ends at blank `:118` before `[LibraryClasses]` `:119`. Governing headers outside range, live: `:37` `[PcdsFixedAtBuild]` governs `:88-90`; `:97` `[PcdsDynamicDefault]` (in range) governs `:116-117`; `:119` `[LibraryClasses]` closes block. Flag line `:26` `  USE_CUSTOM_DISPLAY_DRIVER      = 1` under `[Defines]` `:16`.

Verbatim `a71.dsc:85-118` (leading spaces as in file):

```
  #
  # Simple Frame Buffer
  #
  gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080
  gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400
  gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32

  #
  # Platform PEI
  #
  gQcomPkgTokenSpaceGuid.PcdPlatformType|"WP"

[PcdsDynamicDefault]
  #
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
  #
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080

```

Every PCD/setter line in range (name → value → section):
- `:88` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080` — `[PcdsFixedAtBuild]` (`:37`)
- `:89` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400` — `[PcdsFixedAtBuild]`
- `:90` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32` — `[PcdsFixedAtBuild]`
- `:95` `gQcomPkgTokenSpaceGuid.PcdPlatformType|"WP"` — `[PcdsFixedAtBuild]` (non-framebuffer setter, in range, listed for completeness)
- `:116` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096` — `[PcdsDynamicDefault]` (`:97`)
- `:117` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080` — `[PcdsDynamicDefault]`

No other PCD/setter line in 85-118. `PixelFormat=height(2400)` at `:111` and `{4096,1080}` at `:113` are comment prose only (GOPPIN1) — no `PcdPixelFormat`/third PCD setter exists in block.

## 2. DEC definitions + scoped consumers + branch liveness

### 2a. DEC definition per PCD (live quoted, feed tree; hakios uefi tree carries no DEC/Silicon/Mu copies — scoped count §2b)

| PCD (DSC line) | DEC definition line quoted (path\|default\|type\|token) |
|---|---|
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080` (`:88`) | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec:39` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|0|UINT32|0x0000A000` |
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|2400` (`:89`) | `…/SiliciumPkg.dec:40` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight|0|UINT32|0x0000A001` |
| `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|32` (`:90`) | `…/SiliciumPkg.dec:41` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth|0|UINT8|0x0000A002` |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096` (`:116`) | `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1986` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009` |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080` (`:117`) | `…/MdeModulePkg.dec:1991` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a` |

All 5 found. DSC-inc intermediate defaults (comment `:100` refers to these): `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:108-109` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0` / `…PcdVideoVerticalResolution|0` under `[PcdsDynamicDefault]` `:107`; `a71.dsc:116-117` overrides them. FrameBuffer trio has no dsc.inc override (DEC default 0, DSC `:88-90` sets values; note DEC type `UINT8` for ColorDepth vs C `FixedPcdGet32` consumer §2b).

### 2b. Scoped consumer counts (method: walk dir excl `Build`/`__pycache__`/`.git`/`.pyc`; substring count per name, all files)

| Scope (root) | Files | PcdFrameBufferWidth | Height | ColorDepth | `PcdFrameBuffer*` total | VideoH | VideoV |
|---|---|---|---|---|---|---|---|
| feed a71Pkg `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg` | 25 | 1 | 1 | 1 | 3 | 1 | 1 |
| hakios a71Pkg `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg` | 24 | 1 | 1 | 1 | 3 | 1 | 1 |
| SimpleFbDxe `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe` | 2 | 2 | 2 | 2 | 6 | 0 | 0 |
| GraphicsConsoleDxe `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe` | 7 | 0 | 0 | 0 | 0 | 2 | 2 |

Dead-branch consumers (SimpleFb, only under `!else` §2c): `SimpleFb.c:107-109` `*Width      = FixedPcdGet32 (PcdFrameBufferWidth);` / `*Height     = FixedPcdGet32 (PcdFrameBufferHeight);` / `*ColorDepth = FixedPcdGet32 (PcdFrameBufferColorDepth);`; INF declaration `SimpleFbDxe.inf:29-31` (the 2nd count per name). Mode mapping in same file: `:164` `mFrameBuffer.Mode->MaxMode = 1;`, `:175-177` `HorizontalResolution = Width; VerticalResolution = Height; PixelsPerScanLine = Width;`, `:182` case 32 → `PixelFormat = PixelBlueGreenRedReserved8BitPerColor`.

Live-branch consumers (GraphicsConsole, count 2/name = `.c` + `.inf`): `GraphicsConsole.c:417-418` `HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);` / `VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);`, then QueryMode loop `:433-438` + Info compare `:440-441` (GOPPIN1 §2, GOPMODE1 §3). `PcdFrameBuffer*` in GraphicsConsoleDxe = 0 (no crossover).

### 2c. Branch condition (live, both trees shape-identical per SIMPLEFB1)

```
a71.dsc:26  USE_CUSTOM_DISPLAY_DRIVER      = 1

Include/DXE.inc:66-70:
!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf
!else
  INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf
!endif

Include/APRIORI.inc:81-85: same !if/!else/!endif shape
```

So `PcdFrameBuffer*` group feeds only the **dead `!else`** SimpleFbDxe on a71 (flag=1); `PcdVideo*` group feeds live GraphicsConsole pin against stock DisplayDxe `QueryMode(0)`. PCDs still defined regardless of branch (DSC setters unconditional) — liveness is consumer-side, not setter-side.

## 3. Value map: PCD → DSC → header field → panel dtsi expected

Header `/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h` `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION` (`:58-86`), fields re-quoted live: `:63` `UINT32 Version;`, `:67` `UINT32 HorizontalResolution;`, `:71` `UINT32 VerticalResolution;`, `:76` `EFI_GRAPHICS_PIXEL_FORMAT PixelFormat;`, `:81` `EFI_PIXEL_BITMASK PixelInformation;`, `:85` `UINT32 PixelsPerScanLine;`.

Panel expected (PANELMODE1 §1a, AMB667UM06 dtsi live): `qcom,mdss-dsi-panel-width = <1080>;` (`:1197`), `qcom,mdss-dsi-panel-height = <2400>;` (`:1198`), `qcom,mdss-dsi-bpp = <24>;` (`:18`), `qcom,mdss-dsi-panel-type = "dsi_cmd_mode";` (`:48`).

| # | PCD (DSC) | DSC value | Header field (GOPMODE1 lines) | Panel dtsi expected | Verdict |
|---|---|---|---|---|---|
| 1 | `PcdFrameBufferWidth` (`:88`) | 1080 | `HorizontalResolution` (`:67`) via dead `=Width` (`SimpleFb.c:175`) | width 1080 | **MATCH** (dead branch) |
| 2 | `PcdFrameBufferHeight` (`:89`) | 2400 | `VerticalResolution` (`:71`) via dead `=Height` (`:176`) | height 2400 | **MATCH** (dead branch) |
| 3 | `PcdFrameBufferColorDepth` (`:90`) | 32 | `PixelFormat` (`:76`) via dead case-32 enum (`:182`) | bpp 24 | **DIVERGE** 32 vs 24 |
| 4 | `PcdVideoHorizontalResolution` (`:116`) | 4096 | `HorizontalResolution` (`:67`), live QueryMode(0) slot 1 | width 1080 | **DIVERGE** 4096 vs 1080 (4096 = internal stride field, comment `:107,111`) |
| 5 | `PcdVideoVerticalResolution` (`:117`) | 1080 | `VerticalResolution` (`:71`), live QueryMode(0) slot 2 | height 2400 | **DIVERGE** 1080 vs 2400 (1080 = dtsi width displaced +1 slot, comment `:111`) |
| — | (no PCD) `PixelFormat=height(2400)` comment (`:111`) | 2400 prose | `PixelFormat` (`:76`) receives height via +1-slot memcpy | height 2400 / bpp 24 | **DIVERGE** as field (2400 outside PF enum 0-3); cross-field = height |
| — | (no PCD in block) `PixelsPerScanLine` (`:85`) | — | internal PPL `+0x78` comment `:108`; dead would be Width 1080 (`SimpleFb.c:177`) | no dtsi token | **NO PCD / UNRESOLVED** live value |

Cross-field identities (shift, not rotation — GOPMODE1/PANELMODE1): live `VerticalResolution 1080` = dtsi width; displaced `PixelFormat 2400` = dtsi height; live `HorizontalResolution 4096` has no dtsi counterpart.

## 4. Hash spot (read-only trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `…/Platforms/Samsung/a71Pkg/a71.dsc` (feed) | 5712 | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `…/a71Pkg/a71.dsc` (hakios nested) | 5712 | identical bytes to feed (sha above) — **byte-identical: YES** |
| `…/MdePkg/Include/Protocol/GraphicsOutput.h` | 10368 | `1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092` |
| `…/SiliciumPkg/SiliciumPkg.dec` | 4488 | `e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4` |
| `…/MdeModulePkg/MdeModulePkg.dec` | 156367 | `e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31` |

## 5. Gaps / residuals (none blocks block naming)

- Hakios uefi tree is a71Pkg-only slice (24 files): DEC/Silicon/Mu definitions exist only in feed tree (§2a); identity claim rests on byte-identical DSC + feed DEC scope, per SIMPLEFB1 tree shape.
- Live `PixelsPerScanLine` value and `+0x58` memcpy shift remain comment-sourced (`a71.dsc:107-111`, GOPMODE1 §5); no PCD setter for PPL in block — named as absent in §3, not guessed.
- Broad feed-uefi sweep (other platforms' `*.dsc` reuse `PcdFrameBuffer*`, e.g. Xiaomi pkgs) excluded by scope design §2b; counts above are a71-scoped only.

## 6. Harness

`scripts/test-dscpcd1.py` (stdlib only, ≤30s): live re-read asserts §1 verbatim lines 85-118 + governing headers (`:26/:37/:97/:119`) both copies, §2 DEC lines + dsc.inc defaults, scoped counts §2b, branch lines (`a71.dsc:26`, `DXE.inc:66-70`, `APRIORI.inc:81-85`), SimpleFb/GraphicsConsole consumer lines, header fields §3, dtsi expected tokens, hash spot §4, audit machine tokens. `--seed` flips `DSCPCD-BLOCK-NAMED`→`DSCPCD-SEEDFLIP` in scratch copy under `tmp/phase-dscpcd1/` → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-dscpcd1-harness.log`, `logs/phase-dscpcd1-seed.log`, `logs/phase-dscpcd1-harness-postclean.log`.
