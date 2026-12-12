# TAGOTHER1 audit — non-DSI/EDP tag slots classification in stock DisplayDxe.efi

Lane TAGOTHER1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings decode only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-tagother1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `TAGDSI1-AUDIT.md` (slot method + DSI/EDP index ranges verbatim: DSI89 EDP12incl other41; slots strict141/incl142), `TAGTABLE1-AUDIT.md` (full slot list; slot0 InterfaceType @254776, named slots HorizontalActive7/DSIRefreshRate22/DSIBitClockFrequency24, 0-based).

**VERDICT: TAGOTHER-SLOTS-NAMED** (tables §2–§4) — binary sha **MATCH** (§1), slot re-decode **MATCH TAGDSI1: 141 strict / 142 inclusive** (§1), other-slots (not `DSI*`, not `EDP*`) **41** (§2), head4 classes **14** / head6 classes **15** (§3), Active-class slots **7,8** (§3), panel-class slots **5: 1,2,16,17,21** (§4).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`TAGOTHER_SHA=MATCH TAGOTHER_STRIDE=46 TAGOTHER_FIRST=254776 TAGOTHER_END_EXCL=261262`
`TAGOTHER_SLOTS_LT_END=141 TAGOTHER_SLOTS_INCLUSIVE=142 TAGOTHER_COUNT_MATCH=MATCH`
`TAGOTHER_DSI=89 TAGOTHER_EDP_INCLUSIVE=12 TAGOTHER_EDP_STRICT=11 TAGOTHER_OTHER=41`
`TAGOTHER_OTHER_INDICES=0-21,49-50,113-129`
`TAGOTHER_HEAD4_CLASSES=14 TAGOTHER_HEAD6_CLASSES=15`
`TAGOTHER_HEAD4_HORI=7 TAGOTHER_HEAD4_VERT=6 TAGOTHER_HEAD4_DYNA=6 TAGOTHER_HEAD4_BACK=4`
`TAGOTHER_HORIZONTALACTIVE_SLOT0=7 TAGOTHER_VERTICALACTIVE_SLOT0=8 TAGOTHER_ACTIVE_CLASS=7,8`
`TAGOTHER_PANELCLASS=5 TAGOTHER_PANELCLASS_SLOTS=1,2,16,17,21 TAGOTHER_PANEL_TOKEN=2 TAGOTHER_DIRECTION_TOKEN=0 TAGOTHER_COLOR_TOKEN=3 TAGOTHER_FORMAT_TOKEN=1`

## 1. Live binary + slot re-decode (count MATCH TAGDSI1)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Method (stated, per TAGDSI1 §1 / TAGTABLE1 §1): slots start at 254776, stride 46B. Per slot, string = slot bytes `d[off:off+46]` trimmed at the first NUL (`split(b'\x00',1)[0]`), decoded ASCII; pre-NUL bytes printable 0x20–0x7e, byte after each string NUL within the slot (harness-asserted).

Counts (actuals, **MATCH TAGDSI1**):
- Strict `slot_start < 261262`: **141 slots**, indices 0–140, offsets 254776…261216.
- Inclusive through @261262: **142 slots**, indices 0–141 (slot141 `EDPMaxAuxRetry ` at the end bound; TAGDSI1 boundary artifact, no new drift).
- Prefix counts re-derived live: `DSI` **89** (22–48, 51–112), `EDP` **12 inclusive / 11 strict** (130–141), **other 41** (0–21, 49–50, 113–129). Strict/inclusive other both 41 (only slot141 differs and it is `EDP…`).
- Anchors re-verified: slot0 `InterfaceType` @254776; slot7 `HorizontalActive` @255098; slot8 `VerticalActive` @255144; slot22 `DSIRefreshRate` @255788; slot24 `DSIBitClockFrequency` @255880; strict-last slot140 `EDPPowerUpWaitInMs` @261216; inclusive-last slot141 `EDPMaxAuxRetry ` @261262.
- All 142 inclusive slots non-empty, unique, printable pre-NUL, max length 27 (harness-asserted).

Filter (stated): **other-slots = slot strings NOT starting `DSI` AND NOT starting `EDP`** (case-sensitive `startswith` on the §1 decode). Class method (stated): leading-token head = first 6 chars for head6 counts (§3b) and first 4 chars for head4 counts (§3a); head is literal prefix of the slot string, no case-folding, no semantic grouping beyond the cut.

