# HDR6TIMING1 audit — hdr6 (AMS670TA01) timing vs hdr3 in stock DisplayDxe.efi

Lane HDR6TIMING1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-hdr6timing1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `HDR4TIMING1-AUDIT.md` (block-locate + compare method exact), `HDR3TIMING1-AUDIT.md` (hdr3 values verbatim, block `[230033,234218)`), `PANELDESC1-AUDIT.md` (body6 owner/value: `1080x2400` @244978 nested in `PanelDescription` value, open hit 244926/close 244996), `DSIXML1-AUDIT.md` (body#6 open @249037, rows12, panel `AMS670TA01`).

**VERDICT: HDR6TIMING-COMPARED** — hdr6 block `[244854,249037)` (4183B, 2B shorter than hdr3's 4185B) carries `HorizontalActive=1080` @245077 and `VerticalActive=2400` @245532. Timing compare (§2): **40 same / 4 differ** across 44 timing tags (18 core + 26 DSITiming*); differs are `VerticalFrontPorch` (hdr3 `248` vs hdr6 `16`), `VerticalBackPorch` (hdr3 `16` vs hdr6 `2`), `DSIBitClockFrequency` (hdr3 `1176500000` vs hdr6 `1200000000`) and `DSITimingCLKPostValue` (hdr3 `0x0F` vs hdr6 `0x10`). Only other differing pair in the whole block is the identity `PanelName` (`AMB667UM06` vs `AMS670TA01`), not a timing tag.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`HDR6TIMING_BLOCK_START=244854 HDR6TIMING_BLOCK_END=249037 HDR6TIMING_BLOCK_LEN=4183`
`HDR6TIMING_CORE_TAGS=18 HDR6TIMING_DSITIMING_PAIRS=26 HDR6TIMING_TIMING_TAGS=44`
`HDR6TIMING_SAME=40 HDR6TIMING_DIFFER=4`
`HDR6TIMING_PANELNAME_TAG=244892 HDR6TIMING_PANELNAME_AT=244903 HDR6TIMING_PANELNAME_VAL=AMS670TA01`
`HDR6TIMING_HACT_VAL=245077 HDR6TIMING_VACT_VAL=245532`
`HDR6TIMING_1080_AT=244978,245077 HDR6TIMING_2400_AT=244983,245532,247052,247097`
`HDR6TIMING_DIFF_BITCLOCK=1176500000vs1200000000 HDR6TIMING_DIFF_CLKPOST=0Fvs10`
`HDR6TIMING_DIFF_VFRONTPORCH=248vs16 HDR6TIMING_DIFF_VBACKPORCH=16vs2`

## 1. Live binary + hdr6 block bounds + timing tags

Tree binary (HDR3TIMING1 §1 / PANELDESC1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Block-start method (HDR4TIMING1 §1, task-specified): nearest `<?xml` at/before the 244978 PanelDescription hit. Whole-binary `<?xml` ×6 live @ `211892,224460,230033,235034,239958,244854`; `max(xml ≤ 244978) = 244854`. Block end = open#6 `<DSIInitSequence>` @249037 (DSIXML1 §1 opens re-verified in harness). Span `[244854,249037)`, length **4183** — start delta +14821 vs hdr3 `[230033,234218)`; 2B shorter than hdr3/hdr4 (4185B): the two shorter vertical-porch values in §2 (`248`→`16`, `16`→`2`) shrink all later offsets by 1B then 2B (harness-checked triples, §2).

Hdr6 first-hit re-verification (PANELDESC1 body6): `1080` @244978 lies inside `<PanelDescription>` value (open tag @244925, close hit 244996; PANELDESC1 §2 row 6). ±32B context `d[244978-32 : 244978+32]` (64B, verbatim, 1 run):

```
244978±32 ` Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescripti`
```

Method: parse `<Tag attrs>value</Tag>` pairs in `[244854,249037)` at true file offsets (tag offset = `<` of open tag; value offset = first value byte), same method as HDR3TIMING1 §1 / HDR4TIMING1 §1. Core timing = `Horizontal*`/`Vertical*` (14) + `DSIRefreshRate` + `DSIBitClockFrequency` + `DSITEvSyncStartPos`/`DSITEvSyncInitVal` (2) = **18 rows** (§2 table). Hdr6 `1080` hits in block: 244978,245077; `2400` hits: 244983,245532,247052,247097 (2+4, mirror of hdr3/hdr4, §2 owners below).

`DSITiming*` pairs in hdr6 (26 tags = 13 `*Override` all `True` + 13 `*Value`, compact; value offsets): `DSITimingCLKZeroValue=0x27` @248045, `DSITimingCLKPrepareValue=0x0A` @248116, `DSITimingCLKTrailValue=0x0A` @248188, `DSITimingHSExitValue=0x27` @248256, `DSITimingHSZeroValue=0x25` @248322, `DSITimingHSPrepareValue=0x0A` @248391, `DSITimingHSTrailValue=0x0B` @248461, `DSITimingHSRequestValue=`0x07 `` @248531, `DSITimingTASureValue=`0x00 `` @248601, `DSITimingTAGoValue=0x02` @248666, `DSITimingTAGetValue=0x04` @248729, `DSITimingCLKPreValue=0x3B` @248934, `DSITimingCLKPostValue=0x10` @249001 (value offsets; overrides `True` at CLKZero/Prepare/Trail, HSExit/Zero/Prepare/Trail/Request, TASure/Go/Get, CLKPre/Post). Note `0x07 `/`0x00 ` carry a trailing space before the close tag, verbatim as in hdr3.

## 2. Compare table hdr3 vs hdr6 (per timing tag)

Values quoted verbatim both sides. `same` = byte-identical value text.

| tag | hdr3 value (val @) | hdr6 value (val @) | verdict |
|---|---|---|---|
| HorizontalActive | 1080 (230256) | 1080 (245077) | same |
| HorizontalFrontPorch | 120 (230321) | 120 (245142) | same |
| HorizontalBackPorch | 122 (230388) | 122 (245209) | same |
| HorizontalSyncPulse | 121 (230454) | 121 (245275) | same |
| HorizontalSyncSkew | 0 (230519) | 0 (245340) | same |
| HorizontalLeftBorder | 0 (230583) | 0 (245404) | same |
| HorizontalRightBorder | 0 (230650) | 0 (245471) | same |
| VerticalActive | 2400 (230711) | 2400 (245532) | same |
| VerticalFrontPorch | 248 (230767) | 16 (245588) | DIFFER |
| VerticalBackPorch | 16 (230825) | 2 (245645) | DIFFER |
| VerticalSyncPulse | 2 (230881) | 2 (245700) | same |
| VerticalSyncSkew | 0 (230935) | 0 (245754) | same |
| VerticalTopBorder | 0 (230989) | 0 (245808) | same |
| VerticalBottomBorder | 0 (231047) | 0 (245866) | same |
| DSIRefreshRate | 0x3C0000 (231757) | 0x3C0000 (246576) | same |
| DSIBitClockFrequency | 1176500000 (231821) | 1200000000 (246640) | DIFFER |
| DSITEvSyncStartPos | 2400 (232233) | 2400 (247052) | same |
| DSITEvSyncInitVal | 2400 (232278) | 2400 (247097) | same |
| DSITimingCLKZeroValue | 0x27 (233226) | 0x27 (248045) | same |
| DSITimingCLKPostValue | 0x0F (234182) | 0x10 (249001) | DIFFER |

Hdr6 values explicitly: `DSIBitClockFrequency=1200000000`, `DSITimingCLKPostValue=0x10` (vs hdr3 `1176500000` / `0x0F` above).

Remaining 11 `DSITiming*Value` tags + all 13 `DSITiming*Override` (=`True` both sides) same — compact (tag: hdr3=hdr6): CLKZeroValue 0x27, CLKPrepareValue 0x0A, CLKTrailValue 0x0A, HSExitValue 0x27, HSZeroValue 0x25, HSPrepareValue 0x0A, HSTrailValue 0x0B, HSRequestValue `0x07 `, TASureValue `0x00 `, TAGoValue 0x02, TAGetValue 0x04, CLKPreValue 0x3B (12 same; +CLKPost differ = 13 values, 25/26 DSITiming* tags same counting overrides).

Counts: core 18 = **15 same / 3 differ** (`VerticalFrontPorch`, `VerticalBackPorch`, `DSIBitClockFrequency`); DSITiming* 26 = **25 same / 1 differ** (`DSITimingCLKPostValue`). Total timing 44 = **40 same / 4 differ**. Whole-block pair census (65 `<Tag>value</Tag>` pairs each side, harness-checked in §4): only 5 tags differ by value at all — the 4 timing differs above plus `PanelName` (`AMB667UM06` @230082 vs `AMS670TA01` @244903, identity, not timing). No tag present on one side only.

Hdr6 hit owners: `1080` @244978 PanelDescription (value text, paired 2400 @244983), @245077 HorizontalActive; `2400` @244983 PanelDescription, @245532 VerticalActive, @247052 DSITEvSyncStartPos, @247097 DSITEvSyncInitVal. No hit ownerless.

## 3. Gaps

(a) Strings scope only (caps): `DSIRefreshRate=0x3C0000`, `DSIBitClockFrequency` hex/decimal text and `DSITiming*` hex values quoted verbatim, not decoded — no selection/replay semantics claimed. (b) Compare is by value text of parsed `<Tag>value</Tag>` pairs in each block; attribute text (e.g. `units=`) not compared — offsets in §1/§2 are full-block coordinates, stated as method. (c) `PanelName` differs by design (different panel); excluded from timing counts, named here so the whole-block 5-diff census is not mistaken for 5 timing differs.

**VERDICT: HDR6TIMING-COMPARED** — sha MATCH (§1), hdr6 block `[244854,249037)` via nearest-`<?xml`-before-244978 method + ±32B PanelDescription context (§1), HActive=1080/VActive=2400 (§1), 40 same / 4 differ timing table with both values quoted (§2); gaps (a)–(c) above.

## 4. Harness

`scripts/test-hdr6timing1.py` (stdlib only, ≤30s): live re-extract asserts §1–§2 actuals — size/sha MATCH, `<?xml` ×6 + nearest-before-244978 = 244854, block bounds `[244854,249037)` len4183, 18 core tag/value/offset triples exact in hdr6, hdr3 core triples exact, per-tag same/differ verdicts (40/4 timing, 15/3 core, 25/1 DSITiming*, CLKPost+BitClock+VFrontPorch+VBackPorch differs), 26 DSITiming* tags (13 Override=True + 13 values exact) both blocks, whole-block 65-pair census with exactly 5 differing tags (PanelName + 4 timing), hdr6 `1080`/`2400` hit offsets + owners-via-value-spans, ±32B context @244978 exact and quoted, audit compare-table rows present, audit machine tokens. `--seed` flips `HDR6TIMING-COMPARED`→`HDR6TIMING-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-hdr6timing1/` self-cleaned + verified absent every run. Logs: `logs/phase-hdr6timing1-harness.log`, `logs/phase-hdr6timing1-seed.log`, `logs/phase-hdr6timing1-harness-postclean.log`, `logs/phase-hdr6timing1-cleanup.log`.
