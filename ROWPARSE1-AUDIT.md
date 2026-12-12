# ROWPARSE1 audit — body#3 init-row first-byte classification in stock DisplayDxe.efi

Lane ROWPARSE1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-rowparse1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `BODY3ROWS1-AUDIT.md` (23-row table: offsets/lengths/first-4-tokens verbatim — primary source), `BODY3TAIL1-AUDIT.md` (tail boundary correction), `DSIXML1-AUDIT.md` (body boundaries).

**VERDICT: ROWPARSE-FIRSTBYTES-NAMED** — body#3 (`AMB667UM06`) 23 rows re-extracted live, count MATCH audit (§2). Distinct first bytes: `29`×19, `FF`×2, `05`×1, `FE`×1 (no semantic assigned beyond verbatim byte). Body#4 first-5 first-bytes `05,FF,29,29,29` — identical sequence/class to body#3 first-5 (§3).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`ROWPARSE_BODY3_OPEN=234218 ROWPARSE_BODY3_CLOSE=234517 ROWPARSE_BODY3_INNER=282 ROWPARSE_BODY3_ROWS=23`
`ROWPARSE_BODY3_HEXBYTES=94 ROWPARSE_FIRST_29=19 ROWPARSE_FIRST_FF=2 ROWPARSE_FIRST_05=1 ROWPARSE_FIRST_FE=1`
`ROWPARSE_BODY4_OPEN=239219 ROWPARSE_BODY4_FIRST5=05,FF,29,29,29 17+282+18+499+4185=5001`

## 1. Live binary + segment bounds (read live from BODY3ROWS1 §3)

Tree binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0…c1dde6` (full token above; no mismatch headline).

Opens re-verified `213822,228737,234218,239219,244143,249037`; closes `213856,228784,234517,239461,244379,249189`; `<?xml` `211892,224460,230033,235034,239958,244854`.

Segment bounds from BODY3ROWS1 §3 (BODY3TAIL1 §1/§3 re-attribution): open tag 17 `[234218,234235)`, **inner rows+LF 282 `[234235,234517)`**, close tag 18 `[234517,234535)`, post-close 499 `[234535,235034)`, next-header 4185 `[235034,239219)`; `17+282+18+499+4185=5001`. Correction to lane prompt wording: the 23 hex rows live in the **282B inner segment**, not the 499B segment — 499B is post-close `<DSITermSequence>`+code strings `[234535,235034)`, verified in harness. 4185B tail is body4 header region (BODY3TAIL1), not row area.

Row method (BODY3ROWS1 §1): inner=`[234235,234517)`; rows=non-empty lines split `\n`; tokens=whitespace-split 2-hex strings; row offset=`234235+Σ(len(line)+1)`.

## 2. Body#3 per-row first/second/len — 23 rows

| # | offset | first | second (register-addr candidate, quoted only) | len tokens |
|---|---|---|---|---|
| 1 | 234235 | `05` | `11` | 3 |
| 2 | 234244 | `FF` | `0A` | 2 |
| 3 | 234250 | `29` | `F0` | 4 |
| 4 | 234262 | `29` | `35` | 3 |
| 5 | 234271 | `29` | `F0` | 4 |
| 6 | 234283 | `29` | `2A` | 6 |
| 7 | 234301 | `29` | `2B` | 6 |
| 8 | 234319 | `29` | `F0` | 4 |
| 9 | 234331 | `29` | `FC` | 4 |
| 10 | 234343 | `29` | `E5` | 3 |
| 11 | 234352 | `29` | `ED` | 4 |
| 12 | 234364 | `29` | `F0` | 4 |
| 13 | 234376 | `29` | `FC` | 4 |
| 14 | 234388 | `29` | `F0` | 4 |
| 15 | 234400 | `29` | `53` | 3 |
| 16 | 234409 | `29` | `51` | 4 |
| 17 | 234421 | `29` | `F0` | 4 |
| 18 | 234433 | `29` | `F0` | 4 |
| 19 | 234445 | `29` | `B9` | 11 |
| 20 | 234478 | `29` | `F0` | 4 |
| 21 | 234490 | `FF` | `6E` | 2 |
| 22 | 234496 | `FE` | `00` | 4 |
| 23 | 234508 | `29` | `29` | 3 |

Distinct first-byte values: **`29`×19, `FF`×2, `05`×1, `FE`×1** = 23. Total hex bytes 94, lens `3,2,4,3,4,6,6,4,4,3,4,4,4,4,3,4,4,4,11,4,2,4,3` (range 2–11). Second-byte mode `F0`×8 (rows 3,5,8,12,14,17,18,20); second quoted as candidate only, no register semantic claimed (strings/parse caps).

## 3. Body#4 comparison spot — first 5 rows

Same method at open `239219` (DSIXML1 §2 body4 `AMS667UK01`, close 239461, inner 225B):

| # | offset | first | second | len |
|---|---|---|---|---|
| 1 | 239236 | `05` | `11` | 3 |
| 2 | 239245 | `FF` | `0A` | 2 |
| 3 | 239251 | `29` | `F0` | 4 |
| 4 | 239263 | `29` | `35` | 3 |
| 5 | 239272 | `29` | `F0` | 4 |

First-bytes: `05,FF,29,29,29` — **same class/sequence as body#3 first-5** (full first/second/len tuples identical, offset−5001). No different-class spot in first-5.

## 4. Harness

`scripts/test-rowparse1.py` (stdlib only, ≤30s): live re-extract asserts size/sha MATCH, opens/closes/xmls, BODY3-rows bounds/accounting `17+282+18+499+4185=5001` (post-close499 ≠ rows), 23 body3 rows (offset/first/second/len actuals §2), first-byte counts, hex sum 94, body4 first-5 actuals §3 + same-as-body3 check, audit machine tokens. `--seed` flips `ROWPARSE-FIRSTBYTES-NAMED`→`ROWPARSE-SEEDFLIP` in tmp copy under scratch → FAIL rc1 (expected). Scratch `tmp/phase-rowparse1/` self-cleaned + verified absent every run. Logs: `logs/phase-rowparse1-harness.log`, `logs/phase-rowparse1-seed.log`, `logs/phase-rowparse1-harness-postclean.log`, `logs/phase-rowparse1-cleanup.log`.

**VERDICT: ROWPARSE-FIRSTBYTES-NAMED** — per-row table §2, body4 spot §3. Gap/residual: first-byte replay semantics (`29`/`FF`/`05`/`FE`) not decoded; second byte quoted as candidate only; semantics out of strings/parse scope.
