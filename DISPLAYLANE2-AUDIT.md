# DISPLAYLANE2 audit — GOP-PCD closed, DTS consolidated, DDI map final hunt

Lane DISPLAYLANE2 (DISPLAY round 2, successor to DISPLAYLANE1). Caps LIGHT host-only: no builds/device/flash/QEMU/network/disassemblers. Python stdlib only, `nice -n 10`. Scratch only `tmp/phase-displaylane2/` (probes during audit, deleted + verified absent by harness runs). Read-only trees/binaries (hash-spot subjects). Read first: `DISPLAYLANE1-AUDIT.md` (GraphicsConsole PCD UNVERIFIED §5, `read_ddi_id` map absent §4/§6 gap1, DSC 4096/1080 `:417-418`/`:721-722`), `PCDGUID1-AUDIT.md` (PCD GUID values, FD17 GC PE sha `7c050fe9…`), `GCONSOLE1-AUDIT.md` (§1-§2 source chain, §4 FD17 row), `PANELPINS1-AUDIT.md` (`panel_default:1539`, pins 10/11/64/69), `PANELBLOCK1-AUDIT.md` (segment 2195-2240), `MDSSNODE1-AUDIT.md` (descriptor `0x0AE00000`).

**VERDICT: DISPLAYLANE2-GAPS-CLOSED** — (1) GOP-PCD gap closed as ABSENT: shared Mde token-space GUID bytes_le count 0 in FD17 GraphicsConsole PE (sha MATCH, no drift) and in standalone Build `GraphicsConsoleDxe.efi` DEBUG+RELEASE (§1); name tokens 0, module-string positive controls hit (§1). (2) DTS consolidated live: panel@0 block, `panel_default` ±12, pins 10/11 state-present vs 64/69 state-NONE, octa voltages NONE, dtsi mdss/dsi0 reg vs descriptor (§2). (3) DDI numeric map: structured u32 id table **N** in all selection windows ±256B (aligned census, §3); ABSENT-EVIDENCE bounded to that method/windows.

Machine tokens (harness re-counts live):
`VERDICT=DISPLAYLANE2-GAPS-CLOSED GC_FD17_PE=88064 GC_FD17_SHA=7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335 GC_FD17_FFS=88134 GC_GUID=CCCB0C28-4B24-11D5-9A5A-0090273FC14D DEBUG_EFI=24576 DEBUG_SHA=1704bd7bc68fc7cf26fd3e2178cd200cd8416d8e6f529b62305cce2f2e6a5f69 RELEASE_EFI=16384 RELEASE_SHA=e8847fa197e090dbafc0796694eb2011d154690ae44c64ec33366ed9a0a56e99 GC_MDE_LE=0 GC_MDE_BE=0 GC_SIL_LE=0 BUILD_MDE_LE=0 NAME_TOKEN_H=0 NAME_TOKEN_V=0 INNER_MDE_LE=3 INNER_SIL_LE=1`
`BOARD_SIZE=59218 BOARD_SHA=a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed DTSI_SIZE=96217 DTSI_SHA=17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471 PANEL_DEFAULT_LINE=1539 PIN10_STATE=1541 PIN11_STATE=1548 PIN64_STATE=NONE PIN69_STATE=NONE OCTA_VOLTAGES=NONE MDSS_BASE=0x0ae00000 DSI0_BASE=0x0ae94000`
`DISP_SIZE=323584 DISP_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 DDI_WINDOWS=15 DDI_UNION_TOTAL_0_8=10 DDI_LONGEST_RUN=5 DDI_STRUCTURED=N`

## 1. GOP-PCD gap closed — GraphicsConsoleDxe binary GUID + name tokens ABSENT

Subjects located live (two forms, both searched):

