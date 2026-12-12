# DSITIMECHK1 audit — hdr3 DSITiming porches (XML) vs Linux DTS porches, arithmetic cross-check

Lane DSITIMECHK1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-dsitimechk1/` (harness seed copy, deleted + verified absent every run). Read-only binary hash spot. Read first: `HDR3TIMING1-AUDIT.md` (hdr3 block §1/§2 verbatim values + offsets method), `PANELMODE1-AUDIT.md` (§1a DTS porch lines exact + dtsi path).

**VERDICT: DSITIMECHK-PORCHES-COMPARED** — binary sha **MATCH** (§1), `DSITiming*` live count **26 MATCH** HDR3TIMING1 (§1), all seven direct porch/skew counterparts **EQ delta 0** (§3), H total **1443 MATCH**, V total **2666 MATCH**, frame **3847038 MATCH**. Gaps: XML `VerticalSyncSkew`/`DSITEvSync*` have no DTS counterpart token (§3/§4).

Machine tokens (harness re-counts live):
`DSITIMECHK_EFI_SIZE=323584 DSITIMECHK_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`DSITIMECHK_BLOCK_START=230033 DSITIMECHK_BLOCK_END=234218 DSITIMECHK_DSITIMING_PAIRS=26`
`DSITIMECHK_XML_HTOTAL=1443 DSITIMECHK_DTS_HTOTAL=1443 DSITIMECHK_XML_VTOTAL=2666 DSITIMECHK_DTS_VTOTAL=2666`
`DSITIMECHK_XML_FRAME=3847038 DSITIMECHK_DTS_FRAME=3847038 DSITIMECHK_H_AXIS=MATCH DSITIMECHK_V_AXIS=MATCH`

## 1. Live binary + DSITiming* re-extract (hdr3 block `[230033,234218)`)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method (HDR3TIMING1 §1): parse `<Tag attrs>value</Tag>` pairs in `[230033,234218)` at true file offsets (tag offset = `<` of open tag; value offset = first value byte).

`DSITiming*` live re-extract: **26 tags MATCH** HDR3TIMING1 `HDR3TIMING_DSITIMING_PAIRS=26` — 13 `*Override=True` + 13 `*Value` (value offsets):
Overrides: `DSITimingCLKZeroOverride=True` @232445, `DSITimingCLKPrepareOverride=True` @232519, `DSITimingCLKTrailOverride=True` @232594, `DSITimingHSExitOverride=True` @232665, `DSITimingHSZeroOverride=True` @232734, `DSITimingHSPrepareOverride=True` @232806, `DSITimingHSTrailOverride=True` @232879, `DSITimingHSRequestOverride=True` @232952, `DSITimingTASureOverride=True` @233024, `DSITimingTAGoOverride=True` @233091, `DSITimingTAGetOverride=True` @233157, `DSITimingCLKPreOverride=True` @233975, `DSITimingCLKPostOverride=True` @234045.
Values: `DSITimingCLKZeroValue=0x27` @233226, `DSITimingCLKPrepareValue=0x0A` @233297, `DSITimingCLKTrailValue=0x0A` @233369, `DSITimingHSExitValue=0x27` @233437, `DSITimingHSZeroValue=0x25` @233503, `DSITimingHSPrepareValue=0x0A` @233572, `DSITimingHSTrailValue=0x0B` @233642, `DSITimingHSRequestValue=`0x07 `` @233712, `DSITimingTASureValue=`0x00 `` @233782, `DSITimingTAGoValue=0x02` @233847, `DSITimingTAGetValue=0x04` @233910, `DSITimingCLKPreValue=0x3B` @234115, `DSITimingCLKPostValue=0x0F` @234182.
Note trailing spaces in `0x07 `/`0x00 ` verbatim (HDR3TIMING1 §1). These are DSI phy-timing bytes, not porches — count/value check only.

Porch-relevant tags (front/back/sync/start-pos class by tag name, 10) + active inputs (2) — live value+offset table:

| tag | tag @ | value @ | value (verbatim) |
|---|---|---|---|
| HorizontalActive | 230219 | 230256 | 1080 |
| HorizontalFrontPorch | 230280 | 230321 | 120 |
| HorizontalBackPorch | 230348 | 230388 | 122 |
| HorizontalSyncPulse | 230414 | 230454 | 121 |
| HorizontalSyncSkew | 230480 | 230519 | 0 |
| VerticalActive | 230676 | 230711 | 2400 |
| VerticalFrontPorch | 230733 | 230767 | 248 |
| VerticalBackPorch | 230792 | 230825 | 16 |
| VerticalSyncPulse | 230848 | 230881 | 2 |
| VerticalSyncSkew | 230903 | 230935 | 0 |
| DSITEvSyncStartPos | 232213 | 232233 | 2400 |
| DSITEvSyncInitVal | 232259 | 232278 | 2400 |

## 2. DTS live spot-read (PANELMODE1 path)

Primary: `/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi`

Top node verbatim lines (stripped):

```
qcom,mdss-dsi-h-pulse-width = <121>;
qcom,mdss-dsi-h-back-porch = <122>;
qcom,mdss-dsi-h-front-porch = <120>;
qcom,mdss-dsi-h-sync-skew = <0>;
qcom,mdss-dsi-v-pulse-width = <2>;
qcom,mdss-dsi-v-back-porch = <16>;
qcom,mdss-dsi-v-front-porch = <248>;
```

