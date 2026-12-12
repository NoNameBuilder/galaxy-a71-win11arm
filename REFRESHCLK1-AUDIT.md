# REFRESHCLK1 audit — DSIBitClockFrequency arithmetic vs totals/refresh in stock DisplayDxe.efi

Lane REFRESHCLK1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-refreshclk1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSITIMECHK1-AUDIT.md` (H total 1443 = `1080+120+122+121`, V total 2666 = `2400+248+16+2`, frame 3847038, §3 verbatim), `HDR3TIMING1-AUDIT.md` (§1 core table incl. `DSIRefreshRate=0x3C0000` @231757 and `DSIBitClockFrequency=1176500000` @231821, offsets actuals govern), `HDR4TIMING1-AUDIT.md` (§2 differ values verbatim: hdr3 `1176500000` vs hdr4 `1200000000`), `HDR5TIMING1-AUDIT.md` (§2 hdr5 `1200000000`), `PANELMODE1-AUDIT.md` (§1a DTS `qcom,mdss-dsi-panel-framerate = <60>;` :34/:1209, cmd-mode).

**VERDICT: REFRESHCLK-ARITHMETIC-NAMED** — binary sha **MATCH** (§1), `DSIBitClockFrequency` value runs re-located **no drift** vs audits (§1), refresh-tag census hdr3 block (§2), quotients + hdr4/hdr3 ratio table from quoted inputs only (§3). Gaps (§4): no bpp claim (no ColorDepth-class tag in HDR3TIMING1 core table); `DSIRefreshRate=0x3C0000` quoted verbatim, not decoded; AutoRefresh substring hits are not frame-rate values.

Machine tokens (harness re-counts live):
`REFRESHCLK_EFI_SIZE=323584 REFRESHCLK_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`REFRESHCLK_HDR3_BLOCK=230033..234218 REFRESHCLK_HDR4_BLOCK=235034..239219`
`REFRESHCLK_HDR3_BITCLOCK_TAG=231783 REFRESHCLK_HDR3_BITCLOCK_VAL_AT=231821 REFRESHCLK_HDR3_BITCLOCK=1176500000`
`REFRESHCLK_HDR4_BITCLOCK_TAG=236784 REFRESHCLK_HDR4_BITCLOCK_VAL_AT=236822 REFRESHCLK_HDR4_BITCLOCK=1200000000`
`REFRESHCLK_HDR5_BITCLOCK_TAG=241708 REFRESHCLK_HDR5_BITCLOCK_VAL_AT=241746 REFRESHCLK_HDR5_BITCLOCK=1200000000`
`REFRESHCLK_HTOTAL=1443 REFRESHCLK_VTOTAL=2666 REFRESHCLK_FRAME=3847038 REFRESHCLK_REF60=60`
`REFRESHCLK_REFRESHRATE_CI=2 REFRESHCLK_FRAMERATE_CI=0 REFRESHCLK_REFRESH_CI=6 REFRESHCLK_FPS_CI=0`
`REFRESHCLK_DSIREFRESHRATE_VAL=0x3C0000 REFRESHCLK_DSIREFRESHRATE_VAL_AT=231757`
`REFRESHCLK_HDR3_PER_FRAME=305.819698 REFRESHCLK_HDR3_PER_FRAME60=5.096995`
`REFRESHCLK_HDR4_PER_FRAME=311.928294 REFRESHCLK_HDR4_PER_FRAME60=5.198805`
`REFRESHCLK_RATIO_HDR4_HDR3=2400/2353 REFRESHCLK_RATIO_DEC6=1.019975`

## 1. Live binary + DSIBitClockFrequency value runs (no drift)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method (HDR3TIMING1 §1): parse `<Tag attrs>value</Tag>` pairs in each block at true file offsets (tag offset = `<` of open tag; value offset = first value byte). Audit-expected offsets compared live — **drift: none** in either block.

