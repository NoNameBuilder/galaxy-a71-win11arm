# TAGORDER1 audit — timing tag slots vs hdr3 XML tag order in stock DisplayDxe.efi

Lane TAGORDER1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings decode only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-tagorder1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `TAGDSI1-AUDIT.md` (slot indices/method + DSI-Timing flagged list verbatim, §1–§2.1), `HDR3TIMING1-AUDIT.md` (hdr3 `DSITiming*` 26 pairs, §1).

**VERDICT: TAGORDER-ORDER-NAMED** (tables §1–§3) — binary sha **MATCH** (§1, no mismatch headline), slots 53–78 re-decode **MATCH TAGDSI1** (§1, no drift headline; 26 strings), positional compare vs hdr3 XML order (§2): **identical-prefix length 0, total positional matches 3/26** (positions 6, 11, 13 = slots 59, 64, 66), first divergence **position 0 / slot 53** (§3), sorted sets **equal 26/26** (§3, TAGDSI1 set basis re-verified).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`TAGORDER_SHA=MATCH TAGORDER_STRIDE=46 TAGORDER_FIRST=254776 TAGORDER_SLOTS=53-78 TAGORDER_SLOT_COUNT=26 TAGORDER_SLOTS_MATCH_TAGDSI1=MATCH`
`TAGORDER_PREFIX_IDENTICAL=0 TAGORDER_POSITIONAL_MATCHES=3 TAGORDER_POSITIONAL_MATCH_POSITIONS=6,11,13 TAGORDER_POSITIONAL_MATCH_SLOTS=59,64,66`
`TAGORDER_FIRST_DIVERGENCE_POS=0 TAGORDER_FIRST_DIVERGENCE_SLOT=53`
`TAGORDER_SORTED_SET_EQUAL=26/26 TAGORDER_SET_COUNTS=26,26 TAGORDER_HDR3_DSITIMING=26`

## 1. Live binary + slot re-decode slots 53–78 (26 rows, no drift)

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Method (quoted, TAGDSI1 §1): "slots start at 254776, stride 46B. Per slot, string = slot bytes `d[off:off+46]` trimmed at the first NUL (`split(b'\x00',1)[0]`), decoded ASCII; pre-NUL bytes printable 0x20–0x7e, byte after each string NUL within the slot (harness-asserted)." Slot offset = `254776 + 46*slot`.

TAGDSI1 flagged list (quoted verbatim, TAGDSI1 §2.1): **26 slots, contiguous 53–78** — `DSITimingHSZeroOverride, DSITimingHSZeroValue, DSITimingHSExitOverride, DSITimingHSExitValue, DSITimingHSPrepareOverride, DSITimingHSPrepareValue, DSITimingHSTrailOverride, DSITimingHSTrailValue, DSITimingHSRequestOverride, DSITimingHSRequestValue, DSITimingCLKZeroOverride, DSITimingCLKZeroValue, DSITimingCLKTrailOverride, DSITimingCLKTrailValue, DSITimingCLKPrepareOverride, DSITimingCLKPrepareValue, DSITimingCLKPreOverride, DSITimingCLKPreValue, DSITimingCLKPostOverride, DSITimingCLKPostValue, DSITimingTASureOverride, DSITimingTASureValue, DSITimingTAGoOverride, DSITimingTAGoValue, DSITimingTAGetOverride, DSITimingTAGetValue`.

Live re-decode (actuals; every row MATCH TAGDSI1 above, no drift):

|slot|offset|string|
|---|---:|---|
|53|257214|DSITimingHSZeroOverride|
|54|257260|DSITimingHSZeroValue|
|55|257306|DSITimingHSExitOverride|
|56|257352|DSITimingHSExitValue|
|57|257398|DSITimingHSPrepareOverride|
|58|257444|DSITimingHSPrepareValue|
|59|257490|DSITimingHSTrailOverride|
|60|257536|DSITimingHSTrailValue|
|61|257582|DSITimingHSRequestOverride|
|62|257628|DSITimingHSRequestValue|
|63|257674|DSITimingCLKZeroOverride|
|64|257720|DSITimingCLKZeroValue|
|65|257766|DSITimingCLKTrailOverride|
|66|257812|DSITimingCLKTrailValue|
|67|257858|DSITimingCLKPrepareOverride|
|68|257904|DSITimingCLKPrepareValue|
|69|257950|DSITimingCLKPreOverride|
|70|257996|DSITimingCLKPreValue|
|71|258042|DSITimingCLKPostOverride|
|72|258088|DSITimingCLKPostValue|
|73|258134|DSITimingTASureOverride|
|74|258180|DSITimingTASureValue|
|75|258226|DSITimingTAGoOverride|
|76|258272|DSITimingTAGoValue|
|77|258318|DSITimingTAGetOverride|
|78|258364|DSITimingTAGetValue|

