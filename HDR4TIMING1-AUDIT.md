# HDR4TIMING1 audit — hdr4 (AMS667UK01) timing vs hdr3 in stock DisplayDxe.efi

Lane HDR4TIMING1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-hdr4timing1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `HDR3TIMING1-AUDIT.md` (hdr3 18 core tags + 26 DSITiming* pairs, block `[230033,234218)`), `PANELDESC1-AUDIT.md` (hdr4 body4 @235034, PanelDescription open 235106/close 235176, `1080x2400` @235158), `PREOPEN3_1-AUDIT.md` §3 (hdr4 symmetry: `<?xml` @235034, PanelName val @235083, HActive val @235257, VActive val @235712, pre-open#4 window differs from pre-open#3 in 2B).

**VERDICT: HDR4TIMING-COMPARED** — hdr4 block `[235034,239219)` (4185B, same length as hdr3) carries `HorizontalActive=1080` @235257 and `VerticalActive=2400` @235712. Timing compare (§2): **42 same / 2 differ** across 44 timing tags (18 core + 26 DSITiming*); differs are `DSIBitClockFrequency` (hdr3 `1176500000` vs hdr4 `1200000000`) and `DSITimingCLKPostValue` (hdr3 `0x0F` vs hdr4 `0x10`). Only other differing pair in the whole block is the identity `PanelName` (`AMB667UM06` vs `AMS667UK01`), not a timing tag.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`HDR4TIMING_BLOCK_START=235034 HDR4TIMING_BLOCK_END=239219 HDR4TIMING_BLOCK_LEN=4185`
`HDR4TIMING_CORE_TAGS=18 HDR4TIMING_DSITIMING_PAIRS=26 HDR4TIMING_TIMING_TAGS=44`
`HDR4TIMING_SAME=42 HDR4TIMING_DIFFER=2`
`HDR4TIMING_PANELNAME_TAG=235072 HDR4TIMING_PANELNAME_AT=235083 HDR4TIMING_PANELNAME_VAL=AMS667UK01`
`HDR4TIMING_HACT_VAL=235257 HDR4TIMING_VACT_VAL=235712`
`HDR4TIMING_1080_AT=235158,235257 HDR4TIMING_2400_AT=235163,235712,237234,237279`
`HDR4TIMING_DIFF_BITCLOCK=1176500000vs1200000000 HDR4TIMING_DIFF_CLKPOST=0Fvs10`

## 1. Live binary + hdr4 block bounds + timing tags

Tree binary (HDR3TIMING1 §1 / PANELDESC1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Block-start method (task-specified, PREOPEN3_1 symmetry): nearest `<?xml` at/before the 235158 PanelDescription hit. Whole-binary `<?xml` ×6 live @ `211892,224460,230033,235034,239958,244854`; `max(xml ≤ 235158) = 235034`. Block end = open#4 `<DSIInitSequence>` @239219 (PREOPEN3_1 §1 opens re-verified in harness). Span `[235034,239219)`, length **4185** — identical length to hdr3 `[230033,234218)`, start delta +5001.

Hdr4 first-hit re-verification (PANELDESC1 body4): `1080` @235158 lies inside `<PanelDescription>` value (open tag @235105, close hit 235176; PANELDESC1 §2 row 4). ±32B context `d[235158-32 : 235158+32]` (64B, verbatim):

```
235158±32 ` Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescripti`
```

Method: parse `<Tag attrs>value</Tag>` pairs in `[235034,239219)` at true file offsets (tag offset = `<` of open tag; value offset = first value byte), same method as HDR3TIMING1 §1. Core timing = `Horizontal*`/`Vertical*` (14) + `DSIRefreshRate` + `DSIBitClockFrequency` + `DSITEvSyncStartPos`/`DSITEvSyncInitVal` (2) = **18 rows**. Hdr4 `1080` hits in block: 235158,235257; `2400` hits: 235163,235712,237234,237279 (mirror of hdr3's 2+4, §2 owners below).

`DSITiming*` pairs in hdr4 (26 tags = 13 `*Override` all `True` + 13 `*Value`, compact; value offsets): `DSITimingCLKZeroValue=0x27` @238227, `DSITimingCLKPrepareValue=0x0A` @238298, `DSITimingCLKTrailValue=0x0A` @238370, `DSITimingHSExitValue=0x27` @238438, `DSITimingHSZeroValue=0x25` @238504, `DSITimingHSPrepareValue=0x0A` @238573, `DSITimingHSTrailValue=0x0B` @238643, `DSITimingHSRequestValue=`0x07 `` @238713, `DSITimingTASureValue=`0x00 `` @238783, `DSITimingTAGoValue=0x02` @238848, `DSITimingTAGetValue=0x04` @238911, `DSITimingCLKPreValue=0x3B` @239116, `DSITimingCLKPostValue=0x10` @239183 (value offsets; overrides `True` at CLKZero/Prepare/Trail, HSExit/Zero/Prepare/Trail/Request, TASure/Go/Get, CLKPre/Post). Note `0x07 `/`0x00 ` carry a trailing space before the close tag, verbatim as in hdr3.

## 2. Compare table hdr3 vs hdr4 (per timing tag)

Values quoted verbatim both sides. `same` = byte-identical value text.

| tag | hdr3 value (val @) | hdr4 value (val @) | verdict |
|---|---|---|---|
| HorizontalActive | 1080 (230256) | 1080 (235257) | same |
| HorizontalFrontPorch | 120 (230321) | 120 (235322) | same |
| HorizontalBackPorch | 122 (230388) | 122 (235389) | same |
| HorizontalSyncPulse | 121 (230454) | 121 (235455) | same |
| HorizontalSyncSkew | 0 (230519) | 0 (235520) | same |
| HorizontalLeftBorder | 0 (230583) | 0 (235584) | same |
| HorizontalRightBorder | 0 (230650) | 0 (235651) | same |
| VerticalActive | 2400 (230711) | 2400 (235712) | same |
| VerticalFrontPorch | 248 (230767) | 248 (235768) | same |
| VerticalBackPorch | 16 (230825) | 16 (235826) | same |
| VerticalSyncPulse | 2 (230881) | 2 (235882) | same |
| VerticalSyncSkew | 0 (230935) | 0 (235936) | same |
| VerticalTopBorder | 0 (230989) | 0 (235990) | same |
| VerticalBottomBorder | 0 (231047) | 0 (236048) | same |
| DSIRefreshRate | 0x3C0000 (231757) | 0x3C0000 (236758) | same |
| DSIBitClockFrequency | 1176500000 (231821) | 1200000000 (236822) | DIFFER |
| DSITEvSyncStartPos | 2400 (232233) | 2400 (237234) | same |
| DSITEvSyncInitVal | 2400 (232278) | 2400 (237279) | same |
| DSITimingCLKZeroValue | 0x27 (233226) | 0x27 (238227) | same |
| DSITimingCLKPostValue | 0x0F (234182) | 0x10 (239183) | DIFFER |

Remaining 11 `DSITiming*Value` tags + all 13 `DSITiming*Override` (=`True` both sides) same — compact (tag: hdr3=hdr4): CLKZeroValue 0x27, CLKPrepareValue 0x0A, CLKTrailValue 0x0A, HSExitValue 0x27, HSZeroValue 0x25, HSPrepareValue 0x0A, HSTrailValue 0x0B, HSRequestValue `0x07 `, TASureValue `0x00 `, TAGoValue 0x02, TAGetValue 0x04, CLKPreValue 0x3B (12 same; +CLKPost differ = 13 values, 25/26 DSITiming* tags same counting overrides).

Counts: core 18 = **17 same / 1 differ** (`DSIBitClockFrequency`); DSITiming* 26 = **25 same / 1 differ** (`DSITimingCLKPostValue`). Total timing 44 = **42 same / 2 differ**. Whole-block pair census (65 `<Tag>value</Tag>` pairs each side, harness-checked in §3): only 3 tags differ by value at all — the 2 timing differs above plus `PanelName` (`AMB667UM06` @230082 vs `AMS667UK01` @235083, identity, not timing). No tag present on one side only.

Hdr4 hit owners (mirror HDR3TIMING1 §2, offsets +5001): `1080` @235158 PanelDescription (value text, paired 2400 @235163), @235257 HorizontalActive; `2400` @235163 PanelDescription, @235712 VerticalActive, @237234 DSITEvSyncStartPos, @237279 DSITEvSyncInitVal. No hit ownerless.

## 3. Gaps

(a) Strings scope only (caps): `DSIRefreshRate=0x3C0000`, `DSIBitClockFrequency` hex/decimal text and `DSITiming*` hex values quoted verbatim, not decoded — no selection/replay semantics claimed. (b) Compare is by value text of parsed `<Tag>value</Tag>` pairs in each block; attribute text (e.g. `units=`) not compared — offsets in §1/§2 are full-block coordinates, stated as method. (c) `PanelName` differs by design (different panel); excluded from timing counts, named here so the whole-block 3-diff census is not mistaken for 3 timing differs.

**VERDICT: HDR4TIMING-COMPARED** — sha MATCH (§1), hdr4 block `[235034,239219)` via nearest-`<?xml`-before-235158 method + ±32B PanelDescription context (§1), HActive=1080/VActive=2400 (§1), 42 same / 2 differ timing table with both values quoted (§2); gaps (a)–(c) above.

## 4. Harness

`scripts/test-hdr4timing1.py` (stdlib only, ≤30s): live re-extract asserts §1–§2 actuals — size/sha MATCH, `<?xml` ×6 + nearest-before-235158 = 235034, block bounds `[235034,239219)` len4185, 18 core tag/value/offset triples exact in hdr4, hdr3 core triples exact, per-tag same/differ verdicts (42/2 timing, 17/1 core, 25/1 DSITiming*, CLKPost+BitClock differs), 26 DSITiming* tags (13 Override=True + 13 values exact) both blocks, whole-block 65-pair census with exactly 3 differing tags (PanelName + 2 timing), hdr4 `1080`/`2400` hit offsets + owners-via-value-spans, ±32B context @235158 exact and quoted, audit compare-table rows present, audit machine tokens. `--seed` flips `HDR4TIMING-COMPARED`→`HDR4TIMING-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-hdr4timing1/` self-cleaned + verified absent every run. Logs: `logs/phase-hdr4timing1-harness.log`, `logs/phase-hdr4timing1-seed.log`, `logs/phase-hdr4timing1-harness-postclean.log`, `logs/phase-hdr4timing1-cleanup.log`.
