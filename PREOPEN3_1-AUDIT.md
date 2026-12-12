# PREOPEN3_1 audit — pre-open#3 header window `[233218,234218)` in stock DisplayDxe.efi

Lane PREOPEN3_1 (slug preopen3, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-preopen3/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `TEXT1080_1-AUDIT.md` (per-slice table + hit offsets/contexts exact), `DSIXML1-AUDIT.md` (opens/panel order), `BODY3TAIL1-AUDIT.md` (shifted-header interpretation).

**VERDICT: PREOPEN3-A71HDR-NAMED** — window `[233218,234218)` (1000B before open#3 `AMB667UM06` @234218) is a single printable run, the tail fragment of hdr3's run#4 (`DSITimingCLK*` elements, ending `</Group>` @234210), **not** a panel-name/timing-number block: `AMB667UM06`/`PanelName`/`HorizontalActive`/`VerticalActive`/`1080`/`2400` all occur **0× inside the window** (§1–§2). The header block that the window tails belongs to starts earlier, at `<?xml` @230033 with `<PanelName>` value `AMB667UM06` @230082 — stated from the extended file-order runs, not from the window cut (§2). Symmetry window before open#4 is byte-identical except `DSITimingCLKPostValue`, 2B differing (§3). Gap named in §2/§4: the 1000B window itself carries no name/timing-number hits; naming comes from hdr3 runs extending ~3.2kB before the window.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`PREOPEN3_OPEN3=234218 PREOPEN3_WIN_START=233218 PREOPEN3_WIN_END=234218 PREOPEN3_WIN_LEN=1000`
`PREOPEN3_RUNS=1 PREOPEN3_RUN_AT=233218 PREOPEN3_RUN_LEN=1000 PREOPEN3_PRINT=1000 PREOPEN3_ZERO=0 PREOPEN3_LF=0`
`PREOPEN3_INWIN_AMB667UM06=0 PREOPEN3_INWIN_PANELNAME=0 PREOPEN3_INWIN_HACT=0 PREOPEN3_INWIN_VACT=0 PREOPEN3_INWIN_1080=0 PREOPEN3_INWIN_2400=0`
`PREOPEN3_BLOCK_START=230033 PREOPEN3_HDR3_PANELNAME_TAG=230071 PREOPEN3_HDR3_PANELNAME_AT=230082 PREOPEN3_GROUP_CLOSE_AT=234210`
`PREOPEN3_HDR3_1080_AT=230157,230256 PREOPEN3_HDR3_2400_AT=230162,230711,232233,232278 PREOPEN3_HDR3_HACT_VAL=230256 PREOPEN3_HDR3_VACT_VAL=230711`
`PREOPEN3_SYM_WIN_START=238219 PREOPEN3_SYM_WIN_END=239219 PREOPEN3_SYM_RUNS=1 PREOPEN3_SYM_RUN_AT=238219 PREOPEN3_SYM_GROUP_CLOSE_AT=239211`
`PREOPEN3_SYM_INWIN_AMS667UK01=0 PREOPEN3_SYM_INWIN_1080=0 PREOPEN3_SYM_INWIN_2400=0 PREOPEN3_SYM_INWIN_HACT=0`
`PREOPEN3_SYM_HDR4_XML=235034 PREOPEN3_SYM_PANELNAME_AT=235083 PREOPEN3_SYM_HACT_VAL=235257 PREOPEN3_SYM_VACT_VAL=235712`
`PREOPEN3_WIN_DIFF_AT=234184,234185 PREOPEN3_WIN_DIFF_BYTES=0Fvs10`

## 1. Live binary + window bounds

Tree binary (TEXT1080_1 §1 / DSIXML1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Opens re-verified `213822,228737,234218,239219,244143,249037`; `<?xml` ×6 @ `211892,224460,230033,235034,239958,244854`. Window = `[234218−1000, 234218)` = `[233218,234218)`, 1000B, i.e. the last 1000B before open#3 (A71 `AMB667UM06` body, DSIXML1 §2). Byte profile: printable **1000** / zero **0** / LF **0** (no non-printable byte at all).

## 2. Window runs (≤40) + header-start candidate

Method: maximal printable runs `[\x20-\x7e]{4,}` in `[233218,234218)` at true file offsets, file order. Exactly **1 run** (quoted first120/last120 verbatim):

```
1 233218 len1000 first120=`nteger">0x27</DSITimingCLKZeroValue> <DSITimingCLKPrepareValue units="integer">0x0A</DSITimingCLKPrepareValue> <DSITimin` last120=` units="integer">0x3B</DSITimingCLKPreValue> <DSITimingCLKPostValue units="integer">0x0F</DSITimingCLKPostValue></Group>` class=timing-tail (DSITimingCLK*/DSITimingHS*/DSITimingTA* close/open tags, then </Group>)
```

The run starts mid-word (`nteger">…`, tail of an `integer` attribute) — the window cut at 233218 falls **inside** a run, not at a run/block boundary. In full-header coordinates (same run method over hdr3 `[230033,234218)`, 4185B) hdr3 has 4 runs: `230033` len2341 (`<?xml …<PanelName>AMB667UM06…`), `232375` len4 (`  00`), `232380` len24 (` </DSIControllerMapping>`), `232405` len1813 (` <DSITimingCLKZeroOverride …`). The window run is run#4's last 1000B (window start = run#4 start +813, window end = run#4 end = open#3).

Hits **inside the window**: `AMB667UM06`=0, `PanelName`=0, `HorizontalActive`=0, `VerticalActive`=0, `1080`=0, `2400`=0, `<?xml`=0, `<DSIInitSequence>`=0; `</Group>` @234210 (seg ends `</Group>`, last 8B). Element tag names in window: `DSITimingCLKZeroValue`, `DSITimingCLKPrepareValue`, `DSITimingCLKTrailValue`, `DSITimingHSExitValue`, `DSITimingHSZeroValue`, `DSITimingHSPrepareValue`, `DSITimingHSTrailValue`, `DSITimingHSRequestValue`, `DSITimingTASureValue`, `DSITimingTAGoValue`, `DSITimingTAGetValue`, `DSITimingCLKPreOverride`, `DSITimingCLKPostOverride`, `DSITimingCLKPreValue`, `DSITimingCLKPostValue`, `Group` (open+close each).

**Header start candidate (from extended runs): `230033`.** The panel-name block does **not** begin within the window; it begins at hdr3 run#1 @230033 (`<?xml` @230033, `<PanelName>` tag @230071, value `AMB667UM06` @230082), and its timing hits sit there too: `1080` @230157 (PanelDescription `(1080x2400 24bpp)`) and @230256 (`<HorizontalActive …>1080`, TEXT1080_1 §2–§3), `2400` @230162, @230711 (`VerticalActive` value), @232233, @232278. **Preceding run class** before block start 230033: previous-body (body2) post-close segment `[228802,230033)` — XML tail fragment runs @228802 (`<TLMMGPIODefaultHigh …><Group id='Backlight Configuration'>…`) ending `</Group>` @229064, then code-string runs (@229074 `PBA_BOOTING_FHD_init`, @229248 `S6E3FA9_AMB667UM06_FHD_octa_init`, … last run @230007 `dlen (%d), data_idx (%d)`) — i.e. previous body tail + code strings, no header block. So 233218 is an arbitrary mid-run cut; block start stated from runs is **230033**, 3185B before the window.

## 3. Symmetry spot — 1000B before open#4 `[238219,239219)`

Same method. Exactly **1 run**, 1000B all-printable (0 zero, 0 LF), class timing-tail, ends `</Group>` @239211:

```
1 238219 len1000 first120=`nteger">0x27</DSITimingCLKZeroValue> <DSITimingCLKPrepareValue units="integer">0x0A</DSITimingCLKPrepareValue> <DSITimin` last120=` units="integer">0x3B</DSITimingCLKPreValue> <DSITimingCLKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>`
```

Inside this window likewise: `AMS667UK01`=0, `1080`=0, `2400`=0, `HorizontalActive`=0, `PanelName`=0. The two windows differ in exactly 2 bytes: rel offsets 966–967 = absolute `234184,234185` `0F` (pre3 `DSITimingCLKPostValue`) vs `10` (pre4). Hdr4 runs in full coordinates mirror hdr3 exactly (4 runs, same lengths/offsets +5001): `<?xml` @235034, `<PanelName>` tag @235072, value `AMS667UK01` @235083, `HorizontalActive` value `1080` @235257, `VerticalActive` value `2400` @235712. **Confirms header-before-open pattern**: each open#i is immediately preceded (ending exactly at the open, `</Group>` last) by its own named panel header; the shifted-by-one ownership (TEXT1080_1 §2, BODY3TAIL1 §1) is structural, and the 1000B pre-open windows are the identical header-tail fragment in both cases.

## 4. Gaps

(a) The 1000B window contains no panel-name and no `1080`/`2400` text — any claim locating `AMB667UM06` or timing numbers *inside* `[233218,234218)` would be false; naming/timing offsets above are hdr3-full coordinates (230033…232278), harness-verified. (b) Block start 230033 and preceding-segment class use runs extended outside the window (hdr3 run census + `[228802,230033)` segment), stated here as method, not window-internal evidence. (c) Strings scope only (caps): no replay/selection semantics decoded.

**VERDICT: PREOPEN3-A71HDR-NAMED** — sha MATCH (§1), 1-run window table + zero in-window name/timing hits (§2), block start 230033 from extended runs (§2), sym window 2B-diff + hdr4 mirror (§3); gap (a) above is the load-bearing caveat.

## 5. Harness

`scripts/test-preopen3.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, opens/xmls, window bounds/profile, 1 run exact (offset/len/first120/last120), zero in-window tokens, `</Group>` @234210 + seg tail, hdr3 4-run census + window=subsegment (run#4+813), hdr3 name/timing value offsets, preceding-segment runs (`</Group>` @229064 in `[228802,230033)`, code run @230007), sym window 1 run exact + zero tokens + `</Group>` @239211, 2B window diff `0Fvs10` @234184,234185, hdr4 name/timing offsets, audit machine tokens + quoted run strings. `--seed` flips `PREOPEN3-A71HDR-NAMED`→`PREOPEN3-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-preopen3/` self-cleaned + verified absent every run. Logs: `logs/phase-preopen3-harness.log`, `logs/phase-preopen3-seed.log`, `logs/phase-preopen3-harness-postclean.log`, `logs/phase-preopen3-cleanup.log`.