## 2. Other-slots table — 41 rows (indices + strings)

`flag`: `ACT` = Active-class (§3, string contains `Active`); `-` = none. Panel-class membership is §4 (slots 1,2,16,17,21 sit in this table too).

|slot0|offset|string|head4|head6|flag|
|---|---:|---|---|---|---|
|0|254776|InterfaceType|Inte|Interf|-|
|1|254822|PanelOrientation|Pane|PanelO|-|
|2|254868|InterfaceColorFormat|Inte|Interf|-|
|3|254914|HorizontalFrontPorch|Hori|Horizo|-|
|4|254960|HorizontalBackPorch|Hori|Horizo|-|
|5|255006|HorizontalSyncPulse|Hori|Horizo|-|
|6|255052|HorizontalSyncSkew|Hori|Horizo|-|
|7|255098|HorizontalActive|Hori|Horizo|ACT|
|8|255144|VerticalActive|Vert|Vertic|ACT|
|9|255190|VerticalFrontPorch|Vert|Vertic|-|
|10|255236|VerticalBackPorch|Vert|Vertic|-|
|11|255282|VerticalSyncPulse|Vert|Vertic|-|
|12|255328|HorizontalLeftBorder|Hori|Horizo|-|
|13|255374|HorizontalRightBorder|Hori|Horizo|-|
|14|255420|VerticalTopBorder|Vert|Vertic|-|
|15|255466|VerticalBottomBorder|Vert|Vertic|-|
|16|255512|BorderColor|Bord|Border|-|
|17|255558|UnderflowColor|Unde|Underf|-|
|18|255604|InvertDataPolarity|Inve|Invert|-|
|19|255650|InvertVsyncPolairty|Inve|Invert|-|
|20|255696|InvertHsyncPolarity|Inve|Invert|-|
|21|255742|PanelId|Pane|PanelI|-|
|49|257030|DisplayResetGpio|Disp|Displa|-|
|50|257076|DisplayResetInfo|Disp|Displa|-|
|113|259974|I2CInitSequence|I2CI|I2CIni|-|
|114|260020|I2CTermSequence|I2CT|I2CTer|-|
|115|260066|DynamicEDIDEnabled|Dyna|Dynami|-|
|116|260112|DynamicEDIDI2CSlaveAddress|Dyna|Dynami|-|
|117|260158|DynamicEDIDI2CFrequency|Dyna|Dynami|-|
|118|260204|DynamicEDIDI2CGSBIPort|Dyna|Dynami|-|
|119|260250|DynamicEDIDPTM|Dyna|Dynami|-|
|120|260296|DynamicEDIDStartAddress|Dyna|Dynami|-|
|121|260342|BacklightType|Back|Backli|-|
|122|260388|BacklightPmicControlType|Back|Backli|-|
|123|260434|BacklightDefault|Back|Backli|-|
|124|260480|BacklightBitWidth|Back|Backli|-|
|125|260526|DisplayPrimaryFlags|Disp|Displa|-|
|126|260572|TLMMGPIODefaultLow|TLMM|TLMMGP|-|
|127|260618|TLMMGPIODefaultHigh|TLMM|TLMMGP|-|
|128|260664|PMICGPIODefaultLow|PMIC|PMICGP|-|
|129|260710|PMICGPIODefaultHigh|PMIC|PMICGP|-|

## 3. Head-class tables (other-slots only, counts sum 41)

### 3a. Distinct 4-char heads — 14 classes (≤20), slot order of first occurrence

Active-class definition (stated): other-slot string contains `Active` — exactly slots **7 `HorizontalActive`** (in `Hori`) and **8 `VerticalActive`** (in `Vert`), flagged `ACT` in §2 and in the note column here. No other other-slot contains `Active`.

<!--HEAD4-BEGIN-->
|head4|count|slot0 indices|note|
|---|---:|---|---|
|Inte|2|0,2||
|Pane|2|1,21||
|Hori|7|3,4,5,6,7,12,13|ACT slot7|
|Vert|6|8,9,10,11,14,15|ACT slot8|
|Bord|1|16||
|Unde|1|17||
|Inve|3|18,19,20||
|Disp|3|49,50,125||
|I2CI|1|113||
|I2CT|1|114||
|Dyna|6|115,116,117,118,119,120||
|Back|4|121,122,123,124||
|TLMM|2|126,127||
|PMIC|2|128,129||
<!--HEAD4-END-->

