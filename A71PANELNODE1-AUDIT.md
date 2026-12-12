# A71PANELNODE1-AUDIT — panel/dsi nodes in `sm7150-samsung-a71.dts`

Lane A71PANELNODE1 (display priority). LIGHT: no builds, no device, no network, no QEMU. Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-a71panelnode1/`, removed by seed run, verified absent (§5). Board DTS read-only (§1).

Read first: A71DTSINC1-AUDIT.md (board path/sha, includes `sm7150.dtsi` at line 23); MDSSNODE1-AUDIT.md (`dsi0` in dtsi panel-ref NONE, `dsi0_out` empty, both mdss/dsi0 `status = "disabled"` in dtsi); PANELMODE1-AUDIT.md (linux-android S6E3FA9_AMB667UM06 vendor dtsi porches, §2 cross-ref below).

Verdict: **A71PANELNODE-NAMED** — board DTS sha MATCH (§1); CI token counts + 19 node-start lines (§1); panel node `panel@0` span 2207-2224 inside `&dsi0` 2202-2225, compatible `samsung,s6e3fa9-amb667um06` (§2); board-side activation `status = "okay"` on `&mdss`/`&dsi0`/`&mdss_dsi0_phy` (§3). Gaps: `qcom,samsung-panel-class` ×0 in board DTS; no `status` line inside `panel@0`, `&dsi0_out`, or `&mdss_dsi1_phy`; PANELMODE1 quoted panel line numbers 2205-2206 vs live 2207-2208 (off by 2, live wins).

Machine counts (CI = case-insensitive; lines = lines containing token, occ = total occurrences):
`panel_lines=12 panel_occ=13 dsi_lines=6 dsi_occ=6 mdss_lines=4 mdss_occ=4 amb667_lines=1 amb667_occ=1 s6e3fa9_lines=1 s6e3fa9_occ=1`

## 1. Live board DTS spot + CI token grep

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Sha spot **MATCH** A71DTSINC1 §1 (59218 / `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`). No mismatch headline.

| token (CI) | lines | occ | line numbers |
|---|---|---|---|
| `panel` | 12 | 13 | 771, 778, 786, 796, 1539, 1930, 2207, 2213, 2214, 2217, 2220, 2228 |
| `dsi` | 6 | 6 | 704, 2202, 2221, 2227, 2232, 2237 |
| `mdss` | 4 | 4 | 1930, 2194, 2232, 2237 |
| `amb667` | 1 | 1 | 2208 |
| `s6e3fa9` | 1 | 1 | 2208 |

`panel` occ 13 > lines 12: line 1539 `panel_default: panel-default-state {` carries the token twice. Union of panel/dsi/mdss lines = 19 node-start-ish lines (≤20 cap, quoted verbatim stripped, path `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts`):

| line | verbatim |
|---|---|
| sm7150-samsung-a71.dts:704 | `* Both DSI PHYs run from the shared PM6150 0.9 V rail (pm6150_l4),` |
| sm7150-samsung-a71.dts:771 | `* Panel OCTA rails. Stock models these as GPIO-controlled fixed` |
| sm7150-samsung-a71.dts:778 | `panel_vddi: fixed_reg_octa_vddi {` |
| sm7150-samsung-a71.dts:786 | `panel_vddr: fixed_reg_octa_vddr {` |
| sm7150-samsung-a71.dts:796 | `* dvdd (rail generated off-SoC, as panel rails above).` |
| sm7150-samsung-a71.dts:1539 | `panel_default: panel-default-state {` |
| sm7150-samsung-a71.dts:1930 | `* blocks deferred queue before mdss/panel. Re-enable once diagnosed. */` |
| sm7150-samsung-a71.dts:2194 | `&mdss {` |
| sm7150-samsung-a71.dts:2202 | `&dsi0 {` |
| sm7150-samsung-a71.dts:2207 | `panel@0 {` |
| sm7150-samsung-a71.dts:2213 | `vddi-supply = <&panel_vddi>;` |
| sm7150-samsung-a71.dts:2214 | `vddr-supply = <&panel_vddr>;` |
| sm7150-samsung-a71.dts:2217 | `pinctrl-0 = <&panel_default>;` |
| sm7150-samsung-a71.dts:2220 | `panel_in: endpoint {` |
| sm7150-samsung-a71.dts:2221 | `remote-endpoint = <&dsi0_out>;` |
| sm7150-samsung-a71.dts:2227 | `&dsi0_out {` |
| sm7150-samsung-a71.dts:2228 | `remote-endpoint = <&panel_in>;` |
| sm7150-samsung-a71.dts:2232 | `&mdss_dsi0_phy {` |
| sm7150-samsung-a71.dts:2237 | `&mdss_dsi1_phy {` |

## 2. Panel node block — span 2207-2224, inside `&dsi0` 2202-2225

Panel node block quoted (compatible/reg/label lines singled out below the block):

| line | verbatim |
|---|---|
| sm7150-samsung-a71.dts:2202 | `&dsi0 {` |
| sm7150-samsung-a71.dts:2204 | `vdda-supply = <&pm6150l_l3>;` |
| sm7150-samsung-a71.dts:2205 | `status = "okay";` |
| sm7150-samsung-a71.dts:2207 | `panel@0 {` |
| sm7150-samsung-a71.dts:2208 | `compatible = "samsung,s6e3fa9-amb667um06";` |
| sm7150-samsung-a71.dts:2209 | `reg = <0>;` |
| sm7150-samsung-a71.dts:2211 | `reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:2212 | `te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;` |
| sm7150-samsung-a71.dts:2213 | `vddi-supply = <&panel_vddi>;` |
| sm7150-samsung-a71.dts:2214 | `vddr-supply = <&panel_vddr>;` |
| sm7150-samsung-a71.dts:2216 | `pinctrl-names = "default";` |
| sm7150-samsung-a71.dts:2217 | `pinctrl-0 = <&panel_default>;` |
| sm7150-samsung-a71.dts:2219 | `port {` |
| sm7150-samsung-a71.dts:2220 | `panel_in: endpoint {` |
| sm7150-samsung-a71.dts:2221 | `remote-endpoint = <&dsi0_out>;` |
| sm7150-samsung-a71.dts:2222 | `};` |
| sm7150-samsung-a71.dts:2223 | `};` |
| sm7150-samsung-a71.dts:2224 | `};` |
| sm7150-samsung-a71.dts:2225 | `};` |

- Span: `panel@0 {` line 2207 to its closing `};` line 2224 (2207-2224); parent `&dsi0 {` 2202 to `};` 2225 (2202-2225).
- Compatible: `compatible = "samsung,s6e3fa9-amb667um06";` (2208) — sole `amb667`/`s6e3fa9` hit in board DTS.
- Reg: `reg = <0>;` (2209).
- Label: `panel@0` itself has **no label prefix** (bare `panel@0 {` 2207); endpoint label is `panel_in: endpoint {` (2220).
- `qcom,samsung-panel-class`: **×0** in board DTS (also `samsung-panel-class` ×0, `panel-class` ×0) — no such string verbatim anywhere in file.
- No timing/porch fields inside `panel@0` (2207-2224): no width/height/pulse/porch/clock tokens. Simple-framebuffer only: `width = <1080>;` :58, `height = <2400>;` :59 (matches PANELMODE1 §0 mainline note).

Cross-ref vendor timings (PANELMODE1 §1a, separate tree/file — NOT in board DTS): `/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi` — `qcom,mdss-dsi-panel-width = <1080>;` (:1197), `qcom,mdss-dsi-panel-height = <2400>;` (:1198), `qcom,mdss-dsi-panel-type = "dsi_cmd_mode";` (:48), porches h-pulse/h-back/h-front 121/122/120, v-pulse/v-back/v-front 2/16/248 (:20-27), clockrate top `1200000000` (:35) vs `fhd` `1176500000` (:1211). Board compatible `samsung,s6e3fa9-amb667um06` names the same AMB667UM06 model (lowercase/hyphen form) with timings absent board-side.

Line-number delta vs PANELMODE1: PANELMODE1 §0 quoted mainline `panel@0` compatible at :2205-2206 and node :2205-2222; live board DTS (sha MATCH above) places them at 2207-2208 / 2207-2224 — off by 2. Live lines govern; content otherwise matches.

## 3. Activation — `status` per mdss/dsi label (board-side overrides)

Board-side status lines (≤10 quoted; these override dtsi `status = "disabled"` from MDSSNODE1 §2/§3):

| label (line) | status line | token |
|---|---|---|
| `&mdss {` (:2194) | `status = "okay";` (:2195) | okay (enabled) |
| `&mdp {` (:2198) | `status = "okay";` (:2199) | okay (enabled) |
| `&dsi0 {` (:2202) | `status = "okay";` (:2205) | okay (enabled) |
| `&mdss_dsi0_phy {` (:2232) | `status = "okay";` (:2234) | okay (enabled) |
| `panel@0 {` (:2207) | — none in 2207-2224 | no status token |
| `&dsi0_out {` (:2227) | — none in 2227-2230 | no status token (endpoint) |
| `&mdss_dsi1_phy {` (:2237) | — none in 2237-2239 (`vdds-supply` only) | no status token |

Quote verbatim (4 status lines + their label starts):
`&mdss {` / `status = "okay";` / `&mdp {` / `status = "okay";` / `&dsi0 {` / `status = "okay";` / `&mdss_dsi0_phy {` / `status = "okay";`

No `"enabled"` status token used for any mdss/dsi label — activation token is `"okay"` (enabled-equivalent in DT). Wiring that dtsi left NONE (MDSSNODE1 §3) is completed board-side, reciprocal:
`remote-endpoint = <&dsi0_out>;` (:2221, in `panel_in`) and `remote-endpoint = <&panel_in>;` (:2228, in `&dsi0_out` with `data-lanes = <0 1 2 3>;` :2229).

## 4. Harness / cleanup

`scripts/test-a71panelnode1.py` (stdlib only, ≤30s): live re-read board DTS — exists/size 59218/sha256 `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines, CI token line/occ counts (`panel_lines=12 panel_occ=13 dsi_lines=6 dsi_occ=6 mdss_lines=4 mdss_occ=4 amb667_lines=1 amb667_occ=1 s6e3fa9_lines=1 s6e3fa9_occ=1`), 19 node-start lines verbatim, panel block 2202-2225 verbatim incl. `compatible = "samsung,s6e3fa9-amb667um06";` / `reg = <0>;` / `panel_in: endpoint {`, `qcom,samsung-panel-class` count 0, §3 status per-label asserts (okay ×4, none in panel@0/dsi0_out/mdss_dsi1_phy), vendor dtsi cross-ref spot lines (:48/:1197/:1198/:1211), audit tokens, scratch-absent check. `--seed` flips `A71PANELNODE-NAMED` → `A71PANELNODE-NAMEX` in scratch copy under `tmp/phase-a71panelnode1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-a71panelnode1-harness.log`), seed FAIL rc1 (`logs/phase-a71panelnode1-seed.log`), post-cleanup PASS rc0 (`logs/phase-a71panelnode1-harness-postclean.log`).

Scratch `tmp/phase-a71panelnode1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTS untouched; no modifications outside deliverables (`A71PANELNODE1-AUDIT.md`, `scripts/test-a71panelnode1.py`, `logs/phase-a71panelnode1-*.log`).

## Verdict

A71PANELNODE-NAMED — board DTS `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` sha MATCH (59218, `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines); CI counts panel 12 lines/13 occ, dsi 6/6, mdss 4/4, amb667 1/1, s6e3fa9 1/1; panel node `panel@0` span 2207-2224 inside `&dsi0` 2202-2225, `compatible = "samsung,s6e3fa9-amb667um06";`, `reg = <0>;`, no label on panel@0 (`panel_in:` endpoint label :2220), `qcom,samsung-panel-class` ×0, no timing fields board-side (vendor AMB667UM06 dtsi carries 1080x2400/porches); activation `status = "okay"` on `&mdss` :2195, `&mdp` :2199, `&dsi0` :2205, `&mdss_dsi0_phy` :2234, none inside panel@0/&dsi0_out/&mdss_dsi1_phy; reciprocal panel_in↔dsi0_out wiring board-side. Gaps: panel-class token absent, panel@0/dsi1_phy carry no status line, PANELMODE1 panel line numbers off by 2 vs live.
