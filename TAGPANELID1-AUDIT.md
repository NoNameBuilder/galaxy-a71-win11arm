# TAGPANELID1 audit — PanelId slot neighbourhood + PanelId census in stock DisplayDxe.efi

Lane TAGPANELID1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/decode only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-tagpanelid1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `TAGPANEL1-AUDIT.md` (selected slot table verbatim §2: slot21 `PanelId`, slots 1 PanelOrientation/2 InterfaceColorFormat/7 HorizontalActive/8 VerticalActive/16 BorderColor/17 UnderflowColor, overlap HDR3 core(18)=2 slots7,8; decode method §1), `HDR3TIMING1-AUDIT.md` (hdr3 tag list §1 + no-PanelID basis §3–§4: no `PanelID`/`PanelId`/`panel_id` token in block), `TAGTABLE1-AUDIT.md` (table bounds 254776…261262, stride 46B, slot21 row §2), `DSIXML1-AUDIT.md` (6 `<?xml` starts, 6 `<DSIInitSequence>` body opens, closes §1).

**VERDICT: TAGPANELID-CONTEXT-NAMED** (tables §1–§2) — binary sha **MATCH** (§1), slots 18–24 re-decoded live (§1, slot21 **MATCH** TAGPANEL1), whole-file `PanelId` census **×1 @255742, tag-table-slot only** (§2), `PanelId=` **×0** and no XML body carries a `PanelId` value (§3); gaps §4.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`TAGPANELID1_SHA=MATCH TAGPANELID1_STRIDE=46 TAGPANELID1_FIRST=254776 TAGPANELID1_END_EXCL=261262`
`TAGPANELID1_SLOTS=18,19,20,21,22,23,24 TAGPANELID1_SLOT21_AT=255742 TAGPANELID1_SLOT21_MATCH=MATCH`
`TAGPANELID1_PANELID_HITS=1 TAGPANELID1_PANELID_AT=255742`
`TAGPANELID1_CLASS_TAGTABLE=1 TAGPANELID1_CLASS_XMLBODY=0 TAGPANELID1_CLASS_OTHER=0`
`TAGPANELID1_PANELID_EQ=0 TAGPANELID1_PANELID_XMLTAG=0 TAGPANELID1_PANELID_CAPS=0 TAGPANELID1_PANEL_ID_LOWER=0`
`TAGPANELID1_BODIES=6 TAGPANELID1_BODIES_WITH_PANELID=0`
`TAGPANELID1_XML_STARTS=211892,224460,230033,235034,239958,244854`
`TAGPANELID1_XML_OPENS=213822,228737,234218,239219,244143,249037`
`TAGPANELID1_XML_CLOSES=213856,228784,234517,239461,244379,249189`

## 1. Live binary + slot 18–24 neighbourhood (slot21 MATCH TAGPANEL1)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Method (stated, per TAGPANEL1 §1 / TAGTABLE1 §1): slots start at 254776, stride 46B. Per slot, string = slot bytes `d[off:off+46]` trimmed at the first NUL (`split(b'\x00',1)[0]`), decoded ASCII; pre-NUL bytes printable 0x20–0x7e, byte after each string NUL within the slot (harness-asserted). Trailing-space-visible method (stated): strings are quoted as Python `repr()` in the table, so a trailing space would appear inside the quotes (e.g. slot141 `EDPMaxAuxRetry ` in TAGTABLE1 would show as `'EDPMaxAuxRetry '`); none of slots 18–24 has a trailing space under this `repr` quoting. Slot 21 re-verify: live `(21, 255742, 'PanelId')` == TAGPANEL1 §2 selected row and TAGTABLE1 §2 slot21 row — **MATCH**, no drift headline.

<!--SLOTS-BEGIN-->
|slot0|offset|repr(string)|
|---|---:|---|
|18|255604|'InvertDataPolarity'|
|19|255650|'InvertVsyncPolairty'|
|20|255696|'InvertHsyncPolarity'|
|21|255742|'PanelId'|
|22|255788|'DSIRefreshRate'|
|23|255834|'DSIDynamicRefreshRates'|
|24|255880|'DSIBitClockFrequency'|
<!--SLOTS-END-->

Neighbourhood reading (verbatim spellings): slot21 `PanelId` sits between slot20 `InvertHsyncPolarity` (pred, −46B) and slot22 `DSIRefreshRate` (succ, +46B), inside the Invert*Polarity run slots 18–20 (`InvertDataPolarity`, `InvertVsyncPolairty` [sic], `InvertHsyncPolarity`) and the DSI* run from slot22. Offset arithmetic `254776+46*i` holds per row (harness-asserted).

## 2. XML census — whole-file `PanelId` ASCII hits ×1, class tag-table-slot

Census method (stated): case-sensitive ASCII search for `PanelId` over the whole 323584B file (non-overlapping scan left-to-right, every start offset recorded). Classification per hit by offset, disjoint classes:
- `tag-table-slot`: offset == a slot start `254776+46*i` for i in 0..141 (TAGTABLE1 inclusive chain; slot bytes [254776, 261308)).
- `XML-body`: offset inside any DSIXML1 body envelope S_i = `[<?xml_i, close_i+18)`, i-th `<?xml` start paired in file order with i-th `</DSIInitSequence>` close (18B); opens `<DSIInitSequence>` @213822,228737,234218,239219,244143,249037 lie inside these envelopes, so the envelope is a superset of header+inner-body (stronger than inner-only).
- `other`: neither.