Top head4 classes: `Hori`×7, `Vert`×6, `Dyna`×6, `Back`×4. Note `I2CI`/`I2CT` are distinct head4 classes (slots 113/114) — head4 does not merge the two `I2C*` slots.

### 3b. Distinct 6-char heads — 15 classes, slot order of first occurrence

Per §1 stated method (first 6 chars). Head6 splits `Pane` into `PanelO`/`PanelI` (slots 1/21) but merges nothing else vs head4 except that split: 14 head4 → 15 head6.

<!--HEAD6-BEGIN-->
|head6|count|slot0 indices|
|---|---:|---|
|Interf|2|0,2|
|PanelO|1|1|
|Horizo|7|3,4,5,6,7,12,13|
|Vertic|6|8,9,10,11,14,15|
|Border|1|16|
|Underf|1|17|
|Invert|3|18,19,20|
|PanelI|1|21|
|Displa|3|49,50,125|
|I2CIni|1|113|
|I2CTer|1|114|
|Dynami|6|115,116,117,118,119,120|
|Backli|4|121,122,123,124|
|TLMMGP|2|126,127|
|PMICGP|2|128,129|
<!--HEAD6-END-->

## 4. Panel-class slots — 5 (≤15)

Method (stated): among other-slots (§2) only, case-sensitive substring contains `Panel`, `Direction`, `Color`, or `Format` anywhere in the slot string. Token totals over other-slots: `Panel`×2, `Direction`×0, `Color`×3, `Format`×1; distinct slots **5** (slot2 matches two tokens, counted once as a slot).

<!--PANEL-BEGIN-->
|slot0|string|matched tokens|
|---|---|---|
|1|PanelOrientation|Panel|
|2|InterfaceColorFormat|Color,Format|
|16|BorderColor|Color|
|17|UnderflowColor|Color|
|21|PanelId|Panel|
<!--PANEL-END-->

`Direction`×0 is a real zero, not a gap: slot1 `PanelOrientation` contains `Orientation`, not `Direction`. No other other-slot contains any of the four tokens (harness-asserted over live decode).

## 5. Gaps

(a) Heads are literal 4/6-char prefixes only — semantic families beyond the cut are not claimed: head4/head6 `Disp`/`Displa` merges `DisplayReset*` (49,50) with `DisplayPrimaryFlags` (125); `Inve`/`Invert` merges the three `Invert*Polarity` slots without endorsing the slot19 spelling `InvertVsyncPolairty` [sic, verbatim]. (b) Active-class (§3) and panel-class (§4) are substring predicates on the slot string, stated above; no tag-id/order semantics claimed. (c) Slot tail bytes after each name's NUL not decoded (TAGDSI1/TAGTABLE1 §gaps stand); classes are on the pre-NUL string only. (d) Strict/inclusive other both 41 (§1); quoting other=41 needs no boundary qualifier, unlike EDP (11 strict / 12 inclusive).

**VERDICT: TAGOTHER-SLOTS-NAMED** (tables) — sha MATCH (§1), slots 141 strict / 142 inclusive MATCH TAGDSI1 (§1), other 41 indices 0-21,49-50,113-129 (§2), head4 14 classes / head6 15 classes (§3), Active-class 7,8 (§3), panel-class 5 slots 1,2,16,17,21 with Direction×0 (§4); gaps (a)–(d).

## 6. Harness

`scripts/test-tagother1.py` (stdlib only, ≤30s): live re-decode asserts §1–§4 actuals — size/sha MATCH, strict 141 / inclusive 142 MATCH TAGDSI1 tokens, DSI×89 / EDP×12incl×11strict / other×41 indices, anchors 0/7/8/22/24/140/141, all slots non-empty/unique/printable/NUL-terminated/max-len 27, §2 table == live other×41 (slot/offset/string/head4/head6/ACT flags), head4×14 + head6×15 tables == live Counters (sums 41), Active-class == [7,8], panel-class == [1,2,16,17,21] with token totals Panel2/Direction0/Color3/Format1, audit machine tokens/verdict. `--seed` flips `TAGOTHER-SLOTS-NAMED`→`TAGOTHER-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-tagother1/` self-cleaned + verified absent every run. Logs: `logs/phase-tagother1-harness.log`, `logs/phase-tagother1-seed.log`, `logs/phase-tagother1-harness-postclean.log`, `logs/phase-tagother1-cleanup.log`.
