# PANELGPIO1-AUDIT — panel@0 power/GPIO lines census in `sm7150-samsung-a71.dts`

Lane PANELGPIO1 (display priority). LIGHT: no builds, no device, no network, no QEMU. Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-panelgpio1/`, removed by seed run, verified absent (§5). Board DTS read-only (§1).

Read first: PANELBLOCK1-AUDIT.md (§2 segment 2195-2240 full quote; panel@0 span :2207-2224, subnodes `port` :2219 / `panel_in: endpoint` :2220); A71PANELNODE1-AUDIT.md (§2 compatible/reg lines :2208-2209).

Verdict: **PANELGPIO-LINES-NAMED** — board DTS sha MATCH (§1); in panel@0 span 2207-2224 power/GPIO/supply lines are only :2211-2214, token classes reset+vdd PRESENT, enable+vcc+backlight ABSENT (§2); whole-file CI counts reset-gpios 5/5, enable-gpios 1/1, en-gpios 0/0, supply 35/35, backlight 0/0 with block/elsewhere split (§3); BLOCK-NO-TIMING (§4).

Machine counts (CI; lines/occ): `WG_RESETGPIOS=5/5 BLOCK=1/1 ELSE=4 WG_ENABLEGPIOS=1/1 BLOCK=0/0 ELSE=1 WG_ENGPIOS=0/0 WG_SUPPLY=35/35 BLOCK=2/2 ELSE=33 WG_BACKLIGHT=0/0 WG_RESET=40/43 WG_ENABLE=19/19 WG_VDD=46/55 WG_VCC=2/2`

## 1. Live board DTS spot

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Sha spot **MATCH** PANELBLOCK1 §1 (59218 / `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`). No mismatch headline.

## 2. panel@0 span 2207-2224 — power/GPIO/supply/backlight lines

Every power/GPIO/supply-class line in span 2207-2224, verbatim (stripped). No backlight-class line exists in span.

| line | verbatim | class |
|---|---|---|
| sm7150-samsung-a71.dts:2211 | `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;` | reset + gpio |
| sm7150-samsung-a71.dts:2212 | `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` | gpio (te, not enable) |
| sm7150-samsung-a71.dts:2213 | `vddi-supply = <&panel_vddi>;` | vdd + supply |
| sm7150-samsung-a71.dts:2214 | `vddr-supply = <&panel_vddr>;` | vdd + supply |

All other nonblank lines in 2207-2224 are compatible/reg/pinctrl/port/endpoint per PANELBLOCK1 §2 quote (pinctrl lines are not power-rail/GPIO properties and are excluded here).

Token classes in span 2207-2224 (CI, lines/occ):

| token class | verdict | lines/occ in span |
|---|---|---|
| reset | PRESENT | 1/1 (:2211) |
| enable | ABSENT | 0/0 |
| vdd | PRESENT | 2/4 (:2213, :2214 — property name + rail label per line) |
| vcc | ABSENT | 0/0 |
| backlight | ABSENT | 0/0 |
| supply (context) | PRESENT | 2/2 (:2213, :2214) |
| gpio (context) | PRESENT | 2/4 (:2211, :2212) |
| reset-gpios / te-gpios | PRESENT / PRESENT | 1/1 :2211 / 1/1 :2212 |
| enable-gpios / en-gpios | ABSENT / ABSENT | 0/0 / 0/0 |
| power (literal, context) | ABSENT | 0/0 |

## 3. Whole-file CI counts — block vs elsewhere

Primary classes (§2 tokens reset-gpios, en-gpios/enable-gpios, supply, backlight). Line numbers quoted in this section: 5 elsewhere numbers (reset-gpios ×4 + enable-gpios ×1) + 3 block numbers = 8 distinct, ≤15 cap; supply elsewhere (33 lines) counted, not enumerated.

| token (CI) | whole lines/occ | block 2207-2224 lines/occ | elsewhere lines |
|---|---|---|---|
| `reset-gpios` | 5/5 | 1/1 | 4 |
| `enable-gpios` | 1/1 | 0/0 | 1 |
| `en-gpios` | 0/0 | 0/0 | 0 |
| `en-gpios`/`enable-gpios` combined class | 1/1 | 0/0 | 1 |
| `supply` | 35/35 | 2/2 | 33 |
| `backlight` | 0/0 | 0/0 | 0 |

Supplementary whole-file CI counts for the §2 token classes (lines/occ, block split): `reset` 40/43 (block 1/1, elsewhere 39 lines); `enable` 19/19 (block 0/0, elsewhere 19); `vdd` 46/55 (block 2 lines/4 occ, elsewhere 44 lines); `vcc` 2/2 (block 0/0, elsewhere 2); `gpio` context 141/202 (block 2/4, elsewhere 139 lines).

Elsewhere verbatim (5 lines, the full reset-gpios elsewhere set + the sole enable-gpios hit):

| line | verbatim |
|---|---|
| sm7150-samsung-a71.dts:1568 | `reset-gpios = <&tlmm 119 GPIO_ACTIVE_LOW>;` |
| sm7150-samsung-a71.dts:1937 | `reset-gpios = <&tlmm 58 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:1959 | `reset-gpios = <&tlmm 8 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:2085 | `enable-gpios = <&tlmm 12 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:2285 | `reset-gpios = <&lpass_tlmm 24 GPIO_ACTIVE_LOW>;` |

