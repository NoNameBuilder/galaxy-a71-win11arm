# PANELDESC1 audit — `PanelDescription` lines in all 6 bodies in stock DisplayDxe.efi

Lane PANELDESC1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-paneldesc1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `TEXT1080_1-AUDIT.md` (`(1080x2400)` desc @235158 in hdr4, per-slice table), `PREOPEN3_1-AUDIT.md` (hdr3 `[230033,234218)`, block-start method), `DSIXML1-AUDIT.md` (opens/panel names/descriptions per body).

**VERDICT: PANELDESC-LINES-NAMED** — whole-binary ASCII `PanelDescription` = **12** hits (§1): exactly one open+close pair per body header, 2 per body × 6 bodies, 0 elsewhere. Per-body owners (§2): `VirtioDSI`, `AMS622MR01`, `AMB667UM06` (A71), `AMS667UK01`, `AMS646UJ01`, `AMS670TA01`. `1080x2400` substring = **4** hits (§3), each nested inside the `PanelDescription` value of bodies 3–6; bodies 1–2 hold `640x480` / `1080x1920` instead. Overlap arithmetic §3: 4 offset-disjoint, 4/4 value-nested, 0 stray.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`PANELDESC_HITS=12 PANELDESC_OPEN=6 PANELDESC_CLOSE=6`
`PANELDESC_AT=211971,212015,224532,224600,230105,230175,235106,235176,240030,240100,244926,244996`
`PANELDESC_XML=211892,224460,230033,235034,239958,244854`
`PANELDESC_OPEN_TAG_AT=211970,224531,230104,235105,240029,244925`
`RES1080X2400_HITS=4 RES1080X2400_AT=230157,235158,240082,244978`

## 1. Live binary + whole-binary census

