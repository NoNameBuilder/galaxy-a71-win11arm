# WORD480_1 audit — uint32 window around lone 480 @0x36c68 in stock DisplayDxe.efi

Lane WORD480_1 (slug word480, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib byte-scan only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-word480/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `PAIR640_1-AUDIT.md` (count method + offsets `480×1 @0x36c68`, `640×0`, `1920×2 @0x2a6d8/0x2a6e0`, `1080×1 @0x2a6e4`), `MODEVALS1-AUDIT.md` (uint32-LE every-byte-offset method; cluster = ≥2 distinct mode-values chained ≤64B).

**VERDICT: WORD480-WINDOW-NAMED** — live sha/size MATCH (§1); the lone 480 re-verifies at `0x36c68` (no drift headline, §1); its 48-word neighbourhood (§1) shows **no** adjacent (H,V)-plausible pair (§2, NONE), with the immediate breaks `12` before and `3` after the 480; strings in-window: exactly 1 run, an XML declaration 100B after the 480 (§3), no label/header token adjacent to `0x36c68`.

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 V640=0 V480=1 V1920=2 V1080=1 S480_OFFS=0x36c68 WIN_START=0x36c28 WIN_END=0x36ce8 WIN_WORDS=48 WORDS=896,6,1280,6,1376,12,288,3,992,3,1040,3,1472,3,1520,12,480,3,1088,3,1136,3,1568,3,1616,8,672,3,1184,3,1232,3,1664,3,1712,1,10,0,10,1,10,1836597052,1702240364,1869181810,824327534,539111470,1868787301,1735289188 PRE_OFF=0x36c64 PRE_VAL=12 POST_OFF=0x36c6c POST_VAL=3 PLAUSIBLE_PAIRS=NONE PLAUSIBLE_N=0 STR_N=1 STR1_OFF=0x36ccc STR1_DIST=100 VERDICT=WORD480-WINDOW-NAMED`

## Method (stated)

- Binary read-only; sha256 + size spot-check against the pin (§1).
- Counts (§1): values `{640,480,1920,1080}` as 4-byte LE patterns (`struct.pack('<I', v)`), searched at every byte offset (overlapping, +1) — PAIR640_1/MODEVALS1 method, no alignment filter, no disassembly.
- Window (§1): uint32-LE words `[0x36c68−64B, 0x36c68+128B) = [0x36c28, 0x36ce8)`, 48 words, read at 4B stride from `0x36c28` (the 480 is word index 16).
- Neighbours (§2): plausible (H,V) = both words in `200..5000`. Checked (a) every consecutive adjacent word pair in the window (47 pairs) and (b) stride-2 record pairs from the window start (24 pairs). Break = a word outside `200..5000` (zero or small or >5000).
- Strings (§3): printable ASCII runs `[ -~]{4,}` inside the window bytes only.

## 1. Binary pin + 480 re-verification + window words (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

Counts re-verified live (PAIR640_1 method): `640×0`, `480×1 @0x36c68`, `1920×2 @0x2a6d8,0x2a6e0`, `1080×1 @0x2a6e4` — **no drift** vs PAIR640_1.

Window words `[0x36c28,0x36ce8)`, offset:value (48 words; `*` = the 480):

```
0x36c28:896   0x36c2c:6     0x36c30:1280  0x36c34:6
0x36c38:1376  0x36c3c:12    0x36c40:288   0x36c44:3
0x36c48:992   0x36c4c:3     0x36c50:1040  0x36c54:3
0x36c58:1472  0x36c5c:3     0x36c60:1520  0x36c64:12
0x36c68:480*  0x36c6c:3     0x36c70:1088  0x36c74:3
0x36c78:1136  0x36c7c:3     0x36c80:1568  0x36c84:3
0x36c88:1616  0x36c8c:8     0x36c90:672   0x36c94:3
0x36c98:1184  0x36c9c:3     0x36ca0:1232  0x36ca4:3
0x36ca8:1664  0x36cac:3     0x36cb0:1712  0x36cb4:1
0x36cb8:10    0x36cbc:0     0x36cc0:10    0x36cc4:1
0x36cc8:10    0x36ccc:1836597052  0x36cd0:1702240364  0x36cd4:1869181810
0x36cd8:824327534  0x36cdc:539111470  0x36ce0:1868787301  0x36ce4:1735289188
```

Shape, stated as pattern-match only: words `0x36c28..0x36cb7` alternate plausible-range / small (`896,6 | 1280,6 | 1376,12 | 288,3 | … | 1520,12 | 480,3 | 1088,3 | … | 1712,1`) — the same alternating shape MODEVALS1 noted for the `800@0x36c20` singleton (`…,18,0,6,800,6,896,6,…`, just 8B before this window). From `0x36cb8` the words are `10,0,10,1,10`, then ASCII bytes (§3) read as huge uint32s. No semantics claimed for the alternating shape beyond the values above.

## 2. Neighbour classification (actuals)

Immediate neighbours of the 480 @`0x36c68`:

| Word | Offset | Value | Plausible (200..5000)? |
|---|---|---|---|
| pre-2 | `0x36c60` | 1520 | Y |
| pre-1 | `0x36c64` | **12** | N — break |
| **480** | `0x36c68` | **480** | Y |
| post-1 | `0x36c6c` | **3** | N — break |
| post-2 | `0x36c70` | 1088 | Y |

So both pairs touching the 480 fail: `(12,480)` and `(480,3)` are not (H,V)-plausible.

Whole-window result: **PLAUSIBLE_PAIRS=NONE** — zero adjacent pairs (consecutive words, 47 checked) have both values in `200..5000`, and zero stride-2 record pairs (24 checked) do either. Break points (zero/non-plausible gaps): every odd-index word `0x36c2c,0x36c34,…,0x36cb4` (values `6,6,12,3,3,3,3,12,3,3,3,3,8,3,3,3,3,1`) breaks consecutive pairing across the whole alternating region; then `0x36cb8=10`, `0x36cbc=0` (zero), `0x36cc0=10`, `0x36cc4=1`, `0x36cc8=10` break the tail, and from `0x36ccc` the words exceed 5000 (ASCII, §3). In particular there is no `(480, x)` or `(x, 480)` plausible pair, consistent with PAIR640_1 §2 (`480` pairs with neither `640` before nor after).

## 3. String adjacency (actuals)

Printable runs `[ -~]{4,}` within `[0x36c28,0x36ce8)`: **1** run (≤10 cap not reached):

| Offset | Distance from `0x36c68` | Run (28B, truncated at window end) |
|---|---|---|
| `0x36ccc` | +100B | `<?xml version="1.0" encoding` |

No label/header token sits near the 480 itself: the sole run starts 100B after `0x36c68` and is the XML-declaration head of a panel-XML blob whose bytes run past the window end (continuation outside the window is out of scope here). UTF-16LE-style runs `{4,}`: none. Token: no adjacent label — `STR_N=1`, `STR1_OFF=0x36ccc`, `STR1_DIST=100`.

## 4. Gaps / residuals

- Byte-scan shape only: plausible = both words in `200..5000` (task definition); no claim any code reads these words as (H,V), and no field assignment beyond adjacent-word values.
- The alternating plausible/small shape (§1) is reported as bytes only; it resembles MODEVALS1's `800@0x36c20` context but its record semantics (if any) are not shown without disassembly (out of caps).
- String scan is window-bounded: the XML run at `0x36ccc` continues past `0x36ce8`; nothing beyond the window is quoted or claimed.
- MODEVALS1 cluster definition (≥2 distinct mode-values chained ≤64B) is not re-run here; PAIR640_1 already showed the 480 forms no pair, and §2 shows it forms no plausible adjacent pair in-window either.

## 5. Harness

`scripts/test-word480.py` (stdlib only, ≤30s, `nice -n 10`): live re-scan asserts binary size/sha MATCH, uint32 counts + offsets for `640/480/1920/1080`, the exact 48-word list + 480 position + pre/post neighbours (`1520,12,480,3,1088`), adjacent + stride-2 plausible-pair NONE + break points, in-window printable runs (exact list + distance), derived verdict, and audit machine tokens (parsed vs live). `--seed` copies the audit into `tmp/phase-word480/`, flips `V480` 1→2 there, re-runs the token-vs-live check against the copy → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-word480-harness.log`, `logs/phase-word480-seed.log`, `logs/phase-word480-harness-postclean.log`.
