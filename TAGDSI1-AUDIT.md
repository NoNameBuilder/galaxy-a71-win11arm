# TAGDSI1 audit — tag-table prefix classification in stock DisplayDxe.efi

Lane TAGDSI1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings decode only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-tagdsi1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `TAGTABLE1-AUDIT.md` (46B-stride table [254776,261262], slots, slot decode method + full slot list verbatim), `REFSTAND1-AUDIT.md` (table method), `HDR3TIMING1-AUDIT.md` (hdr3 `DSITiming*` 26 pairs list, §1).

**VERDICT: TAGDSI-CLASSES-NAMED** (tables §2–§3) — binary sha **MATCH** (§1), slot re-decode **MATCH TAGTABLE1: 141 strict / 142 inclusive** (§1, no count drift beyond the slot141 boundary definition), prefix counts actuals **DSI 89, EDP 12 inclusive (11 strict), other 41** (§2), `DSI`+Timing-containing subset **26 slots 53–78 flagged †** (§2.1), hdr3 `DSITiming*` ∩ DSI-slots **26/26 names exact-matched, 0 unmatched** (§3). Headline gap: task spec expected a DSI table ≤40 rows, actual DSI slots are 89 — §2.1 therefore packs 3 entries per table row (30 data rows ≤40) so every DSI slot is still named (§2, §4b).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`TAGDSI_SHA=MATCH TAGDSI_STRIDE=46 TAGDSI_FIRST=254776 TAGDSI_END_EXCL=261262`
`TAGDSI_SLOTS_LT_END=141 TAGDSI_SLOTS_INCLUSIVE=142 TAGDSI_CLAIM=142 TAGDSI_COUNT_MATCH=MATCH`
`TAGDSI_DSI_INCLUSIVE=89 TAGDSI_DSI_STRICT=89 TAGDSI_DSI_RUNS=22-48,51-112`
`TAGDSI_EDP_INCLUSIVE=12 TAGDSI_EDP_STRICT=11 TAGDSI_EDP_SLOTS=130-141`
`TAGDSI_DSI_TIMING=26 TAGDSI_TIMING_SLOTS=53-78 TAGDSI_OTHER=41`
`TAGDSI_HDR3_DSITIMING=26 TAGDSI_OVERLAP=26 TAGDSI_OVERLAP_UNMATCHED=0`
`TAGDSI_HORIZONTAL_SLOT0=7 TAGTABLE_HORIZONTAL_AT=255098 TAGDSI_REFRESH_SLOT0=22 TAGDSI_BITCLOCK_SLOT0=24`

## 1. Live binary + slot re-decode (count MATCH, slot string list)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Method (stated, per TAGTABLE1 §1 / REFSTAND1 §1): slots start at 254776, stride 46B. Per slot, string = slot bytes `d[off:off+46]` trimmed at the first NUL (`split(b'\x00',1)[0]`), decoded ASCII; pre-NUL bytes printable 0x20–0x7e, byte after each string NUL within the slot (harness-asserted).

