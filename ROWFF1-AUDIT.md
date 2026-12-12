# ROWFF1 audit — FF/FE/05 init rows full bytes in DisplayDxe.efi body#3

Lane ROWFF1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-rowff1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `ROWPARSE1-AUDIT.md` (23-row table row#/offset/first/second/len verbatim — FF/FE/05 row numbers from there), `BODY3ROWS1-AUDIT.md` (§3 segment bounds correction: rows in 282B inner segment, not 499B post-close segment).

**VERDICT: ROWFF-ROWS-NAMED** — body#3 (`AMB667UM06`) inner `[234235,234517)` 282B re-parsed live: 23 rows MATCH ROWPARSE1 count/first-bytes (`29`×19/`FF`×2/`05`×1/`FE`×1, 94 hex bytes). FF×2 = rows 2,21; FE×1 = row 22; 05×1 = row 1 — full hex + neighbours §2. 29-row spot §3.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`ROWFF_BODY3_OPEN=234218 ROWFF_BODY3_CLOSE=234517 ROWFF_BODY3_INNER=282 ROWFF_BODY3_ROWS=23`
`ROWFF_FIRST_29=19 ROWFF_FIRST_FF=2 ROWFF_FIRST_05=1 ROWFF_FIRST_FE=1`
`ROWFF_R1=05 11 00 ROWFF_R2=FF 0A ROWFF_R21=FF 6E ROWFF_R22=FE 00 00 00`
`ROWFF_29_FIRST3_ROWS=3,4,5 ROWFF_29_FIRST3_REGS=F0,35,F0 ROWFF_29_FIRST3_PAYLOAD=2,1,2`
`ROWFF_29_LONG3_ROWS=3,5,6 ROWFF_29_LONG3_REGS=F0,F0,2A ROWFF_29_LONG3_PAYLOAD=2,2,4`
`17+282+18+499+4185=5001`

## 1. Live binary + segment (MATCH, no mismatch headline)

Tree binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` **MATCH** (323584B sha `d4c6d9b0…c1dde6` spot; no mismatch headline).

Opens `213822,228737,234218,239219,244143,249037`; closes `213856,228784,234517,239461,244379,249189`; `<?xml` `211892,224460,230033,235034,239958,244854` (re-verified, ROWPARSE1 §1).

Segment bounds (BODY3ROWS1 §3 correction, applied): open tag 17 `[234218,234235)`, **inner rows+LF 282 `[234235,234517)`**, close tag 18 `[234517,234535)`, post-close 499 `[234535,235034)` (`<DSITermSequence>`…, not rows), next-header 4185 `[235034,239219)`; `17+282+18+499+4185=5001`. Row method (ROWPARSE1 §1): inner=`[234235,234517)`; rows=non-empty lines split `\n`; tokens=whitespace-split 2-hex strings; offset=`234235+Σ(len(line)+1)`.

Live re-parse: 23 rows, first-byte counts `29`×19/`FF`×2/`05`×1/`FE`×1, total hex bytes 94 — **MATCH** ROWPARSE1 §2 / BODY3ROWS1 §2 (no drift headline).

## 2. FF/FE/05 rows — full hex (all tokens) + neighbours

| pos N of 23 | offset | first | full row hex (all tokens) | len tokens | previous row (first,len) | next row (first,len) |
|---|---|---|---|---|---|---|
| 1 | 234235 | `05` | `05 11 00` | 3 | none (first row) | row2 `FF`,2 @234244 |
| 2 | 234244 | `FF` | `FF 0A` | 2 | row1 `05`,3 @234235 | row3 `29`,4 @234250 |
| 21 | 234490 | `FF` | `FF 6E` | 2 | row20 `29`,4 @234478 | row22 `FE`,4 @234496 |
| 22 | 234496 | `FE` | `FE 00 00 00` | 4 | row21 `FF`,2 @234490 | row23 `29`,3 @234508 |

Row numbers verbatim from ROWPARSE1 §2 (row1 `05/11/3`, row2 `FF/0A/2`, row21 `FF/6E/2`, row22 `FE/00/4`); full tokens beyond first/second quoted live above (row1 tail `00`, row22 tail `00 00`; FF rows are exactly 2 tokens). No semantic assigned to `05`/`FF`/`FE` beyond verbatim byte (ROWPARSE1/BODY3ROWS1 residual stands).

## 3. 29-rows payload pattern spot (live re-parse, ROWPARSE1 method)

Byte2 quoted as register candidate only (no semantic claimed). Payload len = tokens − 2 (excluding first byte + byte2/register).

First 3 `29` rows overall:

| pos | offset | byte2 (register) | total len | payload len (len−2) | full row |
|---|---|---|---|---|---|
| 3 | 234250 | `F0` | 4 | 2 | `29 F0 5A 5A` |
| 4 | 234262 | `35` | 3 | 1 | `29 35 00` |
| 5 | 234271 | `F0` | 4 | 2 | `29 F0 A5 A5` |

Registers: `F0,35,F0`; payload lens: `2,1,2`.

First 3 long `29` rows (len ≥4 tokens, stated definition to disambiguate "long-write"):

| pos | offset | byte2 (register) | total len | payload len (len−2) | full row |
|---|---|---|---|---|---|
| 3 | 234250 | `F0` | 4 | 2 | `29 F0 5A 5A` |
| 5 | 234271 | `F0` | 4 | 2 | `29 F0 A5 A5` |
| 6 | 234283 | `2A` | 6 | 4 | `29 2A 00 00 04 37` |

Registers: `F0,F0,2A`; payload lens: `2,2,4`. (Row4 `29 35 00` len3 excluded by the ≥4 long definition; both readings named, harness asserts both.)

## 4. Harness

`scripts/test-rowff1.py` (stdlib only, `nice -n 10`, ≤30s): live re-extract asserts size/sha MATCH, opens/closes/xmls, inner-282 bounds + accounting `17+282+18+499+4185=5001` (post-close499 ≠ rows), all 23 rows full-hex MATCH, first-byte counts, FF/FE/05 rows §2 full-hex+neighbours actuals, 29-row spots §3 (both readings), audit machine tokens. `--seed` flips `ROWFF-ROWS-NAMED`→`ROWFF-SEEDFLIP` in tmp copy under scratch → FAIL rc1 (expected). Scratch `tmp/phase-rowff1/` self-cleaned + verified absent every run. Logs: `logs/phase-rowff1-harness.log`, `logs/phase-rowff1-seed.log`, `logs/phase-rowff1-harness-postclean.log`, `logs/phase-rowff1-cleanup.log`.

**VERDICT: ROWFF-ROWS-NAMED** — full-hex table §2, 29-spot §3. Gaps/residual: first-byte replay semantics (`29`/`FF`/`05`/`FE`) and byte2 register semantics not decoded (quoted verbatim/candidate only; parse scope).
