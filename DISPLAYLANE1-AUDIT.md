# DISPLAYLANE1 audit — DisplayDxe panel/GOP story end-to-end in stock DisplayDxe.efi

Lane DISPLAYLANE1 (display). Caps LIGHT host-only: no builds, no device/flash, no QEMU/network/disassemblers. Python stdlib only, `nice -n 10`. Scratch only `tmp/phase-displaylane/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSIXML1-AUDIT.md`, `HDR3TIMING1-AUDIT.md`, `HDR4/5/6TIMING1-AUDIT.md`, `HDR12TIMING1-AUDIT.md`, `TAGTABLE1/TAGDSI1/TAGORDER1/TAGOTHER1/TAGPANEL1-AUDIT.md`, `LCDSEL1/PAIRTABLE1-AUDIT.md`, `PAIR640_1/WORDTABFWD1/PRETABLE1-AUDIT.md`, `GOP1/GOPMODE1/GCONSOLE1-AUDIT.md`, `PANELMODE1-AUDIT.md`. Tree binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`, live size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (harness re-hashes every run).

**VERDICT: DISPLAYLANE-STORY-NAMED** — 6 XML bodies named (§1, body3 `AMB667UM06` 1080x2400 == HDR3TIMING1), 46B tag table 141 strict/142 inclusive DSI89/EDP12incl/other41 with timing-slot set equal to XML but order differing (§2), pair structs @0x36c20 (21 pairs + leftover, 480-row idx9) and @0x2a6c0 (6 GOP-shape pairs) both lack candidate pairs 1080x2400/4096x1080/640x480 (§3), selection string sequence pool-order only (§4), GOP console exact-match 4096/1080 source-live with binary PCD-token check UNVERIFIED (§5); gaps §6.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`DISPLAYLANE_BODIES=6 DISPLAYLANE_PANELNAMES=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01`
`DISPLAYLANE_XML_OFFS=211892,224460,230033,235034,239958,244854 DISPLAYLANE_OPEN_OFFS=213822,228737,234218,239219,244143,249037 DISPLAYLANE_CLOSE_OFFS=213856,228784,234517,239461,244379,249189`
`DISPLAYLANE_BODY3_H=1080 DISPLAYLANE_BODY3_V=2400 DISPLAYLANE_BODY3_BITCLOCK=1176500000 DISPLAYLANE_BODY3_EQ_HDR3=Y`
`DISPLAYLANE_SLOTS_STRICT=141 DISPLAYLANE_SLOTS_INCLUSIVE=142 DISPLAYLANE_DSI=89 DISPLAYLANE_EDP_INCLUSIVE=12 DISPLAYLANE_EDP_STRICT=11 DISPLAYLANE_OTHER=41`
`DISPLAYLANE_HACTIVE_SLOT=7 DISPLAYLANE_VACTIVE_SLOT=8 DISPLAYLANE_REFRESH_SLOT=22 DISPLAYLANE_BITCLOCK_SLOT=24 DISPLAYLANE_PANELID_SLOT=21 DISPLAYLANE_CORE_SLOT_PRESENT=17 DISPLAYLANE_CORE_SLOT_ABSENT=VerticalSyncSkew`
`DISPLAYLANE_DSITIMING_SLOTS=53-78 DISPLAYLANE_DSITIMING_SET_EQUAL=26/26 DISPLAYLANE_DSITIMING_PREFIX=0 DISPLAYLANE_DSITIMING_POSITIONAL=3@6,11,13`
`DISPLAYLANE_PAIR36_START=0x36c20 DISPLAYLANE_PAIR36_WORDS=43 DISPLAYLANE_PAIR36_PAIRS=21 DISPLAYLANE_480ROW=9:(480,3)@0x36c68 DISPLAYLANE_PAIR36_END=0x36ccc DISPLAYLANE_GOPPAIR_START=0x2a6c0 DISPLAYLANE_GOPPAIR_COUNT=6`
`DISPLAYLANE_CAND_1080X2400=0 DISPLAYLANE_CAND_4096X1080=0 DISPLAYLANE_CAND_640X480=0 DISPLAYLANE_U32_640=0 DISPLAYLANE_U32_2400=0 DISPLAYLANE_U32_480=1 DISPLAYLANE_U32_1080=1`
`DISPLAYLANE_SEL_READDDI=197656 DISPLAYLANE_SEL_LCDID=196397 DISPLAYLANE_SEL_SELECTOR=196532 DISPLAYLANE_SEL_QUOTED_RUNS=15`
`DISPLAYLANE_PCD_H_LINE=417 DISPLAYLANE_PCD_V_LINE=418 DISPLAYLANE_DSC_H=4096 DISPLAYLANE_DSC_V=1080 DISPLAYLANE_GC_BINARY_PCDTOKENS=UNVERIFIED VERDICT=DISPLAYLANE-STORY-NAMED`

## 1. XML bodies — spans, `PanelName`, core timing (live decode)

Method: body span = `[<?xml start, </DSIInitSequence> end)` (header + open + inner + close); header = `[xml, open)`, inner = bytes between the 17B `<DSIInitSequence>` and 18B `</DSIInitSequence>` tags. Panel = `<PanelName>` value in preceding header (DSIXML1 method). Core tags = 18-tag universe (HDR3TIMING1 §1): 14 `Horizontal*`/`Vertical*` + `DSIRefreshRate` + `DSIBitClockFrequency` + `DSITEvSyncStartPos`/`DSITEvSyncInitVal`. Values verbatim; `ABSENT` = ×0 in that header.

| # | PanelName | `<?xml` dec (hex) | open dec (hex) | close dec (hex) | header B (inner B/rows) |
|---|---|---|---|---|---|
| 1 | `VirtioDSI` | 211892 (0x33bb4) | 213822 (0x3433e) | 213856 (0x34360) | 1930 (17/1) |
| 2 | `AMS622MR01` | 224460 (0x36ccc) | 228737 (0x37d81) | 228784 (0x37db0) | 4277 (30/3) |
| 3 | `AMB667UM06` | 230033 (0x38291) | 234218 (0x392ea) | 234517 (0x39415) | 4185 (282/23) |
| 4 | `AMS667UK01` | 235034 (0x3961a) | 239219 (0x3a673) | 239461 (0x3a765) | 4185 (225/18) |
| 5 | `AMS646UJ01` | 239958 (0x3a956) | 244143 (0x3b9af) | 244379 (0x3ba9b) | 4185 (219/17) |
| 6 | `AMS670TA01` | 244854 (0x3bc76) | 249037 (0x3cccd) | 249189 (0x3cd65) | 4183 (135/12) |

Close-tag ends: 213874 (0x34372), 228802 (0x37dc2), 234535 (0x39427), 239479 (0x3a777), 244397 (0x3baad), 249207 (0x3cd77) — full spans `[xml, close_end)`.

Core timing per body (columns = bodies 1–6):

| tag | b1 VirtioDSI | b2 AMS622MR01 | b3 AMB667UM06 | b4 AMS667UK01 | b5 AMS646UJ01 | b6 AMS670TA01 |
|---|---|---|---|---|---|---|
| HorizontalActive | 640 | 1080 | 1080 | 1080 | 1080 | 1080 |
| HorizontalFrontPorch | 13 | 92 | 120 | 120 | 120 | 120 |
| HorizontalBackPorch | 14 | 36 | 122 | 122 | 122 | 122 |
| HorizontalSyncPulse | 15 | 12 | 121 | 121 | 121 | 121 |
| HorizontalSyncSkew | 0 | 0 | 0 | 0 | 0 | 0 |
| HorizontalLeftBorder | 0 | 0 | 0 | 0 | 0 | 0 |
| HorizontalRightBorder | 0 | 0 | 0 | 0 | 0 | 0 |
| VerticalActive | 480 | 1920 | 2400 | 2400 | 2400 | 2400 |
| VerticalFrontPorch | 11 | 7 | 248 | 248 | 248 | 16 |
| VerticalBackPorch | 12 | 7 | 16 | 16 | 16 | 2 |
| VerticalSyncPulse | 13 | 2 | 2 | 2 | 2 | 2 |
| VerticalSyncSkew | 0 | 0 | 0 | 0 | 0 | 0 |
| VerticalTopBorder | 0 | 0 | 0 | 0 | 0 | 0 |
| VerticalBottomBorder | 0 | 0 | 0 | 0 | 0 | 0 |
| DSIRefreshRate | 0x3c0000 | 0x3C0000 | 0x3C0000 | 0x3C0000 | 0x3C0000 | 0x3C0000 |
| DSIBitClockFrequency | ABSENT | ABSENT | 1176500000 | 1200000000 | 1200000000 | 1200000000 |
| DSITEvSyncStartPos | ABSENT | 1920 | 2400 | 2400 | 2400 | 2400 |
| DSITEvSyncInitVal | ABSENT | ABSENT | 2400 | 2400 | 2400 | 2400 |

`DSITiming*` tag count per body: b1 0, b2–b6 26 each. Body3 row-for-row == HDR3TIMING1 §1 18-tag table (incl. value offsets 230256/230711/231821 re-verified live in harness) — **verified equal**. A71 identity: body3 `AMB667UM06`, desc `LSI Single DSI Command Mode Panel (1080x2400 24bpp)`; Linux dtsi porches/clock `1176500000` in `fhd` subnode match body3 (PANELMODE1 §1a), top-node `1200000000` matches b4–b6 — split noted as gap §6.5. Bodies 4/5 differ from body3 only in BitClock (+CLKPost `0x0F`→`0x10`, HDR4/5); body6 also VFront 248→16, VBack 16→2 (HDR6).

## 2. Tag table — 46B slots, classes, timing-slot set vs XML set

Method (TAGTABLE1): slots start 254776, stride 46B, string = pre-NUL bytes of `d[off:off+46]`. Strict `<261262` = **141** slots (0–140), inclusive through slot141 @261262 = **142**. Prefix classes (case-sensitive `startswith`, inclusive): `DSI` **89** (runs 22–48, 51–112), `EDP` **12 incl / 11 strict** (130–141), other **41** (0–21, 49–50, 113–129); 89+12+41=142.

Named slots (0-based, live): slot0 `InterfaceType` @254776; slot7 `HorizontalActive` @255098; slot8 `VerticalActive` @255144; **slot21 `PanelId` @255742** (the file's sole `PanelId` ASCII token — slot start itself); slot22 `DSIRefreshRate` @255788; slot24 `DSIBitClockFrequency` @255880; slot94 `DSITEvSyncStartPos` @259100; slot102 `DSITEvSyncInitVal` @259468. Strict-last slot140 `EDPPowerUpWaitInMs`, inclusive-last slot141 `EDPMaxAuxRetry ` (trailing space).

Core-timing slot presence (18-tag XML universe vs slot strings): **17 present** — HFront3, HBack4, HSyncPulse5, HSyncSkew6, HActive7, VActive8, VFront9, VBack10, VSyncPulse11, HLeft12, HRight13, VTop14, VBottom15, Refresh22, BitClock24, EvSyncStart94, EvSyncInit102 — **1 absent: `VerticalSyncSkew`** (×0 as slot string; present as XML tag in all 6 bodies). Slot order ≠ XML order (slots interleave borders after VSyncPulse; XML groups H-block then V-block).

`DSITiming*` subset: slots **53–78** (26, contiguous, all `DSI`+`Timing`) vs body3 XML `DSITiming*` 26 names: **sorted sets EQUAL 26/26, 0 unmatched either side** (TAGDSI1 §3 / TAGORDER1 §3 re-verified live). Order differs: identical-prefix **0**, positional matches **3/26** at positions 6,11,13 (slots 59,64,66), first divergence position 0 / slot53 `DSITimingHSZeroOverride` vs XML `DSITimingCLKZeroOverride` @232406. Slots interleave Override/Value pairs; XML groups Overrides first.

## 3. Pair structs — @0x36c20 wider window + @0x2a6c0, candidate dims

### 3a. Struct @0x36c20 (WORDTABFWD1/PRETABLE1 re-verified live)

Wider window: backward `[0x36be0,0x36c20)` words `0,0,0,0,0,0,1,1,0,0,0,0,0,18,0,6` — break = isolated `0@0x36c18` between `18@0x36c14` and `6@0x36c1c`; 256B pre-window `[0x36b20,0x36c20)` has 0 printable bytes (PRETABLE1). Forward `[0x36c20,0x36ccc)` = **43 words, 172B** ending at body2 `<?xml` @0x36ccc (224460): **21 complete (a,b) pairs + 1 leftover word `10@0x36cc8`**:

```
idx0 (800,6) idx1 (896,6) idx2 (1280,6) idx3 (1376,12) idx4 (288,3) idx5 (992,3) idx6 (1040,3)
idx7 (1472,3) idx8 (1520,12) idx9 (480,3) idx10 (1088,3) idx11 (1136,3) idx12 (1568,3) idx13 (1616,8)
idx14 (672,3) idx15 (1184,3) idx16 (1232,3) idx17 (1664,3) idx18 (1712,1) idx19 (10,0) idx20 (10,1)
```

480-row: idx9 `(480,3)@0x36c68` — the file's sole uint32 `480`. Class (evidence-bounded): col1 values 288–1712 (rows0–18; tail 10s rows19–20+leftover) vs col2 ∈ {0,1,3,6,8,12} — shape is (large, tiny-count), **not (H,V) pixel dims** (no second column ≥240); (offset,count/length)-style reading is shape-consistent but **semantics UNPROVEN** (no label string adjacent, no code reader in scope). No `1080`/`2400`/`4096`/`640` as col1 in rows0–18.

### 3a2. GOP-shape pair table @0x2a6c0 (PAIRTABLE1 re-verified live)

Preamble `9312,0,9432,0@0x2a6b0`; table `[0x2a6c0,0x2a6f0)` = 12 words = **6 pairs**: `4096x2160, 3840x2160, 2560x1440, 1920x1280, 1920x1080, 1280x720`; break at 0x2a6f0 (string bytes). Both cols 720–4096 — pixel-dim shape, unlike §3a.

Candidate dims (file-wide uint32-LE adjacent-pair scan, every offset; singles `640=0, 2400=0, 480=1@0x36c68, 1080=1@0x2a6e4`):

| candidate | @0x36c20 struct | @0x2a6c0 table | file-wide uint32 pair |
|---|---|---|---|
| 1080x2400 | absent (`2400` int ×0) | absent | **0** |
| 4096x1080 | absent | absent (4096 paired 2160; sole `1080` int is V of 1920x1080) | **0** |
| 640x480 | absent (`640` int ×0; 480-row is (480,3)) | absent | **0** |

So `{4096,1080}` GOP report is **not a row in either pair struct** — see §5.

## 4. Selection path — tokens, windows, evidenced steps only (15 runs quoted)

Token offsets (ASCII, live): `read_ddi_id` ×6 substrings @197656,197686,197769,197785,197820,197877 (3 `read_ddi_id_cont` within); `lcd_id` ×4 @196397,198136,198249,198269; `ddi_id` @196302 (+ read/cmdline hits); `samsung_panel_select_xml_data` @196532 ×1; `Selected` @196566 ×1; `PanelId` @255742 ×1 (= slot21, §2 — param/slot name, no numeric map); `update_cmdline_ddi_id` @198148. Windows (LCDSEL1, re-verified): primary union `[196141,196822)` 681B, 29 overlapping runs; gap `[196822,197880)` 1058B holds read lane; second union `[197880,198525)` 645B, 20 overlapping runs.

Quoted runs (≤15, file order; run start @, verbatim):

```
196204 samsung_check_support_panel
196302 ddi_id: 0x%x
196316 %a: valid_bit_mask(%06x) expect_data(%06x) 
196361 %a: panel is matched : num(%d)
196393 %a: lcd_id : 0x%06x
196414 %a: found supported panel: %d
196445 %a: can not find supported panel, NEXT..: %d
196491 %a: choose last panel %d
196532 samsung_panel_select_xml_data
196562 %a: Selected - Panel ID : %d 
197656 read_ddi_id ++: num_panel=%d
197686 read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x
197785 read_ddi_id_cont ++: num_panel=%d
197820 read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x
198148 update_cmdline_ddi_id
```

Evidenced steps (string-pool order, **not** proven execution order): check-support → `ddi_id` log → valid-mask/expect compare → panel-matched (`matched`@196374) → `lcd_id` log (@196397) → found-supported / cannot-find-NEXT (`NEXT`@196479) → choose-last (`choose last`@196495) → `samsung_panel_select_xml_data` → Selected-Panel-ID; ID source = `read_ddi_id(_cont)` reads `id1/id2/id3` (+type/color) per panel; then cmdline append lane (`update_cmdline_ddi_id`, `lcd_id` tokens @198136/198249/198269 in second union, runs not quoted — cap). No concrete numeric ID→panel/body map in strings (LCDSEL1: concrete `0x` constants ×0 in quoted runs; all are printf formats). Which body any given id1–3 triple selects — incl. body3 for A71 — is **not** evidenced here.

## 5. GOP/console chain — pair modes vs DSC PCD 4096/1080, exact-match/fallback

Live source (re-verified this lane, hashes MATCH GCONSOLE1 §5): `GraphicsConsole.c` (60678B sha `9cf8b1a4…1655f`) `:417 HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);` `:418 VerticalResolution = PcdGet32 (PcdVideoVerticalResolution);`; DSC `a71.dsc` (5712B sha `ed82f9d7…f58cc53`) `:116 PcdVideoHorizontalResolution|4096` `:117 PcdVideoVerticalResolution|1080`.

Chain (GCONSOLE1 §1–§2, lines live): both PCDs non-zero → zero/highest branch `:426` skipped → `CheckModeSupported(GOP,4096,1080)` `:460` loops `QueryMode(0..MaxMode-1)` breaking only on exact `Info->HorizontalResolution==4096 && Info->VerticalResolution==1080` (`:721-722`), `SetMode` inside helper (`:733`) unless already current; no match → `EFI_UNSUPPORTED` (`:745-746`) → caller fallback retry `800x600` (`:470-471`) → adopt GOP current `Mode->Info/Mode` (`:483-485`). **Exact-match required; no nearest/first-capable fallback in non-zero branch.**

Vs pair tables (§3): neither struct contains `(4096,1080)` — the match target is the GOP `QueryMode(0)` report `{4096,1080}`, which GOPMODE1 §1 sources to the `a71.dsc:101-114` comment (`entry+0x58` memcpy shift: stride→HRes 4096, width→VRes 1080, height→PixelFormat 2400; `MaxMode==0xFFFFFFFF` quirk). Strings cannot confirm it: DisplayDxe binary `QueryMode`×0, `MaxMode`×0, `4096` text×0 (GOPMODE1 §2, re-verified live for `4096` text ×0). Panel-native `1080x2400` (body3) is **not** the GOP pair — applying §3 literal pairs naively would miss exactly this shift.

`GraphicsConsoleDxe` binary PCD token strings: **UNVERIFIED** — basis: prior audits name no standalone `GraphicsConsoleDxe.efi` path (only source `GraphicsConsole.c` + FD17 FFS presence, GCONSOLE1 §4/FD17BIN1 row4); glob under `/home/signalss/a71` and this repo finds no such `.efi` file. Source-level PCD tokens above are verified live instead; whether the strings `PcdVideoHorizontalResolution`/`PcdVideoVerticalResolution` occur in any built binary is not claimed.

## 6. Conclusion — proven vs gaps

Proven (live, this lane): (a) 6 bodies/panels/spans + 18-tag timing per body incl. ABSENT asymmetries; body3 == HDR3TIMING1, A71 panel clock `1176500000` matches dtsi `fhd`. (b) Tag table 141/142, DSI89/EDP12incl/other41, named slots, core-slot presence 17/18 (`VerticalSyncSkew` slot-absent), DSITiming slot set == XML set 26/26 with order divergence. (c) Both pair structs fully decoded; candidate pairs 1080x2400/4096x1080/640x480 absent as uint32 pairs file-wide (singles 640=0, 2400=0). (d) Selection string sequence + read_ddi_id id1–3 source lane in pool order. (e) Console exact-match/fallback logic from live source + DSC pin.

Numbered gaps: (1) numeric `id1/id2/id3`→body assignment (which triple selects body3) — absent in strings, needs code/device evidence. (2) @0x36c20 struct semantics and reader — shape only. (3) @0x2a6c0 reader + QueryMode(0) construction/`MaxMode` quirk — comment-sourced only. (4) `GraphicsConsoleDxe` binary PCD strings — UNVERIFIED (§5 basis). (5) body3 `1176500000` vs dtsi top-node/b4–b6 `1200000000` — which clock the live path consumes undecided. (6) slot tail bytes post-NUL + `VerticalSyncSkew` slot absence cause — not decoded. (7) execution/replay order of selection and DCS init — pool order only, no disassembly per caps.

**VERDICT: DISPLAYLANE-STORY-NAMED** — sha MATCH, §§1–5 above; gaps (1)–(7).

## 7. Harness

`scripts/test-displaylane1.py` (stdlib only, ≤60s): live re-decode asserts binary size/sha, 6 body spans/panel names, 18-tag ×6 values + DSITiming counts + body3==HDR3 triples, slot decode/classes/named indices/core presence/DSITiming set+order, both pair structs exact words + candidate-pair file-wide scans, selection token offsets + 15 quoted runs + window run counts (29/20), GOP source lines 417-418/426/470-471/721-722/745-746 + DSC 116-117 + file hashes, audit machine tokens + verdict. `--seed` flips `DISPLAYLANE-STORY-NAMED`→`DISPLAYLANE-SEEDFLIP` in a scratch copy under `tmp/phase-displaylane/` → token check FAILs rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-displaylane1-harness.log`, `logs/phase-displaylane1-seed.log`, `logs/phase-displaylane1-harness-postclean.log`, `logs/phase-displaylane1-cleanup.log`.
