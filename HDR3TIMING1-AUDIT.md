# HDR3TIMING1 audit — full hdr3 timing block `[230033,234218)` in stock DisplayDxe.efi

Lane HDR3TIMING1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-hdr3timing1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `PREOPEN3_1-AUDIT.md` (block bounds 230033→234218, hit offsets, run method), `TEXT1080_1-AUDIT.md` (per-slice counts, hdr3 own-header hits), `DSIXML1-AUDIT.md` (`<?xml`→open header structure, `<PanelName>`-before-open naming).

**VERDICT: HDR3TIMING-VALUES-NAMED** — block `[230033,234218)` (4185B, `<?xml` hdr3 → open#3) carries **18 core timing tags** (§1 table, offsets + verbatim values), including `HorizontalActive=1080` @230256 and `VerticalActive=2400` @230711. All six `1080`/`2400` hits re-verify live and each has a named tag owner (§2). `AMB667UM06` is the `<PanelName>` value @230082 under tag @230071 (§3). The remaining `DSITiming*` override/value tags (26 pairs) are named compactly in §1 — no timing value in the block is unnamed. Gap (§4): no `PanelID`/`PanelId` tag exists in the block; the only panel name is `PanelName`.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`HDR3TIMING_BLOCK_START=230033 HDR3TIMING_BLOCK_END=234218 HDR3TIMING_BLOCK_LEN=4185`
`HDR3TIMING_CORE_TAGS=18 HDR3TIMING_DSITIMING_PAIRS=26`
`HDR3TIMING_1080_AT=230157,230256 HDR3TIMING_2400_AT=230162,230711,232233,232278`
`HDR3TIMING_PANELNAME_TAG=230071 HDR3TIMING_PANELNAME_AT=230082 HDR3TIMING_PANELNAME_VAL=AMB667UM06`
`HDR3TIMING_HACT_VAL=230256 HDR3TIMING_VACT_VAL=230711`

## 1. Live binary + core timing-tag table (18 rows)

Tree binary (PREOPEN3_1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method: parse `<Tag attrs>value</Tag>` pairs in `[230033,234218)` at true file offsets (tag offset = `<` of open tag; value offset = first value byte). Core timing = `Horizontal*`/`Vertical*` (14) + `DSIRefreshRate` + `DSIBitClockFrequency` + `DSITEvSyncStartPos`/`DSITEvSyncInitVal` (2) = **18 rows**:

| tag | tag @ | value @ | value (verbatim) |
|---|---|---|---|
| HorizontalActive | 230219 | 230256 | 1080 |
| HorizontalFrontPorch | 230280 | 230321 | 120 |
| HorizontalBackPorch | 230348 | 230388 | 122 |
| HorizontalSyncPulse | 230414 | 230454 | 121 |
| HorizontalSyncSkew | 230480 | 230519 | 0 |
| HorizontalLeftBorder | 230542 | 230583 | 0 |
| HorizontalRightBorder | 230608 | 230650 | 0 |
| VerticalActive | 230676 | 230711 | 2400 |
| VerticalFrontPorch | 230733 | 230767 | 248 |
| VerticalBackPorch | 230792 | 230825 | 16 |
| VerticalSyncPulse | 230848 | 230881 | 2 |
| VerticalSyncSkew | 230903 | 230935 | 0 |
| VerticalTopBorder | 230956 | 230989 | 0 |
| VerticalBottomBorder | 231011 | 231047 | 0 |
| DSIRefreshRate | 231741 | 231757 | 0x3C0000 |
| DSIBitClockFrequency | 231783 | 231821 | 1176500000 |
| DSITEvSyncStartPos | 232213 | 232233 | 2400 |
| DSITEvSyncInitVal | 232259 | 232278 | 2400 |

`DSITiming*` pairs in the same block (26, compact; all `*Override` = `True`): `DSITimingCLKZeroValue=0x27` @233226, `DSITimingCLKPrepareValue=0x0A` @233297, `DSITimingCLKTrailValue=0x0A` @233369, `DSITimingHSExitValue=0x27` @233437, `DSITimingHSZeroValue=0x25` @233503, `DSITimingHSPrepareValue=0x0A` @233572, `DSITimingHSTrailValue=0x0B` @233642, `DSITimingHSRequestValue=`0x07 `` @233712, `DSITimingTASureValue=`0x00 `` @233782, `DSITimingTAGoValue=0x02` @233847, `DSITimingTAGetValue=0x04` @233910, `DSITimingCLKPreValue=0x3B` @234115, `DSITimingCLKPostValue=0x0F` @234182 (value offsets; overrides `True` at CLKZero/Prepare/Trail, HSExit/Zero/Prepare/Trail/Request, TASure/Go/Get, CLKPre/Post). Note the two value strings `0x07 `/`0x00 ` carry a trailing space before the close tag, verbatim as parsed. `DSIRefreshRate` value is hex text `0x3C0000`, not decimal — quoted verbatim, not decoded (strings scope).

## 2. `1080`/`2400` hits — tag owners (±16B contexts, 6 runs)

Hits re-verified live in block: `1080` @230157,230256; `2400` @230162,230711,232233,232278. Context method: `d[off-16 : off+4+16]` (36B) decoded ASCII, file order (≤12 quoted):

```
230157 `and Mode Panel (1080x2400 24bpp)</Pa`
230162 `ode Panel (1080x2400 24bpp)</PanelDe`
230256 `ts="Dot Clocks">1080</HorizontalActi`
230711 `ts="Dot Clocks">2400</VerticalActive`
232233 `TEvSyncStartPos>2400</DSITEvSyncStar`
232278 `ITEvSyncInitVal>2400</DSITEvSyncInit`
```

| hit @ | value | owning tag | basis |
|---|---|---|---|
| 230157 | 1080 | PanelDescription | value text `(1080x2400 24bpp)` inside `<PanelDescription>` @230104 |
| 230162 | 2400 | PanelDescription | same `PanelDescription` value, 5B after the 1080 hit |
| 230256 | 1080 | HorizontalActive | `<HorizontalActive units="Dot Clocks">1080</HorizontalActive>` (§1) |
| 230711 | 2400 | VerticalActive | `<VerticalActive units="Dot Clocks">2400</VerticalActive>` (§1) |
| 232233 | 2400 | DSITEvSyncStartPos | `<DSITEvSyncStartPos>2400</DSITEvSyncStartPos>` (§1) |
| 232278 | 2400 | DSITEvSyncInitVal | `<DSITEvSyncInitVal>2400</DSITEvSyncInitVal>` (§1) |

So `1080` has exactly 2 owners in hdr3 — `PanelDescription` (descriptive, paired with 2400 @230162) and `HorizontalActive` (timing) — and `2400` has 4: `PanelDescription`, `VerticalActive`, `DSITEvSyncStartPos`, `DSITEvSyncInitVal`. No hit is ownerless; none sits in a `DSITiming*` hex value.

## 3. PanelID/PanelName lines (±64B contexts, other name/id lines)

`AMB667UM06` tag/value: `<PanelName>` open tag @**230071**, value `AMB667UM06` @**230082** (single occurrence in block). ±64B windows [230007,230135) and [230018,230146) each contain 2 printable runs (`[\x20-\x7e]{4,}`; a `\n\x00` pair separates the runs @230031–230032) (≤10 quoted):

```
230071±64 `dlen (%d), data_idx (%d)` @230007
230071±64 `<?xml version="1.0" encoding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DS` @230033
230082±64 `data_idx (%d)` @230018
230082±64 `<?xml version="1.0" encoding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DSI Command M` @230033
```

Other name/id attributes in the same block (7 lines): `<PanelName>AMB667UM06</PanelName>` @230071; `<PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription>` @230104; `<Group id="Active Timing">` @230192; `<Group id="Display Interface">` @231255; `<Group id="DSI Interface">` @231432; `<DSIChannelId units="DSI_Channel_IDType">2</DSIChannelId>` @231459; `<DSIVirtualId units="DSI_Display_VCType">0</DSIVirtualId>` @231517. No `PanelID`/`PanelId`/`panel_id` token exists in the block (0× each, harness-checked) — panel identity in hdr3 is carried solely by `PanelName`; the three `Group id="…"` values are section labels, not panel IDs.

## 4. Gaps

(a) No `PanelID` tag in block — identity = `PanelName` value only (§3). (b) `DSIRefreshRate=0x3C0000` and `DSITiming*` hex values quoted verbatim; numeric decoding/semantics out of strings-only scope. (c) Window `[233218,234218)` inside this block holds `DSITiming*` tail only (PREOPEN3_1 §2: 0× `1080`/`2400`/`PanelName` in-window) — all §1–§2 offsets are full-block coordinates, stated as method.

**VERDICT: HDR3TIMING-VALUES-NAMED** — sha MATCH (§1), 18-row core timing table + 26 `DSITiming*` pairs (§1), six hit owners (§2), PanelName ±64B runs + name/id census (§3); gaps (a)–(c) above.

## 5. Harness

`scripts/test-hdr3timing1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, block bounds, 18 core tag/value/offset triples exact, audit table rows present, `DSITiming*` 26 pairs exact, hit offsets + owners + ±16B contexts exact and quoted in audit, PanelName tag/value offsets + ±64B runs exact and quoted, Group-id/DSI-Id name lines, `PanelID`/`PanelId`/`panel_id` = 0 in block, audit machine tokens. `--seed` flips `HDR3TIMING-VALUES-NAMED`→`HDR3TIMING-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-hdr3timing1/` self-cleaned + verified absent every run. Logs: `logs/phase-hdr3timing1-harness.log`, `logs/phase-hdr3timing1-seed.log`, `logs/phase-hdr3timing1-harness-postclean.log`, `logs/phase-hdr3timing1-cleanup.log`.
