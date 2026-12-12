# REFRESHTAGS1 audit — DSIRefreshRate values in hdr3–hdr6 blocks, stock DisplayDxe.efi

Lane REFRESHTAGS1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-refreshtags1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `REFRESHCLK1-AUDIT.md` (hdr3 tag @231741 / value @231757 `0x3C0000`; `RefreshRate` CI ×2 @231745,231770 in hdr3 block; §2 census), `HDR3TIMING1-AUDIT.md` (§1 method: parse `<Tag attrs>value</Tag>` at true file offsets, tag @ = `<`, value @ = first value byte; hdr3 span `[230033,234218)`), `HDR6TIMING1-AUDIT.md` (hdr6 span `[244854,249037)`; hdr6 `DSIRefreshRate=0x3C0000` @246576).

**VERDICT: REFRESHTAGS-VALUES-NAMED** — binary sha **MATCH** (§1), whole-binary ASCII `DSIRefreshRate` census ×13 = 6 tag pairs + 1 standalone name (§1), per-body values named (§2 table: hdr3/hdr4/hdr5/hdr6 all `0x3C0000`), distinct value strings ×2 with equal hex-integer parse (§3). Gaps (§4): no unit/semantics decoded from the hex text; pre-hdr3/standalone hits labelled by preceding-`<?xml`/position only, formal spans given only for hdr3–hdr6.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`REFRESHTAGS_HITS=13 REFRESHTAGS_HIT_AT=213712,213737,226161,226186,231742,231767,236743,236768,241667,241692,246561,246586,255788`
`REFRESHTAGS_PAIRS=6 REFRESHTAGS_STANDALONE=1`
`REFRESHTAGS_HDR3_BLOCK=230033..234218 REFRESHTAGS_HDR4_BLOCK=235034..239219 REFRESHTAGS_HDR5_BLOCK=239958..244143 REFRESHTAGS_HDR6_BLOCK=244854..249037`
`REFRESHTAGS_HDR3_TAG=231741 REFRESHTAGS_HDR3_VAL_AT=231757 REFRESHTAGS_HDR3_VAL=0x3C0000`
`REFRESHTAGS_HDR4_TAG=236742 REFRESHTAGS_HDR4_VAL_AT=236758 REFRESHTAGS_HDR4_VAL=0x3C0000`
`REFRESHTAGS_HDR5_TAG=241666 REFRESHTAGS_HDR5_VAL_AT=241682 REFRESHTAGS_HDR5_VAL=0x3C0000`
`REFRESHTAGS_HDR6_TAG=246560 REFRESHTAGS_HDR6_VAL_AT=246576 REFRESHTAGS_HDR6_VAL=0x3C0000`
`REFRESHTAGS_DISTINCT=0x3C0000,0x3c0000 REFRESHTAGS_DISTINCT_INT=3932160`

## 1. Live binary + whole-binary census (no drift on hdr3 anchor)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline; spot prefix `d4c6d9b0…c1dde6` matches full token).

Census method: exact ASCII byte search `DSIRefreshRate` over whole binary (no case folding), advancing 1B per hit. Actuals: **×13** @ `213712,213737,226161,226186,231742,231767,236743,236768,241667,241692,246561,246586,255788`. Hdr3 re-verify vs REFRESHCLK1: pair tag @231741, value `0x3C0000` @231757 — **MATCH, no drift** (REFRESHCLK1 §2; the `RefreshRate` CI offsets 231745,231770 quoted there are the `+3` substring offsets inside the two `DSIRefreshRate` name runs @231742,231767 here — same pair, different needle start).

Whole-binary tag-pair parse (HDR3TIMING1 §1 method, `<DSIRefreshRate>value</DSIRefreshRate>`, no attributes on this tag): **×6** pairs. The 13th hit @255788 is not a pair (§2 last row).

## 2. Per-hit value runs + ±32B context runs + owner block

Owner method: containment in the given half-open span table hdr3 `[230033,234218)`, hdr4 `[235034,239219)`, hdr5 `[239958,244143)`, hdr6 `[244854,249037)` (hit offset inside `[lo,hi)` ⇒ that block). Hits inside no hdr3–hdr6 span are labelled outside, sub-labelled by nearest preceding `<?xml` (HDR6TIMING1 §1 method; live `<?xml` ×6 @211892,224460,230033,235034,239958,244854) or, for @255788, standalone position after hdr6 end. Context method: window `d[hit-32 : hit+32]` (64B), printable runs `[\x20-\x7e]{4,}` in that window (≤4/hit — actual ×1 per hit, runs below verbatim, run text may be window-truncated at either edge):

```
213712 ±32 @213680 `/DSILowPowerModeInBLLP>        <DSIRefreshRate>0x3c0000</DSIRefr`
213737 ±32 @213705 `      <DSIRefreshRate>0x3c0000</DSIRefreshRate>    </Group>     `
226161 ±32 @226129 `s units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr`
226186 ±32 @226154 `anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSICmdSwapInter`
231742 ±32 @231710 `s units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr`
231767 ±32 @231735 `anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq`
236743 ±32 @236711 `s units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr`
236768 ±32 @236736 `anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq`
241667 ±32 @241635 `s units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr`
241692 ±32 @241660 `anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq`
246561 ±32 @246529 `s units="integer">4</DSILanes> <DSIRefreshRate>0x3C0000</DSIRefr`
246586 ±32 @246554 `anes> <DSIRefreshRate>0x3C0000</DSIRefreshRate> <DSIBitClockFreq`
255788 ±32 @255788 `DSIRefreshRate`
```

