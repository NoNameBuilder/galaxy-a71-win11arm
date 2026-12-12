# LCDSEL1 audit — DisplayDxe panel-selection string order, deep ±256B windows

Lane LCDSEL1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-lcdsel1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `PANELID1-AUDIT.md` (selection cluster @196374 `match`, `PanelId`×1 @255742 param-name only, no numeric ID→AMB map in strings), `DSIXML1-AUDIT.md` (6 bodies named by preceding `<PanelName>`, `PanelId`=0 in all headers, `DisplayPrimaryFlags` only bodies #1/#2).

**VERDICT: LCDSEL-SEQUENCE-NAMED** — ordered run table §2 (29 runs, primary span 681B): check-support → `ddi_id`/mask → matched → `lcd_id` → found-supported / NEXT → choose-last → `samsung_panel_select_xml_data` → Selected. Gaps stated with intervals in §3/§4: no concrete numeric ID→panel map in quoted runs (concrete `0x` constants ×0, §3B); inter-cluster gap `[196822,197880)` (1058B) holds the `read_ddi_id` lane, quoted subset only; second `lcd_id` union `[197880,198525)` full=20 runs, quoted ID-source subset 7, omitted 13 (≤40 quoted-runs cap, §3).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`LCDSEL_OFFS=lcd_id=196397,198136,198249,198269;samsung_panel_select_xml_data=196532;Selected=196566;PanelId=255742`
`LCDSEL_SPAN=196141-196822:681B:runs29 LCDSEL_QUOTED=29+11=40`
`LCDSEL_0X=0x%x:1,0x%06x:1,0x%02x:11,0xbare:2,total15,concrete0`
`LCDSEL_SECOND_UNION=197880-198525:645B:runs20:quoted7:omitted13 LCDSEL_GAP=196822-197880:1058B`

## 1. Live binary + token census (ASCII, case-sensitive)

Tree binary (PANELID1/DSIXML1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method: `bytes.count`/`find` ASCII, case-sensitive, no folding. Run = full printable run ≥4 (`[\x20-\x7e]{4,}`) at true file offset; window `[center−256, center+256)`, runs overlapping the window.

| token | count | offsets (run start where token is inside a run) |
|---|---|---|
| `lcd_id` | 4 | 196397 (run @196393), 198136 (run @198117), 198249 (run @198248), 198269 (run @198268) |
| `samsung_panel_select_xml_data` | 1 | 196532 (run @196532) |
| `Selected - Panel ID` | 1 | 196566 (run @196562; `Panel ID` substring @196577) |
| `Selected-Panel-ID` (literal, hyphens, no spaces) | 0 | — |
| `Selected` | 1 | 196566 |
| `PanelId` | 1 | 255742 (param-name only, PANELID1 §2B; outside cluster, no window here) |
| `matched` | 1 | 196374 (run @196361) |
| `NEXT` | 1 | 196479 (run @196445) |
| `choose last` | 1 | 196495 (run @196491) |

## 2. ±256B windows, primary selection cluster (Task 1+2) — 29 runs, file order

Per-token windows (primary/selection-cluster representatives):

- `lcd_id` @196397: `[196141, 196653)`, 19 runs overlapping.
- `samsung_panel_select_xml_data` @196532: `[196276, 196788)`, 23 runs overlapping.
- `Selected - Panel ID` @196566: `[196310, 196822)`, 24 runs overlapping.

Combined span (Task 2 rule): min token −256 = **196141**, max token +256 = **196822**, span **681B ≤ 8KiB** — so the combined file-ordered sequence is the deduped union of the three windows, **29 runs**, quoted once below (not re-quoted per window). This is the complete ±256B run listing for the selection cluster.

```
196143 %a: power_down function is null
196176 %a panel_list_max : %d ++ 
196204 samsung_check_support_panel
196232 %a DSIDriver_MinimalInit fail
196263 %a mipi_error_flag fail. PBA booting.
196302 ddi_id: 0x%x
196316 %a: valid_bit_mask(%06x) expect_data(%06x) 
196361 %a: panel is matched : num(%d)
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
196672  [PPS] %02x 
196685  [R%02xh]
196695  [R%02xh] : 
196708 %02x 
196716 [R%02xh] 
196726 NULL Function
196741 send_display_on_cmd ++
196765 send_display_on_cmd --
196789 display on read 0A : 0x%02x
196818 display on read E3 : 0x%02x
```

Selection sequence (run numbers in table above, file order): **3** check-support-panel → **6** `ddi_id` log → **7** valid-mask/expect-data compare → **8** panel-is-matched (`matched` @196374) → **9** `lcd_id` log (@196397) → **10** found-supported-panel → **11** can-not-find/NEXT (`NEXT` @196479) → **12** choose-last-panel (@196491) → **15** `samsung_panel_select_xml_data` (@196532) → **16** Selected-Panel-ID (@196566). Runs 1–5 are the preceding function-entry/error strings in the first window head; runs 17–29 are the tail inside the Selected window (pmic-type query, PPS/register-read format strings, display-on command markers, panel read-command names 0A/E3 at runs 28–29). File order is string-pool order, not proven execution order (no disasm, caps) — named as sequence of strings only.

## 3. ID-source evidence + numeric constants (Task 3) — 11 more runs, total quoted 40

### 3A. Hardware-ID source tokens, per window

Primary windows (runs already quoted in §2, referred to by number, not re-quoted): `lcd_id` window — runs 6 (`ddi_id`), 7 (mask/expect), 9 (`lcd_id`); `samsung_panel_select_xml_data` window — additionally runs 20–24 (PPS / `[R%02xh]` register-read format strings) and 26–27 (display-on cmd markers); `Selected` window — additionally runs 28–29 (display-on **read** 0A / E3 lane names). No run in the primary span spells a `read_id`/`_read_register` lane name; register access is evidenced only by the `[R%02xh]` format strings (runs 21, 22, 24) and the 0A/E3 read names (runs 28–29). Run 29 starts @196818 inside the Selected window end (196822); its `0x` substring sits at 196839, just past the window byte-end (run-overlap rule).

Other `lcd_id` occurrences form a second union: min 198136−256 = **197880**, max 198269+256 = **198525**, span **645B ≤ 8KiB**, full overlapping runs = **20**. Between the primary span end and that union lies gap **G = [196822, 197880), 1058B**, which contains the `read_ddi_id` lane (runs quoted below at 197656/197686/197785/197820 are **in G, in no ±256B token window** — stated gap). Quoted ID-source subset (file order; 4 gap runs + 7 second-union runs = 11; 29+11 = **40 ≤ 40** cap):

```
197656 read_ddi_id ++: num_panel=%d
197686 read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x
197785 read_ddi_id_cont ++: num_panel=%d
197820 read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x
197877 read_ddi_id_cont --
197921 Default prepare read function
198062 %a: Failed to set boot service variable <>. Returned 
198117 %a: ndx=%d, Append lcd_id :%a
198148 update_cmdline_ddi_id
198248  lcd_id=0x
198268  lcd_id2=0x
```

Reading: the DDI-ID lane reads three ID bytes (`id1/id2/id3`, plus type/color in the non-cont variant) per panel — that is the hardware ID source feeding the §2 comparison; the second cluster then appends `lcd_id`/`lcd_id2` to the boot cmdline (`update_cmdline_ddi_id`, run @198148) after setting a boot service variable (run @198062). ID-source lane names evidenced in strings: `read_ddi_id`, `read_ddi_id_cont`, `update_cmdline_ddi_id`, `ddi_id`, `lcd_id`, display-on read 0A/E3, `[R%02xh]` register reads.

Unquoted remainder (cap-forced, offsets only, no run text quoted): second-union runs omitted = **13** @ 197898, 197952, 197979, 198008, 198047, 198300, 198322, 198349, 198370, 198441, 198462, 198473, 198513 (non-ID strings: default init/power functions, DevicePath/PrintLib asserts). Gap G remainder is likewise unquoted except the 4 runs above; G interval is stated so no interval is hidden.

### 3B. Numeric constants as strings (`0x…`) in the 40 quoted runs — exact list, concrete ×0

Method: regex `0x[0-9a-fA-F%x]*` over each quoted run text; offset = run start + match start; file order.

Primary (§2 runs): 196310 `0x%x`, 196406 `0x%06x`, 196652 `0x%02x`, 196810 `0x%02x`, 196839 `0x%02x` — **5**.
ID-source (§3A runs): 197708 `0x%02x`, 197721 `0x%02x`, 197734 `0x%02x`, 197747 `0x%02x`, 197761 `0x%02x` (all in run @197686), 197843 `0x%02x`, 197856 `0x%02x`, 197869 `0x%02x` (all in run @197820), 198256 `0x` bare (run @198248), 198277 `0x` bare (run @198268) — **10**.

Totals: `0x%x`×1, `0x%06x`×1, `0x%02x`×11, bare `0x`×2 = **15**. Every entry is a printf format or a bare prefix awaiting appended hex digits — a concrete numeric constant (`0x` followed by hex digits) occurs **×0** in the quoted runs. No numeric `lcd_id`/`ddi_id` value, threshold, or ID→`AMB667UM06`/body#3 map exists in these strings (consistent with PANELID1; headers also carry `PanelId`=0 in all 6 bodies, DSIXML1 §5 — selection is code-side, not header-marked).

## 4. Gaps / verdict

**VERDICT: LCDSEL-SEQUENCE-NAMED** — ordered run table §2 (29 runs, span `[196141,196822)` 681B) names the selection string sequence; ID-source lane named in §3A (`read_ddi_id`/`read_ddi_id_cont` id1–id3 reads in gap `[196822,197880)`, cmdline append in union `[197880,198525)`).

Gaps (intervals stated): (1) numeric ID→panel/body assignment — absent in strings, concrete `0x` constants ×0 in quoted runs (§3B), needs disasm/device (caps out); (2) gap G `[196822,197880)` 1058B — `read_ddi_id` lane quoted subset 4 runs only, rest unquoted under the ≤40 cap; (3) second union `[197880,198525)` 645B/20 runs — full listing would make 49 quoted runs (>40 cap), so 13 non-ID runs omitted by offset (§3A). String-pool order only — execution order not proven (caps).

## 5. Harness

`scripts/test-lcdsel1.py` (stdlib only, ≤30s): live re-extract asserts §1–§4 actuals — size/sha vs token, token offsets (`lcd_id`×4, selector×1, Selected×1/literal-hyphen×0, `matched`/`NEXT`/`choose last`), per-token ±256B window counts (19/23/24) and union span `[196141,196822)` 681B with the exact 29-run table, second-union `[197880,198525)` 645B/20 runs with quoted-subset (7) + omitted-offsets (13) exact, gap runs in `[196822,197880)`, total quoted 29+11=40 ≤40, the exact 15-entry `0x` list with concrete-constant count 0, `PanelId`=0 in all 6 body headers, audit machine tokens. `--seed` flips `LCDSEL-SEQUENCE-NAMED`→`LCDSEL-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-lcdsel1/` self-cleaned + verified absent every run. Logs: `logs/phase-lcdsel1-harness.log`, `logs/phase-lcdsel1-seed.log`, `logs/phase-lcdsel1-harness-postclean.log`, `logs/phase-lcdsel1-cleanup.log`.
