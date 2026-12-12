# BINGAPREST1 audit — gap remainder runs enumeration in stock DisplayDxe.efi

Lane BINGAPREST1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-bingaprest1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `BINGAP1-AUDIT.md` (listed 30 runs offsets/strings verbatim, ≥6 method, class rules), `PRETABLE1-AUDIT.md` (gap bounds method: table `0x36c20`=224288, last ≥4 run `=(knN`@220435 len5).

**VERDICT: BINGAPREST-REMAINDER-NAMED** — live sha/size MATCH (§1); gap re-scan total 66 ≥6B with no drift (§1); remainder 36 by set-diff vs BINGAP1 listed-30 named in full (§2); panel-class ×3 with ±64B windows quoted total 12 (§3); class totals recomputed, no drift vs BINGAP1 (§3). **Threshold-class statement (not byte drift): `=(knN`@220435 absent at ≥6, present at ≥4 (§1).**

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 GAP_START=214000 GAP_END=224288 GAP_LEN=10288 RUNS_GE6=66 RUNS_GE6_LISTED30=30 RUNS_GE6_REMAINDER=36 RUNS_GE4=67 KN5_OFF=220435 KN5_LEN=5 KN5_GE6=ABSENT KN5_GE4=PRESENT CLASS_XML=0 CLASS_PANEL=3 CLASS_DSI=26 CLASS_CODESTRING=26 CLASS_OTHER=11 REM_XML=0 REM_PANEL=2 REM_DSI=18 REM_CODESTRING=7 REM_OTHER=9 PANEL_OFFSETS=214980,215761,216161 PANEL_WIN_TOTAL=12 PANEL_WIN_214980=214928,214980,215032 PANEL_WIN_215761=215663,215716,215761,215833,215891 PANEL_WIN_216161=216096,216161,216216,216231 VERDICT=BINGAPREST-REMAINDER-NAMED`

## Method (stated)

- Run: maximal match of `[\x20-\x7e]{6,}` inside gap slice `[214000,224288)`; offsets absolute file offsets (BINGAP1 method, unchanged).
- Set-diff: remainder = live ≥6 runs whose offset is NOT in the BINGAP1 listed-30 offset set parsed from `BINGAP1-AUDIT.md` table (30 offsets, §1). No string matching in the diff.
- Run class (BINGAP1 rules restated, single class per run, first match wins in this order, quoted substrings): **xml** = contains both `<` and `>`; **panel** = contains `Panel` or `PANEL`; **dsi** = contains `DSI`; **code-string** = contains any of `%d`, `%x`, `%04x`, `failed`, `Failed`; **other** = none of the above.
- Panel window: for each panel-class run, the global ≥6 runs overlapping `[panel_start−64, panel_end+64)` where `panel_end = panel_start + len(panel run)`; windows quoted in §3 (total rows ≤15).

## 1. Live binary + total re-scan (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

Gap `[214000,224288)` length 10288 (PRETABLE1/BINGAP1 bounds). Re-scan live: **66** runs ≥6B — count actual **66 vs BINGAP1 66, no drift**. Listed-30 set parsed from BINGAP1-AUDIT.md = first 30 live offsets in order (214001…215530); set-diff remainder = 66−30 = **36** (§2).

**Threshold-class token statement:** `KN5_GE4=PRESENT KN5_GE6=ABSENT` — `=(knN`@220435 len5 (flanked `0x80` before, `0x00` at end) is present at ≥4 (≥4 total 67) and absent at ≥6 (no ≥6 run starts at 220435; sole ≥4-not-≥6 extra). Byte content matches PRETABLE1; this is a length-threshold statement, not binary drift.

## 2. Remainder table — 36 runs (actuals, set-diff method §Method)

| offset | len | class | verbatim |
|---|---|---|---|
| 215570 | 50 | code-string | `DisplayDxe: Clock lane failed to enter HS pre-init` |
| 215622 | 39 | code-string | `DisplayDxe: Failed to send I2C command ` |
| 215663 | 51 | code-string | `DisplayDxe: Clock lane failed to enter HS post-init` |
| 215716 | 43 | code-string | `DixplayDxe: UncachedAllocateZeroPool failed` |
| 215761 | 70 | panel | `DixplayDxe: MDPPlatformConfigure(MDPPLATFORM_CONFIG_RESETPANEL) failed` |
| 215833 | 56 | dsi | `DSIDriver_CalibratePLL no valid pllcodes buffer provided` |
| 215891 | 66 | dsi | `DSIDriver_CalibratePLL dynamic refresh frequency number is invalid` |
| 215959 | 35 | dsi | `DixplayDxe: DSIDriver_Init() failed` |
| 215996 | 38 | dsi | `DixplayDxe: DSIDriver_SetMode() failed` |
| 216036 | 59 | dsi | `DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_LP11) Failed` |
| 216096 | 64 | dsi | `DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_RESETCORE) Failed` |
| 216161 | 53 | panel | `DixplayDxe: SendPanelXMLSequence() failed on device%d` |
| 216216 | 13 | other | `Offset   Data` |
| 216231 | 68 | other | `-------+------------------------------------------------------------` |
| 216301 | 9 | code-string | `0x%04x   ` |
| 216311 | 10 | other | `--ERROR-- ` |
| 216322 | 55 | code-string | `DisplayDxe: Packet transmission failed CMD:%d Length:%d` |
| 216540 | 13 | other | `mdss_esc0_clk` |
| 216600 | 14 | other | `mdss_pclk0_clk` |
| 216660 | 14 | other | `mdss_byte0_clk` |
| 217152 | 51 | dsi | `DSI_Display_ClientWrite %d, Do not use DSI. return!` |
| 217205 | 48 | dsi | `DSIDriver: Packet Timeout, Resending DSI Packet.` |
| 217255 | 42 | dsi | `DSIDriver: DSI%d Phy configuration failed.` |
| 217299 | 42 | dsi | `DSIDriver: DSI%d Pll configuration failed.` |
| 217384 | 75 | dsi | `DSIDriver: DSI Write command is too long for FIFO (Use DMA backed packets).` |
| 217460 | 25 | code-string | `uDynamicBitClkFreq[%d]=%d` |
| 217487 | 28 | dsi | `DSI Phy timing setup failed.` |
| 217517 | 50 | dsi | `DSIDriver: DSI%d PLL cannot be locked (Freq:%dHz)!` |
| 217808 | 51 | dsi | `DSIDriver: DSI%d clock source cannot be configured.` |
| 217861 | 43 | dsi | `DSIDriver: DSI%d clocks cannot be disabled.` |
| 217916 | 10 | other | `#%&)*,1248` |
| 219268 | 51 | dsi | `HAL_DSI_PhyFxnsInit, Wrong version, maj=%d minor=%d` |
| 219534 | 6 | other | `<E(knN` |
| 219752 | 54 | dsi | `Wait for Refgen timed out on DSI %d after %d microsecs` |
| 219808 | 20 | dsi | `DSI_Pll_Lock: Failed` |
| 220090 | 10 | other | `L>(knNUUPB` |

