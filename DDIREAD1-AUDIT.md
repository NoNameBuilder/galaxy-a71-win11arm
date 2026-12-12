# DDIREAD1 audit — `read_ddi_id` gap window in stock DisplayDxe.efi, full run table

Lane DDIREAD1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-ddiread1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `LCDSEL1-AUDIT.md` (selection span `[196141,196822)` 29 runs; `lcd_id` @196397, selector @196532, `Selected` @196566; gap `[196822,197880)` 1058B with `read_ddi_id` subset quoted only), `PANELID1-AUDIT.md` (binary path), `DSIXML1-AUDIT.md` (body context: selection code-side, not header-marked).

**VERDICT: DDIREAD-GAP-NAMED** — full gap run table §2: 37 runs starting in `[196822,197880)` (38 overlapping its bytes), classified DDI 6 / register-format 3 / register-name 1 / other 27; `read_ddi_id` id1–id3 (+type/color) runs in §2, register-read `[R%02xh]` gap hits ×3 plus `debug_read_register` ×1, display-on read `0A`/`E3` literals only at the pre-gap boundary (§3), concrete `0x` constants ×0 (§4). No selection token (`lcd_id`/selector/`Selected`/`PanelId`) occurs in gap bytes (§3).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`DDIREAD_OFFS=read_ddi_id:197656,197686,197769,197785,197820,197877;read_ddi_id_cont:197785,197820,197877`
`DDIREAD_R02XH=all:196686,196696,196716,197276,197345,197576;gap:197276,197345,197576`
`DDIREAD_GAP=[196822,197880):1058B:start37:overlap38:expanded49:quoted39`
`DDIREAD_CLASS=ddi6,regfmt3,regname1,other27`
`DDIREAD_0X=gapstart15:0x%02x9,0x%x5,0x%08x1,concrete0:quoted39total16`

## 1. Live binary + token census (ASCII, case-sensitive) vs LCDSEL1 gap claim