| block | DSIBitClockFrequency tag @ | value @ | value (verbatim) | audit source | drift |
|---|---|---|---|---|---|
| hdr3 `[230033,234218)` | 231783 | 231821 | 1176500000 | HDR3TIMING1 §1 `\| DSIBitClockFrequency \| 231783 \| 231821 \| 1176500000 \|` | none |
| hdr4 `[235034,239219)` | 236784 | 236822 | 1200000000 | HDR4TIMING1 §2 `1200000000 (236822)`; tag = hdr3 tag +5001 block delta | none |
| hdr5 `[239958,244143)` (cross-ref) | 241708 | 241746 | 1200000000 | HDR5TIMING1 §2 `1200000000 (241746)` | none |

Tag-name byte runs (ASCII, open+close): hdr3 `DSIBitClockFrequency` @231784,231833; hdr4 @236785,236834; hdr5 @241709,241758. Value byte runs are the value @ offsets above (10-digit decimal text each; hdr5 = hdr4 value).

## 2. Refresh-tag census — hdr3 block `[230033,234218)`, ASCII case-insensitive

Method: lowercase byte search for each token inside the hdr3 block segment only; offsets are absolute file offsets of the token substring (opening and closing tag-name hits both counted — substring census, not tag-pair census). ×0 tokens listed explicitly.

| token (CI) | count | offsets (absolute) |
|---|---|---|
| RefreshRate | ×2 | 231745, 231770 |
| FrameRate | ×0 | — none — |
| Refresh | ×6 | 231745, 231770, 231991, 232031, 232048, 232093 |
| Fps/FPS | ×0 | — none — |

Disambiguation — the 3 tag pairs behind the `Refresh` hits (tag @ / value @ / value verbatim, live parse):

| tag | tag @ | value @ | value (verbatim) | note |
|---|---|---|---|---|
| DSIRefreshRate | 231741 | 231757 | 0x3C0000 | sole `RefreshRate` tag; value quoted verbatim, not decoded (HDR3TIMING1 §1/§4) |
| DSIEnableAutoRefresh | 231977 | 232012 | True | `Refresh`-substring hit via AutoRefresh; not a rate value |
| DSIAutoRefreshFrameNumDiv | 232040 | 232083 | 2 | `Refresh`-substring hit via AutoRefresh; contains `Frame` but not `FrameRate` |

Hdr4/hdr5 mirror: `DSIRefreshRate=0x3C0000` @236758/@241682 (same value text, HDR4TIMING1 §2 / HDR5TIMING1 §2), same AutoRefresh tags. No `FrameRate`/`Fps`/`FPS` token (CI) exists in the hdr3 block; no frame-rate value is carried by any tag name in the block other than the verbatim `DSIRefreshRate` text above.

Extra CI spot-checks (hdr3 block, for §4 bpp boundary): `ColorDepth` ×0; `bpp` ×1 @230169 (inside `PanelDescription` value @230122: `LSI Single DSI Command Mode Panel (1080x2400 24bpp)`).

## 3. Arithmetic — quoted inputs only, formulas stated

Inputs (quoted values only, no others):
- H total = `1080+120+122+121=1443` (DSITIMECHK1 §3; live porch tags re-parsed by harness).
- V total = `2400+248+16+2=2666` (DSITIMECHK1 §3).
- Frame = `1443*2666=3847038` (DSITIMECHK1 §3).
- Refresh divisor `60` = DTS `qcom,mdss-dsi-panel-framerate = <60>;` (PANELMODE1 §1a :34 top node and :1209 `fhd` subnode; panel-type `dsi_cmd_mode` :48, cmd-mode). The `60` here is the quoted DTS integer, **not** a decoding of `DSIRefreshRate=0x3C0000` text.
- BitClocks (§1 live): hdr3 `1176500000`, hdr4 `1200000000`, hdr5 `1200000000`.

Formulas: `per_frame = BitClock / (1443*2666)`; `per_frame60 = BitClock / (1443*2666*60)` (so `per_frame60 = per_frame/60` exactly). Decimals rounded to 6dp (≤6dp as tasked); exact reduced fractions shown alongside.

| BitClock | BitClock/3847038 (6dp) | BitClock/(3847038*60) (6dp) | exact per-frame fraction | exact per-frame60 fraction |
|---|---|---|---|---|
| hdr3 1176500000 | 305.819698 | 5.096995 | 45250000/147963 | 2262500/443889 |
| hdr4 1200000000 | 311.928294 | 5.198805 | 200000000/641173 | 10000000/1923519 |
| hdr5 1200000000 (=hdr4) | 311.928294 | 5.198805 | 200000000/641173 | 10000000/1923519 |