Remainder count actual: **36**. Remainder class breakdown (recomputed §3): xml 0 / panel 2 / dsi 18 / code-string 7 / other 9.

## 3. Panel-class subset + class totals recompute (actuals)

Panel-class runs (3, verbatim):

| offset | len | verbatim |
|---|---|---|
| 214980 | 50 | `DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!` |
| 215761 | 70 | `DixplayDxe: MDPPlatformConfigure(MDPPLATFORM_CONFIG_RESETPANEL) failed` |
| 216161 | 53 | `DixplayDxe: SendPanelXMLSequence() failed on device%d` |

Panel runs: 214980 is in BINGAP1 listed-30; 215761 and 216161 are in the §2 remainder.

±64B window runs (global ≥6 runs overlapping `[panel_start−64, panel_end+64)` per panel; quoted total **12** ≤15):

| panel_anchor | offset | len | verbatim | tag |
|---|---|---|---|---|
| 214980 | 214928 | 50 | `DisplayDxe: Failed to send max return size packet!` | neighbour |
| 214980 | 214980 | 50 | `DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!` | panel |
| 214980 | 215032 | 77 | `DisplayDxe: DSIDriver_Write: DSI_Display_ClientWrite failed! DSI Status: 0x%x` | neighbour |
| 215761 | 215663 | 51 | `DisplayDxe: Clock lane failed to enter HS post-init` | neighbour |
| 215761 | 215716 | 43 | `DixplayDxe: UncachedAllocateZeroPool failed` | neighbour |
| 215761 | 215761 | 70 | `DixplayDxe: MDPPlatformConfigure(MDPPLATFORM_CONFIG_RESETPANEL) failed` | panel |
| 215761 | 215833 | 56 | `DSIDriver_CalibratePLL no valid pllcodes buffer provided` | neighbour |
| 215761 | 215891 | 66 | `DSIDriver_CalibratePLL dynamic refresh frequency number is invalid` | neighbour |
| 216161 | 216096 | 64 | `DSI_Display_SetProperty(DSI_DISPLAY_PROPERTYID_RESETCORE) Failed` | neighbour |
| 216161 | 216161 | 53 | `DixplayDxe: SendPanelXMLSequence() failed on device%d` | panel |
| 216161 | 216216 | 13 | `Offset   Data` | neighbour |
| 216161 | 216231 | 68 | `-------+------------------------------------------------------------` | neighbour |