Counts (actuals, **MATCH TAGTABLE1**):
- Strict `slot_start < 261262`: **141 slots**, indices 0–140, offsets 254776…261216.
- Inclusive through @261262: **142 slots**, indices 0–141. TAGTABLE1 claim 142 — count_match = inclusive 142, strict 141 (slot141 `EDPMaxAuxRetry ` starts exactly at the end bound; the −1 strict drift is TAGTABLE1's stated boundary artifact, not new drift here).
- Anchors re-verified: first slot0 `InterfaceType` @254776; slot7 `HorizontalActive` @255098; slot22 `DSIRefreshRate` @255788; slot24 `DSIBitClockFrequency` @255880; strict-last slot140 `EDPPowerUpWaitInMs` @261216; inclusive-last slot141 `EDPMaxAuxRetry ` (trailing space) @261262.
- All 142 inclusive slots non-empty, unique, printable pre-NUL, max length 27 (harness-asserted).

Full slot string list (re-decoded live; `index:string` tokens `|`-separated, 4 per line; `␣` = trailing space 0x20 in slot141, shown so the space is visible — every other token verbatim):

<!--SLOTLIST-BEGIN-->
```
0:InterfaceType|1:PanelOrientation|2:InterfaceColorFormat|3:HorizontalFrontPorch
4:HorizontalBackPorch|5:HorizontalSyncPulse|6:HorizontalSyncSkew|7:HorizontalActive
8:VerticalActive|9:VerticalFrontPorch|10:VerticalBackPorch|11:VerticalSyncPulse
12:HorizontalLeftBorder|13:HorizontalRightBorder|14:VerticalTopBorder|15:VerticalBottomBorder
16:BorderColor|17:UnderflowColor|18:InvertDataPolarity|19:InvertVsyncPolairty
20:InvertHsyncPolarity|21:PanelId|22:DSIRefreshRate|23:DSIDynamicRefreshRates
24:DSIBitClockFrequency|25:DSILanes|26:DSICPhyMode|27:DSIChannelId
28:DSIVirtualId|29:DSIColorFormat|30:DSIPacketTransferHS|31:DSIClockHSForceRequest
32:DSIHostLaneMapping|33:DSILP11AtInit|34:DSIPhyDCDCMode|35:DSIDisableEoTAfterHSXfer
36:DSIControllerMapping|37:DSIInterfaceMaster|38:DSIFlags|39:DSIDSCEnable
40:DSIDSCMajor|41:DSIDSCMinor|42:DSIDSCScr|43:DSIDSCProfileID
44:DSIDSCSliceHeight|45:DSIDSCSliceWidth|46:DSIAutoRefreshFrameNumDiv|47:DSIEnableAutoRefresh
48:DSIInitMasterTime|49:DisplayResetGpio|50:DisplayResetInfo|51:DSIEscapeClockDivisor
52:DSIEscapeClockFrequency|53:DSITimingHSZeroOverride|54:DSITimingHSZeroValue|55:DSITimingHSExitOverride
56:DSITimingHSExitValue|57:DSITimingHSPrepareOverride|58:DSITimingHSPrepareValue|59:DSITimingHSTrailOverride
60:DSITimingHSTrailValue|61:DSITimingHSRequestOverride|62:DSITimingHSRequestValue|63:DSITimingCLKZeroOverride
64:DSITimingCLKZeroValue|65:DSITimingCLKTrailOverride|66:DSITimingCLKTrailValue|67:DSITimingCLKPrepareOverride
68:DSITimingCLKPrepareValue|69:DSITimingCLKPreOverride|70:DSITimingCLKPreValue|71:DSITimingCLKPostOverride
72:DSITimingCLKPostValue|73:DSITimingTASureOverride|74:DSITimingTASureValue|75:DSITimingTAGoOverride
76:DSITimingTAGoValue|77:DSITimingTAGetOverride|78:DSITimingTAGetValue|79:DSITrafficMode
80:DSIHsaHseAfterVsVe|81:DSILowPowerModeInHFP|82:DSILowPowerModeInHBP|83:DSILowPowerModeInHSA
84:DSILowPowerModeInBLLPEOF|85:DSILowPowerModeInBLLP|86:DSIForceCmdInVideoHS|87:DSICmdModeIdleTime
88:DSICMDSwapInterface|89:DSICMDUsingTrigger|90:DSISlaveControllerSkewLines|91:DSICmdModePixelAlignment
92:DSITECheckEnable|93:DSITEUsingDedicatedTEPin|94:DSITEvSyncStartPos|95:DSITEvSyncContinueLines
96:DSITEvSyncStartLineDivisor|97:DSITEvSyncPosSafetyMargin|98:DSITEvSyncBelowSafetyMargin|99:DSITEPercentVariance
100:DSITEvSyncRdPtrIrqLine|101:DSITEvSyncSelect|102:DSITEvSyncInitVal|103:DSIDataStrengthLP
104:DSIDataStrengthHS|105:DSIClockStrengthHS|106:DSIInitSequence|107:DSITermSequence
108:DSII2CSlaveAddressList|109:DSII2CI2CNumOfSlaves|110:DSII2CFrequency|111:DSII2CGSBIPort
112:DSII2COffsetLength|113:I2CInitSequence|114:I2CTermSequence|115:DynamicEDIDEnabled
116:DynamicEDIDI2CSlaveAddress|117:DynamicEDIDI2CFrequency|118:DynamicEDIDI2CGSBIPort|119:DynamicEDIDPTM
120:DynamicEDIDStartAddress|121:BacklightType|122:BacklightPmicControlType|123:BacklightDefault
124:BacklightBitWidth|125:DisplayPrimaryFlags|126:TLMMGPIODefaultLow|127:TLMMGPIODefaultHigh
128:PMICGPIODefaultLow|129:PMICGPIODefaultHigh|130:EDPRefreshRate|131:EDPVoltageSwingLevel
132:EDPPreemphasisLevel|133:EDPNumberOfLanes|134:EDPLinkRate|135:EDPMaxLinkRate
136:EDPTraining|137:EDPDPCDRead|138:EDPEDIDRead|139:EDPHPDActiveLow
140:EDPPowerUpWaitInMs|141:EDPMaxAuxRetry␣
```
<!--SLOTLIST-END-->

## 2. Prefix classes (actual counts)

Prefix = slot-string `startswith` (case-sensitive) on the §1 decode. Inclusive counts use all 142 slots; strict counts use the 141 slots with start <261262 (only slot141 differs, and it is `EDP…`, so DSI counts are identical strict/inclusive).

|prefix class|inclusive|strict|slot0 indices|contiguous runs|
|---|---:|---:|---|---|
|DSI|89|89|22–48, 51–112|22–48 (27), 51–112 (62)|
|EDP|12|11|130–141 (strict 130–140)|130–141 (12)|
|DSI + contains `Timing` (subset)|26|26|53–78|53–78 (26)|
|other (neither DSI nor EDP)|41|41|0–21, 49–50, 113–129|—|

Check: 89 + 12 + 41 = 142 inclusive; 89 + 11 + 41 = 141 strict.

### 2.1 Slots starting `DSI` — 89 entries, packed 3 per table row (30 data rows ≤40), `†` = Timing-containing

Actual DSI count is 89, above the ≤40-row spec expectation (§4b); packing keeps the table at 30 data rows while naming every slot. `†` flags exactly the `DSI`+Timing subset (26 entries, slots 53–78, §3).

|slot:string|slot:string|slot:string|
|---|---|---|
|22:DSIRefreshRate|23:DSIDynamicRefreshRates|24:DSIBitClockFrequency|
|25:DSILanes|26:DSICPhyMode|27:DSIChannelId|
|28:DSIVirtualId|29:DSIColorFormat|30:DSIPacketTransferHS|
|31:DSIClockHSForceRequest|32:DSIHostLaneMapping|33:DSILP11AtInit|
|34:DSIPhyDCDCMode|35:DSIDisableEoTAfterHSXfer|36:DSIControllerMapping|
|37:DSIInterfaceMaster|38:DSIFlags|39:DSIDSCEnable|
|40:DSIDSCMajor|41:DSIDSCMinor|42:DSIDSCScr|
|43:DSIDSCProfileID|44:DSIDSCSliceHeight|45:DSIDSCSliceWidth|
|46:DSIAutoRefreshFrameNumDiv|47:DSIEnableAutoRefresh|48:DSIInitMasterTime|
|51:DSIEscapeClockDivisor|52:DSIEscapeClockFrequency|53:DSITimingHSZeroOverride†|
|54:DSITimingHSZeroValue†|55:DSITimingHSExitOverride†|56:DSITimingHSExitValue†|
|57:DSITimingHSPrepareOverride†|58:DSITimingHSPrepareValue†|59:DSITimingHSTrailOverride†|
|60:DSITimingHSTrailValue†|61:DSITimingHSRequestOverride†|62:DSITimingHSRequestValue†|
|63:DSITimingCLKZeroOverride†|64:DSITimingCLKZeroValue†|65:DSITimingCLKTrailOverride†|
|66:DSITimingCLKTrailValue†|67:DSITimingCLKPrepareOverride†|68:DSITimingCLKPrepareValue†|
|69:DSITimingCLKPreOverride†|70:DSITimingCLKPreValue†|71:DSITimingCLKPostOverride†|
|72:DSITimingCLKPostValue†|73:DSITimingTASureOverride†|74:DSITimingTASureValue†|
|75:DSITimingTAGoOverride†|76:DSITimingTAGoValue†|77:DSITimingTAGetOverride†|
|78:DSITimingTAGetValue†|79:DSITrafficMode|80:DSIHsaHseAfterVsVe|
|81:DSILowPowerModeInHFP|82:DSILowPowerModeInHBP|83:DSILowPowerModeInHSA|
|84:DSILowPowerModeInBLLPEOF|85:DSILowPowerModeInBLLP|86:DSIForceCmdInVideoHS|
|87:DSICmdModeIdleTime|88:DSICMDSwapInterface|89:DSICMDUsingTrigger|
|90:DSISlaveControllerSkewLines|91:DSICmdModePixelAlignment|92:DSITECheckEnable|
|93:DSITEUsingDedicatedTEPin|94:DSITEvSyncStartPos|95:DSITEvSyncContinueLines|
|96:DSITEvSyncStartLineDivisor|97:DSITEvSyncPosSafetyMargin|98:DSITEvSyncBelowSafetyMargin|
|99:DSITEPercentVariance|100:DSITEvSyncRdPtrIrqLine|101:DSITEvSyncSelect|
|102:DSITEvSyncInitVal|103:DSIDataStrengthLP|104:DSIDataStrengthHS|
|105:DSIClockStrengthHS|106:DSIInitSequence|107:DSITermSequence|
|108:DSII2CSlaveAddressList|109:DSII2CI2CNumOfSlaves|110:DSII2CFrequency|
|111:DSII2CGSBIPort|112:DSII2COffsetLength||

Timing-containing subset (flagged † above, listed here for the count): **26 slots, contiguous 53–78** — `DSITimingHSZeroOverride, DSITimingHSZeroValue, DSITimingHSExitOverride, DSITimingHSExitValue, DSITimingHSPrepareOverride, DSITimingHSPrepareValue, DSITimingHSTrailOverride, DSITimingHSTrailValue, DSITimingHSRequestOverride, DSITimingHSRequestValue, DSITimingCLKZeroOverride, DSITimingCLKZeroValue, DSITimingCLKTrailOverride, DSITimingCLKTrailValue, DSITimingCLKPrepareOverride, DSITimingCLKPrepareValue, DSITimingCLKPreOverride, DSITimingCLKPreValue, DSITimingCLKPostOverride, DSITimingCLKPostValue, DSITimingTASureOverride, DSITimingTASureValue, DSITimingTAGoOverride, DSITimingTAGoValue, DSITimingTAGetOverride, DSITimingTAGetValue`. No non-`DSI` slot contains `Timing` (harness-asserted: Timing-anywhere = 26 = DSI-Timing).

### 2.2 Slots starting `EDP` — 12 entries (table ≤25)

|slot0|offset|string|
|---|---:|---|
|130|260756|EDPRefreshRate|
|131|260802|EDPVoltageSwingLevel|
|132|260848|EDPPreemphasisLevel|
|133|260894|EDPNumberOfLanes|
|134|260940|EDPLinkRate|
|135|260986|EDPMaxLinkRate|
|136|261032|EDPTraining|
|137|261078|EDPDPCDRead|
|138|261124|EDPEDIDRead|
|139|261170|EDPHPDActiveLow|
|140|261216|EDPPowerUpWaitInMs|
|141|261262|EDPMaxAuxRetry |

Slot141 string has a trailing space (cell `EDPMaxAuxRetry ` before the closing pipe, §1 `␣`); it is the only strict/inclusive difference for EDP (12 inclusive vs 11 strict).

## 3. Overlap: hdr3 `DSITiming*` tags ∩ DSI slots — 26/26

Table method (stated): **slot-string exact-match vs XML tag name** — case-sensitive full-string equality between a §2.1 DSI slot string and an hdr3 XML tag name; prefix/substring/case-fold matches do not count.

XML side: HDR3TIMING1 §1 lists the hdr3 block `[230033,234218)` `DSITiming*` content as 26 pairs (13 `*Value` tag names verbatim there + their 13 `*Override` counterparts). Live re-parse of the same binary block here (open tags `<DSITiming…`, name runs to the following space/`units=` attribute) gives **26 unique tag names**, in hdr3 XML order: `DSITimingCLKZeroOverride, DSITimingCLKPrepareOverride, DSITimingCLKTrailOverride, DSITimingHSExitOverride, DSITimingHSZeroOverride, DSITimingHSPrepareOverride, DSITimingHSTrailOverride, DSITimingHSRequestOverride, DSITimingTASureOverride, DSITimingTAGoOverride, DSITimingTAGetOverride, DSITimingCLKZeroValue, DSITimingCLKPrepareValue, DSITimingCLKTrailValue, DSITimingHSExitValue, DSITimingHSZeroValue, DSITimingHSPrepareValue, DSITimingHSTrailValue, DSITimingHSRequestValue, DSITimingTASureValue, DSITimingTAGoValue, DSITimingTAGetValue, DSITimingCLKPreOverride, DSITimingCLKPostOverride, DSITimingCLKPreValue, DSITimingCLKPostValue` (harness-asserted exact order + `HDR3TIMING_DSITIMING_PAIRS=26` token in HDR3TIMING1-AUDIT.md).

Intersection (exact-match, shown in slot order; hdr3 offset = `<` of the open tag in the live block):

|slot0|matched name|hdr3 open @|
|---:|---|---:|
|53|DSITimingHSZeroOverride|232696|
|54|DSITimingHSZeroValue|233465|
|55|DSITimingHSExitOverride|232627|
|56|DSITimingHSExitValue|233399|
|57|DSITimingHSPrepareOverride|232765|
|58|DSITimingHSPrepareValue|233531|
|59|DSITimingHSTrailOverride|232840|
|60|DSITimingHSTrailValue|233603|
|61|DSITimingHSRequestOverride|232911|
|62|DSITimingHSRequestValue|233671|
|63|DSITimingCLKZeroOverride|232406|
|64|DSITimingCLKZeroValue|233187|
|65|DSITimingCLKTrailOverride|232554|
|66|DSITimingCLKTrailValue|233329|
|67|DSITimingCLKPrepareOverride|232477|
|68|DSITimingCLKPrepareValue|233255|
|69|DSITimingCLKPreOverride|233937|
|70|DSITimingCLKPreValue|234077|
|71|DSITimingCLKPostOverride|234006|
|72|DSITimingCLKPostValue|234143|
|73|DSITimingTASureOverride|232986|
|74|DSITimingTASureValue|233744|
|75|DSITimingTAGoOverride|233055|
|76|DSITimingTAGoValue|233811|
|77|DSITimingTAGetOverride|233120|
|78|DSITimingTAGetValue|233873|

Result: **matched 26, hdr3-not-in-slots 0, DSI-Timing-slots-not-in-hdr3 0** — the §2.1 † subset (slots 53–78) and the hdr3 `DSITiming*` 26-name set are identical under exact-match. XML order differs from slot order (hdr3 groups overrides before values; slots interleave Override/Value pairs) — sets match, sequences do not (stated, not a mismatch).

## 4. Gaps

(a) Slot tail bytes after each name's NUL not decoded — prefix classes are on the pre-NUL slot string only; no tag-id/order semantics claimed beyond name, slot index, stride (TAGTABLE1 §4a stands). (b) Spec-cap gap: task expected the DSI table at ≤40 rows; actual DSI slots = 89, so §2.1 packs 3 entries/row (30 data rows) instead of truncating — a reader expecting one slot per row should read the packed cells as 89 entries. (c) EDP strict/inclusive differ by slot141 @261262 only (§1–§2.2); quoting EDP=11 means strict `<261262`, EDP=12 means inclusive. (d) §3 overlap is exact-match name equality only; XML values (`True`/`0x…`) and near-match/case-variant names are out of scope and none occur (0 unmatched both sides).

**VERDICT: TAGDSI-CLASSES-NAMED** (tables) — sha MATCH (§1), slots 141 strict / 142 inclusive MATCH TAGTABLE1 (§1, full list §1), DSI 89 (runs 22–48, 51–112) / EDP 12 incl, 11 strict (130–141) / other 41 (§2–§2.2), DSI-Timing subset 26 flagged † slots 53–78 (§2.1), hdr3 `DSITiming*` ∩ DSI-slots = 26/26 exact-match (§3); gaps (a)–(d).

## 5. Harness

`scripts/test-tagdsi1.py` (stdlib only, ≤30s): live re-decode asserts §1–§3 actuals — size/sha MATCH, strict 141 / inclusive 142, §1 slot-list block == live decode ×142 (incl. `␣`→trailing-space slot141), anchors 0/7/22/24/140/141, all slots non-empty/unique/printable/NUL-terminated/max-len 27, DSI ×89 (strict×89, runs 22–48+51–112) parsed from the §2.1 packed table with † flags == Timing-containing slots ×26 (53–78), EDP rows == live ×12 (strict ×11), other ×41, hdr3 block live open-tag names ×26 exact order/set, §3 table == slot-order intersection ×26 with hdr3 offsets, unmatched 0 both sides, audit machine tokens/verdict. `--seed` flips `TAGDSI-CLASSES-NAMED`→`TAGDSI-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-tagdsi1/` self-cleaned + verified absent every run. Logs: `logs/phase-tagdsi1-harness.log`, `logs/phase-tagdsi1-seed.log`, `logs/phase-tagdsi1-harness-postclean.log`, `logs/phase-tagdsi1-cleanup.log`.
