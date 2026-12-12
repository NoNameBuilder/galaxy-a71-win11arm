# REGSET1 audit — all-row register-byte list body#3 DisplayDxe.efi

Lane REGSET1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-regset1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `ROWFF1-AUDIT.md` (23-row table + spot values verbatim), `ROWPARSE1-AUDIT.md` (segment bounds corrected inner `[234235,234517)`).

**VERDICT: REGSET-SEQUENCE-NAMED** — body#3 (`AMB667UM06`) inner `[234235,234517)` 282B re-parsed live: 23 rows MATCH ROWFF1 count/first-bytes (`29`×19/`FF`×2/`05`×1/`FE`×1, 94 hex bytes). Full register sequence §2, frequency §3, `F0` page-select class §4 (rows 3,5,8,12,14,17,18,20; payloads alternating `5A 5A`/`A5 A5`).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`REGSET_BODY3_OPEN=234218 REGSET_BODY3_CLOSE=234517 REGSET_BODY3_INNER=282 REGSET_BODY3_ROWS=23`
`REGSET_FIRST_29=19 REGSET_FIRST_FF=2 REGSET_FIRST_05=1 REGSET_FIRST_FE=1`
`REGSET_SEQ_FIRST=05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29`
`REGSET_SEQ_REGS=11,0A,F0,35,F0,2A,2B,F0,FC,E5,ED,F0,FC,F0,53,51,F0,F0,B9,F0,6E,00,29`
`REGSET_SEQ_LEN=3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3`
`REGSET_SEQ_PAYLEN=1,0,2,1,2,4,4,2,2,1,2,2,2,2,1,2,2,2,9,2,0,2,1`
`REGSET_DISTINCT_ALL=15 REGSET_DISTINCT_29=11 REGSET_REG_F0=8 REGSET_REG_FC=2`
`REGSET_FREQ_ALL=00x1,0Ax1,11x1,29x1,2Ax1,2Bx1,35x1,51x1,53x1,6Ex1,B9x1,E5x1,EDx1,F0x8,FCx2`
`REGSET_F0_ROWS=3,5,8,12,14,17,18,20 REGSET_F0_PAYLOADS=5A5A,A5A5,5A5A,A5A5,5A5A,A5A5,5A5A,A5A5`
`REGSET_SPOT_FIRST3_ROWS=3,4,5 REGSET_SPOT_FIRST3_REGS=F0,35,F0 REGSET_SPOT_FIRST3_PAYLOAD=2,1,2`
`REGSET_SPOT_LONG3_ROWS=3,5,6 REGSET_SPOT_LONG3_REGS=F0,F0,2A REGSET_SPOT_LONG3_PAYLOAD=2,2,4`
`17+282+18+499+4185=5001`

## 1. Live binary + segment (MATCH, no mismatch headline)