Class totals recomputed live over all 66 runs ≥6B vs BINGAP1 (xml 0 / panel 3 / dsi 26 / code-string 26 / other 11): **no drift** — xml 0, panel 3, dsi 26, code-string 26, other 11. Remainder-only breakdown: xml 0 / panel 2 / dsi 18 / code-string 7 / other 9 (sums to 36; listed-30 breakdown by subtraction: xml 0 / panel 1 / dsi 8 / code-string 19 / other 2).

## 4. Gaps / residuals

- Remainder is definition-bound to the ≥6 method and the BINGAP1 listed-30 offset set: a different listed set or threshold would recount the remainder; the live total 66 in this slice would not change.
- Panel windows are overlap-bound (§Method): a run starting just outside a window but overlapping it is quoted (e.g. anchors 215761/216161 neighbours); start-in-window counting would quote fewer rows. No window quote cap approached beyond the stated ≤15 (actual 12).
- `=(knN` absence at ≥6 is definition-bound (len5 < 6, §1): byte content MATCHES PRETABLE1/BINGAP1; threshold-class statement only.
- Classes are substring/precedence-bound (BINGAP1 rules restated §Method): panel precedence over dsi moves exactly 1 run in the total census (BINGAP1 §3 basis).

## 5. Harness

`scripts/test-bingaprest1.py` (stdlib only, ≤30s, `nice -n 10`): live re-scan asserts binary size/sha MATCH, gap total 66 with no drift, BINGAP1 listed-30 set parsed live = live first-30 offsets, remainder exact 36 (offset+verbatim+class, set-diff), `=(knN`@220435 len5 present ≥4 / absent ≥6, class totals 0/3/26/26/11 recomputed + remainder breakdown 0/2/18/7/9, panel×3 exact + ±64B window quoted total 12 (per-anchor offset lists exact), audit remainder/panel/window tables row-for-row vs live, audit machine tokens, derived verdict. `--seed` copies the audit into `tmp/phase-bingaprest1/`, flips the total-runs token 66→65 there → token/live check FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-bingaprest1-harness.log`, `logs/phase-bingaprest1-seed.log`, `logs/phase-bingaprest1-harness-postclean.log`.