| Field (quoted token) | Line | Value |
|---|---|---|
| `qcom,mdss-dsi-h-pulse-width = <121>;` | :20 | 121 |
| `qcom,mdss-dsi-h-back-porch = <122>;` | :21 | 122 |
| `qcom,mdss-dsi-h-front-porch = <120>;` | :22 | 120 |
| `qcom,mdss-dsi-h-sync-skew = <0>;` | :23 | 0 |
| `qcom,mdss-dsi-v-pulse-width = <2>;` | :25 | 2 |
| `qcom,mdss-dsi-v-back-porch = <16>;` | :26 | 16 |
| `qcom,mdss-dsi-v-front-porch = <248>;` | :27 | 248 |
| `qcom,mdss-dsi-panel-width = <1080>;` (`fhd`) | :1197 | 1080 |
| `qcom,mdss-dsi-panel-height = <2400>;` (`fhd`) | :1198 | 2400 |
| `qcom,mdss-dsi-h-pulse-width = <121>;` (`fhd`) | :1200 | 121 |
| `qcom,mdss-dsi-h-back-porch = <122>;` (`fhd`) | :1201 | 122 |
| `qcom,mdss-dsi-h-front-porch = <120>;` (`fhd`) | :1202 | 120 |
| `qcom,mdss-dsi-h-sync-skew = <0>;` (`fhd`) | :1203 | 0 |
| `qcom,mdss-dsi-v-pulse-width = <2>;` (`fhd`) | :1205 | 2 |
| `qcom,mdss-dsi-v-back-porch = <16>;` (`fhd`) | :1206 | 16 |
| `qcom,mdss-dsi-v-front-porch = <248>;` (`fhd`) | :1207 | 248 |

No `v-sync-skew` token in whole dtsi (live count 0; `sync-skew` occurs 2×, both `h-sync-skew` top+fhd).

## 3. Arithmetic cross-check XML vs DTS

Delta = XML − DTS. Token per row: EQ / DIFF / NO-COUNTERPART.

| porch | XML | DTS | token | delta |
|---|---|---|---|---|
| H active | HorizontalActive=1080 | qcom,mdss-dsi-panel-width=1080 | EQ | 0 |
| H front | HorizontalFrontPorch=120 | qcom,mdss-dsi-h-front-porch=120 | EQ | 0 |
| H back | HorizontalBackPorch=122 | qcom,mdss-dsi-h-back-porch=122 | EQ | 0 |
| H pulse | HorizontalSyncPulse=121 | qcom,mdss-dsi-h-pulse-width=121 | EQ | 0 |
| H skew | HorizontalSyncSkew=0 | qcom,mdss-dsi-h-sync-skew=0 | EQ | 0 |
| V active | VerticalActive=2400 | qcom,mdss-dsi-panel-height=2400 | EQ | 0 |
| V front | VerticalFrontPorch=248 | qcom,mdss-dsi-v-front-porch=248 | EQ | 0 |
| V back | VerticalBackPorch=16 | qcom,mdss-dsi-v-back-porch=16 | EQ | 0 |
| V pulse | VerticalSyncPulse=2 | qcom,mdss-dsi-v-pulse-width=2 | EQ | 0 |
| V skew | VerticalSyncSkew=0 | absent (no v-sync-skew token) | NO-COUNTERPART | n/a |
| TE start-pos | DSITEvSyncStartPos=2400 | absent | NO-COUNTERPART | n/a |
| TE sync-init | DSITEvSyncInitVal=2400 | absent | NO-COUNTERPART | n/a |

Totals (formula stated; inputs are quoted values above only; skew/borders excluded — XML skew/borders 0, DTS h-skew/borders 0, so H inclusion would not change sum; V-skew DTS absent, see §4):

- H total = Active+Front+Back+Pulse: XML `1080+120+122+121=1443`, DTS `1080+120+122+121=1443` → **MATCH** delta 0.
- V total = Active+Front+Back+Pulse: XML `2400+248+16+2=2666`, DTS `2400+248+16+2=2666` → **MATCH** delta 0.
- Frame = Htotal×Vtotal: `1443*2666=3847038` both → **MATCH** delta 0.

Per-axis verdict: **H MATCH** (active/front/back/pulse/skew all EQ), **V MATCH** on active/front/back/pulse (all EQ); V skew is NO-COUNTERPART gap, excluded from total formula.

## 4. Gaps

(a) `VerticalSyncSkew=0` (XML @230935) has no DTS counterpart; `v-sync-skew` count 0 in dtsi. (b) `DSITEvSyncStartPos=2400`/`DSITEvSyncInitVal=2400` are TE-sync tags (sync/start-pos class), not porches; no DTS token. (c) `DSITiming*` hex values quoted verbatim, semantics out of scope. (d) DTS top-vs-`fhd` clockrate split (PANELMODE1 §4: 1200000000 vs 1176500000) is not a porch field and does not enter totals.

**VERDICT: DSITIMECHK-PORCHES-COMPARED** — sha MATCH (§1), DSITiming 26 MATCH (§1), porch table (§1/§2), per-porch EQ/NO-COUNTERPART arithmetic + totals (§3); gaps (a)–(d).

## 5. Harness

`scripts/test-dsitimechk1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, block bounds, DSITiming* 26 exact (13 Override True + 13 values), porch/active 12 tag/value/offset triples exact, DTS line numbers/values exact (top :20-27 + fhd :1197-1207, `v-sync-skew`=0), per-porch deltas EQ 0 for 7 direct porch/skew rows, totals 1443/2666/3847038 both sides, audit rows/tokens present. `--seed` flips `DSITIMECHK-PORCHES-COMPARED`→`DSITIMECHK-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-dsitimechk1/` self-cleaned + verified absent every run. Logs: `logs/phase-dsitimechk1-harness.log`, `logs/phase-dsitimechk1-seed.log`, `logs/phase-dsitimechk1-harness-postclean.log`, `logs/phase-dsitimechk1-cleanup.log`.
