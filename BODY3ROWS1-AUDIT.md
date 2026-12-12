# BODY3ROWS1 audit — A71 panel init body#3 hex rows in stock DisplayDxe.efi

Lane BODY3ROWS1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-body3rows1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSIXML1-AUDIT.md` (body opens/slice method/hex-row counting method), `DSIINIT1-AUDIT.md` (binary path/sha), `GOP1-AUDIT.md` §2 (`samsung_panel_*`, `S6E3FA9`, a71 disk XML `AMB667UM06`).

**VERDICT: BODY3ROWS-STRUCTURE-NAMED** — body#3 (`AMB667UM06`, A71) inner body is **23 hex rows, 94 hex bytes**, lengths `3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3` tokens (§2). First-token classes: `29`×19, `FF`×2, `05`×1, `FE`×1 (verbatim token only; command semantics not decoded, caps). Slice 5001B accounts exact: `17+282+18+499+4185=5001` (§3).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`BODY3ROWS_OPEN=234218 BODY3ROWS_CLOSE=234517 BODY3ROWS_SLICE=5001 BODY3ROWS_INNER=282 BODY3ROWS_ROWS=23`
`BODY3ROWS_HEXBYTES=94 BODY3ROWS_LENS=3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3`
`BODY3ROWS_TOK29=19 BODY3ROWS_TOKFF=2 BODY3ROWS_TOK05=1 BODY3ROWS_TOKFE=1`
`BODY3ROWS_PANEL=AMB667UM06 BODY3ROWS_XML=230033 BODY3ROWS_NEXTOPEN=239219`

## 1. Live binary + slice re-extraction

Tree binary (DSIINIT1 §1 / GOP1 §2 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0…c1dde6` (full token above; no mismatch headline).

Methods quoted from DSIXML1 §1: "inner body = bytes between open/close tags (17B tag); command-ish count = non-empty hex-row lines in inner body (method stated, e.g. `29 F0 5A 5A` per line)"; slice = `[open_i, open_{i+1})`; header = `[<?xmlstart, open)`. Opens re-verified `213822,228737,234218,239219,244143,249037` — body#3 open @**234218**, next open @**239219**, slice `5001`B exactly as quoted. Own `<?xml` @**230033**, `<PanelName>AMB667UM06</PanelName>` @230071 (preceding-header naming, DSIXML1 §2), header len `4185`.

Header first 200B `[230033,230233)` verbatim (ends mid-tag):
```
<?xml version="1.0" encoding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalAct
```
Slice first 200B `[234218,234418)` verbatim (ends mid-row16):
```
<DSIInitSequence>05 11 00
FF 0A
29 F0 5A 5A
29 35 00
29 F0 A5 A5
29 2A 00 00 04 37
29 2B 00 00 09 5F
29 F0 5A 5A
29 FC 5A 5A
29 E5 13
29 ED 00 4C
29 F0 A5 A5
29 FC A5 A5
29 F0 5A 5A
29 53 20
29 51 03 
```
Row method applied: inner = `[234235,234517)` (open tag 17B, close `</DSIInitSequence>` 18B @234517); rows = non-empty lines split on `\n`, tokens = whitespace-split 2-hex-digit strings. Offset of row *n* = `234235 + Σ(len(line)+1)` over prior rows (1 LF each, 23 LF total, trailing LF before close included in inner).

## 2. Row table — 23 rows (len = hexBytes/textBytes incl. spaces, excl. LF)

