# BINGAP1 audit — printable runs census in hdr1→table gap [214000,224288) in stock DisplayDxe.efi

Lane BINGAP1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-bingap1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `PRETABLE1-AUDIT.md` (window method runs `[\x20-\x7e]{4,}`, last run `=(knN`@220435 len5 gap 3848B to table, 256B window 0 printable, hdr1 open 213822 distance 10466B, BINARY class), `HDR12TIMING1-AUDIT.md` (hdr1 block `[211892,213822)` whose end = body#1 `<DSIInitSequence>` open @213822 with 1 inner row segment), `WORDTAB480_1-AUDIT.md` (table start `0x36c20`=224288, first row `(800,6)`).

**VERDICT: BINGAP-RUNS-NAMED** — live sha/size MATCH (§1); 66 runs ≥6B in gap `[214000,224288)`, first 30 row-listed §1, remainder 36 counted not listed; **DRIFT headline (threshold-class): `=(knN`@220435 ABSENT at ≥6 — it is len5, present only at ≥4** (§1); byte profile printable 3199 / zero 5484 / binary 1605 over 10288B (§2); zero-runs ≥16B ×20 (§2); run classes xml 0 / panel 3 / dsi 26 / code-string 26 / other 11 (§3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 GAP_START=214000 GAP_START_HEX=0x343f0 GAP_END=224288 GAP_END_HEX=0x36c20 GAP_LEN=10288 HDR1_END=213822 GAP_AFTER_HDR1=178 RUNS_GE6=66 RUNS_GE6_LISTED=30 RUNS_GE6_REMAINDER=36 RUNS_GE4=67 KN5_OFF=220435 KN5_LEN=5 KN5_GE6=ABSENT KN5_GE4=PRESENT PRINTABLE=3199 ZERO=5484 BINARY=1605 DISTINCT=190 ZERO16_COUNT=20 ZERO16_LISTED=10 ZERO16_REMAINDER=10 ZERO16_BYTES=1145 ZERO16_MAXLEN=299 ZERO16_FIRST10=214897:23,216553:23,216577:23,216614:46,216674:110,217568:16,218209:19,218673:19,219604:20,219957:19 CLASS_XML=0 CLASS_PANEL=3 CLASS_DSI=26 CLASS_CODESTRING=26 CLASS_OTHER=11 TOK_DSI_SUBSTR=27 TOK_PANEL_SUBSTR=2 TOK_PANELUP_SUBSTR=1 TOK_FAILED_SUBSTR=31 TOK_PCT_SUBSTR=22 VERDICT=BINGAP-RUNS-NAMED`

## Method (stated)

- Run: maximal match of `[\x20-\x7e]{6,}` inside the gap slice; offsets absolute file offsets.
- Byte classes (3-way partition of every gap byte): printable = `0x20..0x7e`; zero = `0x00`; binary = rest (`0x01..0x1f`, `0x7f..0xff`). Counts sum to gap length.
- Zero-run: maximal `\x00{16,}` inside the gap slice.
- Run class (single class per run, first match wins in this order, quoted substrings): **xml** = contains both `<` and `>`; **panel** = contains `Panel` or `PANEL`; **dsi** = contains `DSI`; **code-string** = contains any of `%d`, `%x`, `%04x`, `failed`, `Failed`; **other** = none of the above. Substring-total token counts (§3) are counted over all 66 runs before precedence and are stated separately from class counts.

## 1. Live binary + runs ≥6B (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

Gap arithmetic: `[214000,224288)` = `[0x343f0,0x36c20)`, length **10288**. Gap start is `214000−213822 = 178` bytes past hdr1 end `213822` (`0x3433e`): the excluded 178B head `[213822,214000)` holds the body#1 `<DSIInitSequence>` open @213822 and its close tag (hdr1 inner row segment, HDR12TIMING1/DSIXML1 scope) — xml-class 0 in §3 is therefore a statement about this gap slice only, not about `[213822,214000)`. Gap end `224288` is the WORDTAB480_1 table start `0x36c20` (first word 800, harness-pinned).

Runs ≥6B: **66** (`RUNS_GE6`). First **30** row-listed below (offset order); **remainder 36** counted, not row-listed (their offsets/strings are reproduced by re-running the stated method; several §3 class members and the tail runs sit in the remainder).

| offset | len | verbatim |
|---|---|---|
| 214001 | 62 | `DisplayDxe: PmicGpioProtocol fialed to set gpio LOW ! err = %d` |
| 214065 | 64 | `DisplayDxe: PmicGpioProtocol fialed to set gpio HIGH ! err = %d ` |
| 214131 | 40 | `DisplayDxe: Locate WLED Protocol failed!` |
| 214173 | 37 | `Wled Protocol EnableModulatorA failed` |
| 214212 | 36 | `Wled Protocol SetLedDutyCycle failed` |
| 214250 | 39 | `Wled Protocol ModulatorSrcSelect failed` |
| 214291 | 31 | `Wled Protocol EnableWled failed` |
| 214324 | 38 | `Wled Protocol EnableCurrentSink failed` |
| 214364 | 51 | `Wled Protocol SetLedDutyCycle for ModulatorA failed` |
| 214417 | 51 | `Wled Protocol SetLedDutyCycle for ModulatorB failed` |
| 214470 | 40 | `Backlight dcs bit width is not available` |
| 214512 | 44 | `Backlight brightness DCS command send failed` |
| 214558 | 77 | `DisplayDxe: Failed to initialize handle for External (HDMI) display NPA node.` |
| 214637 | 51 | `DP: failed to configure USB_DP_OE_N GPIO as output ` |
| 214690 | 37 | `DP: failed to drive USB_DP_OE_N GPIO ` |
| 214729 | 55 | `DP: failed to configure USB_EURO_SEL_DC GPIO as output ` |
| 214786 | 41 | `DP: failed to drive USB_EURO_SEL_DC GPIO ` |
| 214829 | 42 | `DisplayDxe: NULL Handle for HDMI NPA node.` |
| 214928 | 50 | `DisplayDxe: Failed to send max return size packet!` |
| 214980 | 50 | `DisplayDxe: DSIDriver_Write: pPanelConfig is NULL!` |
| 215032 | 77 | `DisplayDxe: DSIDriver_Write: DSI_Display_ClientWrite failed! DSI Status: 0x%x` |
| 215111 | 34 | `DixplayDxe: MDP_OSAL_CALLOC failed` |
| 215147 | 36 | `DixplayDxe: Invalid DSI Device ID %d` |
| 215185 | 54 | `DixplayDxe: DSIDriver_Init(MDP_CLOCKTYPE_DSI%d) failed` |
| 215241 | 47 | `DixplayDxe: I2CDriver_Init() failed eStatus=%d ` |
| 215290 | 50 | `DixplayDxe: DSI_Display_Close() failed on device%d` |
| 215342 | 55 | `DixplayDxe: DSIDriver_Close(MDP_CLOCKTYPE_DSI%d) failed` |
| 215399 | 49 | `DixplayDxe: DSI_Device_Close() failed on device%d` |
| 215450 | 78 | `DixplayDxe: DSIDriver_SetMode() Incorrect Lane remap parameter, defalting to 0` |
| 215530 | 38 | `DisplayDxe: Set DSI Scratch Register 1` |

Remainder token: `RUNS_GE6_REMAINDER=36` (66−30).

**DRIFT headline — `=(knN` threshold-class:** PRETABLE1's last ≥4B run before the table, `=(knN` @220435 (len **5**, flanked by `0x80` before and `0x00` at end), is **ABSENT from the ≥6B list** — no ≥6 run starts at 220435, because its maximal printable stretch is exactly 5B. This is a threshold-class statement, not a byte drift: at ≥4 the run is present verbatim in-gap, and it is the **sole** ≥4B-but-not-≥6B run in the gap (≥4B count 67 vs ≥6B count 66). Per PRETABLE1 it is also the last ≥4B run before the table overall, so no ≥6B run exists in the gap tail after it.

## 2. Byte-class profile + zero-runs (actuals)

| class (method §Method) | bytes |
|---|---|
| printable `0x20..0x7e` | **3199** |
| zero `0x00` | **5484** |
| binary (rest) | **1605** |
| total (= gap len, 190 distinct byte values) | **10288** |

Zero is the majority class; binary is the minority. No other class split is claimed.

Zero-runs ≥16B: **20** runs, 1145 bytes total, longest 299B. First **10** (offset:length; cap ≤10) listed; remainder **10** counted, not listed:

`214897:23, 216553:23, 216577:23, 216614:46, 216674:110, 217568:16, 218209:19, 218673:19, 219604:20, 219957:19` — remainder token `ZERO16_REMAINDER=10`.

## 3. Run classes (actuals, method §Method)

Class counts over all 66 runs ≥6B (precedence xml > panel > dsi > code-string > other):

| class | count | basis (quoted substrings) |
|---|---|---|
| xml | **0** | `<` and `>` both present: ×0 runs (the only `<` run and the only `>` run in the remainder are separate incidental runs, neither carries both) |
| panel | **3** | `Panel` ×2 runs + `PANEL` ×1 run, substring totals before dsi precedence |
| dsi | **26** | `DSI` substring ×27 runs total; 1 of those runs is panel-class by precedence, leaving 26 dsi-class |
| code-string | **26** | any of `%d`/`%x`/`%04x`/`failed`/`Failed`; substring totals: `%` ×22 runs, `failed` ×31 runs (totals before dsi/panel precedence) |
| other | **11** | none of the above (incl. the `mdss_` clock-name token ×3 runs and incidental binary-slice runs in the remainder) |
| total | **66** | |

Token totals are run counts whose text contains the substring (before precedence); class counts are after precedence — the two bases differ exactly by the precedence overlaps stated (panel-over-dsi ×1). The row-listed head (§1) is dominated by code-string log lines (`failed`/`Failed`, `%d` formats); the remainder adds the remaining dsi driver strings, the third panel run, clock names, and short incidental runs near the gap tail.

## 4. Gaps / residuals

- Gap slice is task-fixed `[214000,224288)`: it excludes the 178B head after hdr1 end (xml open/close tags there, §1) and starts mid driver-string region; nothing is claimed about `[213822,214000)` beyond that head note, nor about the table extent at/after `0x36c20` beyond the `800` pin.
- Row cap: only the first 30 of 66 runs ≥6B are row-listed (remainder 36, §1) and only the first 10 of 20 zero-runs ≥16B are offset-listed (remainder 10, §2) — full offsets/strings are re-derivable by the §Method definitions, which the harness re-executes live.
- `=(knN` absence at ≥6 is definition-bound (len5 < 6, §1): byte content MATCHES PRETABLE1; classified here as threshold-class drift headline, not binary drift. At ≥4 it remains the last run before the table.
- Run classes are substring/precedence-bound (§Method): xml requires both `<` and `>` in one run; panel precedence over dsi moves exactly 1 run; code-string membership depends on the quoted `%`/`failed` substring set. Different substring sets would recount panel/dsi/code-string/other — xml 0 and the total 66 would not change under any set that keeps `<`+`>` for xml.
- Byte profile is gap-slice only: zero-majority here does not extend the PRETABLE1 256B-window BINARY class (different slice, different question); no section identity is claimed for the gap interior beyond run/class/byte census.

## 5. Harness

`scripts/test-bingap1.py` (stdlib only, ≤30s, `nice -n 10`): live re-scan asserts binary size/sha MATCH, gap arithmetic (`0x343f0`/`0x36c20`, len 10288, 178 past hdr1 end, table word `800@0x36c20`), exact first-30 runs ≥6B (offsets+verbatim) + total 66 + remainder 36, `=(knN`@220435 len5 present at ≥4 / absent at ≥6 + flanks + sole ≥4-not-≥6 extra (67 vs 66), byte profile 3199/5484/1605 + distinct 190, zero-runs ≥16B count 20 + first-10 exact + bytes 1145 + maxlen 299 + remainder 10, run-class counts 0/3/26/26/11 + substring totals (`DSI` 27, `Panel` 2, `PANEL` 1, `failed` 31, `%` 22), audit table row count =30 with offsets = first-30, audit machine tokens, derived verdict. `--seed` copies the audit into `tmp/phase-bingap1/`, flips `RUNS_GE6=66`→`65` there → token/live check FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-bingap1-harness.log`, `logs/phase-bingap1-seed.log`, `logs/phase-bingap1-harness-postclean.log`.