| subject | path / extraction | size B | sha256 |
|---|---|---|---|
| FD17 GC PE (PCDGUID1 subject) | `out/Mu-hakios-fd17.img` → kernel@gzip2048 → BootShim464+FD → LZMA inner FV → FFS walk `GraphicsConsoleDxe` PE32 section (type 0x10) | 88064 | `7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335` |
| Build DEBUG efi ×3 dup paths | `/home/signalss/a71/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/GraphicsConsoleDxe.efi`; `.../MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe/DEBUG/GraphicsConsoleDxe.efi`; `.../OUTPUT/GraphicsConsoleDxe.efi` (all three byte-identical) | 24576 | `1704bd7bc68fc7cf26fd3e2178cd200cd8416d8e6f529b62305cce2f2e6a5f69` |
| Build RELEASE efi ×3 dup paths | `/home/signalss/a71/uefi/Build/a71Pkg/RELEASE_CLANGPDB/AARCH64/GraphicsConsoleDxe.efi`; `.../MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe/DEBUG/GraphicsConsoleDxe.efi`; `.../OUTPUT/GraphicsConsoleDxe.efi` (all three byte-identical) | 16384 | `e8847fa197e090dbafc0796694eb2011d154690ae44c64ec33366ed9a0a56e99` |

FD17 img spot: 1564672 B sha `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56`; embedded FD 3145728 B sha `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c`; inner FV 9232392 B sha `060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc`; FFS count 97; GC row GUID `CCCB0C28-4B24-11D5-9A5A-0090273FC14D` type `0x07` FFS 88134 B.

**Drift headline: NONE.** FD17 GC PE live sha MATCHES PCDGUID1 `7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335` exactly (same extraction path, same size 88064). Standalone Build files are different artifacts (final .efi images, DEBUG 24576 / RELEASE 16384) — no PCDGUID1 sha was ever pinned for those paths, so no drift claim applies to them; they are new pins here.

Patterns (PCDGUID1 §1, live DEC): H and V share ONE token-space GUID `A1AFF049-FDEB-442A-B320-13AB4CB72BBC` (`MdeModulePkg.dec:261`, H token `0x40000009` `:1986`, V token `0x4000000a` `:1991`); bytes_le `49f0afa1ebfd2a44b32013ab4cb72bbc`. Control Silicium GUID `055720A6-A739-0047-BEC1-67FC38345453` (`SiliciumPkg.dec:11`, bytes_le `a620570539a74700bec167fc38345453`). Per-GUID verdicts (searched as separate labels over the shared pattern):

| label | pattern | FD17 GC PE | FD17 GC FFS raw | Build DEBUG efi | Build RELEASE efi | verdict |
|---|---|---|---|---|---|---|
| `PcdVideoHorizontalResolution` | Mde bytes_le | 0 `[]` | 0 | 0 | 0 | **ABSENT** |
| `PcdVideoVerticalResolution` | Mde bytes_le (identical) | 0 `[]` | 0 | 0 | 0 | **ABSENT** |
| control `PcdFrameBufferWidth` | Sil bytes_le | 0 `[]` | 0 | 0 | 0 | ABSENT (expected negative) |
| Mde bytes_be / Sil bytes_be | encoding control | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | ABSENT |

Name tokens (ASCII and UTF-16LE, all GC subjects): `PcdVideoHorizontalResolution` 0, `PcdVideoVerticalResolution` 0, `PcdVideo` 0, `HorizontalResolution` 0. DEC token u32 LE literals `0x40000009`/`0x4000000a` in FD17 GC PE: 0 / 0 (dynamic-PCD database lookup; cf. PCDGUID1 §5 — GUID/token absence in consumer PE does not contradict the source reader).

Positive controls (method discriminates):
- Module strings in FD17 GC PE (ASCII): `GraphicsConsole` ×6 @20400,20640,21576,22169,22188,22213; `GraphicsConsoleDxe` ×4 @20400,22169,22188,22213.
- Module strings in Build DEBUG efi: `GraphicsConsole` ×6 @15008,15200,16008,16563,16582,16607; `GraphicsConsoleDxe` ×4 @15008,16563,16582,16607.
- Build RELEASE efi: module strings 0 (stripped; GUID positive control below therefore carries the discrimination for that subject).
- Inner FV (9232392 B): Mde bytes_le =3 @0x35224,0x3e600,0x1f3234; Sil bytes_le =1 @0x68ef34; bytes_be 0/0. Named: PcdDxe PE Mde bytes_le =1 @0x9390; HiiDatabase PE @0x1e448; SmBiosTableDxe PE Sil @0x3c48 (PCDGUID1 §3, harness re-asserts PcdDxe offset live).
- Tree `DisplayDxe.efi` (323584 B, DISP_SHA above): Mde/Sil bytes_le 0/0, PcdVideo name tokens 0/0; FD17 DisplayDxe PE byte-identical to tree file.