Envelopes S_i (live, harness-asserted): [211892,213874), [224460,228802), [230033,234535), [235034,239479), [239958,244397), [244854,249207). All end before the tag table starts (254776), so the classes are disjoint in this binary.

Hits: **×1 @255742** — sole hit is slot21 start (§1), in no envelope. Quoted rows (1 of ≤10; context = the ≥4-printable run containing the hit, `[\x20-\x7e]{4,}`):

<!--CENSUS-BEGIN-->
|hit#|offset|class|run@|repr(run)|
|---|---:|---|---:|---|
|0|255742|tag-table-slot|255742|'PanelId'|
<!--CENSUS-END-->

Counts: tag-table-slot **1**, XML-body **0**, other **0**. The only printable run containing `PanelId` in the file is the bare slot string `PanelId` @255742 (harness-asserted). Reaffirms HDR3TIMING1 §3 basis live at whole-file scope: the hdr3 envelope S_3=[230033,234535) contains 0 `PanelId` (and whole-file `PanelID` ×0, `panel_id` ×0, §3).

## 3. Value adjacency — `PanelId=` ×0, no body carries a PanelId value

Value-token method (stated): case-sensitive ASCII search whole-file for `PanelId=`, plus XML-tag forms `<PanelId>` / `</PanelId>` as adjacency corroboration. Actuals: `PanelId=` **×0** (no value-token lines/runs to quote — ×0 token), `<PanelId>` **×0**, `</PanelId>` **×0**, `PanelID` **×0**, `panel_id` **×0** (all harness-asserted).

Bodies containing `PanelId` values, by DSIXML1 body envelope S_i (§2 method): per-body `PanelId` counts **[0,0,0,0,0,0]** over bodies 1–6 (`VirtioDSI`, `AMS622MR01`, `AMB667UM06`, `AMS667UK01`, `AMS646UJ01`, `AMS670TA01` per DSIXML1 §2) — list of bodies with a `PanelId` value: **none (0 of 6)**. Given `PanelId=` ×0 whole-file, no `PanelId=<value>` adjacency exists anywhere, in or out of a body; the slot21 name is never instantiated as a tag+value pair in any embedded XML.

## 4. Gaps

(a) Slot tail bytes after each name's NUL not decoded (TAGTABLE1/TAGPANEL1 gaps stand); slot21 context is name/index/offset/stride only, no tag-id semantics claimed. (b) Classification is by offset against the stated slot-start set and the S_i envelope superset (header+inner); a hit in the code-string gaps between envelopes would classify `other` — none occurs for `PanelId` (sole hit named in §2). (c) Census is case-sensitive ASCII for the exact tokens stated (`PanelId`, `PanelId=`, `<PanelId>`, `</PanelId>`, `PanelID`, `panel_id`); any other spelling/encoding is out of scope and was not searched. (d) Absence of a `PanelId` XML value proves no embedded XML body instantiates the slot21 tag; whether parser code reads slot21 by index is beyond strings-only scope (no disassembly, per caps).

**VERDICT: TAGPANELID-CONTEXT-NAMED** (tables) — sha MATCH (§1), slots 18–24 live (§1) with slot21 @255742 MATCH TAGPANEL1 (§1), `PanelId` ×1 tag-table-slot / 0 XML-body / 0 other (§2), `PanelId=` ×0 and 0 of 6 bodies with a value (§3); gaps (a)–(d).

## 5. Harness

`scripts/test-tagpanelid1.py` (stdlib only, ≤30s): live re-decode/re-scan asserts §1–§3 actuals — size/sha MATCH, slots 18–24 slot/offset/`repr` exact (no trailing space, `254776+46*i`, pre-NUL printable, post-string NUL), slot21 row present verbatim in TAGPANEL1-AUDIT.md + TAGTABLE1 bounds tokens, whole-file `PanelId` hits == [255742] ×1 with the sole ≥4-printable run == `'PanelId'` @255742, DSIXML1 `<?xml`/open/close offset lists == §1 tokens and envelopes S_i ends exact with per-hit classification 1/0/0, audit slot+census tables == live, `PanelId=`/`<PanelId>`/`</PanelId>`/`PanelID`/`panel_id` == 0, per-body `PanelId` counts == [0,0,0,0,0,0], HDR3TIMING1 no-PanelID basis + DSIXML1 opens token present, audit machine tokens/verdict. `--seed` flips `TAGPANELID-CONTEXT-NAMED`→`TAGPANELID-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-tagpanelid1/` self-cleaned + verified absent every run. Logs: `logs/phase-tagpanelid1-harness.log`, `logs/phase-tagpanelid1-seed.log`, `logs/phase-tagpanelid1-harness-postclean.log`, `logs/phase-tagpanelid1-cleanup.log`.