## 2. Positional compare vs hdr3 XML order (26 rows)

XML order source (quoted): HDR3TIMING1 §1 lists the hdr3 block `[230033,234218)` `DSITiming*` content as 26 pairs — the 13 `*Value` names in XML order (`DSITimingCLKZeroValue` @233226, `DSITimingCLKPrepareValue` @233297, `DSITimingCLKTrailValue` @233369, `DSITimingHSExitValue` @233437, `DSITimingHSZeroValue` @233503, `DSITimingHSPrepareValue` @233572, `DSITimingHSTrailValue` @233642, `DSITimingHSRequestValue` @233712, `DSITimingTASureValue` @233782, `DSITimingTAGoValue` @233847, `DSITimingTAGetValue` @233910, `DSITimingCLKPreValue` @234115, `DSITimingCLKPostValue` @234182; value offsets) plus their 13 `*Override` counterparts grouped ("overrides `True` at CLKZero/Prepare/Trail, HSExit/Zero/Prepare/Trail/Request, TASure/Go/Get, CLKPre/Post"). The full 26-name sequential XML order, live re-parsed from `<DSITiming…` open tags in that block, is stated verbatim in TAGDSI1 §3: `DSITimingCLKZeroOverride, DSITimingCLKPrepareOverride, DSITimingCLKTrailOverride, DSITimingHSExitOverride, DSITimingHSZeroOverride, DSITimingHSPrepareOverride, DSITimingHSTrailOverride, DSITimingHSRequestOverride, DSITimingTASureOverride, DSITimingTAGoOverride, DSITimingTAGetOverride, DSITimingCLKZeroValue, DSITimingCLKPrepareValue, DSITimingCLKTrailValue, DSITimingHSExitValue, DSITimingHSZeroValue, DSITimingHSPrepareValue, DSITimingHSTrailValue, DSITimingHSRequestValue, DSITimingTASureValue, DSITimingTAGoValue, DSITimingTAGetValue, DSITimingCLKPreOverride, DSITimingCLKPostOverride, DSITimingCLKPreValue, DSITimingCLKPostValue`. Live re-parse this lane (harness-asserted, open-tag `<` offsets in table) == that order exactly.

Compare method (stated): position = 0-based index within the 26 (slot sequence 53–78 in §1 order vs XML sequence above); MATCH iff slot string == XML tag name, case-sensitive full-string equality; `xml @` = `<` of the XML open tag.

|pos|slot|slot string|XML tag name|xml @|result|
|---:|---:|---|---|---:|---|
|0|53|DSITimingHSZeroOverride|DSITimingCLKZeroOverride|232406|differ|
|1|54|DSITimingHSZeroValue|DSITimingCLKPrepareOverride|232477|differ|
|2|55|DSITimingHSExitOverride|DSITimingCLKTrailOverride|232554|differ|
|3|56|DSITimingHSExitValue|DSITimingHSExitOverride|232627|differ|
|4|57|DSITimingHSPrepareOverride|DSITimingHSZeroOverride|232696|differ|
|5|58|DSITimingHSPrepareValue|DSITimingHSPrepareOverride|232765|differ|
|6|59|DSITimingHSTrailOverride|DSITimingHSTrailOverride|232840|MATCH|
|7|60|DSITimingHSTrailValue|DSITimingHSRequestOverride|232911|differ|
|8|61|DSITimingHSRequestOverride|DSITimingTASureOverride|232986|differ|
|9|62|DSITimingHSRequestValue|DSITimingTAGoOverride|233055|differ|
|10|63|DSITimingCLKZeroOverride|DSITimingTAGetOverride|233120|differ|
|11|64|DSITimingCLKZeroValue|DSITimingCLKZeroValue|233187|MATCH|
|12|65|DSITimingCLKTrailOverride|DSITimingCLKPrepareValue|233255|differ|
|13|66|DSITimingCLKTrailValue|DSITimingCLKTrailValue|233329|MATCH|
|14|67|DSITimingCLKPrepareOverride|DSITimingHSExitValue|233399|differ|
|15|68|DSITimingCLKPrepareValue|DSITimingHSZeroValue|233465|differ|
|16|69|DSITimingCLKPreOverride|DSITimingHSPrepareValue|233531|differ|
|17|70|DSITimingCLKPreValue|DSITimingHSTrailValue|233603|differ|
|18|71|DSITimingCLKPostOverride|DSITimingHSRequestValue|233671|differ|
|19|72|DSITimingCLKPostValue|DSITimingTASureValue|233744|differ|
|20|73|DSITimingTASureOverride|DSITimingTAGoValue|233811|differ|
|21|74|DSITimingTASureValue|DSITimingTAGetValue|233873|differ|
|22|75|DSITimingTAGoOverride|DSITimingCLKPreOverride|233937|differ|
|23|76|DSITimingTAGoValue|DSITimingCLKPostOverride|234006|differ|
|24|77|DSITimingTAGetOverride|DSITimingCLKPreValue|234077|differ|
|25|78|DSITimingTAGetValue|DSITimingCLKPostValue|234143|differ|