Source fallback re-verified live (hashes MATCH GCONSOLE1 §5 / DSCPCD1): `GraphicsConsole.c` 60678 B sha `9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f` `:417 HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);` `:418 VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);` `:721 if ((Info->HorizontalResolution == HorizontalResolution) &&` `:722 (Info->VerticalResolution == VerticalResolution))`; `a71.dsc` 5712 B sha `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` `:116 gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096` `:117 gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080`. Exact-match/fallback semantics unchanged from DISPLAYLANE1 §5 / GCONSOLE1 §2 (4096x1080 exact → 800x600 → GOP current; no nearest fallback).

## 2. DTS consolidation — board panel / panel_default / pins / octa / dtsi reg

Files live: board `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` 59218 B sha `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` 2454 lines (MATCH PANELPINS1/PANELBLOCK1); dtsi `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` 96217 B sha `17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471` 3798 lines (MATCH MDSSNODE1). All quoted lines below stripped verbatim, file:line stated.

### 2a. Board `panel@0` block (sm7150-samsung-a71.dts:2207-2224)

```
panel@0 {
compatible = "samsung,s6e3fa9-amb667um06";
reg = <0>;
reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;
te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;
vddi-supply = <&panel_vddi>;
vddr-supply = <&panel_vddr>;
pinctrl-names = "default";
pinctrl-0 = <&panel_default>;
port {
panel_in: endpoint {
remote-endpoint = <&dsi0_out>;
};
};
};
```

Blank lines inside span: 2210, 2215, 2218. Node has no `status` line (PANELBLOCK1 §4 ABSENT row). Parent `&dsi0 {` :2202, `status = "okay";` :2205.

### 2b. `panel_default` segment :1539 ±12 (sm7150-samsung-a71.dts:1527-1551)

```
bias-pull-up;
};
/* Stock attn_irq (fragment@86): sec_ts irq on gpio9. */
ts_sec_default: ts-sec-default-state {
pins = "gpio9";
function = "gpio";
drive-strength = <2>;
bias-disable;
input-enable;
};
panel_default: panel-default-state {
te-pins {
pins = "gpio10";
function = "mdp_vsync";
drive-strength = <2>;
bias-pull-down;
};
reset-pins {
pins = "gpio11";
function = "gpio";
drive-strength = <8>;
bias-disable;
```

Lines 1552-1553 (just outside ±12) close the block: `};` (reset-pins) then `};` (panel_default). Blank lines in ±12 span: 1529, 1538, 1546.

### 2c. Pins 10/11/64/69 — polarity + pin-state presence/absence per pin

| pin | `&tlmm` line (board) | polarity token | `pins = "gpioN"` pin-state | pin-state parent |
|---|---|---|---|---|
| 10 | :2212 `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` | `GPIO_ACTIVE_HIGH` | PRESENT :1541 `pins = "gpio10";` | `panel_default: panel-default-state` :1539 (`te-pins` :1540, `function = "mdp_vsync";` :1542) |
| 11 | :2211 `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;` | `GPIO_ACTIVE_HIGH` | PRESENT :1548 `pins = "gpio11";` | `panel_default` :1539 (`reset-pins` :1547, `function = "gpio";` :1549) |
| 64 | :789 `gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;` | `GPIO_ACTIVE_HIGH` | **NONE** (no `"gpio64"` line in file) | — (regulator node §2d) |
| 69 | :781 `gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;` | `GPIO_ACTIVE_HIGH` | **NONE** (no `"gpio69"` line in file) | — (regulator node §2d) |

Each flagged pin: exactly 1 `&tlmm` line. All 4 polarity `GPIO_ACTIVE_HIGH` (no LOW). Link: :2217 `pinctrl-0 = <&panel_default>;` selects the :1539 state for pins 10/11 only.

### 2d. Octa regulators :778 / :786 — voltages NONE re-verified

