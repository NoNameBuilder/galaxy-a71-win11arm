# PANELPINS1-AUDIT — panel `&tlmm` pin references census in `sm7150-samsung-a71.dts`

Lane PANELPINS1 (display priority). LIGHT: no builds, no device, no network, no QEMU. Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-panelpins1/`, removed by seed run, verified absent (§5). Board DTS read-only (§1).

Read first: OCTASUPPLY1-AUDIT.md (§2 def spans :778-784/:786-792 + gpio lines :781/:789 verbatim, §1 sha); PANELSUPPLY1-AUDIT.md (§2 lines :2211-2212 verbatim, §3 `tlmm` resolution sm7150.dtsi:1299); PANELGPIO1-AUDIT.md (§2 property lines :2211-2212 verbatim).

Verdict: **PANELPINS-REFS-NAMED** — board DTS sha MATCH (§1); whole-file `&tlmm` lines 29 counted, 25-row capped table in §1 (flagged pins 10/11/64/69 all present, 4 non-flagged rows omitted by cap, harness asserts all 29); literal nearest-label context §2a; actual `pins = "gpioN"` pin-states §2b; polarity census §3.

Machine counts (live): `TLMM_LINES=29 OCC=29 HIGH=19/19 LOW=3/3 NEITHER=7` (lines/occ where stated; §3).

## 1. Live board DTS spot + whole-file `&tlmm` census

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Sha spot **MATCH** OCTASUPPLY1 §1 (59218 / `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines). No mismatch headline.

Grep `&tlmm` whole file: **29 lines / 29 occ** (one per line). Table cap: **≤25 rows stated** — table below is exactly 25 rows = first 21 non-flagged lines in file order + 4 flagged rows (pins 69/64/11/10) in file order. Omitted by cap (line numbers only, not tabulated, harness asserts live): sm7150-samsung-a71.dts:2006, sm7150-samsung-a71.dts:2082, sm7150-samsung-a71.dts:2085, sm7150-samsung-a71.dts:2086.

| line | verbatim (stripped) | flag |
|---|---|---|
| sm7150-samsung-a71.dts:739 | `gpios = <&tlmm 91 GPIO_ACTIVE_LOW>;` | |
| sm7150-samsung-a71.dts:749 | `gpios = <&tlmm 93 GPIO_ACTIVE_LOW>;` | |
| sm7150-samsung-a71.dts:781 | `gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;` | FLAGGED pin69 |
| sm7150-samsung-a71.dts:789 | `gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;` | FLAGGED pin64 |
| sm7150-samsung-a71.dts:801 | `gpio = <&tlmm 4 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:810 | `gpio = <&tlmm 56 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:819 | `sda-gpios = <&tlmm 101 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:820 | `scl-gpios = <&tlmm 102 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:832 | `interrupt-parent = <&tlmm>;` | |
| sm7150-samsung-a71.dts:862 | `interrupt-parent = <&tlmm>;` | |
| sm7150-samsung-a71.dts:876 | `sda-gpios = <&tlmm 42 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:877 | `scl-gpios = <&tlmm 43 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:905 | `flash-gpios = <&tlmm 22 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:906 | `torch-gpios = <&tlmm 24 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:924 | `sda-gpios = <&tlmm 46 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:925 | `scl-gpios = <&tlmm 47 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:1222 | `&tlmm {` | |
| sm7150-samsung-a71.dts:1568 | `reset-gpios = <&tlmm 119 GPIO_ACTIVE_LOW>;` | |
| sm7150-samsung-a71.dts:1892 | `cd-gpios = <&tlmm 88 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:1937 | `reset-gpios = <&tlmm 58 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:1957 | `interrupt-parent = <&tlmm>;` | |
| sm7150-samsung-a71.dts:1959 | `reset-gpios = <&tlmm 8 GPIO_ACTIVE_HIGH>;` | |
| sm7150-samsung-a71.dts:1977 | `interrupt-parent = <&tlmm>;` | |
| sm7150-samsung-a71.dts:2211 | `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;` | FLAGGED pin11 |
| sm7150-samsung-a71.dts:2212 | `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` | FLAGGED pin10 |

Flagged pins (each exactly 1 `&tlmm` line, regex `<&tlmm <pin>\b`): pin69 → :781, pin64 → :789, pin11 → :2211, pin10 → :2212. MATCH OCTASUPPLY1 §2 (69 :781, 64 :789) + PANELSUPPLY1/PANELGPIO1 §2 (11 :2211, 10 :2212).

## 2. Pin-state context for flagged pins

### 2a. Literal task method — nearest `label:` line above each flagged `&tlmm` line, within 15 lines

Scan upward ≤15 lines from the flagged `&tlmm` line for first `^\s*<label>:` line.

| pin | flagged line | nearest `label:` above within 15 (quoted) | note |
|---|---|---|---|
| 69 | sm7150-samsung-a71.dts:781 | sm7150-samsung-a71.dts:778 `panel_vddi: fixed_reg_octa_vddi {` | regulator-fixed node, NOT a pinctrl subnode |
| 64 | sm7150-samsung-a71.dts:789 | sm7150-samsung-a71.dts:786 `panel_vddr: fixed_reg_octa_vddr {` | regulator-fixed node, NOT a pinctrl subnode |
| 11 | sm7150-samsung-a71.dts:2211 | NONE | no `label:` line in :2196-2210 (`panel@0 {` :2207 is unlabeled) |
| 10 | sm7150-samsung-a71.dts:2212 | NONE | no `label:` line in :2197-2211 (`panel@0 {` :2207 is unlabeled) |