Tree binary (PANELID1/DSIXML1/LCDSEL1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method: `bytes.count`/`find` ASCII, case-sensitive, no folding. Run = full printable run ≥4 (`[\x20-\x7e]{4,}`) at true file offset.

| token | count | offsets (actuals) | in gap bytes `[196822,197880)` |
|---|---|---|---|
| `read_ddi_id` | 6 | 197656, 197686, 197769, 197785, 197820, 197877 | all 6 |
| `read_ddi_id_cont` | 3 | 197785, 197820, 197877 | all 3 (each also a `read_ddi_id` substring hit) |
| `[R%02xh]` | 6 | 196686, 196696, 196716, 197276, 197345, 197576 | 197276, 197345, 197576 |
| `display on read` | 2 | 196789, 196818 | 0 (run starts; 196818 run crosses gap start, §3) |
| `debug_read_register` | 1 | 197314 | 197314 |
| `lcd_id` | 4 | 196397, 198136, 198249, 198269 | 0 |
| `samsung_panel_select_xml_data` | 1 | 196532 | 0 |
| `Selected` | 1 | 196566 | 0 |
| `PanelId` | 1 | 255742 | 0 |

vs LCDSEL1 §3A: its gap-quoted subset was runs @197656/197686/197785/197820, with @197877 counted in the second union. Actuals add the plain exit run @197769 (token 197769, §2) — unquoted in LCDSEL1 under its ≤40 cap. Token @197877 lies 3B before gap end 197880; its run crosses into the second union (§3). Plain (non-`_cont`) `read_ddi_id` runs = @197656/197686/197769 (3); `_cont` runs = @197785/197820/197877 (3). Global `[R%02xh]` ×6 splits pre-gap primary ×3 (@196686/196696/196716, LCDSEL1 runs 21/22/24) + gap ×3.

## 2. Full gap extraction — adjusted bounds (stated), 37 runs file order + class

Requested expanded window `[196822−128, 197880+128)` = `[196694, 198008)`, 1314B, overlaps **49** runs — over the ≤40 quoted-runs cap. **Adjustment (stated):** primary extraction = runs **starting** in `[196822,197880)` = **37** runs (table below), plus the 2 boundary runs (§3, drawn from the expanded window) = **39 quoted ≤40**. The remaining 10 expanded-window runs start outside the gap and are listed by offset only in §3. Runs overlapping gap bytes = 38 (37-start + boundary-before crossing in, §3).

Classes: `DDI*` = `read_ddi_id` variants; `REG-FMT` = run contains `[R%02xh]`; `REG-NAME` = `debug_read_register`; all other labels grouped as `other27` in the summary below. Two spaces then `[CLASS]` appended after the exact run text (class suffix is not part of the run).

```
196847 send_display_off_cmd ++  [DISP-OFF]
196872 send_display_off_cmd --  [DISP-OFF]
196897 %a ++: ndx=%d  [GENERIC-ENTER]
196912 displaydriverlib_init  [INIT]
196934 %a QUEST HW_REV : 0x%x  [HWREV-FMT]
196958 %a HW_REV : 0x%x, ndx=%d  [HWREV-FMT]
196984 %a --: ndx=%d  [GENERIC-EXIT]
196999 %a : failed get gEfiSMEMProtocolGuid Protocol  [ERR-SMEM]
197046 Dispaly_Get_Hw_Revsion  [HWREV-NAME]
197069 %a : failed get SMEM_ID_VENDOR0 from smem  [ERR-SMEM]
197112 Display Power Control protocol not available  [ERR-POWER]
197159 Successfully turned OFF display  [DISP-OFF-STATUS]
197193 Display turne OFF Failed  [ERR-POWER]
197220 %a addr : 0x%x size : 0x%x  [FMT-ADDR]
197248 Samsung_FB_Set_Red_Color  [FB-NAME]
197273 %a [R%02xh] SIZE : %d START_ADDR : 0x%x  [REG-FMT]
197314 debug_read_register  [REG-NAME]
197334 0x%02x   [FMT-VAL]
197342 %a [R%02xh] END  [REG-FMT]
197359 %a Do not send slef mask in ramdump mode..   [SELF-SKIP]
197404 samsung_send_self_mask  [SELF-NAME]
197427 %a Do not send slef mask (PBA booting)..   [SELF-SKIP]
197470 %a ++   [GENERIC-ENTER]
197478 %a No self mask function.   [SELF-MISSING]
197506 Failed to send max package command  [MAXPKG-ERR]
197542 Sent max package command  [MAXPKG-STATUS]
197568 0x%08x   [FMT-VAL]
197576 [R%02xh] response_size: %d  [REG-FMT]
197604 --ERROR--   [ERR]
197616 VDD_DATA is null  [ERR-VDD]
197634 Invalid panel number  [ERR-PANEL]
197656 read_ddi_id ++: num_panel=%d  [DDI-ENTER]
197686 read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x  [DDI-ID]
197769 read_ddi_id --  [DDI-EXIT]
197785 read_ddi_id_cont ++: num_panel=%d  [DDI-CONT-ENTER]
197820 read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x  [DDI-CONT-ID]
197877 read_ddi_id_cont --  [DDI-CONT-EXIT]
```

Broad-class cross-foot (37): **DDI 6** (@197656/197686/197769 plain enter/id/exit + @197785/197820/197877 cont enter/id/exit) + **REG-FMT 3** (@197273/197342/197576) + **REG-NAME 1** (@197314) + **other 27** = 37. Other-27 breakdown by label in table: DISP-OFF/STATUS 3 (@196847/196872/197159), GENERIC 3 (@196897/196984/197470), INIT/HWREV 4 (@196912/196934/196958/197046), ERR-family 7 (@196999/197069/197112/197193/197604/197616/197634), FMT-ADDR/FB/FMT-VAL 4 (@197220/197248/197334/197568), SELF 4 (@197359/197404/197427/197478), MAXPKG 2 (@197506/197542).

Reading (string-pool order only, no disasm): display-off/init/HW_REV/power strings, then a register-read lane (`[R%02xh]` SIZE @197273, `debug_read_register` @197314 + value format @197334, `[R%02xh]` END @197342; later `0x%08x` format @197568 + `[R%02xh] response_size` @197576) interleaved with self-mask/max-package lanes, error guards (@197604/197616/197634), then the DDI-ID lane: plain variant logs id1/id2/id3 **plus type/color**, cont variant logs id1/id2/id3 only. Adjacency in the string pool does not prove same-function/call grouping (caps).

## 3. Boundary runs + gap completeness

```
196818 display on read E3 : 0x%02x
197898 Default init function
```

- **Last run before gap (selector tail):** @196818 (above, first boundary line), ends 196845 — starts before 196822, crosses the gap start. It is LCDSEL1 primary run 29 (tail of the `[196141,196822)` selection span). Its `E3` literal token @196834 is the **only** `0A`/`E3` token inside gap bytes; `0x%02x` substring @196839 (LCDSEL1 §3A note agrees).
- **First run after gap:** @197898 (above, second boundary line), ends 197919 — first run starting at/after 197880. The last gap-start run @197877 (in §2 table) ends 197896, crossing the gap end into the second-union window.
- **Register literals `0A`/`E3`:** `0A` ×0 in gap bytes (token @196805 sits in the pre-gap run @196789, display-on read 0A per LCDSEL1 runs 28–29 context); `E3` ×1 in gap bytes @196834 (boundary run above). **No gap-start run (§2) contains `0A` or `E3`** as substring — the 0A/E3 display-on-read lane is pre-gap/boundary only.
- **Completeness:** runs overlapping `[196822,197880)` = **38** = boundary-before @196818 (crosses start) + 37 gap-start runs (§2, last crosses end). No other run overlaps the interval, so no DDI/register/selection run between 196822–197880 is missed beyond the classified §2 list; corroborated by token census: `lcd_id`/selector/`Selected`/`PanelId` ×0 in gap bytes (§1).
- **Expanded-window remainder (10 runs, offsets only, not quoted):** starts before gap @196695, 196708, 196716, 196726, 196741, 196765, 196789 (7; LCDSEL1 primary runs, already named there) and starts after gap @197921, 197952, 197979 (3; LCDSEL1 second-union runs, already named there). All 10 start outside `[196822,197880)`, hence outside this lane's gap claim.

## 4. `0x` constants in gap runs — exact list, concrete ×0

Method: regex `0x[0-9a-fA-F%x]*` over each §2 run text; offset = run start + match start; file order. Gap-start runs: **15** — `0x%x` ×5 @196952, 196970, 197230, 197242, 197308; `0x%02x` ×9 @197334, 197708, 197721, 197734, 197747, 197761, 197843, 197856, 197869; `0x%08x` ×1 @197568. Boundary-before run adds `0x%02x` @196839 (16th in the 39 quoted runs); boundary-after run has none. Every entry is a printf format — **concrete numeric `0x` constants (hex digits after `0x`) occur ×0** in gap-start runs and in all 39 quoted runs. No numeric DDI-ID value appears in gap strings.

## 5. Gaps / verdict + harness

**VERDICT: DDIREAD-GAP-NAMED** — §2 table names all 37 gap-start runs (38 overlapping) with classes; §3 boundaries prove completeness; §1/§4 close the token/constant census.

Residual gaps (stated): (1) string-pool order only — execution order, function boundaries, and call grouping between adjacent clusters (HW_REV/power/register/self-mask/max-package/DDI) not proven (caps: no disasm); (2) numeric ID→panel/body map still absent in strings (concrete `0x` ×0, §4; code-side selection per DSIXML1/PANELID1); (3) expanded-window 10 outside-gap runs unquoted by offset under the ≤40 cap (§3) — all previously named in LCDSEL1 primary/second unions, none inside the gap interval.

`scripts/test-ddiread1.py` (stdlib only, ≤30s): live re-extract asserts §1–§4 actuals — size/sha vs token, token census (`read_ddi_id`×6, `_cont`×3, `[R%02xh]`×6 all/gap×3, `display on read`×2, `debug_read_register`×1, `lcd_id`×4, selector/`Selected`/`PanelId`×1), `0A` in-gap ×0 / `E3` in-gap =[196834], selection tokens ×0 in gap bytes, exact 37-run gap-start table, overlap-38 = boundary+37, boundary runs/ends, expanded `[196694,198008)` 49-run partition (before-8/after-4, unquoted-10 offsets), quoted-39 ≤40, class counts (ddi6/regfmt3/regname1/other27 disjoint), `0A`/`E3` ×0 in gap-start run texts, exact 15-entry gap-start `0x` list with concrete ×0 (quoted-39 total 16), audit machine tokens. `--seed` flips `DDIREAD-GAP-NAMED`→`DDIREAD-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-ddiread1/` self-cleaned + verified absent every run. Logs: `logs/phase-ddiread1-harness.log`, `logs/phase-ddiread1-seed.log`, `logs/phase-ddiread1-harness-postclean.log`, `logs/phase-ddiread1-cleanup.log`.