```
panel_vddi: fixed_reg_octa_vddi {
compatible = "regulator-fixed";
regulator-name = "vddi";
gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;
enable-active-high;
regulator-boot-on;
};
panel_vddr: fixed_reg_octa_vddr {
compatible = "regulator-fixed";
regulator-name = "vddr";
gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;
enable-active-high;
regulator-boot-on;
};
```

Spans: vddi node :778-784, vddr node :786-792 (blank :785). **Voltages NONE**: no `regulator-min-microvolt` / `regulator-max-microvolt` / any voltage token in :778-792 (harness asserts substring absence); governing comment :771-773 states rails modelled "without voltages; the rails are generated off-SoC". `enable-active-high;` + `regulator-boot-on;` both nodes (pins 69/64 are plain GPIO regulators, no pinctrl state — consistent §2c NONE).

### 2e. sm7150.dtsi mdss / dsi0 reg vs descriptor base 0x0AE00000

| node | dtsi open line | reg line verbatim (stripped) | vs descriptor (`MemoryMapLib.c:107` MDSS base `0x0AE00000` size `0x00134000`, MDSSNODE1 §4) |
|---|---|---|---|
| mdss | :1992 `mdss_mdp: mdss: display-subsystem@ae00000 {` | :1994 `reg = <0 0x0ae00000 0 0x1000>;` | base EQUAL delta `0x0`; size delta `0x134000-0x1000 = 0x133000` (header-only top reg; children carve span) |
| dsi0 | :2177 `mdss_dsi0: dsi0: dsi@ae94000 {` | :2180 `reg = <0 0x0ae94000 0 0x400>;` | offset `0x0ae94000-0x0ae00000 = 0x94000` inside descriptor span `0x134000` |

Context lines live: mdss :1993 `compatible = "qcom,sm7150-mdss";` :1995 `reg-names = "mdss";` :2012 `ranges;` :2013 `status = "disabled";`; dsi0 :2178 `compatible = "qcom,sm7150-dsi-ctrl",` :2179 `"qcom,mdss-dsi-ctrl";` :2181 `reg-names = "dsi_ctrl";` :2198 `phys = <&mdss_dsi0_phy>;` :2202 `status = "disabled";`. Both nodes disabled in dtsi (board enables via `&mdss`/`&dsi0` status okay — PANELBLOCK1 §4).

## 3. DDI numeric map final hunt — structured u32 id table N

