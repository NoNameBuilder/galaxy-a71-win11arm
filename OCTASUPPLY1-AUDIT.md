# OCTASUPPLY1-AUDIT — octa regulator node blocks (`panel_vddi`/`panel_vddr`) in `sm7150-samsung-a71.dts`

Lane OCTASUPPLY1 (display priority). LIGHT: no builds, no device, no network, no QEMU. Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-octasupply1/`, removed by seed run, verified absent (§5). Board DTS read-only (§1).

Read first: PANELSUPPLY1-AUDIT.md (§3 definitions: board :778 `panel_vddi: fixed_reg_octa_vddi {` + :779/`regulator-fixed`, :786 `panel_vddr: fixed_reg_octa_vddr {` + :787/`regulator-fixed`; sm7150.dtsi:1299 tlmm; :2213/:2214 supply refs); PANELBLOCK1-AUDIT.md (§2 segment 2195-2240, panel@0 :2207-2224, supplies :2213-2214).

Verdict: **OCTASUPPLY-BLOCKS-NAMED** — board DTS sha MATCH (§1); both label definition blocks quoted full (§2); property tables per node (§3); tlmm segment spot MATCH PANELSUPPLY1 (§4). Gap: no voltage lines in either node (§3).

## 1. Live board DTS spot

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Sha spot **MATCH** PANELSUPPLY1 §1 (59218 / `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines). No mismatch headline.

Panel supply refs (context, MATCH PANELBLOCK1 §2 / PANELSUPPLY1 §2): sm7150-samsung-a71.dts:2213 `vddi-supply = <&panel_vddi>;`, :2214 `vddr-supply = <&panel_vddr>;`.

## 2. Label definition blocks — full segment quotes

Grep `panel_vddi` / `panel_vddr` label definitions (`^\s*<label>\s*:`): exactly one each, panel_vddi at sm7150-samsung-a71.dts:778, panel_vddr at sm7150-samsung-a71.dts:786.

### 2a. `panel_vddi: fixed_reg_octa_vddi {` — sm7150-samsung-a71.dts:778-784 (7 lines, ≤15 cap)

| line | verbatim (stripped) |
|---|---|
| sm7150-samsung-a71.dts:778 | `panel_vddi: fixed_reg_octa_vddi {` |
| sm7150-samsung-a71.dts:779 | `compatible = "regulator-fixed";` |
| sm7150-samsung-a71.dts:780 | `regulator-name = "vddi";` |
| sm7150-samsung-a71.dts:781 | `gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:782 | `enable-active-high;` |
| sm7150-samsung-a71.dts:783 | `regulator-boot-on;` |
| sm7150-samsung-a71.dts:784 | `};` |

### 2b. `panel_vddr: fixed_reg_octa_vddr {` — sm7150-samsung-a71.dts:786-792 (7 lines, ≤15 cap)

| line | verbatim (stripped) |
|---|---|
| sm7150-samsung-a71.dts:786 | `panel_vddr: fixed_reg_octa_vddr {` |
| sm7150-samsung-a71.dts:787 | `compatible = "regulator-fixed";` |
| sm7150-samsung-a71.dts:788 | `regulator-name = "vddr";` |
| sm7150-samsung-a71.dts:789 | `gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:790 | `enable-active-high;` |
| sm7150-samsung-a71.dts:791 | `regulator-boot-on;` |
| sm7150-samsung-a71.dts:792 | `};` |

## 3. Property tables per node (≤8 rows present per node)

| node | property | line | verbatim (stripped) |
|---|---|---|---|
| `panel_vddi: fixed_reg_octa_vddi {` :778 | compatible | :779 | `compatible = "regulator-fixed";` |
| `panel_vddi: fixed_reg_octa_vddi {` :778 | regulator-name | :780 | `regulator-name = "vddi";` |
| `panel_vddi: fixed_reg_octa_vddi {` :778 | gpio (enable) | :781 | `gpio = <&tlmm 69 GPIO_ACTIVE_HIGH>;` |
| `panel_vddi: fixed_reg_octa_vddi {` :778 | enable-active-high | :782 | `enable-active-high;` |
| `panel_vddi: fixed_reg_octa_vddi {` :778 | regulator-boot-on | :783 | `regulator-boot-on;` |
| `panel_vddi: fixed_reg_octa_vddi {` :778 | min voltage | — | ABSENT (no `regulator-min-microvolt` line in :778-784) |
| `panel_vddi: fixed_reg_octa_vddi {` :778 | max voltage | — | ABSENT (no `regulator-max-microvolt` line in :778-784) |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | compatible | :787 | `compatible = "regulator-fixed";` |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | regulator-name | :788 | `regulator-name = "vddr";` |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | gpio (enable) | :789 | `gpio = <&tlmm 64 GPIO_ACTIVE_HIGH>;` |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | enable-active-high | :790 | `enable-active-high;` |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | regulator-boot-on | :791 | `regulator-boot-on;` |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | min voltage | — | ABSENT (no `regulator-min-microvolt` line in :786-792) |
| `panel_vddr: fixed_reg_octa_vddr {` :786 | max voltage | — | ABSENT (no `regulator-max-microvolt` line in :786-792) |

Voltage microvolt literals: **NONE** in either node — no `regulator-min-microvolt`, no `regulator-max-microvolt`, no other voltage property line within :778-784 or :786-792. Only the 5 property lines quoted per node exist between node-open and `};` (plus `enable-active-high;` counted above: compatible, regulator-name, gpio, enable-active-high, regulator-boot-on).

## 4. tlmm segment spot — sm7150.dtsi:1299 ±5

Path: `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` (96217 bytes, 3798 lines live). Lines 1294-1304 quoted (11 lines = :1299 ±5). MATCH PANELSUPPLY1 §3 (`tlmm: pinctrl@3500000 {` :1299, `compatible = "qcom,sm7150-tlmm";` :1300). No headline.

| line | verbatim (stripped) |
|---|---|
| sm7150.dtsi:1294 | `required-opps = <&rpmhpd_opp_turbo>;` |
| sm7150.dtsi:1295 | `};` |
| sm7150.dtsi:1296 | `};` |
| sm7150.dtsi:1297 | `};` |
| sm7150.dtsi:1298 | `` (blank) |
| sm7150.dtsi:1299 | `tlmm: pinctrl@3500000 {` |
| sm7150.dtsi:1300 | `compatible = "qcom,sm7150-tlmm";` |
| sm7150.dtsi:1301 | `reg = <0 0x03500000 0 0x300000>,` |
| sm7150.dtsi:1302 | `<0 0x03900000 0 0x300000>,` |
| sm7150.dtsi:1303 | `<0 0x03d00000 0 0x300000>;` |
| sm7150.dtsi:1304 | `reg-names = "west", "north", "south";` |

Compatible (verbatim): sm7150.dtsi:1300 `compatible = "qcom,sm7150-tlmm";`.

## 5. Harness / cleanup

`scripts/test-octasupply1.py` (stdlib only, ≤30s): live re-read board DTS — sha/size/lines MATCH, supply refs :2213/:2214 MATCH, label definition grep (panel_vddi :778 only, panel_vddr :786 only in board file), full block spans :778-784/:786-792 verbatim, property asserts (compatible/regulator-name/gpio/enable-active-high/regulator-boot-on per node) + voltage ABSENT asserts (no `microvolt` substring in either span), tlmm ±5 segment :1294-1304 verbatim + compatible :1300, audit tokens, scratch-absent check. `--seed` flips `OCTASUPPLY-BLOCKS-NAMED` → `OCTASUPPLY-BLOCKS-NAMEX` in scratch copy under `tmp/phase-octasupply1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-octasupply1-harness.log`), seed FAIL rc1 (`logs/phase-octasupply1-seed.log`), post-cleanup PASS rc0 (`logs/phase-octasupply1-harness-postclean.log`).

Scratch `tmp/phase-octasupply1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTS untouched; no modifications outside deliverables (`OCTASUPPLY1-AUDIT.md`, `scripts/test-octasupply1.py`, `logs/phase-octasupply1-*.log`).

## Verdict

OCTASUPPLY-BLOCKS-NAMED — board DTS sha MATCH (59218, `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines); sm7150-samsung-a71.dts:778 `panel_vddi: fixed_reg_octa_vddi {` span :778-784 + :786 `panel_vddr: fixed_reg_octa_vddr {` span :786-792 quoted full in §2; per node (≤8) compatible `regulator-fixed`, regulator-name `vddi`/:780 vs `vddr`/:788, gpio `<&tlmm 69 GPIO_ACTIVE_HIGH>`/:781 vs `<&tlmm 64 GPIO_ACTIVE_HIGH>`/:789, `enable-active-high;`, `regulator-boot-on;` (§3). Gaps: voltage microvolt literals NONE/ABSENT in both nodes (no `regulator-min-microvolt`/`regulator-max-microvolt` in :778-784/:786-792); tlmm sm7150.dtsi:1299 ±5 MATCH PANELSUPPLY1, compatible :1300 `compatible = "qcom,sm7150-tlmm";`.
