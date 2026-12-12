# PAIR640_1 audit — uint32 (640,480) pair scan in stock DisplayDxe.efi

Lane PAIR640_1 (slug pair640, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib byte-scan only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-pair640/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `PAIRTABLE1-AUDIT.md` (pair table proper `0x2a6c0-0x2a6ef`, 6 pairs `4096x2160,3840x2160,2560x1440,1920x1280,1920x1080,1280x720`, break `0x2a6f0`, top words @`0x2a6b0`), `MODEVALS1-AUDIT.md` (uint32-LE counts method, every byte offset: `1080=1,2400=0,4096=66,800=1,600=19`), `HDR12TIMING1-AUDIT.md` (hdr1 VirtioDSI text `HorizontalActive=640` @212088 / `VerticalActive=480` @212455, hdr2 `1080x1920` text).

**VERDICT: PAIR640-ONLY-TABLE** — live sha/size MATCH (§1); uint32 counts `640=0,480=1,1920=2` (§1); no adjacent uint32 `(640,480)`, `(480,640)`, or `(1080,1920)` pair anywhere (§2); the sole adjacent-pair hit among the scanned variants is the control `(1920,1080)` @`0x2a6e0`, inside the pair table (§§2-3). Basis is therefore counts + table membership only, not a named `(640,480)` uint32 pair.

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 V640=0 V480=1 V1920=2 V1080=1 S640_OFFS=none S480_OFFS=0x36c68 S1920_OFFS=0x2a6d8,0x2a6e0 S1080_OFFS=0x2a6e4 P640_480=0 P480_640=0 P1080_1920=0 P1920_1080=1 OFF640_480=none OFF480_640=none OFF1080_1920=none OFF1920_1080=0x2a6e0 CTRL_OFF=0x2a6e0 CTRL_MATCH=Y CTRL_IN_TABLE=Y TABLE_START=0x2a6c0 TABLE_END=0x2a6f0 PAIR_CAP=20 VERDICT=PAIR640-ONLY-TABLE`

## Method (stated)

- Binary read-only; sha256 + size spot-check against the pin (§1).
- Singles (§1): values `{640,480,1920}` (plus `1080` re-verification) as 4-byte little-endian patterns (`struct.pack('<I', v)`), searched at **every byte offset** (overlapping allowed, advance +1) — MODEVALS1 method, no alignment filter, no disassembly.
- Pairs (§2): adjacent uint32-LE = 8-byte pattern `struct.pack('<II', a, b)`, same every-offset search. Scanned variants: `(640,480)`, `(480,640)`, `(1080,1920)`, `(1920,1080)`. Offset lists capped at **20** (`PAIR_CAP=20`); every actual list here is below the cap, so lists are complete.
- Pair-table membership (§2): PAIRTABLE1 table proper `[TABLE_START,TABLE_END) = [0x2a6c0,0x2a6f0)` (the @`0x2a6b0` window's table words, after the `9312,0,9432,0` preamble). Membership Y iff pair offset ∈ `[0x2a6c0,0x2a6f0)`.
- Verdict rule: any targeted pair — `(640,480)`, `(480,640)`, or `(1080,1920)` — anywhere would give `PAIR640-PAIRS-NAMED`; none found, sole hit is the in-table control → `PAIR640-ONLY-TABLE`.

## 1. Binary pin + uint32-LE counts (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

| Value (uint32 LE) | Pattern bytes | Total count | Offsets (actuals) |
|---|---|---|---|
| 640 | `80 02 00 00` | **0** | none |
| 480 | `e0 01 00 00` | **1** | `0x36c68` (224360) |
| 1920 | `80 07 00 00` | **2** | `0x2a6d8` (173784), `0x2a6e0` (173792) |
| 1080 (re-verify) | `38 04 00 00` | **1** | `0x2a6e4` (173796) |

- `1080=1` @`0x2a6e4` re-verifies MODEVALS1 exactly. `1920`×2 are both in the pair table (§3: pair3 H @`0x2a6d8`, pair4 H @`0x2a6e0`).
- HDR12TIMING1 hdr1 `640`/`480` (@212088/@212455) and hdr2 `1080`/`1920` (@224681/@225133) are **ASCII text** values in panel XML, not uint32 words — consistent with `640`×0 as an int here. Text hits are not counted by this uint32 scan.

## 2. Adjacent pair scan (cap 20, actuals)

| Adjacent uint32 pair | Count | Offsets (actuals) | In pair table `[0x2a6c0,0x2a6f0)`? |
|---|---|---|---|
| `(640,480)` | **0** | none | N — no hit anywhere (and not a table pair) |
| `(480,640)` | **0** | none | N — no hit anywhere (and not a table pair) |
| `(1080,1920)` | **0** | none | N — no hit anywhere (and not a table pair) |
| `(1920,1080)` (control) | **1** | `0x2a6e0` (173792) | **Y** — table pair 4 (§3) |

So there is no uint32 `(640,480)` (nor reversed `(480,640)`, nor `(1080,1920)`) pair to name anywhere in the file; the only adjacent hit is the table's own `(1920,1080)`. The table likewise contains no `640x480` and no `1080x2400` (PAIRTABLE1 §2; `2400` int ×0 per MODEVALS1).

## 3. Control re-verification vs PAIRTABLE1

Live-reading the table words `[0x2a6c0,0x2a6f0)` as (H,V) pairs gives exactly PAIRTABLE1's list:

```
4096x2160, 3840x2160, 2560x1440, 1920x1280, 1920x1080, 1280x720
```

Pair 4 `(1920,1080)` sits at `0x2a6c0 + 4*8 = 0x2a6e0`, word `1920` @`0x2a6e0` followed by `1080` @`0x2a6e4` — **MATCH** to PAIRTABLE1 (no drift headline). This is the same hit found by the unconstrained whole-file pair scan in §2, so §2's zero counts for the targeted pairs rest on a scan proven live against a known pair.

## 4. Gaps / residuals

- Byte-scan shape only: adjacent = the 8-byte `pack('<II',a,b)` pattern at any byte offset (overlapping, unaligned allowed, MODEVALS1 method). No claim which code, if any, reads such a pattern; pair reading of the table is PAIRTABLE1's stated (H,V) stride-8 shape.
- The sole `480` int @`0x36c68` is isolated: neither `(480,640)` nor a preceding `640` (count 0) pairs with it. No semantics claimed for that word.
- HDR1's text `640x480` (HDR12TIMING1) evidences a VirtioDSI panel description string, not a uint32 mode pair in this binary; §1 `640=0` shows no int encoding coexists with it.

## 5. Harness

`scripts/test-pair640.py` (stdlib only, ≤30s): live re-scan asserts binary size/sha MATCH, uint32 counts + single offsets for `640/480/1920/1080`, adjacent-pair offsets/counts for `(640,480)/(480,640)/(1080,1920)/(1920,1080)` (cap-20 completeness), live-read PAIRTABLE1 table pairs + control offset/membership, derived verdict, and audit machine tokens (parsed vs live). `--seed` copies the audit into `tmp/phase-pair640/`, flips `P640_480` 0→1 there, re-runs the token-vs-live check against the copy → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-pair640-harness.log`, `logs/phase-pair640-seed.log`, `logs/phase-pair640-harness-postclean.log`.
