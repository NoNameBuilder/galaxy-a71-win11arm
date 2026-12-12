# PANELID1 audit — panel-selection mechanism in stock DisplayDxe.efi (how body#3 is picked)

Lane PANELID1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-panelid1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSIXML1-AUDIT.md` (6 XML bodies, opens/panel order, header selection tokens absent, `DisplayPrimaryFlags` only #1/#2), `DSIINIT1-AUDIT.md` (binary path/sha, token counts), `GOP1-AUDIT.md` §2 (`samsung_panel_select_xml_data` and other `samsung_panel_*` strings).

**VERDICT: PANELID-SELECTION-EVIDENCED** — selection logic is evidenced by tokens+windows (§2): a `match` hit sits in a code-string cluster logging `lcd_id`, `panel is matched`, `found supported panel` / `can not find supported panel, NEXT..`, `choose last panel`, `samsung_panel_select_xml_data`, `Selected - Panel ID`. Qualification: the snake_case tokens `read_id`/`panel_id`/`id_read`/`get_panel` are **ABSENT (0)** — the evidenced ID vocabulary is `lcd_id` / `Panel ID` / `PanelId`, and no quoted window maps a numeric ID value to `AMB667UM06`/body#3 specifically (no disasm, caps). `PanelId` ×1 alone is only a param-name string (§2B), not the mechanism.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`PANELID_COUNTS=read_id:0,panel_id:0,PanelId:1,id_read:0,AMB667UM06:7,UM06:7,get_panel:0,match:5,detect:4`
`PANELID_AMB_OFFS=210344,210425,229256,229334,229518,229707,230082`
`PANELID_AMB_DIST_OPEN3=-23874,-23793,-4962,-4884,-4700,-4511,-4136`
`PANELID_PANELID_OFF=255742 PANELID_MATCH_OFFS=190608,196374,250861,251373,251642 PANELID_DETECT_OFFS=174749,180816,181291,183332`
`PANELID_OPENS=213822,228737,234218,239219,244143,249037`
`PANELID_TRUE_PANELS=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01`

## 1. Live binary + token census (ASCII, case-sensitive)

Tree binary (DSIINIT1 §1 / DSIXML1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** DSIINIT1/DSIXML1 token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method: `bytes.count`/`find` ASCII, case-sensitive, no folding. All offsets listed (counts ≤7).

| token | count | offsets |
|---|---|---|
| `read_id` | 0 | — |
| `panel_id` | 0 | — |
| `PanelId` | 1 | 255742 |
| `id_read` | 0 | — |
| `AMB667UM06` | 7 | 210344, 210425, 229256, 229334, 229518, 229707, 230082 |
| `UM06` | 7 | 210350, 210431, 229262, 229340, 229524, 229713, 230088 (each `AMB667UM06` offset +6) |
| `get_panel` | 0 | — |
| `match` | 5 | 190608, 196374, 250861, 251373, 251642 |
| `detect` | 4 | 174749, 180816, 181291, 183332 |

`AMB667UM06` vs body#3 open @234218 (body#3 header region = `[<?xml@230033, open@234218)`, DSIXML1 §1): distances (−23874, −23793, −4962, −4884, −4700, −4511, −4136) — all 7 hits precede the open; exactly 1 hit lies inside the header region (@230082, the `<PanelName>` value), 6 lie outside it (210344–229707, code/name strings per DSIXML1 §3). `match` hit @196374 is the selection-relevant one (§2C); the other four are mismatch-style log substrings (§2C note). `detect` hit @183332 sits in a run starting @183307 containing substring `panel id` @183345 (error path, not quoted in §2). `lcd_id` ×4 @ 196397, 198136, 198249, 198269 and `Panel ID` ×1 @196577 corroborate the §2C vocabulary (first hits inside §2C windows).

## 2. ±128B windows (20 runs quoted total, ≤20)

Method: window `[center−128, center+128)`; quoted runs = full printable runs (≥4, `[\x20-\x7e]`) overlapping the window, at true file offsets.

### A. First `AMB667UM06` hit outside body#3 header region — @210344, window `[210216, 210472)`, 2 runs

(first overall hit is also the first outside the header; the sole in-header hit @230082 is the `PanelName` value, §3.)

```
210336 S6E3FA9_AMB667UM06_FHD_cmd
210404 ss_dsi_panel_S6E3FA9_AMB667UM06_FHD:
```

Name/code strings only — no selection logic in this window.

### B. `read_id`/`panel_id` hits — literal 0 (no windows); case-variant `PanelId` ×1 @255742, window `[255614, 255870)`, 6 runs

```
255604 InvertDataPolarity
255650 InvertVsyncPolairty
255696 InvertHsyncPolarity
255742 PanelId
255788 DSIRefreshRate
255834 DSIDynamicRefreshRates
```

(255604 run starts 10B before the window and overlaps it.) `PanelId` here is one entry in a 46B-spaced XML param-name list (polarity/refresh-rate names) — a parameter name, not selection-logic code. It occurs in **no** body header (§3: `PanelId` count 0 in all 6 headers).

### C. Selection cluster via `match` hit @196374 — adjacent run + window on `samsung_panel_select_xml_data` @196532, window `[196404, 196660)`, 11 runs + 1 adjacent = 12 runs

The `match` hit's own run, immediately preceding the window (ends @196390, 14B before window start, so not overlapping it; quoted as the 20th §2 run):

```
196361 %a: panel is matched : num(%d)
```

Window centered on the selector function-name string (`samsung_panel_select_xml_data`, GOP1 §2 / DSIXML1 §5; 158B after the `match` hit):

```
196393 %a: lcd_id : 0x%06x
196414 %a: found supported panel: %d
196445 %a: can not find supported panel, NEXT..: %d
196491 %a: choose last panel %d
196517 %a --
196525 %a ++
196532 samsung_panel_select_xml_data
196562 %a: Selected - Panel ID : %d
196593 %a --
196606 get_display_pmic_type
196628 DisplayDriverLib: Type: 0x%02x, Mode : %d,
```

(the 196562 and 196628 runs each end with a trailing space before the NUL.) Reading of the fragments: an `lcd_id` is read/logged, compared against supported panels (`panel is matched`, `found supported panel`), iterating (`NEXT..`) with a `choose last panel` fallback, and the winner is logged as `Selected - Panel ID` inside/around `samsung_panel_select_xml_data`. That is the runtime selection mechanism evidenced at strings level. No numeric ID value, threshold, or `AMB667UM06` string appears in this window — which panel/ID selects body#3 is not strings-decidable (caps: no disasm). The other `match` hits (190608 splash size mismatch, 250861/251373/251642 smem mismatch substrings) are unrelated log text.

§2 quoted-run total: A 2 + B 6 + C 12 = **20**.

## 3. Per-body header re-check — exact string in `[open−64, open)` + preceding `<PanelName>`

Header = `[<?xmlstart, open)` (DSIXML1 §1 method). The panel name is **not** within 64B of any open (open − `<PanelName>`-value distance: 1877, 4228, 4136, 4136, 4136, 4134B) — it sits upstream in the same header segment. `PanelId` count in every header = **0**.

| # | open @ | `<?xml` @ | `<PanelName>` value (tag @ / value @) | exact `[open−64, open)` string | `PanelId` in hdr |
|---|---|---|---|---|---|
| 1 | 213822 | 211892 | `VirtioDSI` (211934 / 211945) | `Group>        <DisplayPrimaryFlags>0x2</DisplayPrimaryFlags>    ` | 0 |
| 2 | 228737 | 224460 | `AMS622MR01` (224498 / 224509) | `os></Group><DisplayPrimaryFlags>0x01000000</DisplayPrimaryFlags>` | 0 |
| 3 | 234218 | 230033 | `AMB667UM06` (230071 / 230082) | `LKPostValue units="integer">0x0F</DSITimingCLKPostValue></Group>` | 0 |
| 4 | 239219 | 235034 | `AMS667UK01` (235072 / 235083) | `LKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>` | 0 |
| 5 | 244143 | 239958 | `AMS646UJ01` (239996 / 240007) | `LKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>` | 0 |
| 6 | 249037 | 244854 | `AMS670TA01` (244892 / 244903) | `LKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>` | 0 |

Header name table body#1..6 (re-confirms DSIXML1 §2 order exactly): `VirtioDSI, AMS622MR01, AMB667UM06, AMS667UK01, AMS646UJ01, AMS670TA01`. Only bodies #1/#2 carry `<DisplayPrimaryFlags>` in the 64B before their open (0x2 / 0x01000000); bodies #3–#6 pre-open bytes are timing-value/`</Group>` tails only — no per-body selection/ID token at the open boundary. Selection is therefore code-side (§2C), not header-marked.

**VERDICT: PANELID-SELECTION-EVIDENCED** — generic runtime selection by panel/lcd ID is evidenced (§2C cluster: `lcd_id` read, matched/supported check, NEXT/choose-last, `samsung_panel_select_xml_data`, `Selected - Panel ID`); literal `read_id`/`panel_id`/`id_read`/`get_panel` absent (0, §1), the sole `PanelId` is a param name (§2B), and no strings map a specific ID value to `AMB667UM06`/body#3 (residual, caps).

## 4. Harness

`scripts/test-panelid1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha vs DSIINIT1 token, case-sensitive counts+offsets for all 9 census tokens, `AMB667UM06` distances to body#3 open + in-header classification (only @230082 in `[230033,234218)`), §2 window run lists exact (A 2 + B 6 + C 11 + adjacent match run 1 = 20 ≤20), opens/`<?xml`/`<PanelName>` offsets+values, exact `[open−64,open)` strings, open−value distances, `PanelId`=0 in all headers, audit machine tokens. `--seed` flips `PANELID-SELECTION-EVIDENCED`→`PANELID-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-panelid1/` self-cleaned + verified absent every run. Logs: `logs/phase-panelid1-harness.log`, `logs/phase-panelid1-seed.log`, `logs/phase-panelid1-harness-postclean.log`, `logs/phase-panelid1-cleanup.log`.
