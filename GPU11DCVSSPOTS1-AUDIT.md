# GPU11DCVSSPOTS1-AUDIT — DCVS table anomaly neighbourhoods #22/#24/#41 in qcdxkm7150.sys

Lane GPU11DCVSSPOTS1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings/bytes only, `nice -n 10`, <=30s/run.
Prior: `GPU10DCVSTABLE1-AUDIT.md` 52-row table extent `[0x2a39c8,0x2a3de8)`,
`PILRegistration` #39@0x2a3cc0 / `PILActivation` #40@0x2a3cd0, stride
`align8(len+1)` exact EXCEPT #22/#24/#41; `GPU9DCVS1-AUDIT.md` stride origin.
Source rows verbatim (GPU10 §1):
`| 22 | 0x2a3b40 | A | 21 | FlushTLBOnEverySubmit |`,
`| 24 | 0x2a3b78 | U | 7 | Address |`,
`| 41 | 0x2a3ce0 | A | 9 | SleepMode |`.
Scratch only `tmp/phase-gpu11dcvsspots1/` (removed, verified absent).
Logs: `logs/phase-gpu11dcvsspots1-census.log` (+ harness logs §5).

Binary spot (live, read-only): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (02b3e5ab…); no mismatch headline.

Definitions (this lane): `storedEnd = start + storedBytes` (`A`: len bytes;
`U`: 2*len bytes; terminator excluded). `slotEnd = start + align8(len+1)`
(A) / `align8(2*len+2)` (U). Window = `[entryStart-32, entryEnd+64)`.
Segment classes: `A` ASCII printable run (0x20-0x7e), `U` UTF-16LE
printable/control char pairs, `Z` zero run (`00`x n, hex class zeros),
`B` other binary run — **no `B` runs occur** in any window below; the only
non-zero non-printable byte is `0x0a` inside UTF-16LE pairs (§1).

## Verdict: GPU11DCVSSPOTS-ANOMALIES-NAMED

Per-spot table (§2 gaps, §1 windows):

| Spot | Prev entry | Anomaly | Next entry | prevEnd→anomStart | anomEnd→nextStart |
|---|---|---|---|---|---|
| #22 | #21 `EnableTrash` A @0x2a3b30 | `FlushTLBOnEverySubmit` A @0x2a3b40 len21 | #23 `Offset` U @0x2a3b68 | 5 B, `00`x5 | 19 B = 3 B `00` + 16 B intervening slot |
| #24 | #23 `Offset` U @0x2a3b68 | `Address` U @0x2a3b78 len7 | #25 `DCVS\%s` A @0x2a3b98 | 4 B, `00`x4 | 18 B = 2 B `00` + 16 B intervening slot |
| #41 | #40 `PILActivation` A @0x2a3cd0 | `SleepMode` A @0x2a3ce0 len9 | #42 `DisableICG` A @0x2a3cf8 | 3 B, `00`x3 | 15 B = 7 B `00` + 8 B `A6x` slot (§3) |

## 1. Windows `[entryStart-32, entryEnd+64)` — segments covering every byte

### #22 `FlushTLBOnEverySubmit` — start 0x2a3b40, storedEnd 0x2a3b55, window `[0x2a3b20,0x2a3b95)` 117 B

First segment `ruptsActive` † is window-tail of `VertexFetchInterruptsActive`
@0x2a3b10 (left-edge truncation). Raw hex:
`72757074734163746976650000000000456e61626c6554726173680000000000466c757368544c424f6e45766572795375626d69740000000a0000000000000020002c000a0000004f006600660073006500740000000000410064006400720065007300730000002c000000000000002500690000`