| # | offset | len | first 4 tokens |
|---|---|---|---|
| 1 | 234235 | 3/8 | `05 11 00` |
| 2 | 234244 | 2/5 | `FF 0A` |
| 3 | 234250 | 4/11 | `29 F0 5A 5A` |
| 4 | 234262 | 3/8 | `29 35 00` |
| 5 | 234271 | 4/11 | `29 F0 A5 A5` |
| 6 | 234283 | 6/17 | `29 2A 00 00 …` |
| 7 | 234301 | 6/17 | `29 2B 00 00 …` |
| 8 | 234319 | 4/11 | `29 F0 5A 5A` |
| 9 | 234331 | 4/11 | `29 FC 5A 5A` |
| 10 | 234343 | 3/8 | `29 E5 13` |
| 11 | 234352 | 4/11 | `29 ED 00 4C` |
| 12 | 234364 | 4/11 | `29 F0 A5 A5` |
| 13 | 234376 | 4/11 | `29 FC A5 A5` |
| 14 | 234388 | 4/11 | `29 F0 5A 5A` |
| 15 | 234400 | 3/8 | `29 53 20` |
| 16 | 234409 | 4/11 | `29 51 03 FF` |
| 17 | 234421 | 4/11 | `29 F0 A5 A5` |
| 18 | 234433 | 4/11 | `29 F0 5A 5A` |
| 19 | 234445 | 11/32 | `29 B9 00 80 …` |
| 20 | 234478 | 4/11 | `29 F0 A5 A5` |
| 21 | 234490 | 2/5 | `FF 6E` |
| 22 | 234496 | 4/11 | `FE 00 00 00` |
| 23 | 234508 | 3/8 | `29 29 00` |

First-token class (verbatim, method stated in §1 — no type-byte dictionary in DSIXML1/DSIINIT1/GOP1 strings, so no DCS semantic assigned): `29` rows 3–20,23 except as listed = **19**, `FF` rows 2,21 = **2**, `05` row 1 = **1**, `FE` row 22 = **1**. Length range 2–11 tokens; mode 4 (×13 rows). Second token observed (not a claimed semantic): `F0`×8 (rows 3,5,8,12,14,17,18,20). Full row19 tokens: `29 B9 00 80 E8 09 00 00 00 11 03`; row6 tail `04 37`, row7 tail `09 5F`.

## 3. Byte accounting (exact)

| Segment | Range | B |
|---|---|---|
| open tag `<DSIInitSequence>` | 234218–234235 | 17 |
| inner rows text (259) + LF (23) | 234235–234517 | 282 |
| close tag `</DSIInitSequence>` | 234517–234535 | 18 |
| post-close → next `<?xml` (own `<DSITermSequence>` @234535 + Backlight group + `S6E3FA9_AMS667UK01…` code strings @≥234864, GOP1/DSIXML1 slice3 cluster) | 234535–235034 | 499 |
| next panel header `[235034,239219)` (body4 `AMS667UK01` head, inside slice by shifted-slice method DSIXML1 §4) | 235034–239219 | 4185 |
| **slice total** | 234218–239219 | **5001** |

Checks: `17+282+18+499+4185=5001` ✓. Row-total: hex bytes **94** tokens; text **259**B (=`Σ(3·tokens−1)`); `259+23 LF=282` inner ✓. Own XML extent (header+open+inner+close) `4185+17+282+18=4502`B `[230033,234535)`; remainder after own close in slice = `4684=499+4185` ✓. No remainder unaccounted.

**VERDICT: BODY3ROWS-STRUCTURE-NAMED** — 23-row table §2, first-200B quotes §1, byte accounting §3 exact. Residual: first-token (`29`/`FF`/`05`/`FE`) replay semantics not decoded — strings-only caps, no disassembler; structure named, semantics out of scope.

## 4. Harness

`scripts/test-body3rows1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, opens/xmls, slice/header bounds, first-200B slice+header verbatim, 23 row offsets/lengths/first-4 tokens, first-token counts, hex-byte/text/LF sums, segment accounting `17+282+18+499+4185=5001`, own-extent 4502, audit machine tokens. `--seed` flips `BODY3ROWS-STRUCTURE-NAMED`→`BODY3ROWS-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-body3rows1/` self-cleaned + verified absent every run. Logs: `logs/phase-body3rows1-harness.log`, `logs/phase-body3rows1-seed.log`, `logs/phase-body3rows1-harness-postclean.log`, `logs/phase-body3rows1-cleanup.log`.
