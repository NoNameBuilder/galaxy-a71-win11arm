# TAGPANEL1 audit — panel-class + active-class tag slots in stock DisplayDxe.efi

Lane TAGPANEL1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings decode only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-tagpanel1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `TAGOTHER1-AUDIT.md` (other 41 slots ranges 0-21,49-50,113-129; Active-class slots 7,8; Panel-class slots 1,2,16,17,21 with Panel2/Direction0/Color3/Format1; slots 141 strict/142 incl MATCH TAGDSI1; decode method), `HDR3TIMING1-AUDIT.md` (hdr3 core tag list §1, 18 tags, for overlap), `TAGTABLE1-AUDIT.md` (table bounds 254776…261262, stride 46B).

**VERDICT: TAGPANEL1-SLOTS-NAMED** (tables §2–§3) — binary sha **MATCH** (§1), slot re-decode **MATCH TAGOTHER1: 141 strict / 142 inclusive** (§1), selected slots **7**: panel-class 1,2,16,17,21 + active-class 7,8 (§2), HDR3TIMING1 core-tag overlap **2 (slots 7,8)** (§2), neighbours of 7 and 16 named with 46B stride actuals (§3).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`TAGPANEL1_SHA=MATCH TAGPANEL1_STRIDE=46 TAGPANEL1_FIRST=254776 TAGPANEL1_END_EXCL=261262`
`TAGPANEL1_SLOTS_LT_END=141 TAGPANEL1_SLOTS_INCLUSIVE=142 TAGPANEL1_COUNT_MATCH=MATCH`
`TAGPANEL1_SELECTED=1,2,7,8,16,17,21 TAGPANEL1_PANEL_SLOTS=1,2,16,17,21 TAGPANEL1_ACTIVE_SLOTS=7,8`
`TAGPANEL1_PANEL_TOKEN=2 TAGPANEL1_DIRECTION_TOKEN=0 TAGPANEL1_COLOR_TOKEN=3 TAGPANEL1_FORMAT_TOKEN=1`
`TAGPANEL1_HDR3_CORE=18 TAGPANEL1_OVERLAP=2 TAGPANEL1_OVERLAP_SLOTS=7,8`
`TAGPANEL1_NEIGHBOURS=6,8,15,17 TAGPANEL1_NEIGHBOUR_STRIDE=46`

## 1. Live binary + slot re-decode (count MATCH TAGOTHER1)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Method (stated, per TAGOTHER1 §1 / TAGTABLE1 §1): slots start at 254776, stride 46B. Per slot, string = slot bytes `d[off:off+46]` trimmed at the first NUL (`split(b'\x00',1)[0]`), decoded ASCII; pre-NUL bytes printable 0x20–0x7e, byte after each string NUL within the slot (harness-asserted). Trailing-space-visible method (stated): strings are quoted as Python `repr()` in §2–§3 tables, so a trailing space would appear inside the quotes before the closing quote (e.g. slot141 `EDPMaxAuxRetry ` in TAGOTHER1/TAGTABLE1 would show as `'EDPMaxAuxRetry '`); none of the selected or neighbour strings below has a trailing space under this `repr` quoting.

Counts (actuals, **MATCH TAGOTHER1 141 strict / 142 incl**):
- Strict `slot_start < 261262`: **141 slots**, indices 0–140, offsets 254776…261216.
- Inclusive through @261262: **142 slots**, indices 0–141.

Selection (stated, per TAGOTHER1 §3–§4 verbatim classes): active-class = other-slot strings containing `Active` → slots **7,8**; panel-class = other-slots containing any of `Panel`/`Direction`/`Color`/`Format` → slots **1,2,16,17,21** (tokens over other-slots: Panel×2, Direction×0, Color×3, Format×1; slot2 counts once as a slot although it matches Color+Format). Selected = union, slot order: **1,2,7,8,16,17,21**.

## 2. Selected slots + HDR3TIMING1 core-tag overlap (7 rows, overlap 2)

Overlap method (stated): HDR3TIMING1 §1 hdr3 **core tags** = the 18 tags in that table (`HorizontalActive`, `HorizontalFrontPorch`, `HorizontalBackPorch`, `HorizontalSyncPulse`, `HorizontalSyncSkew`, `HorizontalLeftBorder`, `HorizontalRightBorder`, `VerticalActive`, `VerticalFrontPorch`, `VerticalBackPorch`, `VerticalSyncPulse`, `VerticalSyncSkew`, `VerticalTopBorder`, `VerticalBottomBorder`, `DSIRefreshRate`, `DSIBitClockFrequency`, `DSITEvSyncStartPos`, `DSITEvSyncInitVal`). A selected slot is `MATCH` iff its §1-decoded string is **exactly equal** (case-sensitive, whole-string, no trimming/normalisation beyond the pre-NUL decode) to a member of that core list; otherwise `NO-MATCH`. Matched count: **2** (slots 7,8).