| Offset | Class | Len | Content |
|---|---|---|---|
| 0x2a3b20 | A | 11 | `ruptsActive` † |
| 0x2a3b2b | Z | 5 | `00`x5 |
| 0x2a3b30 | A | 11 | `EnableTrash` (#21) |
| 0x2a3b3b | Z | 5 | `00`x5 |
| 0x2a3b40 | A | 21 | `FlushTLBOnEverySubmit` (#22) |
| 0x2a3b55 | Z | 3 | `00`x3 |
| 0x2a3b58 | U | 2 | `\x0a` (UTF-16LE LF) |
| 0x2a3b5a | Z | 6 | `00`x6 |
| 0x2a3b60 | U | 6 | ` ,\x0a` (space, comma, LF; 3 U chars) |
| 0x2a3b66 | Z | 2 | `00`x2 |
| 0x2a3b68 | U | 12 | `Offset` (#23) |
| 0x2a3b74 | Z | 4 | `00`x4 |
| 0x2a3b78 | U | 14 | `Address` (#24) |
| 0x2a3b86 | Z | 2 | `00`x2 |
| 0x2a3b88 | U | 2 | `,` |
| 0x2a3b8a | Z | 6 | `00`x6 |
| 0x2a3b90 | U | 4 | `%i` |
| 0x2a3b94 | Z | 1 | `00`x1 (window ends 0x2a3b95) |

No `B` runs; non-printable = `Z` zeros + `0x0a` in U pairs only.

### #24 `Address` — start 0x2a3b78, storedEnd 0x2a3b86, window `[0x2a3b58,0x2a3bc6)` 110 B

First segments are the #22 intervening slot (§2). Last segment
`AlgMinClampPst` † truncated by window end (full run @0x2a3bb8 len17).
Raw hex:
`0a0000000000000020002c000a0000004f006600660073006500740000000000410064006400720065007300730000002c000000000000002500690000000000444356535c257300416c674d6178436c616d7050737461746500000000000000416c674d696e436c616d70507374`

| Offset | Class | Len | Content |
|---|---|---|---|
| 0x2a3b58 | U | 2 | `\x0a` |
| 0x2a3b5a | Z | 6 | `00`x6 |
| 0x2a3b60 | U | 6 | ` ,\x0a` |
| 0x2a3b66 | Z | 2 | `00`x2 |
| 0x2a3b68 | U | 12 | `Offset` (#23) |
| 0x2a3b74 | Z | 4 | `00`x4 |
| 0x2a3b78 | U | 14 | `Address` (#24) |
| 0x2a3b86 | Z | 2 | `00`x2 |
| 0x2a3b88 | U | 2 | `,` |
| 0x2a3b8a | Z | 6 | `00`x6 |
| 0x2a3b90 | U | 4 | `%i` |
| 0x2a3b94 | Z | 4 | `00`x4 |
| 0x2a3b98 | A | 7 | `DCVS\%s` (#25) |
| 0x2a3b9f | Z | 1 | `00`x1 |
| 0x2a3ba0 | A | 17 | `AlgMaxClampPstate` (#26) |
| 0x2a3bb1 | Z | 7 | `00`x7 |
| 0x2a3bb8 | A | 14 | `AlgMinClampPst` † (to window end 0x2a3bc6) |

No `B` runs; non-printable = `Z` zeros + `0x0a` in U pairs only.

### #41 `SleepMode` — start 0x2a3ce0, storedEnd 0x2a3ce9, window `[0x2a3cc0,0x2a3d29)` 105 B

Window starts exactly at `PILRegistration` @0x2a3cc0; last segment `E` † is
first char of `EnableFallbackToDisableSecureMode` @0x2a3d28.
Raw hex:
`50494c526567697374726174696f6e0050494c41637469766174696f6e000000536c6565704d6f646500000000000000413678000000000044697361626c6549434700000000000044697361626c65476d7543470000000044697361626c65476d7541434400000045`

| Offset | Class | Len | Content |
|---|---|---|---|
| 0x2a3cc0 | A | 15 | `PILRegistration` (#39) |
| 0x2a3ccf | Z | 1 | `00`x1 |
| 0x2a3cd0 | A | 13 | `PILActivation` (#40) |
| 0x2a3cdd | Z | 3 | `00`x3 |
| 0x2a3ce0 | A | 9 | `SleepMode` (#41) |
| 0x2a3ce9 | Z | 7 | `00`x7 |
| 0x2a3cf0 | A | 3 | `A6x` (§3) |
| 0x2a3cf3 | Z | 5 | `00`x5 |
| 0x2a3cf8 | A | 10 | `DisableICG` (#42) |
| 0x2a3d02 | Z | 6 | `00`x6 |
| 0x2a3d08 | A | 12 | `DisableGmuCG` (#43) |
| 0x2a3d14 | Z | 4 | `00`x4 |
| 0x2a3d18 | A | 13 | `DisableGmuACD` (#44) |
| 0x2a3d25 | Z | 3 | `00`x3 |
| 0x2a3d28 | A | 1 | `E` † (to window end 0x2a3d29) |

No `B` runs; non-printable = `Z` zeros only.

## 2. Fragment reconstruction: prev/next (live re-verified) + exact gaps

All prev/next/anomaly strings below re-verified live at their GPU10 offsets
(byte-equal, §5). `prevEnd->anomStart` is terminator+pad only (all zeros,
no intervening slot) in every case — the anomaly break is never on the
prev side. `anomEnd->nextStart` = anomaly terminator/pad zeros to its own
`slotEnd`, plus exactly one intervening slot before next start.

**#22** (`FlushTLBOnEverySubmit` A @0x2a3b40, slot `align8(21+1)`=0x18,
slotEnd 0x2a3b58):
- Prev #21 `EnableTrash` A @0x2a3b30, storedEnd 0x2a3b3b, slotEnd 0x2a3b40.
  Gap prevEnd→anomStart = **5 B**, hex `0000000000` (`00`x5 = NUL+4 pad).
- Next #23 `Offset` U @0x2a3b68. Gap anomEnd(0x2a3b55)→nextStart = **19 B**,
  hex `0000000a0000000000000020002c000a000000` = 3 B `00`x3 to slotEnd
  0x2a3b58 + intervening slot `[0x2a3b58,0x2a3b68)` **16 B** hex
  `0a0000000000000020002c000a000000` = U `\x0a` @0x2a3b58 (2 B) + `00`x6
  @0x2a3b5a + U ` ,\x0a` @0x2a3b60 (6 B: `2000 2c00 0a00`) + `00`x2 @0x2a3b66.
  Two <4-char UTF-16LE fragments; no >=4 run, no other bytes.

**#24** (`Address` U @0x2a3b78, stored 14 B, slot `align8(2*7+2)`=0x10,
slotEnd 0x2a3b88):
- Prev #23 `Offset` U @0x2a3b68, storedEnd 0x2a3b74, slotEnd 0x2a3b78.
  Gap prevEnd→anomStart = **4 B**, hex `00000000` (`00`x4 = UTF-16LE
  NUL 2 B + pad 2 B).
- Next #25 `DCVS\%s` A @0x2a3b98. Gap anomEnd(0x2a3b86)→nextStart = **18 B**,
  hex `00002c000000000000002500690000000000` = 2 B `00`x2 to slotEnd
  0x2a3b88 + intervening slot `[0x2a3b88,0x2a3b98)` **16 B** hex
  `2c000000000000002500690000000000` = U `,` @0x2a3b88 (2 B) + `00`x6
  @0x2a3b8a + U `%i` @0x2a3b90 (4 B: `2500 6900`) + `00`x4 @0x2a3b94.
  Two <4-char UTF-16LE fragments; no >=4 run, no other bytes.
  (GPU10 delta #24→#25 is 0x20 vs slot 0x10: 0x10 own slot + 0x10 this slot.)

**#41** (`SleepMode` A @0x2a3ce0, slot `align8(9+1)`=0x10, slotEnd 0x2a3cf0):
- Prev #40 `PILActivation` A @0x2a3cd0, storedEnd 0x2a3cdd, slotEnd 0x2a3ce0.
  Gap prevEnd→anomStart = **3 B**, hex `000000` (`00`x3 = NUL+2 pad).
- Next #42 `DisableICG` A @0x2a3cf8. Gap anomEnd(0x2a3ce9)→nextStart =
  **15 B**, hex `000000000000004136780000000000` = 7 B `00`x7 to slotEnd
  0x2a3cf0 + intervening slot `[0x2a3cf0,0x2a3cf8)` **8 B** (§3).

## 3. `A6x` slot at #41 (verbatim)

Intervening slot `[0x2a3cf0,0x2a3cf8)`, 8 B, hex `4136780000000000`:
literal bytes `b"A6x\x00\x00\x00\x00\x00"` — ASCII printable run `A6x`
(len 3, encoding class **A**, <4 so invisible to GPU10 >=4 extraction)
@0x2a3cf0 + zero run `00`x5 @0x2a3cf3..0x2a3cf7. It occupies exactly one
8-aligned slot between `SleepMode` slotEnd 0x2a3cf0 and `DisableICG`
@0x2a3cf8, explaining delta 0x18 vs `SleepMode` slot 0x10. No UTF-16LE
reading applies (bytes are single-width ASCII + zero pad).

## 4. Gaps / limits

- No unaccounted gap bytes: prev-side gaps are all-zero terminator/pad
  (5/4/3 B); anomaly→next gaps decompose exactly as own-slot remainder
  (3/2/7 B zeros) + one intervening slot (16/16/8 B, bytes quoted §2/§3).
- Fragment semantics (`\n`, ` ,\n`, `,`, `%i`, `A6x`) are quoted as raw
  bytes/classes only — strings-only adjacency, no header/pointer/format-
  string claim (caps: no disassembler). Whether the intervening slots are
  retired/short property names or format fragments is not decided here.

## 5. Harness

`scripts/test-gpu11dcvsspots1.py` (stdlib only, `nice -n 10`, <=30s/run):
live sys size/sha spot (2875504, `02b3e5ab...` MATCH); live byte-equal
re-verification of anomaly + prev/next strings at GPU10 offsets
(#21/#22/#23, #23/#24/#25, #40/#41/#42); exact gap asserts (prevEnd→anomStart
5/4/3 B all-zero hex; anomEnd→nextStart 19/18/15 B with verbatim hex;
intervening slots 16/16/8 B verbatim hex + segment tuples incl. U `\x0a`,
U ` ,\x0a`, U `,`, U `%i`, A `A6x`); window segment asserts for the three
`[start-32,end+64)` windows (coverage = window length, all key segments,
no `B` runs); `A6x` literal slot assert; this audit's tokens (verdict, sha,
offsets, gaps, hex). `--seed` flips `02b3e5ab` sha prefix in a tmp copy of
this audit under `tmp/phase-gpu11dcvsspots1/` -> FAIL rc1 (expected).
Scratch self-cleaned in all modes; post-cleanup default run PASS rc0 with
scratch absent. Logs: `logs/phase-gpu11dcvsspots1-census.log`,
`logs/phase-gpu11dcvsspots1-harness.log`,
`logs/phase-gpu11dcvsspots1-harness-seed.log`,
`logs/phase-gpu11dcvsspots1-harness-postcleanup.log`.
