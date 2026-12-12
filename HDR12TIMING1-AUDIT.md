# HDR12TIMING1 audit — hdr1 (VirtioDSI) + hdr2 (AMS622MR01) timing vs hdr3 in stock DisplayDxe.efi

Lane HDR12TIMING1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-hdr12timing1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `HDR4TIMING1-AUDIT.md` (block-locate method: nearest `<?xml` ≤ PanelDescription hit → block to its `<DSIInitSequence>` open), `HDR3TIMING1-AUDIT.md` (tag set + hdr3 values: 18 core + 26 DSITiming*, block `[230033,234218)`), `DSIXML1-AUDIT.md` (body#1 open @213822 rows1, body#2 open @228737 rows3, panels VirtioDSI/AMS622MR01; ALLPREFIX1 body#1/#2 prefix vs body#3 = 0/0 — inner-row fact, not revisited here), `PANELDESC1-AUDIT.md` (b1/b2 PanelDescription open hits @211971/@224532, values verbatim §1).

**VERDICT: HDR12TIMING-COMPARED** — hdr1 block `[211892,213822)` (1930B) carries `HorizontalActive=640` @212088 and `VerticalActive=480` @212455 (**both DIFFER vs hdr3** 1080/2400), `DSIBitClockFrequency` **ABSENT** and `DSITiming*` **ABSENT ×0** (no CLKPost). hdr2 block `[224460,228737)` (4277B) carries `HorizontalActive=1080` @224681 (**same as hdr3**) and `VerticalActive=1920` @225133 (**DIFFER vs hdr3** 2400), `DSIBitClockFrequency` **ABSENT**, `DSITimingCLKPostValue=0x0D` @228489 (DIFFER vs hdr3 `0x0F`). Timing-tag counts vs hdr3 on the 44-tag universe (present-in-both basis, §3): **b1 6 same / 9 differ / 29 ABSENT-in-b1; b2 23 same / 19 differ / 2 ABSENT-in-b2**.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`HDR12TIMING_B1_BLOCK_START=211892 HDR12TIMING_B1_BLOCK_END=213822 HDR12TIMING_B1_BLOCK_LEN=1930`
`HDR12TIMING_B2_BLOCK_START=224460 HDR12TIMING_B2_BLOCK_END=228737 HDR12TIMING_B2_BLOCK_LEN=4277`
`HDR12TIMING_B1_PANELNAME_TAG=211934 HDR12TIMING_B1_PANELNAME_AT=211945 HDR12TIMING_B1_PANELNAME_VAL=VirtioDSI`
`HDR12TIMING_B2_PANELNAME_TAG=224498 HDR12TIMING_B2_PANELNAME_AT=224509 HDR12TIMING_B2_PANELNAME_VAL=AMS622MR01`
`HDR12TIMING_B1_HACT_VAL=212088 HDR12TIMING_B1_HACT=640 HDR12TIMING_B1_VACT_VAL=212455 HDR12TIMING_B1_VACT=480`
`HDR12TIMING_B2_HACT_VAL=224681 HDR12TIMING_B2_HACT=1080 HDR12TIMING_B2_VACT_VAL=225133 HDR12TIMING_B2_VACT=1920`
`HDR12TIMING_B1_CORE_TAGS=15 HDR12TIMING_B1_DSITIMING_TAGS=0 HDR12TIMING_B1_TIMING_PRESENT=15`
`HDR12TIMING_B2_CORE_TAGS=16 HDR12TIMING_B2_DSITIMING_TAGS=26 HDR12TIMING_B2_TIMING_PRESENT=42`
`HDR12TIMING_B1_SAME=6 HDR12TIMING_B1_DIFFER=9 HDR12TIMING_B1_ABSENT=29`
`HDR12TIMING_B2_SAME=23 HDR12TIMING_B2_DIFFER=19 HDR12TIMING_B2_ABSENT=2`
`HDR12TIMING_B1_BITCLOCK=ABSENT HDR12TIMING_B2_BITCLOCK=ABSENT HDR12TIMING_B1_CLKPOST=ABSENT HDR12TIMING_B2_CLKPOST=0x0D`
`HDR12TIMING_B1_HV=640x480vs1080x2400 HDR12TIMING_B2_HV=1080x1920vs1080x2400`

## 1. Live binary + hdr1/hdr2 block bounds

Tree binary (HDR4TIMING1 §1 / PANELDESC1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Block-start method (HDR4TIMING1, task-specified): nearest `<?xml` at/before each b1/b2 `PanelDescription` open hit from PANELDESC1 (substring hits @211971 b1, @224532 b2). Whole-binary `<?xml` ×6 live @ `211892,224460,230033,235034,239958,244854`; `max(xml ≤ 211971) = 211892`, `max(xml ≤ 224532) = 224460`. Block ends = opens (DSIXML1, re-verified in harness): body#1 `<DSIInitSequence>` @213822, body#2 @228737. Spans: hdr1 `[211892,213822)` length **1930**, hdr2 `[224460,228737)` length **4277** (hdr3 ref `[230033,234218)` length 4185).

First-hit re-verification (PANELDESC1 body#1/#2 rows): values verbatim `DSI Model (640x480 24bpp)` (b1, open tag @211970, close hit 212015) and `LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)` (b2 [sic], open tag @224531, close hit 224600). ±32B contexts `d[hit-32 : hit+32]` (64B, verbatim):

```
211971±32 `lName>VirtioDSI</PanelName>    <PanelDescription>DSI Model (640x`
224532±32 `anelName>AMS622MR01</PanelName><PanelDescription>LSI Single DSI `
```

Method: parse `<Tag attrs>value</Tag>` pairs in each block at true file offsets (tag offset = `<` of open tag; value offset = first value byte), same method as HDR3TIMING1 §1 / HDR4TIMING1 §1. Core timing = `Horizontal*`/`Vertical*` (14) + `DSIRefreshRate` + `DSIBitClockFrequency` + `DSITEvSyncStartPos`/`DSITEvSyncInitVal` (2) = 18-tag universe. Whole-block pair census: hdr1 **35** pairs, hdr2 **67** pairs, hdr3 **65** pairs (harness-checked). Hdr1 `Horizontal*`/`Vertical*` substring hits ×14 each (7 open+close); hdr2 likewise ×14 each; `DSIBitClockFrequency` substring ×0 in hdr1 and ×0 in hdr2 (×2 in hdr3).

## 2. Core compare table hdr3 vs hdr1 vs hdr2 (per core tag)

Values quoted verbatim. `same` = byte-identical value text (HDR4TIMING1 basis). `ABSENT` = tag ×0 in that block.

| tag | hdr3 value (val @) | hdr1 value (val @) | hdr2 value (val @) |
|---|---|---|---|
| HorizontalActive | 1080 (230256) | 640 (212088) | 1080 (224681) |
| HorizontalFrontPorch | 120 (230321) | 13 (212140) | 92 (224746) |
| HorizontalBackPorch | 122 (230388) | 14 (212194) | 36 (224812) |
| HorizontalSyncPulse | 121 (230454) | 15 (212247) | 12 (224877) |
| HorizontalSyncSkew | 0 (230519) | 0 (212299) | 0 (224941) |
| HorizontalLeftBorder | 0 (230583) | 0 (212351) | 0 (225005) |
| HorizontalRightBorder | 0 (230650) | 0 (212406) | 0 (225072) |
| VerticalActive | 2400 (230711) | 480 (212455) | 1920 (225133) |
| VerticalFrontPorch | 248 (230767) | 11 (212503) | 7 (225189) |
| VerticalBackPorch | 16 (230825) | 12 (212553) | 7 (225245) |
| VerticalSyncPulse | 2 (230881) | 13 (212602) | 2 (225300) |
| VerticalSyncSkew | 0 (230935) | 0 (212650) | 0 (225354) |
| VerticalTopBorder | 0 (230989) | 0 (212697) | 0 (225408) |
| VerticalBottomBorder | 0 (231047) | 0 (212748) | 0 (225466) |
| DSIRefreshRate | 0x3C0000 (231757) | 0x3c0000 (213727) | 0x3C0000 (226176) |
| DSIBitClockFrequency | 1176500000 (231821) | ABSENT | ABSENT |
| DSITEvSyncStartPos | 2400 (232233) | ABSENT | 1920 (228651) |
| DSITEvSyncInitVal | 2400 (232278) | ABSENT | ABSENT |

H/V verdicts (task §3, values quoted): **hdr1** `HorizontalActive` 640 vs hdr3 1080 **DIFFER**, `VerticalActive` 480 vs 2400 **DIFFER**. **hdr2** `HorizontalActive` 1080 vs 1080 **same**, `VerticalActive` 1920 vs 2400 **DIFFER**.

Core counts (18-tag universe): hdr1 present **15** (14 `Horizontal*`/`Vertical*` + `DSIRefreshRate`), absent 3 (`DSIBitClockFrequency`, `DSITEvSyncStartPos`, `DSITEvSyncInitVal`); of the 15 present-in-both, **6 same / 9 differ** — same are the six `0` tags (`HorizontalSyncSkew`, `HorizontalLeftBorder`, `HorizontalRightBorder`, `VerticalSyncSkew`, `VerticalTopBorder`, `VerticalBottomBorder`), differ are `HorizontalActive`, `HorizontalFrontPorch`, `HorizontalBackPorch`, `HorizontalSyncPulse`, `VerticalActive`, `VerticalFrontPorch`, `VerticalBackPorch`, `VerticalSyncPulse`, `DSIRefreshRate` (verbatim differ is case-only there: `0x3c0000` vs `0x3C0000`). hdr2 present **16**, absent 2 (`DSIBitClockFrequency`, `DSITEvSyncInitVal`); of the 16 present-in-both, **9 same / 7 differ** — same: `HorizontalActive`, `HorizontalSyncSkew`, `HorizontalLeftBorder`, `HorizontalRightBorder`, `VerticalSyncPulse`, `VerticalSyncSkew`, `VerticalTopBorder`, `VerticalBottomBorder`, `DSIRefreshRate`; differ: `HorizontalFrontPorch`, `HorizontalBackPorch`, `HorizontalSyncPulse`, `VerticalActive`, `VerticalFrontPorch`, `VerticalBackPorch`, `DSITEvSyncStartPos`.

Clock-class tags: `DSIBitClockFrequency` hdr3 `1176500000` @231821 vs hdr1 **ABSENT** (×0) vs hdr2 **ABSENT** (×0) — no clock value to compare in either body. `DSITimingCLKPostValue` in §3.

## 3. DSITiming* tags, CLKPost, and timing same-counts vs hdr3

**Hdr1: `DSITiming*` ABSENT** — substring `DSITiming` ×0 in `[211892,213822)`, so all 26 DSITiming* tags (13 `*Override` + 13 `*Value`) and `DSITimingCLKPostValue` are ABSENT; there is no CLKPost value and no DSITiming same/differ basis (NO-TIMING-TAGS for the DSITiming class; core tags above still compare).

**Hdr2: 26 DSITiming* tags present** (13 `*Override` all `True` + 13 `*Value`, compact; value offsets): `DSITimingCLKZeroValue=0x19` @227541, `DSITimingCLKPrepareValue=0x8` @227612, `DSITimingCLKTrailValue=0x8` @227683, `DSITimingHSExitValue=0x23` @227750, `DSITimingHSZeroValue=0x1F` @227816, `DSITimingHSPrepareValue=0x7` @227885, `DSITimingHSTrailValue=0x9` @227954, `DSITimingHSRequestValue=0x5` @228023, `DSITimingTASureValue=0x0` @228091, `DSITimingTAGoValue=0x03` @228154, `DSITimingTAGetValue=0x04` @228217, `DSITimingCLKPreValue=0x30` @228422, `DSITimingCLKPostValue=0x0D` @228489 (CLKPost hdr3 `0x0F` @234182 → **DIFFER**). Vs hdr3 DSITiming*: **14 same / 12 differ** — same = all 13 `*Override` (`True`) + `DSITimingTAGetValue` (`0x04`); differ = the other 12 `*Value` tags (CLKZero, CLKPrepare, CLKTrail, HSExit, HSZero, HSPrepare, HSTrail, HSRequest, TASure, TAGo, CLKPre, CLKPost). Note hdr3 `0x07 `/`0x00 ` trailing-space values (§HDR3TIMING1) vs hdr2 `0x5`/`0x0` differ verbatim as quoted.

Timing same-counts on the full 44-tag universe (18 core + 26 DSITiming*), basis = present-in-both counted same/differ, absent-in-body counted separately (never as same/differ):

| body | present-in-both | same | differ | ABSENT in body | total |
|---|---|---|---|---|---|
| hdr1 | 15 | 6 | 9 | 29 (3 core + 26 DSITiming*) | 44 |
| hdr2 | 42 | 23 | 19 | 2 (BitClock + EvSyncInitVal) | 44 |

Split: hdr1 core 6 same / 9 differ / 3 absent + DSITiming* 0/0/26. Hdr2 core 9 same / 7 differ / 2 absent + DSITiming* 14 same / 12 differ / 0 absent. Identity tags (`PanelName` hdr1 `VirtioDSI` @211945, hdr2 `AMS622MR01` @224509, hdr3 `AMB667UM06` @230082) excluded from timing counts.

## 4. Gaps

(a) Strings scope only (caps): `DSIRefreshRate`, `DSIBitClockFrequency` and `DSITiming*` hex/text values quoted verbatim, not decoded — no selection/replay semantics claimed (DSIXML1 §5 likewise found no default/first/selected token in any header). (b) Compare is by value text of parsed `<Tag>value</Tag>` pairs; attribute text (e.g. `units=`) not compared — hdr1 `HorizontalActive` carries no `units` attribute where hdr2/hdr3 carry `units="Dot Clocks"`, stated here so the attribute difference is not mistaken for a value difference. (c) ABSENT tags are ×0 substring **and** ×0 parsed pair in the block (harness-checked both ways); absence is not evidence about defaults in code, which is out of strings-only scope. (d) Verbatim basis: case- or trailing-space-only differences (`DSIRefreshRate` hdr1, `DSITimingTASureValue` hdr2) count as differ; numerically-equal-but-text-different values are not folded.

**VERDICT: HDR12TIMING-COMPARED** — sha MATCH (§1), hdr1 `[211892,213822)` / hdr2 `[224460,228737)` via nearest-`<?xml`-before-211971/224532 method (§1), H/V: hdr1 640/480 both differ, hdr2 1080 same / 1920 differ (§2), BitClock ABSENT both + CLKPost ABSENT hdr1 / `0x0D` hdr2 (§2–§3), timing counts hdr1 6/9/29 and hdr2 23/19/2 on the 44-tag universe with present-in-both basis (§3); gaps (a)–(d) above.

## 5. Harness

`scripts/test-hdr12timing1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, `<?xml` ×6 + nearest-≤211971 = 211892 and nearest-≤224532 = 224460, block bounds `[211892,213822)` len1930 / `[224460,228737)` len4277 / hdr3 ref, PanelDescription hits/values + ±32B contexts exact and quoted, PanelName triples, 18 core triples present-or-ABSENT exact in hdr1/hdr2/hdr3, audit core-table rows present, `DSIBitClockFrequency` ×0 in hdr1/hdr2, hdr1 `DSITiming` ×0 + 0 pairs, hdr2 26 DSITiming* (13 Override=True + 13 values exact incl CLKPost `0x0D` @228489), per-body same/differ/absent counts (hdr1 6/9/29, hdr2 23/19/2; core and DSITiming* splits), H/V verdicts quoted, whole-block pair counts 35/67/65, audit machine tokens. `--seed` flips `HDR12TIMING-COMPARED`→`HDR12TIMING-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-hdr12timing1/` self-cleaned + verified absent every run. Logs: `logs/phase-hdr12timing1-harness.log`, `logs/phase-hdr12timing1-seed.log`, `logs/phase-hdr12timing1-harness-postclean.log`, `logs/phase-hdr12timing1-cleanup.log`.
