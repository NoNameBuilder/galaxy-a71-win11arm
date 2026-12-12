# PANELMODE1 audit — S6E3FA9 dtsi timing fields vs GOP QueryMode `{4096 Horizontal,1080 Vertical,PixelFormat=2400 quirk}`

Lane PANELMODE1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/parse only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-panelmode1/` (seed copy, self-cleaned + verified absent every run). Read-only trees. Read first: `GOPMODE1-AUDIT.md` (`GraphicsOutput.h:67,71` fields, `a71.dsc:116-117` pin, dead-branch `PcdFrameBuffer` values), `DISPLAY1-AUDIT.md` (§1 panel timings 1080x2400 cmd-mode), `DISPLAYIDS1-AUDIT.md` (§2 dtsi compatibles list).

**VERDICT: PANELMODE-COMPARE-NAMED** — dtsi active size is `1080x2400` (`panel-width`/`panel-height` in the `fhd` subnode, §1): **MATCH**es dead-branch `PcdFrameBuffer 1080/2400` field-for-field, **DIVERGE**s from live GOP QueryMode `{4096,1080}` field-for-field (§2) — the GOP pair is the +1-slot memcpy shift documented in GOPMODE1 §1 (GOP `VerticalResolution=1080` = dtsi width, GOP `PixelFormat=2400` = dtsi height), not a rotation. Mode token is cmd-mode (§3).

Machine tokens (harness re-counts live):
`DTSI_W=1080 DTSI_H=2400 GOP_H=4096 GOP_V=1080 GOP_PF=2400 DEAD_W=1080 DEAD_H=2400 HACTIVE_TOKEN=0 CMD_MODE=1 VIDEO_MODE_TOKEN=0 ROTATE_TOKEN=0`

## 0. Scope (quoted)

- Primary vendor dtsi source: `/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_*/dsi_panel_S6E3FA9_*_fhd_octa_cmd.dtsi` (3 model dirs, §1). Hakios links to it: `/home/signalss/a71/hakios/drivers/board/panel_s6e3fa9_init.inc:4` `TX ON:  dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi:1225-1264,`.
- Hakios device tree: `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/board.dts` — `panel { model = "S6E3FA9_AMB667UM06"; }` (:220-228) and backlight `panel-mode = "command"; // qcom,mdss-dsi-panel-type = "dsi_cmd_mode"` (:16). **No timing fields** in that file (no `panel-width`/`h-pulse-width`/porch/clock-rate tokens).
- UniXNU device trees: `/home/signalss/a71/UniXNU`, `/home/signalss/a71/UniXNU-sweet` — `S6E3FA9` in 0 `.dts/.dtsi/.c/.h/.inc/.toml` files (harness re-sweeps).
- Mainline (secondary): `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` `panel@0 { compatible = "samsung,s6e3fa9-amb667um06"; }` (:2205-2206) — **no timing fields** in the node; simple-framebuffer `width = <1080>;` (:58) / `height = <2400>;` (:59) only.
- Decompiled Android overlays corroborate, hex form: `sm7150-sec-a71-eur-overlay-r04..r07.dts` AMB667UM06 node (e.g. r07:7272, width `<0x438>` :7429 =1080, height `<0x960>` :7430 =2400, clockrate `<0x461ff720>` :7439 =1176500000 in `fhd`, top `<0x47868c00>` :7288 =1200000000).

## 1. dtsi nodes — per-node timing fields (exact quoted values)

No DRM-style `hactive`/`vactive`/`clock-timing {}` tokens exist in these files (`hactive=0`, `vactive=0` live counts): active size is `qcom,mdss-dsi-panel-width/height` inside `qcom,mdss-dsi-display-timings { fhd { … } }`. The top-level panel node repeats porches/clock but carries **no width/height**.

### 1a. Primary node — AMB667UM06

Path: `/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi`
Node: `&mdss_mdp {` (:13) `ss_dsi_panel_S6E3FA9_AMB667UM06_FHD: ss_dsi_panel_S6E3FA9_AMB667UM06_FHD {` (:14)

