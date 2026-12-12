# PANELSUPPLY1-AUDIT — panel@0 supply/GPIO property values + label resolution in `sm7150-samsung-a71.dts`

Lane PANELSUPPLY1 (display priority). LIGHT: no builds, no device, no network, no QEMU. Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-panelsupply1/`, removed by seed run, verified absent (§5). Board DTS read-only (§1).

Read first: PANELGPIO1-AUDIT.md (§2 four property lines verbatim :2211-2214, §3 whole-file counts incl. supply 35/35); PANELBLOCK1-AUDIT.md (§2 segment 2195-2240 quote, panel@0 span :2207-2224).

Verdict: **PANELSUPPLY-REFS-NAMED** — board DTS sha MATCH (§1); lines :2211-2214 FULL verbatim MATCH PANELGPIO1 tokens, referenced labels extracted by `<...>` first-token method (§2); all distinct labels resolved in board arch dir scope (§3): `tlmm` (selected sm7150 definition, dir-wide count 43), `panel_vddi` (1), `panel_vddr` (1); supply targets named (§4); unresolved NONE.

Machine counts (live grep, board arch dir §3): `FILES=300/209 DEF_TLMM=43 DEF_PANEL_VDDI=1 DEF_PANEL_VDDR=1 RESOLVED=3/3 UNRESOLVED=NONE`

## 1. Live board DTS spot

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Sha spot **MATCH** PANELGPIO1 §1 (59218 / `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines). No mismatch headline.

## 2. Lines :2211-2214 — FULL verbatim + referenced label extraction

Extraction method: per line, referenced phandle/label token = first whitespace-separated token inside `<...>`, with leading `&` and trailing `>` stripped (e.g. `<&tlmm 11 ...>` → `tlmm`).

| line | FULL verbatim (stripped) | referenced label (`<...>` first token, `&` stripped) | full value after label |
|---|---|---|---|
| sm7150-samsung-a71.dts:2211 | `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;` | `tlmm` | `11 GPIO_ACTIVE_HIGH` |
| sm7150-samsung-a71.dts:2212 | `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` | `tlmm` | `10 GPIO_ACTIVE_HIGH` |
| sm7150-samsung-a71.dts:2213 | `vddi-supply = <&panel_vddi>;` | `panel_vddi` | (none) |
| sm7150-samsung-a71.dts:2214 | `vddr-supply = <&panel_vddr>;` | `panel_vddr` | (none) |

All 4 lines **MATCH** PANELGPIO1 §2 tokens verbatim (and PANELBLOCK1 §2). No headline. Distinct referenced labels: 3 (`tlmm` ×2 properties, `panel_vddi`, `panel_vddr`).

## 3. Label resolution — board DTS arch dir scope

Scope: `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/` — flat, 300 `*.dts` + 209 `*.dtsi` = 509 files. Definition grep: `^\s*<label>\s*:` per label. Counts: `tlmm` 43 definitions dir-wide (one per SoC dtsi), `panel_vddi` 1, `panel_vddr` 1. One selected definition verbatim per distinct label (≤1 per label); `tlmm` selected definition is `sm7150.dtsi` because the board DTS includes it (`#include "sm7150.dtsi"` :23) and declares board compatible `"qcom,sm7150"` (:27) — the other 42 `tlmm` definitions belong to other SoCs not included by this board. Compatible line shown only if within +5 lines of definition (all 3 are at +1).

| # | property (ref label) | definition verbatim (≤1 per label) | compatible within +5 lines verbatim |
|---|---|---|---|
| 1 | `reset-gpios` :2211 (`tlmm`) | sm7150.dtsi:1299 `tlmm: pinctrl@3500000 {` | sm7150.dtsi:1300 `compatible = "qcom,sm7150-tlmm";` |
| 2 | `te-gpios` :2212 (`tlmm`) | sm7150.dtsi:1299 `tlmm: pinctrl@3500000 {` | sm7150.dtsi:1300 `compatible = "qcom,sm7150-tlmm";` |
| 3 | `vddi-supply` :2213 (`panel_vddi`) | sm7150-samsung-a71.dts:778 `panel_vddi: fixed_reg_octa_vddi {` | sm7150-samsung-a71.dts:779 `compatible = "regulator-fixed";` |
| 4 | `vddr-supply` :2214 (`panel_vddr`) | sm7150-samsung-a71.dts:786 `panel_vddr: fixed_reg_octa_vddr {` | sm7150-samsung-a71.dts:787 `compatible = "regulator-fixed";` |