<!--SELECTED-BEGIN-->
|slot0|offset|repr(string)|class|hdr3-core|
|---|---:|---|---|---|
|1|254822|'PanelOrientation'|Panel|NO-MATCH|
|2|254868|'InterfaceColorFormat'|Panel|NO-MATCH|
|7|255098|'HorizontalActive'|Active|MATCH|
|8|255144|'VerticalActive'|Active|MATCH|
|16|255512|'BorderColor'|Panel|NO-MATCH|
|17|255558|'UnderflowColor'|Panel|NO-MATCH|
|21|255742|'PanelId'|Panel|NO-MATCH|
<!--SELECTED-END-->

Panel-class matched tokens (same predicate as TAGOTHER1 §4): slot1 `Panel`, slot2 `Color,Format`, slot16 `Color`, slot17 `Color`, slot21 `Panel`; `Direction`×0 (slot1 is `PanelOrientation`, not `*Direction*`). Overlap slots **7 `HorizontalActive`** and **8 `VerticalActive`** only — the panel-class five have no exact core-tag namesake in HDR3TIMING1 §1 (nearest `Panel*` there is `PanelName`/`PanelDescription`, neither a core timing tag nor an exact selected string).

## 3. Slot neighbours — anchors 7 and 16 (4 rows)

Immediate predecessor/successor slots by index (±1), same §1 decode. `delta` = neighbour offset − anchor offset (stride actual, B); offset arithmetic checked as `254776+46*slot0` per row and `|delta|=46`.

<!--NEIGHBOUR-BEGIN-->
|anchor slot0|relation|slot0|offset|repr(string)|delta|
|---|---:|---:|---:|---|---:|
|7|pred|6|255052|'HorizontalSyncSkew'|-46|
|7|succ|8|255144|'VerticalActive'|46|
|16|pred|15|255466|'VerticalBottomBorder'|-46|
|16|succ|17|255558|'UnderflowColor'|46|
<!--NEIGHBOUR-END-->

## 4. Gaps

(a) Slot tail bytes after each name's NUL not decoded (TAGTABLE1/TAGOTHER1 gaps stand); classes/overlap are on the pre-NUL string only. (b) Overlap is exact whole-string equality against the HDR3TIMING1 §1 core list only — `DSITiming*` pairs (26) and other hdr3 tags (`PanelName` etc.) in that audit are not in the core set and were not counted as overlap candidates. (c) Neighbourhood is index±1 in the 46B chain only; no tag-id/order semantics claimed beyond name, slot index, offset, stride.

**VERDICT: TAGPANEL1-SLOTS-NAMED** (tables) — sha MATCH (§1), slots 141 strict / 142 inclusive MATCH TAGOTHER1 (§1), selected 1,2,7,8,16,17,21 (§2), overlap 2 slots 7,8 (§2), neighbours 6,8,15,17 delta ±46 (§3); gaps (a)–(c).

## 5. Harness

`scripts/test-tagpanel1.py` (stdlib only, ≤30s): live re-decode asserts §1–§3 actuals — size/sha MATCH, strict 141 / inclusive 142 MATCH TAGOTHER1 tokens, selected 7 slot/offset/`repr` strings exact (no trailing space), panel-class == [1,2,16,17,21] token totals Panel2/Direction0/Color3/Format1 over other-slots, Active-class == [7,8], HDR3TIMING1 §1 core list parsed from that audit == 18 tags and selected∩core == [7,8] with per-slot MATCH/NO-MATCH, neighbour 4 rows (6,8,15,17) slot/offset/`repr`/delta ±46 exact with `254776+46*i` arithmetic, audit machine tokens/verdict. `--seed` flips `TAGPANEL1-SLOTS-NAMED`→`TAGPANEL1-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-tagpanel1/` self-cleaned + verified absent every run. Logs: `logs/phase-tagpanel1-harness.log`, `logs/phase-tagpanel1-seed.log`, `logs/phase-tagpanel1-harness-postclean.log`, `logs/phase-tagpanel1-cleanup.log`.
