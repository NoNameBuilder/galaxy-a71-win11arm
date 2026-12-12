# HDR5TIMING1 audit — hdr5 (AMS646UJ01) timing vs hdr3 in stock DisplayDxe.efi

Lane HDR5TIMING1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-hdr5timing1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `HDR4TIMING1-AUDIT.md` (block-locate method + compare format, hdr4 block `[235034,239219)`, 42 same/2 differ vs hdr3: `DSIBitClockFrequency` 1176500000↔1200000000, `DSITimingCLKPostValue` 0x0F↔0x10), `HDR3TIMING1-AUDIT.md` (hdr3 values verbatim, block `[230033,234218)`), `PANELDESC1-AUDIT.md` (hdr5 body5 @239958, PanelDescription open tag 240029/close hit 240100, `1080x2400` @240082).

**VERDICT: HDR5TIMING-COMPARED** — hdr5 block `[239958,244143)` (4185B, same length as hdr3/hdr4) carries `HorizontalActive=1080` @240181 and `VerticalActive=2400` @240636. Timing compare (§2): vs hdr3 **42 same / 2 differ** across 44 timing tags (18 core + 26 DSITiming*); differs are `DSIBitClockFrequency` (hdr3 `1176500000` vs hdr5 `1200000000`) and `DSITimingCLKPostValue` (hdr3 `0x0F` vs hdr5 `0x10`) — the same 2 tags as hdr4 vs hdr3. Vs hdr4: **44 same / 0 differ** on timing tags (hdr5 timing = hdr4 timing exactly); only whole-block differing pair is identity `PanelName` (`AMS667UK01` vs `AMS646UJ01`), not a timing tag.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`HDR5TIMING_BLOCK_START=239958 HDR5TIMING_BLOCK_END=244143 HDR5TIMING_BLOCK_LEN=4185`
`HDR5TIMING_CORE_TAGS=18 HDR5TIMING_DSITIMING_PAIRS=26 HDR5TIMING_TIMING_TAGS=44`
`HDR5TIMING_SAME=42 HDR5TIMING_DIFFER=2 HDR5TIMING_VS4_SAME=44 HDR5TIMING_VS4_DIFFER=0`
`HDR5TIMING_PANELNAME_TAG=239996 HDR5TIMING_PANELNAME_AT=240007 HDR5TIMING_PANELNAME_VAL=AMS646UJ01`
`HDR5TIMING_HACT_VAL=240181 HDR5TIMING_VACT_VAL=240636`
`HDR5TIMING_1080_AT=240082,240181 HDR5TIMING_2400_AT=240087,240636,242158,242203`
`HDR5TIMING_DIFF_BITCLOCK=1176500000vs1200000000 HDR5TIMING_DIFF_CLKPOST=0Fvs10`

## 1. Live binary + hdr5 block bounds + timing tags

