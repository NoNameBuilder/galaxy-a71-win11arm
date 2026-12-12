# WORDTAB480_1 audit — 480 struct-table backward extent in stock DisplayDxe.efi

Lane WORDTAB480_1 (slug wordtab480, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib byte-scan only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-wordtab480/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `WORD480_1-AUDIT.md` (48-word window, alternating plausible/small shape, breaks `12`/`3`, XML run @`0x36ccc`).

**VERDICT: WORDTAB480-EXTENT-NAMED** — live sha/size MATCH (§1); backward dump `[0x36a68,0x36c68)` = 128 words (§1); alternating P/S pattern walking backward from `480@0x36c68` holds through row `(800,6)@0x36c20` and breaks at `0x36c18:0` (confirmed by next word `0x36c14:18`, §2); extent rows forward `(800,6)…(1520,12)` + 480-row `(480,3)`, 480-row = forward index 9 / backward-inclusive index 0 (§3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 V480=1 S480_OFF=0x36c68 BACK_START=0x36a68 BACK_END=0x36c68 BACK_WORDS=128 WORDS_BWD=0x2000,0,0x3000,0,0x4000,0,0x5000,0,0,0,0,0,24,0,48,0,72,0,96,0,120,0,0x2800,0,0,0,0,0,0x20000,0,0x22000,0,0x24000,0,0x26000,0,0,0,0,0,0x5be00,0,0x5c600,0,0,0,0,0,0x8000,0,0,0,2048,0,0,0,256,0,0,4,4,2,6,7,4,1,6,1,6,6,7,7,0,0,0xfffffd00,0xfffffd00,0,0xfffffa00,0xffffff80,127,0,0xffffff80,0,0xffffff80,127,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,18,0,6,800,6,896,6,1280,6,1376,12,288,3,992,3,1040,3,1472,3,1520,12 BREAK_OFF=0x36c18 BREAK_VAL=0 PREV_OFF=0x36c1c PREV_VAL=6 CONFIRM_OFF=0x36c14 CONFIRM_VAL=18 EXTENT_START=0x36c20 EXTENT_END=0x36c68 ROWS_FWD=800,6|896,6|1280,6|1376,12|288,3|992,3|1040,3|1472,3|1520,12|480,3 FIRST8_FWD=800,6|896,6|1280,6|1376,12|288,3|992,3|1040,3|1472,3 BACK8_PRE480=1520,12|1472,3|1040,3|992,3|288,3|1376,12|1280,6|896,6 R480_FWD_IDX=9 R480_BACK_INCL_IDX=0 NROWS_PRE480=9 VERDICT=WORDTAB480-EXTENT-NAMED`

## Method (stated)

- Binary read-only; sha256 + size spot-check against the pin (§1).
- Dump (§1): uint32-LE words at 4B stride in `[0x36c68−512B, 0x36c68) = [0x36a68, 0x36c68)`, 128 words. Print method: value `≤5000` shown decimal, value `>5000` shown as HEX token `0x…` (`hex(v)`) to cap print width; harness reconstructs the identical formatted token list from live bytes.
- Classes (§2, per WORD480_1): P = plausible `200..5000`, S = small `0..64`, O = other ( `65..199` or `>5000`).
- Backward walk (§2): start at `0x36c68:480` (P), step −4B. A walked word *fails alternation* if its class equals the previous walked word's class (expected flip P↔S). Break = first occurrence of **2 consecutive failing words** in that walk; the first of the pair is `BREAK_OFF`, the next is `CONFIRM_OFF`. Extent = the aligned (P,S) rows wholly before `BREAK_OFF`.
- Rows (§3): row = forward (P word, next word) pair at 8B-aligned offsets (`0x36c20, 0x36c28, …, 0x36c68`), per WORD480_1 pattern `(1520,12 | 480,3 | 1088,3 …)`. The 480-row's S word (`3@0x36c6c`) is outside the backward dump and taken from WORD480_1 §1 (re-verified by harness neighbours in WORD480 scope only via the pinned word at `0x36c68`).

## 1. Binary pin + backward dump (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline). Lone `480×1 @0x36c68` (WORD480_1 count method) re-pinned by harness.

Dump `[0x36a68,0x36c68)`, offset:value (128 words; `>5000` as HEX token per method):

```
0x36a68:0x2000  0x36a6c:0  0x36a70:0x3000  0x36a74:0
0x36a78:0x4000  0x36a7c:0  0x36a80:0x5000  0x36a84:0
0x36a88:0  0x36a8c:0  0x36a90:0  0x36a94:0
0x36a98:24  0x36a9c:0  0x36aa0:48  0x36aa4:0
0x36aa8:72  0x36aac:0  0x36ab0:96  0x36ab4:0
0x36ab8:120  0x36abc:0  0x36ac0:0x2800  0x36ac4:0
0x36ac8:0  0x36acc:0  0x36ad0:0  0x36ad4:0
0x36ad8:0x20000  0x36adc:0  0x36ae0:0x22000  0x36ae4:0
0x36ae8:0x24000  0x36aec:0  0x36af0:0x26000  0x36af4:0
0x36af8:0  0x36afc:0  0x36b00:0  0x36b04:0
0x36b08:0x5be00  0x36b0c:0  0x36b10:0x5c600  0x36b14:0
0x36b18:0  0x36b1c:0  0x36b20:0  0x36b24:0
0x36b28:0x8000  0x36b2c:0  0x36b30:0  0x36b34:0
0x36b38:2048  0x36b3c:0  0x36b40:0  0x36b44:0
0x36b48:256  0x36b4c:0  0x36b50:0  0x36b54:4
0x36b58:4  0x36b5c:2  0x36b60:6  0x36b64:7
0x36b68:4  0x36b6c:1  0x36b70:6  0x36b74:1
0x36b78:6  0x36b7c:6  0x36b80:7  0x36b84:7
0x36b88:0  0x36b8c:0  0x36b90:0xfffffd00  0x36b94:0xfffffd00
0x36b98:0  0x36b9c:0xfffffa00  0x36ba0:0xffffff80  0x36ba4:127
0x36ba8:0  0x36bac:0xffffff80  0x36bb0:0  0x36bb4:0xffffff80
0x36bb8:127  0x36bbc:0  0x36bc0:0  0x36bc4:0
0x36bc8:0  0x36bcc:0  0x36bd0:0  0x36bd4:0
0x36bd8:0  0x36bdc:0  0x36be0:0  0x36be4:0
0x36be8:0  0x36bec:0  0x36bf0:0  0x36bf4:0
0x36bf8:1  0x36bfc:1  0x36c00:0  0x36c04:0
0x36c08:0  0x36c0c:0  0x36c10:0  0x36c14:18
0x36c18:0  0x36c1c:6  0x36c20:800  0x36c24:6
0x36c28:896  0x36c2c:6  0x36c30:1280  0x36c34:6
0x36c38:1376  0x36c3c:12  0x36c40:288  0x36c44:3
0x36c48:992  0x36c4c:3  0x36c50:1040  0x36c54:3
0x36c58:1472  0x36c5c:3  0x36c60:1520  0x36c64:12
```

## 2. Backward pattern extent + break (actuals)

Backward walk from `480@0x36c68` (P) flips P/S cleanly at every step through
`… 896(P)@0x36c28, 6(S)@0x36c24, 800(P)@0x36c20, 6(S)@0x36c1c` — no failing word in those 20 backward steps (k=0 `480` … k=19 `6@0x36c1c`).

First alternate-failures (class repeats previous walked class), quoted in walk order:

| k (backward steps from 0x36c68) | Offset | Value | Class | vs previous walked |
|---|---|---|---|---|
| 19 | `0x36c1c` | 6 | S | (last good; prev `800` P) |
| 20 | `0x36c18` | **0** | S | S repeats S — fail #1 |
| 21 | `0x36c14` | **18** | S | S repeats S — fail #2 (confirm) |

Rule (§Method): break = 2 consecutive failing words → **break confirmed at `0x36c14:18`, first failing word `BREAK_OFF=0x36c18:0`**. Last complete row before the break is `(800,6)@0x36c20`, so backward extent (pre-480 rows) = **`[0x36c20, 0x36c68)`**, 9 rows / 18 words, immediately followed by the 480-row at `0x36c68`. Below the break the dump is zero/small/O-dominated (`0,0,0,18,0,6` tail at `0x36c08..0x36c1c`, then long zero runs and O words such as `127`, `0xffffff80`, `0xfffffd00` at `0x36b90..0x36bb8`) — no further clean P/S row run; no semantics claimed for those bytes.

## 3. Row-width hypothesis inputs (actuals)

Extent rows forward (row = (P,S) pair; 480-row S=`3@0x36c6c` per WORD480_1):

```
fwd idx0 (800,6)@0x36c20   fwd idx1 (896,6)@0x36c28
fwd idx2 (1280,6)@0x36c30  fwd idx3 (1376,12)@0x36c38
fwd idx4 (288,3)@0x36c40   fwd idx5 (992,3)@0x36c48
fwd idx6 (1040,3)@0x36c50  fwd idx7 (1472,3)@0x36c58
fwd idx8 (1520,12)@0x36c60 fwd idx9 (480,3)@0x36c68  <- 480-row
```

- First 8 rows forward from extent start: `(800,6)|(896,6)|(1280,6)|(1376,12)|(288,3)|(992,3)|(1040,3)|(1472,3)` (`FIRST8_FWD`).
- First 8 rows encountered walking backward from (excluding) the 480-row: `(1520,12)|(1472,3)|(1040,3)|(992,3)|(288,3)|(1376,12)|(1280,6)|(896,6)` (`BACK8_PRE480`); the 9th backward is `(800,6)`, then break (§2).
- 480-row position: forward index **9** from extent start (`R480_FWD_IDX=9`, 10th row incl. itself; `NROWS_PRE480=9` complete pre-480 rows in extent). Counting backward inclusive of the 480-row itself it is index **0** (`R480_BACK_INCL_IDX=0`).

## 4. Gaps / residuals

- Byte-scan shape only: P/S/O classes per task ranges; no claim any code reads these words as a struct table, and no field semantics beyond (P,S) pair values.
- Break rule is the stated adjacency rule (§Method): a word fails iff its class repeats the previous walked class; 2 consecutive failures confirm the break. A strict positional-parity rule (expected P on even backward steps) would instead first show 2 consecutive positional mismatches far below, at `0x36bb8:127` / `0x36bb4:0xffffff80`, after counting the intervening zero-run P-positions as isolated mismatches — reported here only to name the alternative; the adjacency rule above is the one tokenised (`BREAK_OFF`).
- Dump is backward-window-bounded (`[0x36a68,0x36c68)`); forward continuation past the 480-row (`1088,3…`, XML @`0x36ccc`) is WORD480_1 scope, not re-dumped here beyond the 480-row S word used in §3.
- O-class words below the break are not row-parsed.

## 5. Harness

`scripts/test-wordtab480.py` (stdlib only, ≤30s, `nice -n 10`): live re-scan asserts binary size/sha MATCH, the exact 128-word backward dump (numeric + HEX-token formatting for `>5000`), classes, backward adjacency walk (first 2 consecutive failures at `0x36c18:0`/`0x36c14:18`, last good `0x36c1c:6`, extent start `0x36c20:800`), extent rows / first-8 / backward-8 / 480-row indices, derived verdict, and audit machine tokens (parsed vs live). `--seed` copies the audit into `tmp/phase-wordtab480/`, flips `BREAK_OFF` `0x36c18`→`0x36c14` there, re-runs the token-vs-live check against the copy → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-wordtab480-harness.log`, `logs/phase-wordtab480-seed.log`, `logs/phase-wordtab480-harness-postclean.log`.
