# BODY4REG1 audit — body#4 (AMS667UK01) init-row register sequence vs body#3 (AMB667UM06/A71) in stock DisplayDxe.efi

Lane BODY4REG1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-body4reg1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `REGSET1-AUDIT.md` (body#3 full 23-row sequence table verbatim, compare source), `ROWPARSE1-AUDIT.md` (row-segment method + body#4 first-5 `05,FF,29,29,29`), `DSIXML1-AUDIT.md` (body#4 `AMS667UK01` open `239219`, slice `4924B`, inner `225B`, 18 hex rows claimed).

**VERDICT: BODY4REG-COMPARE-NAMED** — binary sha **MATCH** (§1). Body#4 inner `[239236,239461)` **18 rows actual = DSIXML1 18 claim MATCH** (no drift headline), 75 hex bytes; body#3 23 rows, 94 hex bytes. Identical-prefix (§4, tuple `first/reg/payload-len`): **rows 1–8 identical** (full rows also byte-identical). First divergence: **row 9** — body#3 `29/FC/2` vs body#4 `29/B9/8`. Total positional same-rows (rows 1..18, §4 definition): **8** (the prefix only; no positional match after row 9).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`BODY4REG_BODY4_OPEN=239219 BODY4REG_BODY4_CLOSE=239461 BODY4REG_BODY4_INNER=225 BODY4REG_BODY4_SLICE=4924 BODY4REG_BODY4_ROWS=18 BODY4REG_BODY4_HEXBYTES=75`
`BODY4REG_BODY3_OPEN=234218 BODY4REG_BODY3_CLOSE=234517 BODY4REG_BODY3_INNER=282 BODY4REG_BODY3_ROWS=23 BODY4REG_BODY3_HEXBYTES=94`
`BODY4REG_B4_FIRST_29=14 BODY4REG_B4_FIRST_FF=2 BODY4REG_B4_FIRST_05=1 BODY4REG_B4_FIRST_FE=1`
`BODY4REG_B4_SEQ_FIRST=05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29`
`BODY4REG_B4_SEQ_REGS=11,0A,F0,35,F0,2A,2B,F0,B9,F0,F0,53,B5,51,F0,6E,00,29`
`BODY4REG_B4_SEQ_LEN=3,2,4,3,4,6,6,4,10,4,4,3,5,4,4,2,4,3`
`BODY4REG_B4_SEQ_PAYLEN=1,0,2,1,2,4,4,2,8,2,2,1,3,2,2,0,2,1`
`BODY4REG_B3_SEQ_FIRST=05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29`
`BODY4REG_B3_SEQ_REGS=11,0A,F0,35,F0,2A,2B,F0,FC,E5,ED,F0,FC,F0,53,51,F0,F0,B9,F0,6E,00,29`
`BODY4REG_B3_SEQ_LEN=3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3`
`BODY4REG_B3_SEQ_PAYLEN=1,0,2,1,2,4,4,2,2,1,2,2,2,2,1,2,2,2,9,2,0,2,1`
`BODY4REG_B4_DISTINCT=13 BODY4REG_B4_REG_F0=6 BODY4REG_B4_FREQ_ALL=00x1,0Ax1,11x1,29x1,2Ax1,2Bx1,35x1,51x1,53x1,6Ex1,B5x1,B9x1,F0x6`
`BODY4REG_B4_F0_ROWS=3,5,8,10,11,15 BODY4REG_B4_F0_PAYLOADS=5A5A,A5A5,5A5A,A5A5,5A5A,A5A5`
`BODY4REG_PREFIX_IDENTICAL=8 BODY4REG_FIRST_DIVERGENCE_ROW=9 BODY4REG_TOTAL_SAME_ROWS=8`
`BODY4REG_DIVERGENCE_B3=29,FC,2 BODY4REG_DIVERGENCE_B4=29,B9,8`
`BODY4REG_TAIL_B4_ROWS=16,17,18 BODY4REG_TAIL_B3_ROWS=21,22,23`
`17+225+18+479+4185=4924 17+282+18+499+4185=5001`

## 1. Live binary + segment bounds (SHA MATCH, no drift headline)

Tree binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` **MATCH** (323584B sha `d4c6d9b0…c1dde6` spot; no mismatch headline).

Opens `213822,228737,234218,239219,244143,249037`; closes `213856,228784,234517,239461,244379,249189`; `<?xml` `211892,224460,230033,235034,239958,244854` (re-verified live).

Row method (ROWPARSE1 §1): inner=`[open+17, close)`; rows=non-empty lines split `\n`; tokens=whitespace-split 2-hex strings; row offset=`(open+17)+Σ(len(line)+1)`. Payload-len = tokens − 2 (excluding first byte + second byte/register).

| body | open | inner | close | slice accounting `[open,next_open)` |
|---|---|---|---|---|
| body#3 `AMB667UM06` | 234218 | `[234235,234517)` 282B, 23 rows | 234517 | open-tag 17 + inner 282 + close-tag 18 `[234517,234535)` + post-close 499 `[234535,235034)` + next-header 4185 `[235034,239219)` = **5001** |
| body#4 `AMS667UK01` | 239219 | `[239236,239461)` 225B, **18 rows** | 239461 | open-tag 17 + inner 225 + close-tag 18 `[239461,239479)` + post-close 479 `[239479,239958)` + next-header 4185 `[239958,244143)` = **4924** |

Body#4 row count **18 MATCH** DSIXML1 §2 claim (inner 225B / 18 rows, slice 4924B); no drift headline. Body#4 first-5 (`05,FF,29,29,29`; full tuples `05/11/1, FF/0A/0, 29/F0/2, 29/35/1, 29/F0/2`) MATCH ROWPARSE1 §3.

## 2. Body#4 full register sequence — all 18 rows

Second byte quoted as register only (no semantic claimed beyond verbatim byte; `F0` class in §3 by byte value + payload pattern only). Row18 second byte `29` coincides numerically with first-byte `29` class — distinct fields, quoted verbatim.

| row# | offset | first | second (register) | payload-len | total len |
|---|---|---|---|---|---|
| 1 | 239236 | `05` | `11` | 1 | 3 |
| 2 | 239245 | `FF` | `0A` | 0 | 2 |
| 3 | 239251 | `29` | `F0` | 2 | 4 |
| 4 | 239263 | `29` | `35` | 1 | 3 |
| 5 | 239272 | `29` | `F0` | 2 | 4 |
| 6 | 239284 | `29` | `2A` | 4 | 6 |
| 7 | 239302 | `29` | `2B` | 4 | 6 |
| 8 | 239320 | `29` | `F0` | 2 | 4 |
| 9 | 239332 | `29` | `B9` | 8 | 10 |
| 10 | 239362 | `29` | `F0` | 2 | 4 |
| 11 | 239374 | `29` | `F0` | 2 | 4 |
| 12 | 239386 | `29` | `53` | 1 | 3 |
| 13 | 239395 | `29` | `B5` | 3 | 5 |
| 14 | 239410 | `29` | `51` | 2 | 4 |
| 15 | 239422 | `29` | `F0` | 2 | 4 |
| 16 | 239434 | `FF` | `6E` | 0 | 2 |
| 17 | 239440 | `FE` | `00` | 2 | 4 |
| 18 | 239452 | `29` | `29` | 1 | 3 |

Sequences (machine tokens above): first `05,FF,29×13…,FF,FE,29` (29×14 total incl. row18); registers `11,0A,F0,35,F0,2A,2B,F0,B9,F0,F0,53,B5,51,F0,6E,00,29`; payload-lens `1,0,2,1,2,4,4,2,8,2,2,1,3,2,2,0,2,1`; total hex bytes 75. First-byte counts: `29`×14, `FF`×2 (rows 2,16), `05`×1, `FE`×1.

Register frequency (all 18): **13 distinct** — `F0`×6 (rows 3,5,8,10,11,15), remaining 12 registers ×1 (`00` row17, `0A` row2, `11` row1, `29` row18, `2A` row6, `2B` row7, `35` row4, `51` row14, `53` row12, `6E` row16, `B5` row13, `B9` row9); 6+12×1=18. (`29`-first rows only, 14: 9 distinct, `F0`×6 + 8 singles.)

## 3. Body#4 F0 rows — payloads

All 6 `F0`-register rows are first-byte `29`, payload-len 2, strictly alternating `5A 5A` / `A5 A5` starting `5A 5A` at row3 (same alternation start as body#3, REGSET1 §4 — but 6 rows, not 8):

| row# | offset | full row | payload after `F0` |
|---|---|---|---|
| 3 | 239251 | `29 F0 5A 5A` | `5A 5A` |
| 5 | 239272 | `29 F0 A5 A5` | `A5 A5` |
| 8 | 239320 | `29 F0 5A 5A` | `5A 5A` |
| 10 | 239362 | `29 F0 A5 A5` | `A5 A5` |
| 11 | 239374 | `29 F0 5A 5A` | `5A 5A` |
| 15 | 239422 | `29 F0 A5 A5` | `A5 A5` |

F0 payload sequence: `5A5A,A5A5,5A5A,A5A5,5A5A,A5A5` (token above). Body#3 has `F0`×8 with same alternating payloads; body#4 drops the `FC` pair (`FC`×2 in body#3 rows 9,13) and the `E5`/`ED` singles entirely.

## 4. Compare vs body#3 (REGSET1 table verbatim)

Compare tuple per row: `(first, reg, payload-len)` (task definition). Body#3 sequence source: REGSET1 §2 — first `05,FF,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,FF,FE,29`, regs `11,0A,F0,35,F0,2A,2B,F0,FC,E5,ED,F0,FC,F0,53,51,F0,F0,B9,F0,6E,00,29`, payload-lens `1,0,2,1,2,4,4,2,2,1,2,2,2,2,1,2,2,2,9,2,0,2,1` (tokens above, harness re-parses both live).

- **Identical-prefix length: 8 rows.** Rows 1–8 tuples identical: `05/11/1, FF/0A/0, 29/F0/2, 29/35/1, 29/F0/2, 29/2A/4, 29/2B/4, 29/F0/2`. Stronger than the tuple definition: the 8 full row lines are also byte-identical between bodies (offsets differ by exactly +5001, the open gap; harness asserts full-line equality on the prefix).
- **First divergence: row 9.** Body#3 row9 = `29 FC 5A 5A` (first `29`, reg `FC`, payload-len 2); body#4 row9 = `29 B9 00 00 14 18 00 00 00 10` (first `29`, reg `B9`, payload-len 8). First byte same; register and payload-len both differ.
- **Total same-rows count: 8** — positional count over rows 1..18 (body#4 length) of rows whose tuple equals body#3's same-index row. Rows 10–18 all differ positionally: regs `E5,ED,F0,FC,F0,53,51,F0,F0`(b3 rows 10–18) vs `F0,F0,53,B5,51,F0,6E,00,29`(b4 rows 10–18), no tuple match in any of rows 10–18. Body#3 rows 19–23 have no body#4 positional counterpart (body#4 ends at 18).
- Tail note (shifted, not positional, not counted above): body#4 rows 16–18 (`FF/6E/0, FE/00/2, 29/29/1`) equal body#3 rows 21–23 tuple-for-tuple (full lines too) — the closing triplet is shared, shifted by −5 rows in body#4. The intervening body#4-only content is row9 `B9` (8-byte payload; cf. body#3 row19 `B9` with 9-byte payload — same register, different position/length), row13 `B5`×1 (register absent from body#3's 15), and `F0` at rows 10,11,15.

**VERDICT: BODY4REG-COMPARE-NAMED** — body#4 table §2, F0 §3, prefix/divergence/total §4. Gaps/residual: first-byte replay semantics (`29`/`FF`/`05`/`FE`) and register semantics (incl. `F0` page-select meaning beyond byte value + alternating payload, `B9`/`B5` payload meaning) not decoded (quoted verbatim/candidate only; parse scope).

## 5. Harness

`scripts/test-body4reg1.py` (stdlib only, `nice -n 10`, ≤30s): live re-extract asserts size/sha MATCH, opens/closes/xmls, both bodies' bounds + slice accounting (`17+225+18+479+4185=4924`, body#4 rows=18 vs DSIXML1 claim; `17+282+18+499+4185=5001`), all 18 body#4 + 23 body#3 rows full-hex live, both full sequences (first/reg/len/payload-len actuals §2/§4), body#4 first-byte counts + register frequency, body#4 `F0` rows+payloads (§3), prefix=8 + prefix full-line equality, divergence row9 values, total positional same-rows=8, tail shifted match (b4 16–18 = b3 21–23), audit machine tokens. `--seed` flips `BODY4REG-COMPARE-NAMED`→`BODY4REG-SEEDFLIP` in tmp copy under scratch → FAIL rc1 (expected). Scratch `tmp/phase-body4reg1/` self-cleaned + verified absent every run. Logs: `logs/phase-body4reg1-harness.log`, `logs/phase-body4reg1-seed.log`, `logs/phase-body4reg1-harness-postclean.log`, `logs/phase-body4reg1-cleanup.log`.
