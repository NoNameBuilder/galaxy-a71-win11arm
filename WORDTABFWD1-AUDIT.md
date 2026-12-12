# WORDTABFWD1 audit — 480-table all pair rows enumeration in stock DisplayDxe.efi

Lane WORDTABFWD1 (slug wordtabfwd1, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib byte-scan only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-wordtabfwd1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `WORDTAB480_1-AUDIT.md` (pair method + break rule verbatim: extent start `0x36c20:800`, break `0x36c18:0`, prev `0x36c1c:6`, confirm `0x36c14:18`, 480-row fwd idx9, 9 pre-480 rows, back8 pairs), `WORD480_1-AUDIT.md` (`<?xml` run @`0x36ccc`, +100B after `480@0x36c68`).

**VERDICT: WORDTABFWD-ROWS-NAMED** — live sha/size MATCH (§1); forward dump `[0x36c20,0x36ccc)` = 172B / 43 words (§1); 21 complete 8B pair rows `[0x36c20,0x36cc8)` + 1 leftover word `10@0x36cc8` before XML (§2, full table); 480-row re-verifies idx9 `(480,3)` MATCH WORDTAB480_1, no drift (§2); last complete pair `(10,1)@0x36cc0`, last plausible/small-shaped pair `(1712,1)@0x36cb0` before the `10,0,10,1,10` tail (§2–§3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 V480=1 S480_OFF=0x36c68 FWD_START=0x36c20 FWD_END=0x36ccc FWD_BYTES=172 FWD_WORDS=43 WORDS=800,6,896,6,1280,6,1376,12,288,3,992,3,1040,3,1472,3,1520,12,480,3,1088,3,1136,3,1568,3,1616,8,672,3,1184,3,1232,3,1664,3,1712,1,10,0,10,1,10 NPAIRS=21 ROWS=800,6|896,6|1280,6|1376,12|288,3|992,3|1040,3|1472,3|1520,12|480,3|1088,3|1136,3|1568,3|1616,8|672,3|1184,3|1232,3|1664,3|1712,1|10,0|10,1 LEFTOVER_OFF=0x36cc8 LEFTOVER_VAL=10 R480_IDX=9 R480_PAIR=480,3 LAST_PAIR_OFF=0x36cc0 LAST_PAIR=10,1 LASTCLEAN_OFF=0x36cb0 LASTCLEAN_PAIR=1712,1 COL1_SORTED=10,288,480,672,800,896,992,1040,1088,1136,1184,1232,1280,1376,1472,1520,1568,1616,1664,1712 COL2_SORTED=0,1,3,6,8,12 COL1_ORDER=800,896,1280,1376,288,992,1040,1472,1520,480,1088,1136,1568,1616,672,1184,1232,1664,1712,10 COL2_ORDER=6,12,3,8,1,0 VERDICT=WORDTABFWD-ROWS-NAMED`

## Method (stated)

- Binary read-only; sha256 + size spot-check against the pin (§1).
- Dump (§1): uint32-LE words at 4B stride in `[0x36c20, 0x36ccc)`, extent-start (WORDTAB480_1) to XML run start (WORD480_1), 172B / 43 words.
- Rows (§2): row = 2 consecutive words (pair method per WORDTAB480_1 / WORD480_1), 8B stride forward from `0x36c20`. 43 words = 21 complete pairs `[0x36c20,0x36cc8)` + 1 leftover word `@0x36cc8`. Leftover is named, never paired with XML bytes.
- Classes (§3, per WORD480_1): first/second column = word1/word2 of each pair. Distinct lists reported over the 21 complete pairs.
- Break cross-check (§1): re-read `0x36c14:18`, `0x36c18:0`, `0x36c1c:6`, `0x36c20:800` per WORDTAB480_1 verbatim — confirms extent start unchanged.

## 1. Binary pin + forward dump (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline). Lone `480×1 @0x36c68` re-pinned by harness. Break context re-verified: `0x36c14:18`, `0x36c18:0`, `0x36c1c:6`, `0x36c20:800` — MATCH WORDTAB480_1 (break rule verbatim, no drift). XML head at `0x36ccc`: `<?xml version="1.0" encoding="ut…` — MATCH WORD480_1 (offset +100B after `0x36c68`).

Dump `[0x36c20,0x36ccc)`, offset:value (43 words):

```
0x36c20:800   0x36c24:6     0x36c28:896   0x36c2c:6
0x36c30:1280  0x36c34:6     0x36c38:1376  0x36c3c:12
0x36c40:288   0x36c44:3     0x36c48:992   0x36c4c:3
0x36c50:1040  0x36c54:3     0x36c58:1472  0x36c5c:3
0x36c60:1520  0x36c64:12    0x36c68:480*  0x36c6c:3
0x36c70:1088  0x36c74:3     0x36c78:1136  0x36c7c:3
0x36c80:1568  0x36c84:3     0x36c88:1616  0x36c8c:8
0x36c90:672   0x36c94:3     0x36c98:1184  0x36c9c:3
0x36ca0:1232  0x36ca4:3     0x36ca8:1664  0x36cac:3
0x36cb0:1712  0x36cb4:1     0x36cb8:10    0x36cbc:0
0x36cc0:10    0x36cc4:1     0x36cc8:10
```

`*` = the 480-row first word.

## 2. All pair rows extent-start→xml (actuals, full table)

21 complete pairs, 8B stride from `0x36c20`. `480` row highlighted in prose below table.

| Row idx (0-based from 0x36c20) | Offset | Pair (a,b) |
|---|---|---|
| 0 | `0x36c20` | (800,6) |
| 1 | `0x36c28` | (896,6) |
| 2 | `0x36c30` | (1280,6) |
| 3 | `0x36c38` | (1376,12) |
| 4 | `0x36c40` | (288,3) |
| 5 | `0x36c48` | (992,3) |
| 6 | `0x36c50` | (1040,3) |
| 7 | `0x36c58` | (1472,3) |
| 8 | `0x36c60` | (1520,12) |
| 9 | `0x36c68` | **(480,3)** |
| 10 | `0x36c70` | (1088,3) |
| 11 | `0x36c78` | (1136,3) |
| 12 | `0x36c80` | (1568,3) |
| 13 | `0x36c88` | (1616,8) |
| 14 | `0x36c90` | (672,3) |
| 15 | `0x36c98` | (1184,3) |
| 16 | `0x36ca0` | (1232,3) |
| 17 | `0x36ca8` | (1664,3) |
| 18 | `0x36cb0` | (1712,1) |
| 19 | `0x36cb8` | (10,0) |
| 20 | `0x36cc0` | (10,1) |
| — leftover word | `0x36cc8` | 10 (single word, unpaired; next bytes at `0x36ccc` are XML) |

- 480-row re-verify: idx **9** (0-based from `0x36c20`), pair **(480,3)@0x36c68** — MATCH WORDTAB480_1 (`R480_FWD_IDX=9`, back8 `1520,12|1472,3|1040,3|992,3|288,3|1376,12|1280,6|896,6` are rows 8→1 here, rows 0–8 are the 9 pre-480 rows). No drift.
- Last-row pair before xml offset (complete-pair sense): row 20 **(10,1)@0x36cc0**, followed by leftover single `10@0x36cc8`, then XML `@0x36ccc`. Last pair in the extent's alternating plausible/small shape: row 18 **(1712,1)@0x36cb0**; rows 19–20 + leftover are the `10,0,10,1,10` tail (WORD480_1 §1).
- Row count actuals: **43 words = 21 complete pairs + 1 leftover word**. No other words exist in `[0x36c20,0x36ccc)`.

## 3. Column classes (actuals)

Over the 21 complete pairs (rows 0–20):

- First column (a), sorted distinct (20 values; `10` repeats at rows 19–20, every other a is unique): `10,288,480,672,800,896,992,1040,1088,1136,1184,1232,1280,1376,1472,1520,1568,1616,1664,1712`.
- First column (a), first-appearance order: `800,896,1280,1376,288,992,1040,1472,1520,480,1088,1136,1568,1616,672,1184,1232,1664,1712,10`.
- Second column (b) — the small-column set verbatim, sorted distinct (6 values): `0,1,3,6,8,12`.
- Second column (b), first-appearance order: `6,12,3,8,1,0`.

Shape note (bytes only): rows 0–18 are (plausible `200..5000`, small `0..64`) in WORD480_1 class terms, including the 480-row; rows 19–20 break first-column plausibility (`10,10`) and row 19 carries the only `0` second-column value. No semantics claimed beyond pair values.

## 4. Gaps / residuals

- Byte-scan shape only: pair = 2 consecutive uint32-LE words per stated method; no claim any code reads these words as a struct table, and no field semantics beyond (a,b) values.
- Tail rows 19–20 + leftover `10@0x36cc8` are mechanically paired words, not shape-clean table rows (§3) — named here so the `[start,xml)` range is fully accounted (43/43 words), not silently dropped or merged into XML bytes.
- Pre-extent bytes (`<0x36c20`) and post-XML bytes (`≥0x36ccc`) are out of scope; backward break/audit remains WORDTAB480_1, XML/blob continuation remains WORD480_1.

## 5. Harness

`scripts/test-wordtabfwd1.py` (stdlib only, ≤30s, `nice -n 10`): live re-scan asserts binary size/sha MATCH, lone 480, break-context words, XML head, the exact 43-word forward dump, all 21 pairs + leftover word, 480 idx9/pair, last pair + last-clean pair, column distinct lists (sorted + order), derived verdict, and audit machine tokens (parsed vs live). `--seed` copies the audit into `tmp/phase-wordtabfwd1/`, flips the last-pair offset token `0x36cc0`→`0x36cc8` there, re-runs the token-vs-live check against the copy → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-wordtabfwd1-harness.log`, `logs/phase-wordtabfwd1-seed.log`, `logs/phase-wordtabfwd1-harness-postclean.log`.
