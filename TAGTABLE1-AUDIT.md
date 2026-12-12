# TAGTABLE1 audit — parser tag-name table extraction in stock DisplayDxe.efi

Lane TAGTABLE1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings decode only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-tagtable1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `REFSTAND1-AUDIT.md` (46B-stride chain [254776,261262], 142 runs, first `InterfaceType` @254776, last run `EDPMaxAuxRetry ` @261262; bare `DSIRefreshRate` @255788; tag-only `DSIBitClockFrequency` @255880, `HorizontalActive` @255098).

**VERDICT: TAGTABLE-SLOTS-NAMED** (full list §2) — binary sha **MATCH** (§1), strict `<261262` decode = **141 slots** vs REFSTAND1 142-run claim (**drift −1 headline**, §1: slot141 sits exactly at the end bound @261262, so inclusive chain = 142), named slots `HorizontalActive` slot7 / `DSIRefreshRate` slot22 / `DSIBitClockFrequency` slot24 (0-based, §1), boundary breaks at both ends (§3). Gaps (§4): slot tail bytes after NUL not decoded, formal struct extent not proved.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`TAGTABLE_SHA=MATCH TAGTABLE_STRIDE=46 TAGTABLE_FIRST=254776 TAGTABLE_END_EXCL=261262`
`TAGTABLE_SLOTS_LT_END=141 TAGTABLE_SLOTS_INCLUSIVE=142 TAGTABLE_CLAIM=142 TAGTABLE_DRIFT_STRICT=-1`
`TAGTABLE_HORIZONTAL_SLOT0=7 TAGTABLE_HORIZONTAL_AT=255098 TAGTABLE_REFRESH_SLOT0=22 TAGTABLE_REFRESH_AT=255788 TAGTABLE_BITCLOCK_SLOT0=24 TAGTABLE_BITCLOCK_AT=255880`
`TAGTABLE_FIRST_STR=InterfaceType TAGTABLE_LAST_LT_STR=EDPPowerUpWaitInMs TAGTABLE_LAST_INCL_AT=261262`

## 1. Live binary + slot decode method + counts (drift headline)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Method (stated): slots start at 254776, stride 46B. Per slot, string = slot bytes `d[off:off+46]` trimmed at the first NUL (`split(b'\x00',1)[0]`), decoded ASCII; every main-chain slot's pre-NUL bytes are printable 0x20–0x7e (harness-asserted), and the byte immediately after each string is NUL within the slot. Strings >40 chars would be capped in §2 — **none occur** (max main-chain length 27, harness-asserted), so no cap was applied.

Counts (actuals):
- **Strict task rule `slot_start < 261262`: 141 slots**, indices 0–140, offsets 254776…261216.
- **Inclusive chain through the REFSTAND1 last run @261262: 142 slots**, indices 0–141.
- REFSTAND1 claim: 142 runs. **Drift headline: strict count 141 vs claim 142 = −1**, entirely the end-boundary slot141 `EDPMaxAuxRetry ` (trailing space, 15 chars incl. space) whose start is exactly the quoted end 261262 and is therefore excluded by `<` but included in REFSTAND1's run chain. No interior slot is missing or drifted: (261262−254776)/46 = 141 exactly, so @261262 is slot141 zero-based.

