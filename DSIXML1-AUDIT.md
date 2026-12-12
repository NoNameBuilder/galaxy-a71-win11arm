# DSIXML1 audit — which panel each of the 6 XML init bodies in stock DisplayDxe.efi inits

Lane DSIXML1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-dsixml1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSIINIT1-AUDIT.md` (tree path, open marker `<DSIInitSequence>`, offsets/gaps, body sizes), `SIMPLEFB1-AUDIT.md` §3 (binary path/sha), `GOP1-AUDIT.md` §2 (`samsung_panel_*`, `S6E3FA9` strings, a71 disk XML `AMB667UM06`).

**VERDICT: DSIXML-BODIES-NAMED** — each of the 6 `<DSIInitSequence>` bodies is named by the `<PanelName>` in its own preceding panel XML (§2): `VirtioDSI`, `AMS622MR01`, `AMB667UM06`, `AMS667UK01`, `AMS646UJ01`, `AMS670TA01`. `S6E3FA9` is **not** a body and not in any body header/inner text: it is scattered code/name strings (§3) — 6 pre-first-body + 4 in slice2 + 4 in slice3, 0 in every `<?xml`→open header and every inner body. A71-relevant body is body3 `AMB667UM06` (1080x2400 command mode, §2; GOP1 a71 disk XML names the same `S6E3FA9 AMB667UM06` panel). Slice method caveat (§4): `[open_i, open_{i+1})` slices contain the *next* panel's `<PanelName>`/head, shifted by one — naming must use the preceding `<PanelName>`, not the slice's.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`DSIXML_OPEN=6 DSIXML_CLOSE=6 DSIXML_PANELNAME=6 DSIXML_S6E3FA9=14 DSIXML_SAMSUNG_PANEL=3`
`DSIXML_OPENS=213822,228737,234218,239219,244143,249037`
`DSIXML_GAPS=14915,5481,5001,4924,4894 DSIXML_SLICE6_CAP=2048`
`DSIXML_INNER_ROWS=1,3,23,18,17,12 DSIXML_XML_TO_CLOSE_TAGS=79,143,139,139,139,139`
`DSIXML_SLICE_S6E=0,4,4,0,0,0 DSIXML_SLICE_PANELTOK=1,10,5,5,5,0`
`DSIXML_TRUE_PANELS=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01`

## 1. Live binary + body re-location

Tree binary (SIMPLEFB1 §3 / DSIINIT1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** DSIINIT1/SIMPLEFB1 token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Open marker (DSIINIT1 §3 quoted structure): `<DSIInitSequence>` ×6 @ **213822, 228737, 234218, 239219, 244143, 249037**; close `</DSIInitSequence>` ×6 @ 213856, 228784, 234517, 239461, 244379, 249189. Gaps (next-open − open) **14915, 5481, 5001, 4924, 4894** — re-verified exact. `<?xml` ×6 @ 211892, 224460, 230033, 235034, 239958, 244854; `<PanelName>` ×6 @ 211934, 224498, 230071, 235072, 239996, 244892.

Methods (§2–§4): true panel = `<PanelName>…</PanelName>` in the `<?xml` segment preceding its open; inner body = bytes between open/close tags (17B tag); command-ish count = non-empty hex-row lines in inner body (method stated, e.g. `29 F0 5A 5A` per line), with XML tag count `<[^>]+>` in `[<?xml, close]` as secondary; slice = `[open_i, open_{i+1})`, body6 slice capped at +2048B (no next open — stated cap, `DSIXML_SLICE6_CAP=2048`); header = `[<?xmlstart, open)`.

## 2. Per-body table — true panel, sizes, command rows

| # | open @ | true panel (`<PanelName>` @, preceding) | `<PanelDescription>` (same header) | slice B (next−open; #6 capped) | inner B / hex rows | XML-to-close tags | S6E3FA9 in slice / own hdr+inner |
|---|---|---|---|---|---|---|---|
| 1 | 213822 | `VirtioDSI` @211934 | `DSI Model (640x480 24bpp)` | 14915 | 17 / 1 (`32 00 00`) | 79 | N 0 / 0,0 |
| 2 | 228737 | `AMS622MR01` @224498 | `LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)` [sic] | 5481 | 30 / 3 (`FF a0`…) | 143 | N 0 / 0,0 |
| 3 | 234218 | `AMB667UM06` @230071 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | 5001 | 282 / 23 (`05 11 00`…) | 139 | Y 4 / 0,0 |
| 4 | 239219 | `AMS667UK01` @235072 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | 4924 | 225 / 18 (`05 11 00`…) | 139 | N 0 / 0,0 |
| 5 | 244143 | `AMS646UJ01` @239996 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | 4894 | 219 / 17 (`05 11 00`…) | 139 | N 0 / 0,0 |
| 6 | 249037 | `AMS670TA01` @244892 | `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` | cap 2048 (no next open) | 135 / 12 (`05 11 00`…) | 139 | N 0 (cap) / 0,0 |

Header lengths `[<?xml,open)`: 1930, 4277, 4185, 4185, 4185, 4183. Bodies 3–6 share first-row head `05 11 00` (DSIINIT1 §3). Body3 is the A71 panel by name+mode: GOP1 §2 a71 disk XML `:2` `<PanelDescription>ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>` — same `AMB667UM06` + 1080x2400 command mode as body3 above, even though the binary body3 header text itself contains no `S6E3FA9` token.

## 3. S6E3FA9 — scattered, not a body

Global `S6E3FA9` ASCII ×14 @ 210112, 210193, 210336, 210417, 210560, 210641, 229248, 229326, 229510, 229699, 234864, 234920, 234976, 235015. All 14 sit in standalone code/name runs (≥4 printable), none in any §2 header or inner body (verified 0/0 per body, §2 last col):

Pre-first-body name table (6, before `<?xml`@211892, hence in no slice):
```
210112 S6E3FA9_AMS667UK01_FHD_cmd
210180 ss_dsi_panel_S6E3FA9_AMS667UK01_FHD:
210336 S6E3FA9_AMB667UM06_FHD_cmd
210404 ss_dsi_panel_S6E3FA9_AMB667UM06_FHD:
210560 S6E3FA9_AMB667UM07_FHD_cmd
210628 ss_dsi_panel_S6E3FA9_AMB667UM07_FHD:
```
(`AMB667UM07` here has no `<PanelName>` body among the 6 — name-string only.)

Slice2 cluster (4, @229248–229699, after body2 close, before body3 `<?xml`@230033):
```
229248 S6E3FA9_AMB667UM06_FHD_octa_init
229303 display_panel_power_up_S6E3FA9_AMB667UM06
229485 display_panel_power_down_S6E3FA9_AMB667UM06
229679 check_support_panel_S6E3FA9_AMB667UM06
```
Slice3 cluster (4, @234864–235015, after body3 close, before body4 `<?xml`@235034):
```
234864 S6E3FA9_AMS667UK01_FHD_octa_init
234897 display_panel_power_up_S6E3FA9_AMS667UK01
234951 display_panel_power_down_S6E3FA9_AMS667UK01
234995 check_support_panel_S6E3FA9_AMS667UK01
```
No `<PanelName>S6E3FA9…</PanelName>` exists (PanelName values are exactly the §2 six). `samsung_panel` ×3 @195554, 196089, 196532 (`samsung_panel_reset`, `samsung_panel_power_up`, `samsung_panel_select_xml_data`, GOP1 §2) likewise sits ~18kB before slice1 — in no slice, header, or inner body (0 in all slices).

## 4. Slice token census — shifted-by-one warning (method stated)

Panel-name token method: distinct `[A-Za-z][A-Za-z0-9_]{3,}` tokens in slice containing `S6E3FA9`/`samsung_panel`/`_panel_`/`panel_`/`AMS`/`AMB` or starting `AMS\d|AMB\d|ANA\d|SW\d|PBA_|VirtioDSI`, in offset order (≤12 quoted per body — none exceeds 12). `DSIXML_SLICE_PANELTOK=1,10,5,5,5,0`, `DSIXML_SLICE_S6E=0,4,4,0,0,0`:

- slice1 (14915): `AMS622MR01` — 1 token. This is body2's name (its `<?xml` head @224460 falls inside slice1), not body1's.
- slice2 (5481): `PBA_BOOTING_FHD_init`, `display_panel_power_up_PBA_BOOTING`, `PBA_BOOTING`, `S6E3FA9_AMB667UM06_FHD_octa_init`, `display_panel_power_up_S6E3FA9_AMB667UM06`, `display_panel_power_down_S6E3FA9_AMB667UM06`, `check_support_panel_S6E3FA9_AMB667UM06`, `panel_type`, `panel_color`, `AMB667UM06` — 10 tokens. Last token is body3's `<PanelName>` (head @230033 inside slice2).
- slice3 (5001): `S6E3FA9_AMS667UK01_FHD_octa_init`, `display_panel_power_up_S6E3FA9_AMS667UK01`, `display_panel_power_down_S6E3FA9_AMS667UK01`, `check_support_panel_S6E3FA9_AMS667UK01`, `AMS667UK01` — 5 tokens (last = body4's name). S6E=Y here, but tokens name AMS667UK01 (body4), not body3.
- slice4 (4924): `ANA6705_AMS667UK01_FHD_octa_init`, `display_panel_power_up_ANA6705_AMS667UK01`, `display_panel_power_down_ANA6705_AMS667UK01`, `check_support_panel_ANA6705_AMS667UK01`, `AMS646UJ01` — 5 tokens (last = body5's name). S6E=N.
- slice5 (4894): `ANA6705_AMS670TD01_FHD_octa_init`, `display_panel_power_up_ANA6705_AMS670TD01`, `display_panel_power_down_ANA6705_AMS670TD01`, `check_support_panel_ANA6705_AMS670TD01`, `AMS670TA01` — 5 tokens (last = body6's name). S6E=N. (`AMS670TD01` code strings vs body6 `AMS670TA01` PanelName — TD/TA differ as quoted.)
- slice6 (cap 2048, no next open): 0 tokens, S6E=N in capped window. Exact body6 size is inner 135B (§2); a next-open gap does not exist, so no gap size is claimed for #6.

Slice XML-tag counts (`<[^>]+>` in slice): 145, 147, 147, 147, 147, 10 (cap) — dominated by the next panel's header tags folded into slices 1–5, hence the inner hex-row count (§2) is the command-ish count, not the slice tag count.

## 5. Panel-selection evidence in body headers

Header = `[<?xmlstart, open)` per §2 (§1 method). Case-insensitive `default`/`first`/`selected`: **ABSENT (0) in all 6 headers** — no default/first-body/selected token marks any body. `Active` ×5 per header in all 6, but only timing fields, e.g. `<Group id="Active Timing">`, `<HorizontalActive>`, `<VerticalActive>` (open+close) — not selection. `DisplayPrimaryFlags`: body1 `<DisplayPrimaryFlags>0x2</DisplayPrimaryFlags>`, body2 `<DisplayPrimaryFlags>0x01000000</DisplayPrimaryFlags>`, bodies 3–6 **ABSENT** (no such tag in header). `<TLMMGPIODefaultHigh>` after body2's close (@228784 run) and global `samsung_panel_select_xml_data` (@196532) are outside all headers — GPIO/code strings, not header selection markers. Selection among the 6 XMLs is therefore not evidenced in body headers; the in-binary selector name is the code string `samsung_panel_select_xml_data` (GOP1 §2), whose logic is out of strings-only scope.

**VERDICT: DSIXML-BODIES-NAMED** — per-body table §2 (true panel per body), S6E3FA9 scattered per §3 (bodies 3-slice/4-slice clusters name AMB667UM06/AMS667UK01 code-side; no S6E body), selection token absent in headers per §5. Residual: body6 has no next-open gap (cap stated, §4); replay/selection logic beyond strings not decoded (caps).

## 6. Harness

`scripts/test-dsixml1.py` (stdlib only, ≤30s): live re-extract asserts §1–§5 actuals — size/sha, open/close/`<?xml`/PanelName offsets, gaps + slice6 cap, inner sizes/hex rows, XML-to-close + slice tag counts, PanelName/description per body, slice panel-token lists + S6E offsets/counts per slice, all 14 S6E runs exact, S6E/`samsung_panel` =0 in every header/inner, header `default`/`first`/`selected`=0 + `Active`×5 + `DisplayPrimaryFlags` values, audit machine tokens. `--seed` flips `DSIXML-BODIES-NAMED`→`DSIXML-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-dsixml1/` self-cleaned + verified absent every run. Logs: `logs/phase-dsixml1-harness.log`, `logs/phase-dsixml1-seed.log`, `logs/phase-dsixml1-harness-postclean.log`, `logs/phase-dsixml1-cleanup.log`.