Binary: tree `DisplayDxe.efi` 323584 B sha `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (MATCH DISPLAYLANE1).

Method stated: windows `[c-256, c+256)` for each of the 15 DISPLAYLANE1 quoted-run starts `c` (§4 there, reused verbatim): 196204, 196302, 196316, 196361, 196393, 196414, 196445, 196491, 196532, 196562, 197656, 197686, 197785, 197820, 198148. Census per window: uint32 LE at absolute 4-byte-aligned offsets (`ceil(lo/4)*4` step 4, through `hi-4`), count values in 0..8 per value; longest run = longest consecutive aligned words all in 0..8. Structured id table criterion: longest run ≥6 consecutive aligned words in 0..8 (≥6 panels/entries would need at least 6 words; rationale stated, threshold fixed before verdict). Sensitivity check (sliding step-1 census on the two main lane windows 196532/197656) also yields 0 — alignment choice does not create the result.

Live token offsets corroborating anchors: `read_ddi_id` ×6 @197656,197686,197769,197785,197820,197877; `ddi_id` ×8 @196302,197661,197691,197774,197790,197825,197882,198163.

| window center c | span `[lo,hi)` | total 0..8 | counts 0/1/2/3/4/5/6/7/8 | longest run |
|---|---|---|---|---|
| 196204 | [195948,196460) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196302 | [196046,196558) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196316 | [196060,196572) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196361 | [196105,196617) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196393 | [196137,196649) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196414 | [196158,196670) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196445 | [196189,196701) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196491 | [196235,196747) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196532 | [196276,196788) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 196562 | [196306,196818) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 197656 | [197400,197912) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 197686 | [197430,197942) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 197785 | [197529,198041) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 197820 | [197564,198076) | 0 | 0/0/0/0/0/0/0/0/0 | 0 |
| 198148 | [197892,198404) | 10 | 6/3/1/0/0/0/0/0/0 | 5 @198280 values [0,0,2,1,0] |

Union check over the selection pool (DISPLAYLANE1 unions `[196141,196822)` + gap + `[197880,198525)`): aligned census over `[196141,198525)` = 595 words, total 0..8 = 10 (0:6, 1:3, 2:1), longest run 5, runs ≥6 = 0. The sole nonzero window's run sits @198280-198296 between the ` lcd_id=0x` / ` lcd_id2=0x` format strings and `DevicePathUtilities.c` — words [0,0,2,1,0] flanked by string bytes (next word `Devi…`), i.e. inter-string padding/variable bytes, not a 6-entry id table. All `read_ddi_id`/`ddi_id` token windows (8 token anchors) likewise total 0, except the `update_cmdline_ddi_id` substring anchor @198163 which is the same tail window (total 10, longest 5).

**Structured id table found: N.**

**ABSENT-EVIDENCE statement:** within the 15 selection windows ±256B (and the enclosing selection-pool union) under the stated aligned uint32 0..8 census, no structured numeric `id1/id2/id3`→panel/body table exists: 14/15 windows contain zero aligned words in 0..8 (they are string-pool bytes — printf formats at the quoted offsets), and the remaining window's longest 0..8 run is 5 words of inter-string bytes. This bounds the absence to these windows/method; a numeric map encoded as bytes/code immediates outside these windows, or consumed via a code reader, is not excluded by this census (no disassembly per caps). DISPLAYLANE1 gap (1) therefore remains open as evidence, now with a final-hunt negative rather than UNVERIFIED.

## 4. Conclusion — gaps closed vs residuals

Closed this round: (a) GOP-PCD binary claim upgraded UNVERIFIED→**ABSENT** for both GUID bytes (H and V separately, shared pattern) and PCD name tokens, in FD17 PE + Build DEBUG/RELEASE efi, with positive controls; FD17 PE sha no-drift. (b) DTS display facts consolidated in one place with live file:line (§2) — panel@0, panel_default state for 10/11, state-NONE for 64/69, octa voltages NONE, dtsi reg vs descriptor. (c) DDI map final hunt: structured table N + ABSENT-EVIDENCE (§3).

Residuals (not this lane's gaps): H-vs-V attribution from GUID bytes impossible by construction (shared token space; token u32s also 0 in consumer PE — dynamic database resolution, PCDGUID1 §5). Numeric id→body assignment still needs code/device evidence outside string windows. RELEASE efi module strings stripped (0) — GUID discrimination there rests on inner-FV/PcdDxe positive controls. Execution order of selection remains pool-order only (DISPLAYLANE1 gap7).

**VERDICT: DISPLAYLANE2-GAPS-CLOSED**

## 5. Harness

`scripts/test-displaylane2.py` (stdlib only, ≤60s): live re-extracts FD17 (img/FD/inner shas pinned), asserts GC row + FD17 PE sha MATCH (no drift), rebuilds GUID patterns from DEC lines :261/:11/:1986/:1991, searches H/V (separate labels, shared pattern) + Sil control + BE controls in FD17 PE/FFS + Build DEBUG/RELEASE OUTPUT efi + all 6 Build paths sha/size pinned, name-token ASCII/UTF16 counts, module-string positive-control offsets, inner-FV + PcdDxe GUID controls, source lines :417-418/:721-722 + DSC :116-117 + file hashes; board+dtsi DTS live asserts (§2a/2b quoted lines, pins table, octa voltage-token absence, reg arithmetic vs descriptor); DisplayDxe token offsets + 15-window aligned census (§3 totals/counts/longest/union) + structured=N; audit machine tokens + verdict. `--seed` flips `DISPLAYLANE2-GAPS-CLOSED`→`DISPLAYLANE2-SEEDFLIP` in a scratch copy under `tmp/phase-displaylane2/` → token check FAILs rc1 (expected); scratch self-cleaned + verified absent every run. Logs: `logs/phase-displaylane2-harness.log`, `logs/phase-displaylane2-seed.log`, `logs/phase-displaylane2-harness-postclean.log`, `logs/phase-displaylane2-cleanup.log`.