Named slots (0-based primary; 1-based = +1):
- `HorizontalActive` — **slot7 (1-based #8)** @255098 (254776+7·46). REFSTAND1 tag-only ×1 @255098 confirmed as slot start.
- `DSIRefreshRate` — **slot22 (1-based #23)** @255788 (254776+22·46). Bare standalone @255788 confirmed as slot start.
- `DSIBitClockFrequency` — **slot24 (1-based #25)** @255880 (254776+24·46). REFSTAND1 tag-only ×1 @255880 confirmed as slot start.

All 142 inclusive slots: non-empty, unique strings, printable pre-NUL (harness-asserted).

## 2. Full slot table — slot0/offset/string (141 strict + slot141 at end bound)

Slot141 row is the inclusive-chain last slot at exactly 261262 (excluded by strict `<`, §1); all other rows are the strict 141. String verbatim; slot141 trailing space is inside the cell before the closing pipe.

|slot0|offset|string|
|---|---:|---|
|0|254776|InterfaceType|
|1|254822|PanelOrientation|
|2|254868|InterfaceColorFormat|
|3|254914|HorizontalFrontPorch|
|4|254960|HorizontalBackPorch|
|5|255006|HorizontalSyncPulse|
|6|255052|HorizontalSyncSkew|
|7|255098|HorizontalActive|
|8|255144|VerticalActive|
|9|255190|VerticalFrontPorch|
|10|255236|VerticalBackPorch|
|11|255282|VerticalSyncPulse|
|12|255328|HorizontalLeftBorder|
|13|255374|HorizontalRightBorder|
|14|255420|VerticalTopBorder|
|15|255466|VerticalBottomBorder|
|16|255512|BorderColor|
|17|255558|UnderflowColor|
|18|255604|InvertDataPolarity|
|19|255650|InvertVsyncPolairty|
|20|255696|InvertHsyncPolarity|
|21|255742|PanelId|
|22|255788|DSIRefreshRate|
|23|255834|DSIDynamicRefreshRates|
|24|255880|DSIBitClockFrequency|
|25|255926|DSILanes|
|26|255972|DSICPhyMode|
|27|256018|DSIChannelId|
|28|256064|DSIVirtualId|
|29|256110|DSIColorFormat|
|30|256156|DSIPacketTransferHS|
|31|256202|DSIClockHSForceRequest|
|32|256248|DSIHostLaneMapping|
|33|256294|DSILP11AtInit|
|34|256340|DSIPhyDCDCMode|
|35|256386|DSIDisableEoTAfterHSXfer|
|36|256432|DSIControllerMapping|
|37|256478|DSIInterfaceMaster|
|38|256524|DSIFlags|
|39|256570|DSIDSCEnable|
|40|256616|DSIDSCMajor|
|41|256662|DSIDSCMinor|
|42|256708|DSIDSCScr|
|43|256754|DSIDSCProfileID|
|44|256800|DSIDSCSliceHeight|
|45|256846|DSIDSCSliceWidth|
|46|256892|DSIAutoRefreshFrameNumDiv|
|47|256938|DSIEnableAutoRefresh|
|48|256984|DSIInitMasterTime|
|49|257030|DisplayResetGpio|
|50|257076|DisplayResetInfo|
|51|257122|DSIEscapeClockDivisor|
|52|257168|DSIEscapeClockFrequency|
|53|257214|DSITimingHSZeroOverride|
|54|257260|DSITimingHSZeroValue|
|55|257306|DSITimingHSExitOverride|
|56|257352|DSITimingHSExitValue|
|57|257398|DSITimingHSPrepareOverride|
|58|257444|DSITimingHSPrepareValue|
|59|257490|DSITimingHSTrailOverride|
|60|257536|DSITimingHSTrailValue|
|61|257582|DSITimingHSRequestOverride|
|62|257628|DSITimingHSRequestValue|
|63|257674|DSITimingCLKZeroOverride|
|64|257720|DSITimingCLKZeroValue|
|65|257766|DSITimingCLKTrailOverride|
|66|257812|DSITimingCLKTrailValue|
|67|257858|DSITimingCLKPrepareOverride|
|68|257904|DSITimingCLKPrepareValue|
|69|257950|DSITimingCLKPreOverride|
|70|257996|DSITimingCLKPreValue|
|71|258042|DSITimingCLKPostOverride|
|72|258088|DSITimingCLKPostValue|
|73|258134|DSITimingTASureOverride|
|74|258180|DSITimingTASureValue|
|75|258226|DSITimingTAGoOverride|
|76|258272|DSITimingTAGoValue|
|77|258318|DSITimingTAGetOverride|
|78|258364|DSITimingTAGetValue|
|79|258410|DSITrafficMode|
|80|258456|DSIHsaHseAfterVsVe|
|81|258502|DSILowPowerModeInHFP|
|82|258548|DSILowPowerModeInHBP|
|83|258594|DSILowPowerModeInHSA|
|84|258640|DSILowPowerModeInBLLPEOF|
|85|258686|DSILowPowerModeInBLLP|
|86|258732|DSIForceCmdInVideoHS|
|87|258778|DSICmdModeIdleTime|
|88|258824|DSICMDSwapInterface|
|89|258870|DSICMDUsingTrigger|
|90|258916|DSISlaveControllerSkewLines|
|91|258962|DSICmdModePixelAlignment|
|92|259008|DSITECheckEnable|
|93|259054|DSITEUsingDedicatedTEPin|
|94|259100|DSITEvSyncStartPos|
|95|259146|DSITEvSyncContinueLines|
|96|259192|DSITEvSyncStartLineDivisor|
|97|259238|DSITEvSyncPosSafetyMargin|
|98|259284|DSITEvSyncBelowSafetyMargin|
|99|259330|DSITEPercentVariance|
|100|259376|DSITEvSyncRdPtrIrqLine|
|101|259422|DSITEvSyncSelect|
|102|259468|DSITEvSyncInitVal|
|103|259514|DSIDataStrengthLP|
|104|259560|DSIDataStrengthHS|
|105|259606|DSIClockStrengthHS|
|106|259652|DSIInitSequence|
|107|259698|DSITermSequence|
|108|259744|DSII2CSlaveAddressList|
|109|259790|DSII2CI2CNumOfSlaves|
|110|259836|DSII2CFrequency|
|111|259882|DSII2CGSBIPort|
|112|259928|DSII2COffsetLength|
|113|259974|I2CInitSequence|
|114|260020|I2CTermSequence|
|115|260066|DynamicEDIDEnabled|
|116|260112|DynamicEDIDI2CSlaveAddress|
|117|260158|DynamicEDIDI2CFrequency|
|118|260204|DynamicEDIDI2CGSBIPort|
|119|260250|DynamicEDIDPTM|
|120|260296|DynamicEDIDStartAddress|
|121|260342|BacklightType|
|122|260388|BacklightPmicControlType|
|123|260434|BacklightDefault|
|124|260480|BacklightBitWidth|
|125|260526|DisplayPrimaryFlags|
|126|260572|TLMMGPIODefaultLow|
|127|260618|TLMMGPIODefaultHigh|
|128|260664|PMICGPIODefaultLow|
|129|260710|PMICGPIODefaultHigh|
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

Last rows reading: slot140 @261216 `EDPPowerUpWaitInMs` (strict-last), slot141 @261262 `EDPMaxAuxRetry ` (inclusive-last, trailing space).

## 3. Boundary — 2 slots before 254776, slots at/after 261262

Stride-46 slot starts outside the strict table (same NUL-trim decode; empty = first slot byte 0x00):

|class|offset|string|
|---|---:|---|
|before-2|254684|``|
|before-1|254730|``|
|at-end/incl-last|261262|`EDPMaxAuxRetry `|
|after-1|261308|``|
|after-2|261354|`sp_cc_mdss_esc0_clk`|

Table-start basis: first slot string verbatim `InterfaceType` @254776 (slot0); the 2 preceding stride slots @254684/@254730 decode empty (byte0 = 0x00, binary tail bytes after that in slot) — preceding slot class = **non-tag binary slots**, so the tag-name chain starts at 254776 by slot content, not by a proved struct header (REFSTAND1 §4 gap (b) stands).
Table-end basis: slot @261262 is still a bare tag-name-like slot (`EDPMaxAuxRetry `, NUL-padded) — the chain's content continues to the end bound; the next stride slot @261308 is empty/binary, and @261354 decodes as `sp_cc_mdss_esc0_clk`, the mid-string suffix of the code string `disp_cc_mdss_esc0_clk` whose run starts 2B earlier @261352 (REFSTAND1 §4) — following slot class = **empty then misaligned code-string suffix**, so the inclusive tail ends at slot141 by content break.

## 4. Gaps

(a) Slot tail bytes after each name's NUL (binary fields/padding to the 46B boundary) not decoded — strings-only caps; no tag-id/order semantics claimed beyond name, slot index, and stride. (b) Formal table bounds are by slot-content chain only (254776…261262 inclusive starts; no proved struct extent/header/footer). (c) The strict-`<` vs inclusive count difference (−1) is a boundary-definition artifact stated in §1, not a missing interior slot; readers quoting "142 slots" mean the inclusive chain, readers quoting the `<261262` decode mean 141.

**VERDICT: TAGTABLE-SLOTS-NAMED** (full list §2) — sha MATCH (§1), strict 141 / inclusive 142 with drift −1 headline explained by slot141 @261262 (§1), named slot0 indices 7/22/24 (§1–§2), first `InterfaceType` / strict-last `EDPPowerUpWaitInMs` / inclusive-last `EDPMaxAuxRetry ` (§2), boundary breaks both ends (§3); gaps (a)–(c).

## 5. Harness

`scripts/test-tagtable1.py` (stdlib only, ≤30s): live re-decode asserts §1–§3 actuals — size/sha MATCH, strict count 141 + inclusive 142 + drift −1, named slot0 indices 7/22/24 (offsets 255098/255788/255880), all slots non-empty/unique/printable-pre-NUL/max-len ≤27, §2 table rows parsed from this audit == live inclusive decode ×142, boundary strings @254684/254730/261262/261308/261354 exact, audit tokens/verdict present. `--seed` flips `TAGTABLE-SLOTS-NAMED`→`TAGTABLE-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-tagtable1/` self-cleaned + verified absent every run. Logs: `logs/phase-tagtable1-harness.log`, `logs/phase-tagtable1-seed.log`, `logs/phase-tagtable1-harness-postclean.log`, `logs/phase-tagtable1-cleanup.log`.