## 4. Timing props in block — BLOCK-NO-TIMING

**BLOCK-NO-TIMING** — no timing-class line inside span 2207-2224 (CI lines/occ in span, all 0/0): `panel-width`, `panel-height`, `width`, `height`, `refresh`, `hfp`. Corroborating porch/pulse/clock tokens also 0/0 in span. Whole board DTS carries `width` 1/1 and `height` 1/1, both elsewhere (zero in block).

File split (PANELBLOCK1 quote basis + PANELMODE1 quote): PANELBLOCK1 §2 quotes the full board-DTS panel@0 block (:2207-2224) as compatible/reg/reset/te/vddi/vddr/pinctrl/port/endpoint only — no timing lines. Porches/width/height live in the separate vendor file quoted by PANELMODE1 §1a, `/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi` (`qcom,mdss-dsi-panel-width` :1197 / `panel-height` :1198, porches :20-27) — a different tree/file from board `sm7150-samsung-a71.dts`, not present in this block.

## 5. Harness / cleanup

`scripts/test-panelgpio1.py` (stdlib only, ≤30s): live re-read board DTS — sha/size/lines MATCH, block power lines :2211-2214 verbatim, §2 token-class present/absent + lines/occ in span, §3 whole-file CI counts (reset-gpios/enable-gpios/en-gpios/supply/backlight + supplementary reset/enable/vdd/vcc/gpio) with block/elsewhere split, 5 elsewhere verbatim lines, §4 timing tokens 0 in span + BLOCK-NO-TIMING + vendor-dtsi file-split tokens, audit machine-count tokens, scratch-absent check. `--seed` flips `PANELGPIO-LINES-NAMED` → `PANELGPIO-LINES-NAMEX` in scratch copy under `tmp/phase-panelgpio1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-panelgpio1-harness.log`), seed FAIL rc1 (`logs/phase-panelgpio1-seed.log`), post-cleanup PASS rc0 (`logs/phase-panelgpio1-harness-postclean.log`).

Scratch `tmp/phase-panelgpio1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTS untouched; no modifications outside deliverables (`PANELGPIO1-AUDIT.md`, `scripts/test-panelgpio1.py`, `logs/phase-panelgpio1-*.log`).

## Verdict

PANELGPIO-LINES-NAMED — board DTS sha MATCH (59218, `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines); panel@0 span 2207-2224 power/GPIO/supply lines only :2211 `reset-gpios`, :2212 `te-gpios`, :2213 `vddi-supply`, :2214 `vddr-supply` — reset PRESENT, vdd PRESENT (2 lines/4 occ), enable/vcc/backlight/enable-gpios/en-gpios/power-literal ABSENT in span; whole-file CI reset-gpios 5/5 (block 1, elsewhere 4), enable-gpios 1/1 (elsewhere only :2085), en-gpios 0/0, supply 35/35 (block 2, elsewhere 33), backlight 0/0, supplementary reset 40/43, enable 19/19, vdd 46/55, vcc 2/2; BLOCK-NO-TIMING (panel-width/panel-height/width/height/refresh/hfp all 0 in span) — timings live in the PANELMODE1-quoted linux-android vendor dtsi, separate file from board DTS. Gaps: no enable/vcc/backlight line in panel@0 (panel rails are vddi/vddr supplies + reset/te GPIOs only); `en-gpios` spelling absent file-wide (sole enable-class hit is `enable-gpios` elsewhere).