Tree binary (TEXT1080_1 §1 / DSIXML1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

ASCII `PanelDescription` whole-binary (stdlib `bytes.find` overlap scan): **12** @ `211971,212015,224532,224600,230105,230175,235106,235176,240030,240100,244926,244996`. Split by preceding byte: `<PanelDescription>` open ×6 (substring at +1 after `<`), `</PanelDescription>` close ×6 (substring at +2 after `</`) — no other form (no attribute-bearing or bare-word occurrence). `<?xml` headers re-located live ×6 @ `211892,224460,230033,235034,239958,244854` (DSIXML1 §1 / TEXT1080_1 §1 MATCH).

## 2. Per-hit ownership + value text

Method (stated): each hit assigned to the body whose `<?xml` block start is nearest preceding it (`max(xml ≤ hit)`), i.e. the header `[<?xml_i, <DSIInitSequence>_i)` of DSIXML1 §2 — shifted-by-one slice ownership (TEXT1080_1 §2) does not apply here, hits are inside headers by this rule. Value text = bytes between `<PanelDescription>` and `</PanelDescription>` (regex `<PanelDescription>([^<]*)</PanelDescription>`), verbatim per hit. Context = `d[off-48 : off+16+48]` (112B, 16 = len(`PanelDescription`)), ≤12 runs quoted total (§2 table below is the full set).

| # | owner body (`<?xml` @, `<PanelName>`) | open hit @ (value follows) | close hit @ | value text (verbatim) | `1080x2400` inside value |
|---|---|---|---|---|---|
| 1 | `VirtioDSI` (`<?xml`@211892) | 211971 | 212015 | `DSI Model (640x480 24bpp)` | — (640x480) |
| 2 | `AMS622MR01` (`<?xml`@224460) | 224532 | 224600 | `LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)` | — (1080x1920; `Vidoe` [sic]) |
| 3 | `AMB667UM06` A71 (`<?xml`@230033) | 230105 | 230175 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | @230157 |
| 4 | `AMS667UK01` (`<?xml`@235034) | 235106 | 235176 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | @235158 |
| 5 | `AMS646UJ01` (`<?xml`@239958) | 240030 | 240100 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | @240082 |
| 6 | `AMS670TA01` (`<?xml`@244854) | 244926 | 244996 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | @244978 |

All 12 hits lie in `[<?xml_i, open_i)` headers (opens `213822,228737,234218,239219,244143,249037`); 0 in inner bodies, 0 outside headers. A71's own pair is body3 @230105/@230175 in hdr3 `[230033,234218)` (PREOPEN3_1 block start 230033); TEXT1080_1's @235158 desc hit is the `1080` inside body4's value here.

±48B contexts (12 runs, file order, verbatim):
```
211971 `tf-8"?>    <PanelName>VirtioDSI</PanelName>    <PanelDescription>DSI Model (640x480 24bpp)</PanelDescription>   `
212015 `   <PanelDescription>DSI Model (640x480 24bpp)</PanelDescription>    <Group id="Active Timing">        <Horizont`
224532 `ding="utf-8"?><PanelName>AMS622MR01</PanelName><PanelDescription>LSI Single DSI Vidoe Mode Panel (1080x1920 24bp`
224600 ` Single DSI Vidoe Mode Panel (1080x1920 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un`
230105 `ding="utf-8"?><PanelName>AMB667UM06</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24`
230175 `ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un`
235106 `ding="utf-8"?><PanelName>AMS667UK01</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24`
235176 `ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un`
240030 `ding="utf-8"?><PanelName>AMS646UJ01</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24`
240100 `ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un`
244926 `ding="utf-8"?><PanelName>AMS670TA01</PanelName><PanelDescription>LSI Single DSI Command Mode Panel (1080x2400 24`
244996 `ingle DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><Group id="Active Timing"> <HorizontalActive un`
```

## 3. `1080x2400` cross-check vs PanelDescription hits

ASCII `1080x2400` whole-binary: **4** @ `230157,235158,240082,244978` (TEXT1080_1 §2 offsets are the `1080` halves of these 4, plus unrelated timing `1080`s — distinct token).

Reconciliation arithmetic:
- Offset overlap: `1080x2400` set ∩ `PanelDescription` set = **0** (no shared offset; tokens are disjoint strings).
- Value nesting: each `1080x2400` hit lies strictly between its body's open-hit end and close-hit start — `230105+16 < 230157 < 230175`, `235106+16 < 235158 < 235176`, `240030+16 < 240082 < 240100`, `244926+16 < 244978 < 244996` — **4/4 nested**, 0 stray `1080x2400` outside a `PanelDescription` value.
- Complement: 12 PanelDescription hits − 4 nested-res hits = 8 hits (2 pairs, bodies 1–2) whose values carry `640x480` / `1080x1920`, not `1080x2400`. 4+8=12 ✓; per-body: `1080x2400`-in-value = 0,0,1,1,1,1.

**VERDICT: PANELDESC-LINES-NAMED** — sha MATCH (§1), 12 hits / 6 pairs with per-body owners + verbatim values + ±48B contexts (§2), `1080x2400` 4/4 value-nested reconciliation (§3). Gaps: none for naming/counts; strings scope only (caps) — no selection/replay semantics claimed, and hdr3 timing tags are HDR3TIMING1 lane scope, not duplicated here.

## 4. Harness

`scripts/test-paneldesc1.py` (stdlib only, ≤30s): live re-scan asserts §1–§3 actuals — size/sha MATCH, `PanelDescription` 12 hits exact + 6 open/6 close split, `<?xml` ×6 exact, nearest-preceding-`<?xml` ownership per hit, per-body values verbatim + `@235158`-in-body4 check, all 12 ±48B contexts exact and quoted in audit, `1080x2400` 4 hits exact + 0 offset-overlap + 4/4 value-nesting arithmetic, audit machine tokens. `--seed` flips `PANELDESC-LINES-NAMED`→`PANELDESC-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-paneldesc1/` self-cleaned + verified absent every run. Logs: `logs/phase-paneldesc1-harness.log`, `logs/phase-paneldesc1-seed.log`, `logs/phase-paneldesc1-harness-postclean.log`, `logs/phase-paneldesc1-cleanup.log`.