| Field (quoted token) | Line | Value |
|---|---|---|
| `qcom,mdss-dsi-bpp = <24>;` | :18 | 24 |
| `qcom,mdss-dsi-h-pulse-width = <121>;` | :20 | 121 |
| `qcom,mdss-dsi-h-back-porch = <122>;` | :21 | 122 |
| `qcom,mdss-dsi-h-front-porch = <120>;` | :22 | 120 |
| `qcom,mdss-dsi-h-sync-skew = <0>;` | :23 | 0 |
| `qcom,mdss-dsi-v-pulse-width = <2>;` | :25 | 2 |
| `qcom,mdss-dsi-v-back-porch = <16>;` | :26 | 16 |
| `qcom,mdss-dsi-v-front-porch = <248>;` | :27 | 248 |
| borders `h-left/h-right/v-top/v-bottom = <0>` | :29-32 | 0/0/0/0 |
| `qcom,mdss-dsi-panel-framerate = <60>;` | :34 | 60 |
| `qcom,mdss-dsi-panel-clockrate = <1200000000>;` (top node) | :35 | 1200000000 |
| `qcom,mdss-dsi-panel-type = "dsi_cmd_mode";` | :48 | dsi_cmd_mode |
| `qcom,mdss-dsi-color-order = "rgb_swap_rgb";` | :59 | rgb_swap_rgb |
| `qcom,mdss-dsi-display-timings {` / `fhd {` | :1192 / :1193 | — |
| `qcom,mdss-dsi-panel-width = <1080>;` (`fhd`) | :1197 | **1080** |
| `qcom,mdss-dsi-panel-height = <2400>;` (`fhd`) | :1198 | **2400** |
| porches in `fhd` (h-pulse/h-back/h-front/h-skew) | :1200-1203 | 121/122/120/0 |
| porches in `fhd` (v-pulse/v-back/v-front) | :1205-1207 | 2/16/248 |
| `qcom,mdss-dsi-panel-framerate = <60>;` (`fhd`) | :1209 | 60 |
| `qcom,mdss-dsi-panel-clockrate = <1176500000>;` (`fhd`) | :1211 | 1176500000 |

Within-node diverge (unresolved, §4): top clockrate `1200000000` (:35) vs `fhd` clockrate `1176500000` (:1211); porches/framerate agree top vs `fhd`.

### 1b. Other S6E3FA9 model nodes (same directory family)

| Node | File | panel-width / height (`fhd`) | Porches (both levels) | framerate | clockrate top / `fhd` | panel-type |
|---|---|---|---|---|---|---|
| `ss_dsi_panel_S6E3FA9_AMB667UM07_FHD` (:14) | `…/S6E3FA9_AMB667UM07/dsi_panel_S6E3FA9_AMB667UM07_fhd_octa_cmd.dtsi` | `<1080>` :964 / `<2400>` :965 | h 121/122/120, skew 0; v 2/16/248 (:20-27, :967-974) | 60 (:34, :976) | 1200000000 (:35) / 1176500000 (:978) | `"dsi_cmd_mode"` :48 |
| `ss_dsi_panel_S6E3FA9_AMS667UK01_FHD` (:14) | `…/S6E3FA9_AMS667UK01/dsi_panel_S6E3FA9_AMS667UK01_fhd_octa_cmd.dtsi` | `<1080>` :879 / `<2400>` :880 | h 121/122/120, skew 0; v 2/16/248 (:22-29, :882-889) | 60 (:36, :891) | 1200000000 (:37) / **1200000000** (:893) | `"dsi_cmd_mode"` :50 |

All three: `bpp = <24>` (UM06 :18, UM07 :18, AMS :18), borders 0, `color-order = "rgb_swap_rgb"`. Only clockrate-in-`fhd` differs (AMS matches its top level; UM06/UM07 do not).

## 2. Compare table — dtsi vs GOP QueryMode vs dead-branch Pcd

GOP side (GOPMODE1 §1-2, live re-quoted by harness): `GraphicsOutput.h` `HorizontalResolution` (:67), `VerticalResolution` (:71), `PixelFormat` (:76), `PixelsPerScanLine` (:85); pin `a71.dsc:116-117` `PcdVideoHorizontalResolution|4096` / `PcdVideoVerticalResolution|1080`; quirk `HRes=4096, VRes=width(1080), PixelFormat=height(2400)`, `QueryMode(0) = {4096,1080}`. Dead branch: `a71.dsc:88-90` `PcdFrameBufferWidth|1080`, `PcdFrameBufferHeight|2400`, `PcdFrameBufferColorDepth|32` (SimpleFbDxe, not taken on a71).

