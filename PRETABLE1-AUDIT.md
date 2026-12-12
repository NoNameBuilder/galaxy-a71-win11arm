# PRETABLE1 audit — section boundary before pair table @0x36c20 in stock DisplayDxe.efi

Lane PRETABLE1 (slug pretable1, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/words only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-pretable1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `WORDTAB480_1-AUDIT.md` (extent start `0x36c20` val800, break `0x36c18:0`, prev `0x36c1c:6`, confirm `0x36c14:18`), `XMLHEAD1-AUDIT.md` (run @`0x36ccc` decimal 224460 = hdr2 block start; 21 pairs `[0x36c20,0x36ccc)` per WORDTABFWD1), `HDR12TIMING1-AUDIT.md` (hdr1 block `[211892,213822)`, end = `<DSIInitSequence>` open @213822).

**VERDICT: PRETABLE-BOUNDARY-NAMED** — live sha/size MATCH (§1); 256B window before table `[0x36b20,0x36c20)` carries **0 printable bytes** (0 runs at any min-length ≥1, §1); last ≥4B run before table is incidental binary `=(knN` ending 3848B before table (§1); 64B word window breaks at first backward zero `0x36c18:0` (§2); immediate pre-table section class = **BINARY** (word data, no xml/text token), hdr1-tail hypothesis unsupported on quoted runs — hdr1 end @213822 is 10466B before table (§3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 TABLE_OFF=0x36c20 TABLE_DEC=224288 WIN_START=0x36b20 WIN_END=0x36c20 WIN_START_DEC=224032 WIN_END_DEC=224288 WIN_PRINTABLE=0 WIN_ZERO_BYTES=213 WIN_RUNS_GE4=0 WIN_RUNS_GE1=0 WIN_DISTINCT_BYTES=13 LAST_GE4_OFF_DEC=220435 LAST_GE4_OFF_HEX=0x35d13 LAST_GE4_END_DEC=220440 LAST_GE4_END_HEX=0x35d18 LAST_GE4_LEN=5 LAST_GE4_GAP=3848 LAST_GE1_OFF_DEC=223985 LAST_GE1_OFF_HEX=0x36af1 LAST_GE1_END_DEC=223986 LAST_GE1_GAP=302 LAST_GE1_BYTE_HEX=0x60 LAST_TEXT_GE16_OFF_DEC=219808 LAST_TEXT_GE16_END_DEC=219828 LAST_TEXT_GE16_GAP=4460 WORDS64=0,0,0,0,0,0,1,1,0,0,0,0,0,18,0,6 FIRST_ZERO_BWD_OFF=0x36c18 FIRST_ZERO_BWD_DEC=224280 FIRST_ZERO_BWD_VAL=0 PREV_WORD_OFF=0x36c1c PREV_WORD_VAL=6 CONFIRM_OFF=0x36c14 CONFIRM_VAL=18 ZERO_RUN_64=0x36be0:6,0x36c00:5,0x36c18:1 TABLE_FIRST_VAL=800 HDR1_END_DEC=213822 HDR1_END_HEX=0x3433e HDR1_TO_TABLE=10466 HDR1_TO_TABLE_HEX=0x28e2 HDR1_TO_WIN_START=10210 WIN_XML_OPEN=0 WIN_LT_BYTE=0 WIN_PANEL_TOKEN=0 SECTION_CLASS=BINARY VERDICT=PRETABLE-BOUNDARY-NAMED`

## 1. Live binary + 256B window census (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

Table start arithmetic: `0x36c20 = 224288` decimal (3×65536+0xc20: 0x36000=221184, +0xc20=3104 → 224288). Window `[0x36c20−256B, 0x36c20)` = `[0x36b20, 0x36c20)` = `[224032, 224288)`.

Window census (run definition `[\x20-\x7e]{4,}` per prior lanes; min-1 checked too): **0 runs** — in fact **0 printable bytes at all** in the 256B (`WIN_PRINTABLE=0`, so `WIN_RUNS_GE4=0` and `WIN_RUNS_GE1=0`). 213/256 bytes are `0x00`; distinct byte values (13): `00 01 02 04 06 07 08 12 7f 80 fa fd ff` — small-word low bytes, sign/0x80 continuation bytes, and `7f` (DEL, non-printable). No run to quote inside the window (≤25 quoted cap not approached).

Last runs before table start (whole-file backward search from `0x36c20`, quoted ≤25 — 3 shown):

| run class | start dec (hex) | end dec (hex) | len | gap to `0x36c20` | verbatim |
|---|---|---|---|---|---|
| last ≥4B run | 220435 (`0x35d13`) | 220440 (`0x35d18`) | 5 | **3848** | `=(knN` |
| last ≥1B printable byte | 223985 (`0x36af1`) | 223986 | 1 | **302** | byte `0x60` (single incidental low byte of word `0x26000@0x36af0`) |
| last ≥16B (text-like) run | 219808 (`0x35aa0`) | 219828 | 20 | **4460** | `DSI_Pll_Lock: Failed` |

Gap arithmetic: last ≥4B run end `220440`; `224288 − 220440 = 3848`. Its flanking bytes are non-printable (byte before = `0x80`, byte at end = `0x00`), i.e. an incidental printable stretch inside binary data, not a text string. The nearest printable byte of any kind (`0x60` @223985) sits inside a table-adjacent word region and still leaves a 302B printable-free gap to the table.

## 2. Words `[0x36c20−64B, 0x36c20)` (actuals)

16 uint32-LE words forward (`WORDS64`), offsets `0x36be0`..`0x36c1c`:

```
0x36be0:0  0x36be4:0  0x36be8:0  0x36bec:0
0x36bf0:0  0x36bf4:0  0x36bf8:1  0x36bfc:1
0x36c00:0  0x36c04:0  0x36c08:0  0x36c0c:0
0x36c10:0  0x36c14:18 0x36c18:0  0x36c1c:6
```

- Walking backward from table start: first pre-table word `6@0x36c1c` (nonzero, S-class), next word `0@0x36c18` (224280) = **first zero word going backward** — the isolated zero between `18` and `6`, exactly the WORDTAB480_1 adjacency break (S repeats S), confirmed by `18@0x36c14`.
- Zero runs in window (forward): `0x36be0:6` (6 words, 24B), `0x36c00:5` (5 words, 20B), `0x36c18:1` (1 word). Class-break point = the isolated `0x36c18:0` (flanked by S-class `18`/`6`, unlike the long padding zero runs).
- Table first word re-pinned: `800@0x36c20` (`TABLE_FIRST_VAL=800`).

## 3. Section class + hdr1 distance (actuals)

Classification from quoted runs/tokens only: window has 0 runs, 0 bytes `<`, 0× `<?xml`, 0× `Panel` token (`WIN_XML_OPEN=0 WIN_LT_BYTE=0 WIN_PANEL_TOKEN=0`) — no xml or text token basis. Window bytes are exclusively uint32 word values (§2 tail + §1 distinct-byte set: zeros, small ints, `0xffffff80`-class words). Immediate pre-table section class = **BINARY** (`SECTION_CLASS=BINARY`).

Hdr1-tail hypothesis: hdr1 block end (per HDR12TIMING1) = `<DSIInitSequence>` open @213822 decimal = `0x3433e`. Distance to table: `0x36c20 − 0x3433e = 0x28e2 = 10466` (224288 − 213822 = 10466). Window start is already `224032 − 213822 = 10210` bytes past hdr1 end. Between hdr1 end and table lie ≥4460B past the last text-like run (§1) and a 3848B printable-run-free tail — on quoted-run evidence the pre-table window is **not** an hdr1 tail; it is binary word data terminating in the `…1,1,0,0,0,0,0,18,0,6` tail (§2) before `(800,6)@0x36c20`. What section the binary region belongs to is not named by strings/words scope (gap below).

## 4. Gaps / residuals

- Boundary is named by class+bytes only: isolated zero break @`0x36c18` + 0-printable 256B window + table word `800@0x36c20`. No claim any code reads the pre-table words as a named structure; section identity beyond BINARY class is unresolved in this scope.
- "Last run" is definition-bound: primary convention ≥4B (`=(knN`, gap 3848); ≥1B incidental byte and ≥16B last text-like run are stated alongside (§1) so the boundary claim does not rest on the threshold choice — all three leave ≥302B gaps, and the window itself is empty at ≥1B.
- Interval `[213822, 224288)` between hdr1 end and table is not fully section-mapped here (only its tail census + last-run facts); body#1 XML and driver strings inside it are prior-lane scope.
- Forward side (21 pairs + leftover, XML @`0x36ccc` = 224460) is WORDTABFWD1/XMLHEAD1 scope, not re-censused beyond the `800@0x36c20` pin.

## 5. Harness

`scripts/test-pretable1.py` (stdlib only, ≤30s, `nice -n 10`): live re-scan asserts binary size/sha MATCH, table/window arithmetic, window census (0 printable bytes, 213 zero bytes, 13 distinct bytes, 0 runs ≥4B/≥1B, 0 `<`/`<?xml`/`Panel`), last ≥4B/≥1B/≥16B runs before table (offsets, ends, gaps, verbatim quotes in audit), exact 16-word list, first-backward-zero @`0x36c18` + prev/confirm + zero runs, `800@0x36c20` pin, hdr1 distance arithmetic (10466 / `0x28e2`, window-start 10210), audit machine tokens, derived verdict. `--seed` copies the audit into `tmp/phase-pretable1/`, flips `FIRST_ZERO_BWD_OFF=0x36c18`→`0x36c14` there → token check FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-pretable1-harness.log`, `logs/phase-pretable1-seed.log`, `logs/phase-pretable1-harness-postclean.log`.