### 2b. Actual pin-state definitions — `pins = "gpioN"` grep (supplementary, distinct from §2a)

Same ≤15 nearest-label scan applied above each `pins = "gpioN"` line.

| pin | `pins = "gpioN"` line(s) | nearest `label:` above within 15 (quoted) |
|---|---|---|
| 10 | sm7150-samsung-a71.dts:1541 `pins = "gpio10";` | sm7150-samsung-a71.dts:1539 `panel_default: panel-default-state {` (2 above) |
| 11 | sm7150-samsung-a71.dts:1548 `pins = "gpio11";` | sm7150-samsung-a71.dts:1539 `panel_default: panel-default-state {` (9 above) |
| 64 | NONE (no `"gpio64"` line in file) | NONE |
| 69 | NONE (no `"gpio69"` line in file) | NONE |

Link: sm7150-samsung-a71.dts:2217 `pinctrl-0 = <&panel_default>;` (inside panel@0) selects the :1539 state for pins 10/11 only. Pins 64/69 (octa regulator GPIOs) have no pin-state definition in this file.

## 3. Polarity census on `&tlmm` lines

Whole-file, over the 29 `&tlmm` lines (29 occ): `GPIO_ACTIVE_HIGH` 19 lines/19 occ, `GPIO_ACTIVE_LOW` 3 lines/3 occ, neither polarity token 7 lines (:832, :862, :1222, :1957, :1977 tabulated in §1 + omitted :2006, :2082 — `interrupt-parent` ×5, `&tlmm {` ×1, IRQ_TYPE line ×1).

Panel-relevant 4 pins — polarity tokens verbatim:

| pin | line | polarity token verbatim |
|---|---|---|
| 69 | sm7150-samsung-a71.dts:781 | `GPIO_ACTIVE_HIGH` |
| 64 | sm7150-samsung-a71.dts:789 | `GPIO_ACTIVE_HIGH` |
| 11 | sm7150-samsung-a71.dts:2211 | `GPIO_ACTIVE_HIGH` |
| 10 | sm7150-samsung-a71.dts:2212 | `GPIO_ACTIVE_HIGH` |

All 4 flagged pins: `GPIO_ACTIVE_HIGH`, no `GPIO_ACTIVE_LOW` on any flagged line.

## 4. Harness / cleanup

`scripts/test-panelpins1.py` (stdlib only, ≤30s): live re-read board DTS — sha/size/lines MATCH, all 29 `&tlmm` lines/occ verbatim + HIGH 19/19 + LOW 3/3 + neither-7 line set, flagged-pin regex (69→:781, 64→:789, 11→:2211, 10→:2212, exactly 1 each), table-cap check (25 tabulated, omitted :2006/:2082/:2085/:2086 excluded from §1 table), §2a literal nearest-label-within-15 (778/786 regulators, 11/10 NONE), §2b `pins = "gpioN"` (10→:1541, 11→:1548 under :1539 `panel_default`, 64/69 NONE) + :2217 link, §3 all-4 HIGH tokens, audit tokens (all 25 tabulated lines quoted), scratch-absent check. `--seed` flips `PANELPINS-REFS-NAMED` → `PANELPINS-REFS-NAMEX` in scratch copy under `tmp/phase-panelpins1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-panelpins1-harness.log`), seed FAIL rc1 (`logs/phase-panelpins1-seed.log`), post-cleanup PASS rc0 (`logs/phase-panelpins1-harness-postclean.log`).

Scratch `tmp/phase-panelpins1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTS untouched; no modifications outside deliverables (`PANELPINS1-AUDIT.md`, `scripts/test-panelpins1.py`, `logs/phase-panelpins1-*.log`).

## Verdict

PANELPINS-REFS-NAMED — board DTS sha MATCH (59218, `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines); `&tlmm` census 29 lines/29 occ whole-file, §1 table 25 rows (≤25 cap) with FLAGGED pin69 :781 `gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;`, pin64 :789 `gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;`, pin11 :2211 `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;`, pin10 :2212 `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` (§1); §2a literal nearest-label ≤15: 69→:778 `panel_vddi: fixed_reg_octa_vddi {`, 64→:786 `panel_vddr: fixed_reg_octa_vddr {`, 11/10→NONE; §2b actual pin-states: 10→:1541 + 11→:1548 under :1539 `panel_default: panel-default-state {` (linked :2217 `pinctrl-0 = <&panel_default>;`), 64/69→NONE; §3 polarity HIGH 19/19, LOW 3/3, neither 7, all 4 flagged pins `GPIO_ACTIVE_HIGH`. Gaps: no pinctrl subnode label enclosing any flagged `&tlmm` line (64/69 nearest labels are regulator nodes, 10/11 NONE in ≤15); pins 64/69 have no `pins = "gpio64"`/`"gpio69"` pin-state anywhere in file; 4 non-flagged `&tlmm` lines (:2006, :2082, :2085, :2086) omitted from printed table by 25-row cap (live-asserted by harness, not unresolved).