Per-body table (open-hit / close-hit name offsets; value run verbatim per pair):

| body | owner basis | name hits (open, close) | tag @ | value @ | value run (verbatim) |
|---|---|---|---|---|---|
| pre-hdr3 `<?xml` @211892 block | outside hdr3–hdr6 spans; nearest preceding `<?xml` @211892 | 213712, 213737 | 213711 | 213727 | `<DSIRefreshRate>0x3c0000</DSIRefreshRate>` |
| pre-hdr3 `<?xml` @224460 block | outside hdr3–hdr6 spans; nearest preceding `<?xml` @224460 | 226161, 226186 | 226160 | 226176 | `<DSIRefreshRate>0x3C0000</DSIRefreshRate>` |
| hdr3 `[230033,234218)` | inside span | 231742, 231767 | 231741 | 231757 | `<DSIRefreshRate>0x3C0000</DSIRefreshRate>` |
| hdr4 `[235034,239219)` | inside span | 236743, 236768 | 236742 | 236758 | `<DSIRefreshRate>0x3C0000</DSIRefreshRate>` |
| hdr5 `[239958,244143)` | inside span | 241667, 241692 | 241666 | 241682 | `<DSIRefreshRate>0x3C0000</DSIRefreshRate>` |
| hdr6 `[244854,249037)` | inside span | 246561, 246586 | 246560 | 246576 | `<DSIRefreshRate>0x3C0000</DSIRefreshRate>` |
| standalone @255788 | outside all spans (after hdr6 end 249037); no `<…>` pair | 255788 only | — none — | — none — | — none: NUL-terminated name bytes `DSIRefreshRate\x00…`, no `=`/value run — |

So hdr3=hdr4=hdr5=hdr6=`0x3C0000` byte-identical; the @224460 pre-hdr3 pair matches them; only the @211892 pair differs in text case (`0x3c0000`, lowercase `c`). The @255788 hit is a bare name-table entry (next run `DSIDynamicRefreshRates` follows in the same table region), not a timing-tag value — it carries no value run and is excluded from the distinct-value list in §3.

## 3. Value structure — distinct strings + numeric parse

Pair values (×6, §2): `0x3C0000` ×5 (hdr3, hdr4, hdr5, hdr6, @224460-block), `0x3c0000` ×1 (@211892-block).

Distinct value strings (actuals, sorted): `0x3C0000`, `0x3c0000` — **×2 distinct**, differing only in hex-digit case (`C` vs `c`).

Numeric parse per distinct value (Python `int(value, 16)`, stated computation):

| distinct value | parse | hex int | decimal int |
|---|---|---|---|
| `0x3C0000` | `int("0x3C0000", 16)` | `0x3C0000` | 3932160 |
| `0x3c0000` | `int("0x3c0000", 16)` | `0x3C0000` | 3932160 |

Both parse to the same integer **3932160** (hex digits are case-insensitive); the case difference is textual only. Hdr3 re-verify (task item 3): live hdr3 value string `0x3C0000` @231757, parse 3932160 — **MATCH REFRESHCLK1** (`REFRESHCLK_DSIREFRESHRATE_VAL=0x3C0000 REFRESHCLK_DSIREFRESHRATE_VAL_AT=231757`), no drift headline.

Format note (structure only): each distinct value is `0x` + 6 hex digits, 8 chars total, no trailing space, no attributes on the tag.

## 4. Gaps

(a) Hex-integer parse (§3) is arithmetic on the quoted text only — no refresh-unit semantics (Hz / fixed-point / divisor) claimed; strings-only scope (REFRESHCLK1 §4a, HDR3TIMING1 §4b pattern). (b) Formal `[lo,hi)` spans exist in the task table only for hdr3–hdr6; the two pre-hdr3 pairs are owned by nearest-preceding-`<?xml` labelling (§2), not by a proved span end, and @255788 by exclusion/position — no hdr1/hdr2 span or body numbering claimed. (c) Open/close name hits of one pair share one value run (§2); hit count ×13 is a name-run census, pair count is ×6 — neither is a panel count.

**VERDICT: REFRESHTAGS-VALUES-NAMED** — sha MATCH (§1), census ×13 actuals (§1), per-body table hdr3–hdr6 all `0x3C0000` + pre-hdr3/standalone accounted (§2), distinct values ×2 → 3932160 both, hdr3 MATCH REFRESHCLK1 (§3); gaps (a)–(c).

## 5. Harness

`scripts/test-refreshtags1.py` (stdlib only, ≤30s): live re-scan asserts §1–§3 actuals — size/sha MATCH, `DSIRefreshRate` ASCII census ×13 offsets exact, ×6 pair triples (tag @/value @/value) exact, per-block containment hdr3–hdr6 values `0x3C0000`, hdr3 re-verify vs REFRESHCLK1 (value @231757 + `RefreshRate` CI @231745,231770 in hdr3 block), ±32B window runs exact (×1/hit, ≤4) and quoted in audit, standalone @255788 has no pair + NUL after name, distinct values ×2 with `int(,16)=3932160` each, audit rows/tokens present. `--seed` flips `REFRESHTAGS-VALUES-NAMED`→`REFRESHTAGS-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-refreshtags1/` self-cleaned + verified absent every run. Logs: `logs/phase-refreshtags1-harness.log`, `logs/phase-refreshtags1-seed.log`, `logs/phase-refreshtags1-harness-postclean.log`, `logs/phase-refreshtags1-cleanup.log`.