Tree binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` **MATCH** (323584B sha `d4c6d9b0…c1dde6` spot; no mismatch headline).

Opens `213822,228737,234218,239219,244143,249037`; closes `213856,228784,234517,239461,244379,249189`; `<?xml` `211892,224460,230033,235034,239958,244854` (re-verified, ROWFF1 §1).

Segment bounds (ROWPARSE1 §1 correction, applied): open tag 17 `[234218,234235)`, **inner rows+LF 282 `[234235,234517)`**, close tag 18 `[234517,234535)`, post-close 499 `[234535,235034)` (`<DSITermSequence>`…, not rows), next-header 4185 `[235034,239219)`; `17+282+18+499+4185=5001`. Row method: inner=`[234235,234517)`; rows=non-empty lines split `\n`; tokens=whitespace-split 2-hex strings; offset=`234235+Σ(len(line)+1)`.

Live re-parse: 23 rows, first-byte counts `29`×19/`FF`×2/`05`×1/`FE`×1, total hex bytes 94 — **MATCH** ROWFF1 §1 / ROWPARSE1 §2 (no drift headline). Spot cross-checks MATCH ROWFF1 §3: first3 `29` regs `F0,35,F0` payload `2,1,2`; long (≥4 tokens) first3 regs `F0,F0,2A` payload `2,2,4`.

## 2. Full register sequence — all 23 rows

Second byte quoted as register only (no semantic claimed beyond verbatim byte; `F0` page-select class named in §4 by byte value only). Payload-len = tokens − 2 (excluding first byte + second byte/register). Row23 second byte `29` coincides numerically with first-byte `29` class — distinct fields, quoted verbatim.

| row# | offset | first | second (register) | payload-len | total len |
|---|---|---|---|---|---|
| 1 | 234235 | `05` | `11` | 1 | 3 |
| 2 | 234244 | `FF` | `0A` | 0 | 2 |
| 3 | 234250 | `29` | `F0` | 2 | 4 |
| 4 | 234262 | `29` | `35` | 1 | 3 |
| 5 | 234271 | `29` | `F0` | 2 | 4 |
| 6 | 234283 | `29` | `2A` | 4 | 6 |
| 7 | 234301 | `29` | `2B` | 4 | 6 |
| 8 | 234319 | `29` | `F0` | 2 | 4 |
| 9 | 234331 | `29` | `FC` | 2 | 4 |
| 10 | 234343 | `29` | `E5` | 1 | 3 |
| 11 | 234352 | `29` | `ED` | 2 | 4 |
| 12 | 234364 | `29` | `F0` | 2 | 4 |
| 13 | 234376 | `29` | `FC` | 2 | 4 |
| 14 | 234388 | `29` | `F0` | 2 | 4 |
| 15 | 234400 | `29` | `53` | 1 | 3 |
| 16 | 234409 | `29` | `51` | 2 | 4 |
| 17 | 234421 | `29` | `F0` | 2 | 4 |
| 18 | 234433 | `29` | `F0` | 2 | 4 |
| 19 | 234445 | `29` | `B9` | 9 | 11 |
| 20 | 234478 | `29` | `F0` | 2 | 4 |
| 21 | 234490 | `FF` | `6E` | 0 | 2 |
| 22 | 234496 | `FE` | `00` | 2 | 4 |
| 23 | 234508 | `29` | `29` | 1 | 3 |

Sequences (machine tokens above): first `05,FF,29×19…FF,FE,29` in row order; registers `11,0A,F0,35,F0,2A,2B,F0,FC,E5,ED,F0,FC,F0,53,51,F0,F0,B9,F0,6E,00,29`; payload-lens `1,0,2,1,2,4,4,2,2,1,2,2,2,2,1,2,2,2,9,2,0,2,1`.

## 3. Register-frequency table (second byte)

All 23 rows: **15 distinct** registers. `F0`×8, `FC`×2, remaining 13 registers ×1 (`00,0A,11,29,2A,2B,35,51,53,6E,B9,E5,ED`); 8+2+13×1=23.

`29`-first rows only (19): **11 distinct** — `F0`×8 (rows 3,5,8,12,14,17,18,20), `FC`×2 (rows 9,13), singles ×1 (`29` row23, `2A` row6, `2B` row7, `35` row4, `51` row16, `53` row15, `B9` row19, `E5` row10, `ED` row11); 8+2+9×1=19. Non-`29` rows contribute singles `11` (row1), `0A` (row2), `6E` (row21), `00` (row22) to the all-23 table.

| register | count (all 23) | rows |
|---|---|---|
| `F0` | 8 | 3,5,8,12,14,17,18,20 |
| `FC` | 2 | 9,13 |
| `00` | 1 | 22 |
| `0A` | 1 | 2 |
| `11` | 1 | 1 |
| `29` | 1 | 23 |
| `2A` | 1 | 6 |
| `2B` | 1 | 7 |
| `35` | 1 | 4 |
| `51` | 1 | 16 |
| `53` | 1 | 15 |
| `6E` | 1 | 21 |
| `B9` | 1 | 19 |
| `E5` | 1 | 10 |
| `ED` | 1 | 11 |

## 4. F0 rows — page-select class (second byte `F0`)

All 8 `F0`-register rows are first-byte `29`. Payload = tokens after `F0` (tokens[2:]): every `F0` row payload-len 2, sequence strictly alternating `5A 5A`, `A5 A5`, … starting `5A 5A` at row3.

| row# | offset | full row | payload after `F0` |
|---|---|---|---|
| 3 | 234250 | `29 F0 5A 5A` | `5A 5A` |
| 5 | 234271 | `29 F0 A5 A5` | `A5 A5` |
| 8 | 234319 | `29 F0 5A 5A` | `5A 5A` |
| 12 | 234364 | `29 F0 A5 A5` | `A5 A5` |
| 14 | 234388 | `29 F0 5A 5A` | `5A 5A` |
| 17 | 234421 | `29 F0 A5 A5` | `A5 A5` |
| 18 | 234433 | `29 F0 5A 5A` | `5A 5A` |
| 20 | 234478 | `29 F0 A5 A5` | `A5 A5` |

F0 payload sequence in order: `5A5A,A5A5,5A5A,A5A5,5A5A,A5A5,5A5A,A5A5` (token `REGSET_F0_PAYLOADS` above; each pair payload-len 2). No other register repeats >2×; `FC` payloads for contrast rows 9,13 = `5A 5A`, `A5 A5` (not F0-class, listed only to bound the `F0` claim).

## 5. Harness

`scripts/test-regset1.py` (stdlib only, `nice -n 10`, ≤30s): live re-extract asserts size/sha MATCH, opens/closes/xmls, inner-282 bounds + accounting `17+282+18+499+4185=5001` (post-close499 ≠ rows), all 23 rows full-hex MATCH, first-byte counts, full sequence (first/reg/len/payload-len actuals §2), register-frequency all-23 + `29`-only (§3), `F0` rows+payloads in order (§4), ROWFF1 spots (first3/long3), audit machine tokens. `--seed` flips `REGSET-SEQUENCE-NAMED`→`REGSET-SEEDFLIP` in tmp copy under scratch → FAIL rc1 (expected). Scratch `tmp/phase-regset1/` self-cleaned + verified absent every run. Logs: `logs/phase-regset1-harness.log`, `logs/phase-regset1-seed.log`, `logs/phase-regset1-harness-postclean.log`, `logs/phase-regset1-cleanup.log`.

**VERDICT: REGSET-SEQUENCE-NAMED** — full table §2, frequency §3, F0 sequence §4. Gaps/residual: first-byte replay semantics (`29`/`FF`/`05`/`FE`) and second-byte register semantics (incl. `F0` page-select meaning beyond byte value + payload pattern) not decoded (quoted verbatim/candidate only; parse scope).