| # | Field | dtsi (AMB667UM06 `fhd`) | GOP QueryMode(0) | vs GOP | Dead PcdFrameBuffer | vs dead |
|---|---|---|---|---|---|---|
| 1 | Horizontal active / `HorizontalResolution` | width `[1080]` :1197 | `[4096]` | **DIVERGE** [1080 vs 4096] | `[1080]` | **MATCH** [1080] |
| 2 | Vertical active / `VerticalResolution` | height `[2400]` :1198 | `[1080]` | **DIVERGE** [2400 vs 1080] | `[2400]` | **MATCH** [2400] |
| 3 | `PixelFormat` | no token; `bpp [24]` :18 | `[2400]` (height displaced, GOPMODE1 §1) | **DIVERGE** [24bpp vs PF=2400, PF enum is 0-3] | ColorDepth `[32]` | **DIVERGE** [24 vs 32] |
| 4 | `PixelsPerScanLine` | no token | no dtsi counterpart (value comment-sourced only, GOPMODE1 §5) | **UNRESOLVED** | would be Width `[1080]` (SimpleFb.c, GOPMODE1 §3) | MATCH-by-construction |
| 5 | Porches / sync / borders | h 121/122/120/0, v 2/16/248, borders 0 (§1a) | no porch fields in `MODE_INFORMATION` | **NO-EQUIVALENT** | none | NO-EQUIVALENT |
| 6 | Clock / framerate | clockrate `[1200000000]` top / `[1176500000]` `fhd`; framerate `[60]` | no clock/framerate fields in struct | **NO-EQUIVALENT** (+ within-dtsi diverge §4) | none | NO-EQUIVALENT |

Cross-field identity (the shift, not a rotation): GOP `VerticalResolution [1080]` = dtsi width `[1080]`; GOP `PixelFormat [2400]` = dtsi height `[2400]`; GOP `HorizontalResolution [4096]` = internal stride field with **no dtsi counterpart**.

## 3. Orientation / mode tokens

- Mode: `qcom,mdss-dsi-panel-type = "dsi_cmd_mode";` (UM06 :48, UM07 :48, AMS :50) — **cmd-mode**. `video` token count in UM06 dtsi = 0; no `dsi_video_mode` string.
- Rotation: `rotat` = 0, `flip` = 0, `mirror` = 0 in UM06 dtsi. No rotation/axis-swap property → native portrait `1080 (w) x 2400 (h)` as stored; nothing in dtsi explains or excuses the GOP `{4096,1080}` pair (that is the memcpy shift, GOPMODE1 §1).
- Swap tokens present, neither is an axis swap: `qcom,mdss-dsi-color-order = "rgb_swap_rgb";` (:59, subpixel colour order) and `samsung,support_factory_panel_swap;` (:92, factory panel-swap support flag, no value).
- Hakios echo: `panel-mode = "command"` (board.dts :16). Mainline `panel@0` has no rotation property either (:2205-2222).

## 4. Unresolved fields (do not block the h/v compare)

1. UM06/UM07 clockrate split: top `[1200000000]` vs `fhd` `[1176500000]` (UM06 :35/:1211, UM07 :35/:978; overlay r07 same split). Which value the live driver path consumes is not decidable from dtsi text alone. AMS667UK01 has no split (`1200000000` both).
2. GOP `PixelsPerScanLine` and displaced `Version`: no dtsi counterpart; known only from the `a71.dsc:101-114` comment (GOPMODE1 §5).
3. Top-level dtsi node carries no width/height — active size exists only in the `fhd` subnode (§1a).
4. Hakios `board.dts` and mainline `panel@0` carry no timing fields at all (§0) — timings live only in the vendor dtsi / overlay / XML (DISPLAY1 §1) sources.

## 5. Harness

`scripts/test-panelmode1.py` (stdlib only, ≤30s): live re-grep asserts the 3 vendor dtsi files' exact field lines (§1 tables, incl. negative `hactive/vactive/rotat/video` counts and UM06/UM07-vs-AMS clockrate actuals), `GraphicsOutput.h` field lines + `a71.dsc:88-90/116-117` + quirk tokens, hakios board.dts model/panel-mode + no-timing negatives, mainline panel@0 compatible + simple-fb 1080/2400 + no-timing negatives, UniXNU `S6E3FA9`=0 sweep (.dts/.dtsi/.c/.h/.inc/.toml), overlay-r07 hex width/height/clockrate decoded (=1080/2400/1176500000), audit machine tokens. `--seed` flips `PANELMODE-COMPARE-NAMED`→`PANELMODE-SEEDFLIP` in a scratch copy under `tmp/phase-panelmode1/` → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-panelmode1-harness.log`, `logs/phase-panelmode1-seed.log`, `logs/phase-panelmode1-harness-postclean.log`.