Resolved: 3/3 distinct labels (`tlmm`, `panel_vddi`, `panel_vddr`), 4/4 property rows.

## 4. Supply targets (vddi/vddr)

| supply property | label | definition node-name token | compatible token |
|---|---|---|---|
| `vddi-supply` :2213 | `panel_vddi` | `fixed_reg_octa_vddi` (sm7150-samsung-a71.dts:778) | `regulator-fixed` (:779) |
| `vddr-supply` :2214 | `panel_vddr` | `fixed_reg_octa_vddr` (sm7150-samsung-a71.dts:786) | `regulator-fixed` (:787) |

Definition node-name/compatible tokens verbatim: `panel_vddi: fixed_reg_octa_vddi {` + `compatible = "regulator-fixed";`; `panel_vddr: fixed_reg_octa_vddr {` + `compatible = "regulator-fixed";`.

Unresolved labels: NONE

## 5. Harness / cleanup

`scripts/test-panelsupply1.py` (stdlib only, ≤30s): live re-read board DTS — sha/size/lines MATCH, lines :2211-2214 FULL verbatim + `<...>` first-token extraction (`tlmm`/`tlmm`/`panel_vddi`/`panel_vddr`), board arch dir scope counts (300/209 files; definition counts tlmm 43, panel_vddi 1, panel_vddr 1), selected definition + compatible-within-+5 verbatim asserts (sm7150.dtsi:1299-1300, board :778-779, :786-787), supply-target tokens, unresolved NONE, audit tokens, scratch-absent check. `--seed` flips `PANELSUPPLY-REFS-NAMED` → `PANELSUPPLY-REFS-NAMEX` in scratch copy under `tmp/phase-panelsupply1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-panelsupply1-harness.log`), seed FAIL rc1 (`logs/phase-panelsupply1-seed.log`), post-cleanup PASS rc0 (`logs/phase-panelsupply1-harness-postclean.log`).

Scratch `tmp/phase-panelsupply1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTS untouched; no modifications outside deliverables (`PANELSUPPLY1-AUDIT.md`, `scripts/test-panelsupply1.py`, `logs/phase-panelsupply1-*.log`).

## Verdict

PANELSUPPLY-REFS-NAMED — board DTS sha MATCH (59218, `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines); :2211 `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;` → `tlmm`, :2212 `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` → `tlmm`, :2213 `vddi-supply = <&panel_vddi>;` → `panel_vddi`, :2214 `vddr-supply = <&panel_vddr>;` → `panel_vddr` (method: `<...>` first token, `&`/`>` stripped), all MATCH PANELGPIO1; dir `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/` 300/209 files, definition counts tlmm 43 / panel_vddi 1 / panel_vddr 1, selected defs sm7150.dtsi:1299 `tlmm: pinctrl@3500000 {` + :1300 `compatible = "qcom,sm7150-tlmm";`, board :778 `panel_vddi: fixed_reg_octa_vddi {` + :779 `compatible = "regulator-fixed";`, :786 `panel_vddr: fixed_reg_octa_vddr {` + :787 `compatible = "regulator-fixed";` — 3/3 distinct labels resolved, 4/4 rows; supply targets `fixed_reg_octa_vddi`/`regulator-fixed` and `fixed_reg_octa_vddr`/`regulator-fixed`. Gaps per label: `tlmm` — dir-wide ambiguous (43 definitions), resolved only via sm7150 include chain (board :23 include + :27 `qcom,sm7150`), no board-local `tlmm:` definition; `panel_vddi`/`panel_vddr` — none. Unresolved: NONE.