Verbatim formula lines (harness-checked):
`1176500000/3847038=305.819698`
`1176500000/(3847038*60)=5.096995`
`1200000000/3847038=311.928294`
`1200000000/(3847038*60)=5.198805`
`1200000000/1176500000=2400/2353=1.019975`

Ratio hdr4/hdr3: `1200000000/1176500000` reduces (÷500000) to exact fraction **2400/2353** = **1.019975** (6dp rounded; fuller decimal 1.0199745006…). BitClock delta hdr4−hdr3 = `23500000`. Hdr5/hdr3 ratio is identical (hdr5 value = hdr4 value).

**No bpp claim:** the quotients above are arithmetic only and are **not** labelled bits-per-pixel / bpp. Basis: HDR3TIMING1 §1 18-row core table contains no ColorDepth-class tag row (rows are `Horizontal*`/`Vertical*` ×14, `DSIRefreshRate`, `DSIBitClockFrequency`, `DSITEvSyncStartPos`/`DSITEvSyncInitVal`); live CI `ColorDepth` ×0 in hdr3 block (§2). The only `bpp` text is the descriptive `24bpp` inside the `PanelDescription` value (§2) — not a ColorDepth-class tag row — so no bpp equivalence is claimed from it and no `/24` (or any bpp) divisor enters §3.

## 4. Gaps

(a) `DSIRefreshRate=0x3C0000` (hdr3 @231757, hdr4 @236758, hdr5 @241682) quoted verbatim; numeric decoding/semantics out of strings-only scope (HDR3TIMING1 §4, HDR4TIMING1 §3). The `60` divisor is the quoted DTS framerate integer (§3), not a decode of that text. (b) `Refresh` CI ×6 includes 2 AutoRefresh control tags (`DSIEnableAutoRefresh=True`, `DSIAutoRefreshFrameNumDiv=2`) — substring hits, not frame-rate values (§2). (c) No `FrameRate`/`Fps` token in hdr3 block (§2 ×0 rows). (d) No bpp claim (§3 boundary): no ColorDepth-class tag in HDR3TIMING1 core table, `ColorDepth` CI ×0; descriptive `24bpp` text not used as a divisor. (e) Quotients are pure arithmetic on quoted inputs; no selection/replay semantics, lane-count or pixel-clock equivalence claimed. (f) DTS top-vs-`fhd` clockrate split (`1200000000` :35 vs `1176500000` :1211, PANELMODE1 §4) is noted in §3 inputs via framerate only; which clockrate the live path consumes is not decidable here.

**VERDICT: REFRESHCLK-ARITHMETIC-NAMED** — sha MATCH (§1), BitClock runs no drift (§1), refresh census + values table (§2), arithmetic table + ratio 2400/2353 (§3); gaps (a)–(f).

## 5. Harness

`scripts/test-refreshclk1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, block bounds hdr3/hdr4/hdr5, `DSIBitClockFrequency` tag/value/offset triples exact (no drift), porch sums 1443/2666/3847038 from live hdr3 tags, DTS framerate lines :34/:1209 =60 (and clockrate :35/:1211 spot), hdr3 CI census (RefreshRate ×2 @231745,231770; FrameRate ×0; Refresh ×6 offsets; Fps ×0; ColorDepth ×0; bpp ×1 @230169), refresh tag-pair values table exact, arithmetic from live parsed BitClock/totals/DTS-60 (Fractions exact + 6dp strings 305.819698/5.096995/311.928294/5.198805, ratio 2400/2353=1.019975), audit rows/tokens/formula lines present. `--seed` flips `REFRESHCLK-ARITHMETIC-NAMED`→`REFRESHCLK-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-refreshclk1/` self-cleaned + verified absent every run. Logs: `logs/phase-refreshclk1-harness.log`, `logs/phase-refreshclk1-seed.log`, `logs/phase-refreshclk1-harness-postclean.log`, `logs/phase-refreshclk1-cleanup.log`.