Tree binary (HDR4TIMING1 §1 / PANELDESC1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Block-start method (task-specified, HDR4TIMING1 symmetry): nearest `<?xml` at/before the 240082 PanelDescription hit. Whole-binary `<?xml` ×6 live @ `211892,224460,230033,235034,239958,244854`; `max(xml ≤ 240082) = 239958`. Block end = open#5 `<DSIInitSequence>` @244143 (DSIXML1/PANELDESC1 opens re-verified in harness). Span `[239958,244143)`, length **4185** — identical length to hdr3 `[230033,234218)` and hdr4 `[235034,239219)`, start delta +9925 vs hdr3 / +4924 vs hdr4.

Hdr5 first-hit re-verification (PANELDESC1 body5): `1080` @240082 lies inside `<PanelDescription>` value (open tag @240029, close hit 240100; PANELDESC1 §2 row 5). ±32B context `d[240082-32 : 240082+32]` (64B, verbatim):

```
240082±32 ` Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescripti`
```

Method: parse `<Tag attrs>value</Tag>` pairs in `[239958,244143)` at true file offsets (tag offset = `<` of open tag; value offset = first value byte), same method as HDR4TIMING1 §1. Core timing = `Horizontal*`/`Vertical*` (14) + `DSIRefreshRate` + `DSIBitClockFrequency` + `DSITEvSyncStartPos`/`DSITEvSyncInitVal` (2) = **18 rows**. Hdr5 `1080` hits in block: 240082,240181; `2400` hits: 240087,240636,242158,242203 (mirror of hdr3/hdr4's 2+4, §2 owners below).

`DSITiming*` pairs in hdr5 (26 tags = 13 `*Override` all `True` + 13 `*Value`, compact; value offsets): `DSITimingCLKZeroValue=0x27` @243151, `DSITimingCLKPrepareValue=0x0A` @243222, `DSITimingCLKTrailValue=0x0A` @243294, `DSITimingHSExitValue=0x27` @243362, `DSITimingHSZeroValue=0x25` @243428, `DSITimingHSPrepareValue=0x0A` @243497, `DSITimingHSTrailValue=0x0B` @243567, `DSITimingHSRequestValue=`0x07 `` @243637, `DSITimingTASureValue=`0x00 `` @243707, `DSITimingTAGoValue=0x02` @243772, `DSITimingTAGetValue=0x04` @243835, `DSITimingCLKPreValue=0x3B` @244040, `DSITimingCLKPostValue=0x10` @244107 (value offsets; overrides `True` at CLKZero/Prepare/Trail, HSExit/Zero/Prepare/Trail/Request, TASure/Go/Get, CLKPre/Post). Note `0x07 `/`0x00 ` carry a trailing space before the close tag, verbatim as in hdr3/hdr4.

## 2. Compare table hdr3 vs hdr5 (per timing tag); vs hdr4 subset

Values quoted verbatim both sides. `same` = byte-identical value text.

| tag | hdr3 value (val @) | hdr5 value (val @) | verdict |
|---|---|---|---|
| HorizontalActive | 1080 (230256) | 1080 (240181) | same |
| HorizontalFrontPorch | 120 (230321) | 120 (240246) | same |
| HorizontalBackPorch | 122 (230388) | 122 (240313) | same |
| HorizontalSyncPulse | 121 (230454) | 121 (240379) | same |
| HorizontalSyncSkew | 0 (230519) | 0 (240444) | same |
| HorizontalLeftBorder | 0 (230583) | 0 (240508) | same |
| HorizontalRightBorder | 0 (230650) | 0 (240575) | same |
| VerticalActive | 2400 (230711) | 2400 (240636) | same |
| VerticalFrontPorch | 248 (230767) | 248 (240692) | same |
| VerticalBackPorch | 16 (230825) | 16 (240750) | same |
| VerticalSyncPulse | 2 (230881) | 2 (240806) | same |
| VerticalSyncSkew | 0 (230935) | 0 (240860) | same |
| VerticalTopBorder | 0 (230989) | 0 (240914) | same |
| VerticalBottomBorder | 0 (231047) | 0 (240972) | same |
| DSIRefreshRate | 0x3C0000 (231757) | 0x3C0000 (241682) | same |
| DSIBitClockFrequency | 1176500000 (231821) | 1200000000 (241746) | DIFFER |
| DSITEvSyncStartPos | 2400 (232233) | 2400 (242158) | same |
| DSITEvSyncInitVal | 2400 (232278) | 2400 (242203) | same |
| DSITimingCLKZeroValue | 0x27 (233226) | 0x27 (243151) | same |
| DSITimingCLKPostValue | 0x0F (234182) | 0x10 (244107) | DIFFER |

Remaining 11 `DSITiming*Value` tags + all 13 `DSITiming*Override` (=`True` both sides) same — compact (tag: hdr3=hdr5): CLKZeroValue 0x27, CLKPrepareValue 0x0A, CLKTrailValue 0x0A, HSExitValue 0x27, HSZeroValue 0x25, HSPrepareValue 0x0A, HSTrailValue 0x0B, HSRequestValue `0x07 `, TASureValue `0x00 `, TAGoValue 0x02, TAGetValue 0x04, CLKPreValue 0x3B (12 same; +CLKPost differ = 13 values, 25/26 DSITiming* tags same counting overrides).

Counts vs hdr3: core 18 = **17 same / 1 differ** (`DSIBitClockFrequency`); DSITiming* 26 = **25 same / 1 differ** (`DSITimingCLKPostValue`). Total timing 44 = **42 same / 2 differ**. Whole-block pair census (65 `<Tag>value</Tag>` pairs each side, harness-checked in §3): only 3 tags differ by value at all — the 2 timing differs above plus `PanelName` (`AMB667UM06` @230082 vs `AMS646UJ01` @240007, identity, not timing). No tag present on one side only.

Vs hdr4 subset (≤5 stated): **0 timing differs** — hdr5 = hdr4 on all 44 timing tags, including both clock-class tags (`DSIBitClockFrequency=1200000000`, `DSITimingCLKPostValue=0x10` both sides). Whole-block vs hdr4: exactly 1 differing tag, `PanelName` (`AMS667UK01` @235083 vs `AMS646UJ01` @240007). So hdr5 timing profile is hdr4's, not hdr3's, on the 2 clock tags.

Hdr5 hit owners (mirror HDR3TIMING1 §2): `1080` @240082 PanelDescription (value text, paired 2400 @240087), @240181 HorizontalActive; `2400` @240087 PanelDescription, @240636 VerticalActive, @242158 DSITEvSyncStartPos, @242203 DSITEvSyncInitVal. No hit ownerless.

## 3. Gaps

(a) Strings scope only (caps): `DSIRefreshRate=0x3C0000`, `DSIBitClockFrequency` hex/decimal text and `DSITiming*` hex values quoted verbatim, not decoded — no selection/replay semantics claimed. (b) Compare is by value text of parsed `<Tag>value</Tag>` pairs in each block; attribute text (e.g. `units=`) not compared — offsets in §1/§2 are full-block coordinates, stated as method. (c) `PanelName` differs by design (different panel); excluded from timing counts, named here so whole-block censuses (3 vs hdr3, 1 vs hdr4) are not mistaken for timing differs.

**VERDICT: HDR5TIMING-COMPARED** — sha MATCH (§1), hdr5 block `[239958,244143)` via nearest-`<?xml`-before-240082 method + ±32B PanelDescription context (§1), HActive=1080/VActive=2400 (§1), vs hdr3 42 same / 2 differ timing table with both values quoted and vs hdr4 44 same / 0 differ (§2); gaps (a)–(c) above.

## 4. Harness

`scripts/test-hdr5timing1.py` (stdlib only, ≤30s): live re-extract asserts §1–§2 actuals — size/sha MATCH, `<?xml` ×6 + nearest-before-240082 = 239958, block bounds `[239958,244143)` len4185, 18 core tag/value/offset triples exact in hdr5, hdr3 + hdr4 core triples exact (reference), per-tag same/differ verdicts vs hdr3 (42/2 timing, 17/1 core, 25/1 DSITiming*, CLKPost+BitClock differs) and vs hdr4 (44/0 timing), 26 DSITiming* tags (13 Override=True + 13 values exact) all three blocks, whole-block 65-pair census (vs hdr3 exactly 3 differing tags incl PanelName; vs hdr4 exactly 1, PanelName only), hdr5 `1080`/`2400` hit offsets + owners-via-value-spans, ±32B context @240082 exact and quoted, audit compare-table rows present, audit machine tokens. `--seed` flips `HDR5TIMING-COMPARED`→`HDR5TIMING-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-hdr5timing1/` self-cleaned + verified absent every run. Logs: `logs/phase-hdr5timing1-harness.log`, `logs/phase-hdr5timing1-seed.log`, `logs/phase-hdr5timing1-harness-postclean.log`, `logs/phase-hdr5timing1-cleanup.log`.