Counts (actuals, harness re-counted live): **identical-prefix length 0** (position 0 already differs, §3); **total positional matches 3/26** — positions 6, 11, 13 (`DSITimingHSTrailOverride` slot59, `DSITimingCLKZeroValue` slot64, `DSITimingCLKTrailValue` slot66); remaining 23 positions differ. XML groups first 11 `*Override` tags, then `*Value` tags (CLKPre/CLKPost overrides+values last), slots interleave Override/Value pairs — stated pattern, not an error.

## 3. First divergence + sorted-set equality

First divergence (verbatim values; NONE token does not apply — divergence exists at the first position):
- position: `0` (0-based within the 26)
- slot: `53` @`257214`, slot string `DSITimingHSZeroOverride`
- XML tag name @232406: `DSITimingCLKZeroOverride`
- result: `differ` (hence identical-prefix length **0**)

Sorted-set equality: **TAGORDER_SORTED_SET_EQUAL=26/26** — sorted(slot strings 53–78) == sorted(XML names), each side 26 unique names, 0 names on either side unmatched. Arithmetic basis re-verified live (TAGDSI1 §3: matched 26, hdr3-not-in-slots 0, DSI-Timing-slots-not-in-hdr3 0): `|slots| = 26`, `|XML| = 26`, `|intersection| = 26`, so sorted lists are equal while sequences are not (prefix 0, matches 3/26, §2).

## 4. Gaps

(a) HDR3TIMING1 §1 on its own abbreviates the 13 `*Override` names (grouped suffixes) and lists `*Value` names with value offsets; the full sequential 26-name XML order used in §2 is the TAGDSI1 §3 live open-tag list for the same block `[230033,234218)`, re-parsed live here and asserted == by the harness — no name was inferred from context alone. (b) Slot tail bytes after each name's NUL not decoded (TAGDSI1 §4a stands); order claim is name-sequence only. (c) XML values (`True`/`0x…`) out of scope — positional compare is tag-name vs slot-string only. (d) Positional coincidence (3 MATCH rows) is positional equality only; no pairing/semantics beyond position claimed.

**VERDICT: TAGORDER-ORDER-NAMED** (tables §1–§3) — sha MATCH (§1), slots 53–78 MATCH TAGDSI1 no drift (§1, 26 rows), prefix-identical 0 / positional matches 3/26 at 6,11,13 (§2), first divergence pos0/slot53 `DSITimingHSZeroOverride` vs `DSITimingCLKZeroOverride` (§3), sorted-set equal 26/26 (§3); gaps (a)–(d).

## 5. Harness

`scripts/test-tagorder1.py` (stdlib only, ≤30s): live re-decode asserts §1–§3 actuals — size/sha MATCH, slots 53–78 == expected ×26 with offsets `254776+46*slot`, NUL-terminated/printable/unique, §1 audit table == live, hdr3 block live open-tag order == expected XML ×26 with offsets, §2 audit positional table == live compare ×26 (prefix 0, matches at 6/11/13), first-divergence pos0/slot53 verbatim values, sorted-set equal 26/26 (26 unique each side, 0 unmatched), source audits TAGDSI1/HDR3TIMING1 tokens + value names present, audit machine tokens/verdict. `--seed` flips `TAGORDER-ORDER-NAMED`→`TAGORDER-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-tagorder1/` self-cleaned + verified absent every run. Logs: `logs/phase-tagorder1-harness.log`, `logs/phase-tagorder1-seed.log`, `logs/phase-tagorder1-harness-postclean.log`, `logs/phase-tagorder1-cleanup.log`.
