# PAIRTABLE1 audit — (H,V) pair table extent in stock DisplayDxe.efi around 0x2a6b0

Lane PAIRTABLE1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib byte-scan only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-pairtable1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `MODEVALS1-AUDIT.md` (uint32-LE counts `1080=1,2400=0,4096=66,800=1,600=19`; sole multi-value cluster @0x2a6c0 `4096@0x2a6c0,1080@0x2a6e4`; top words @0x2a6b0 `9312,0,9432,0,4096,2160,3840,2160,2560,1440,1920,1280,1920,1080,1280,720`), `GOPMODE1-AUDIT.md` §2 (text counts `1080`×12/`2400`×16, `4096`-text×0, `QueryMode`×0).

**VERDICT: PAIRTABLE-EXTRACTED** — live sha/size MATCH (§1); table @0x2a6c0 is exactly 6 (H,V) pairs, 12 words, ending at break offset `0x2a6f0` (§§1-2); no `(1080,2400)` and no `(4096,1080)` pair (§2); no label/header string adjacent to the table (§3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 TABLE_START=0x2a6c0 TABLE_END=0x2a6f0 BREAK_OFF=0x2a6f0 BREAK_WORDS=1886611780,1148805484 PAIR_COUNT=6 PAIRS=4096x2160,3840x2160,2560x1440,1920x1280,1920x1080,1280x720 HAS_1080X2400=N HAS_4096X1080=N TOP_WORDS=9312,0,9432,0,4096,2160,3840,2160,2560,1440,1920,1280,1920,1080,1280,720 STR_ADJ_COUNT=3 VERDICT=PAIRTABLE-EXTRACTED`

## Method (stated)

- Binary read-only; sha256 + size spot-check against the pin (§1).
- Dump window: uint32-LE words from `0x2a6b0-64B = 0x2a670`, scan extent to `0x2a6b0+256B = 0x2a7b0` (exclusive). Words listed (§1) from `0x2a670` until the table-break (below).
- Break rule: starting at the table start `0x2a6c0` (words after the first 4 top words `9312,0,9432,0` @0x2a6b0), the table ends at the first offset where **two consecutive** uint32-LE words are both outside the inclusive range `240..5000`. Words before that offset are the table; the two out-of-range words are the break pair (not table words).
- Pair interpretation (§2): table words grouped in order as (H,V) pairs, stride 8B.
- Strings adjacency (§3): printable ASCII runs (≥4 chars, bytes `0x20-0x7e`) inside `[table_start-64, table_start+64)` and `[table_end-64, table_end+64)` (table_end exclusive); union quoted.

## 1. Binary pin + word dump until table-break

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

uint32-LE words `0x2a670` → break pair inclusive (offset:value, 4 per line):

```
0x2a670: 819173698, 1216845142, 1673282473, 1134386560
0x2a680: 2348149503, 1151327183, 1369545624, 2805848013
0x2a690: 1539138108, 1113448410, 1311682185, 1667497519
0x2a6a0: 9004, 0, 9204, 0
0x2a6b0: 9312, 0, 9432, 0
0x2a6c0: 4096, 2160, 3840, 2160
0x2a6d0: 2560, 1440, 1920, 1280
0x2a6e0: 1920, 1080, 1280, 720
0x2a6f0: 1886611780, 1148805484
```

- Words `0x2a670-0x2a69f` are large code-like values (outside `240..5000` individually, but pre-table; the break rule is only applied from `0x2a6c0`).
- `0x2a6a0-0x2a6bf`: `9004,0,9204,0,9312,0,9432,0` — the last 4 (`9312,0,9432,0` @0x2a6b0) are the MODEVALS1 preamble words preceding the table.
- **Actual break offset: `0x2a6f0`** — the first two consecutive words from `0x2a6c0` both outside `240..5000` are `1886611780` @0x2a6f0 and `1148805484` @0x2a6f4. Hence table end (exclusive) = `0x2a6f0`. (Those words decode as ASCII string bytes — §3 — which is why they are huge.)

## 2. Pair interpretation (words after the first 4)

Table words `0x2a6c0-0x2a6ef` = 12 words = **6 actual (H,V) pairs**:

```
(4096,2160) (3840,2160) (2560,1440) (1920,1280) (1920,1080) (1280,720)
i.e. 4096x2160, 3840x2160, 2560x1440, 1920x1280, 1920x1080, 1280x720
```

- `(1080,2400)` pair present: **N** — no `1080` as an H followed by `2400`, and no `2400` uint32 word anywhere (MODEVALS1: `2400`=0; GOPMODE1 `2400`×16 is text in panel XML, not in this table).
- `(4096,1080)` pair present: **N** — `4096` is pair 0's H (`4096x2160`); the sole `1080` int is pair 4's V (`1920x1080`), 36B later. Both values are in the table but never paired together.

## 3. Strings adjacency (±64B of table start/end)

Table start `0x2a6c0` ±64B = `[0x2a680,0x2a700)`; table end `0x2a6f0` ±64B = `[0x2a6b0,0x2a730)`. Printable runs ≥4 in the union `[0x2a680,0x2a730)` (3 runs, quoted ≤10):

```
0x2a69e: "cc,#"
0x2a6f0: "DisplayDxe: Failed to Close event UI_Active"
0x2a71d: "DisplayDxe: Failed "   (clipped at the 0x2a730 window edge)
```

- **Table label/header tokens: ×0.** No run names or labels the table. `cc,#` @0x2a69e is a 4-char artefact inside the pre-table code bytes; the two long runs are unrelated debug strings beginning exactly at/after the break offset `0x2a6f0` (the first starts at the break itself, hence the huge break words in §1). No `1080`/`2400` text occurs in any adjacent run (cf. GOPMODE1 §2 text counts, which live in panel-XML blobs elsewhere).

## 4. Gaps / residuals

- Pair reading is shape-only (H,V stride 8B, MODEVALS1 §3): this scan does not prove which code reads the table, nor any `MODE_INFORMATION` record layout.
- `1920x1280` (pair 3) quoted as-is; pair 4 `1920x1080` exists separately.
- Break rule is the stated two-consecutive-outside-`240..5000` rule from `0x2a6c0`; with this data it fires immediately after the 6th pair, and the following bytes are string data (§3), so no 7th pair is hidden past the break.

## 5. Harness

`scripts/test-pairtable1.py` (stdlib only, ≤30s): live re-scan asserts binary size/sha, top words @0x2a6b0, break-rule derivation (break offset/words, table extent), derived pair list/count + `(1080,2400)`/`(4096,1080)` presence flags, ±64B string runs, and audit machine tokens (parsed vs live). `--seed` copies the audit into `tmp/phase-pairtable1/`, flips `PAIR_COUNT` 6→7 there, re-runs the token-vs-live check against the copy → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-pairtable1-harness.log`, `logs/phase-pairtable1-seed.log`, `logs/phase-pairtable1-harness-postclean.log`.
