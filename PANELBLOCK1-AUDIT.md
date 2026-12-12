# PANELBLOCK1-AUDIT — board DTS segment 2195-2240 full read

Lane PANELBLOCK1 (display priority). LIGHT: no builds, no device, no network, no QEMU. Python stdlib read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-panelblock1/`, removed by seed run, verified absent (§4). Board DTS read-only (§1).

Read first: A71PANELNODE1-AUDIT.md (board path/sha, panel@0 2207-2224 in &dsi0 2202-2225, compatible `samsung,s6e3fa9-amb667um06`, status okay &mdss:2195 &mdp:2199 &dsi0:2205 &mdss_dsi0_phy:2234, panel node status ×0).

Verdict: **PANELBLOCK-SEGMENT-NAMED** — board DTS sha MATCH (§1); segment 2195-2240 full quote 36 nonblank lines, all MATCH A71PANELNODE1 tokens, no drift headline (§2); panel@0 subnodes `port {` :2219 + `panel_in: endpoint {` :2220 (§3); status table 6 rows: 4× `status = "okay";`, 2× ABSENT (§4).

## 1. Live board DTS spot

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Sha spot **MATCH** A71PANELNODE1 §1 (59218 / `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`). No mismatch headline.

Segment arithmetic: lines 2195-2240 inclusive = 46 lines; nonblank = 36; blank = 10 (2197, 2201, 2206, 2210, 2215, 2218, 2226, 2231, 2236, 2240). Segment starts mid-node: `&mdss {` is line 2194, just before segment; first segment line 2195 is its status line.

## 2. Full segment 2195-2240 — every nonblank line verbatim (stripped)

All lines MATCH A71PANELNODE1 tokens per line class (node-open / status / property / endpoint / close / comment); no drift.

| line | verbatim |
|---|---|
| sm7150-samsung-a71.dts:2195 | `status = "okay";` |
| sm7150-samsung-a71.dts:2196 | `};` |
| sm7150-samsung-a71.dts:2198 | `&mdp {` |
| sm7150-samsung-a71.dts:2199 | `status = "okay";` |
| sm7150-samsung-a71.dts:2200 | `};` |
| sm7150-samsung-a71.dts:2202 | `&dsi0 {` |
| sm7150-samsung-a71.dts:2203 | `/* Stock vdda-1p2 = pm6150l_l3 (1.144-1.232 V). */` |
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
| sm7150-samsung-a71.dts:2227 | `&dsi0_out {` |
| sm7150-samsung-a71.dts:2228 | `remote-endpoint = <&panel_in>;` |
| sm7150-samsung-a71.dts:2229 | `data-lanes = <0 1 2 3>;` |
| sm7150-samsung-a71.dts:2230 | `};` |
| sm7150-samsung-a71.dts:2232 | `&mdss_dsi0_phy {` |
| sm7150-samsung-a71.dts:2233 | `vdds-supply = <&pm6150_l4>;` |
| sm7150-samsung-a71.dts:2234 | `status = "okay";` |
| sm7150-samsung-a71.dts:2235 | `};` |
| sm7150-samsung-a71.dts:2237 | `&mdss_dsi1_phy {` |
| sm7150-samsung-a71.dts:2238 | `vdds-supply = <&pm6150_l4>;` |
| sm7150-samsung-a71.dts:2239 | `};` |

Blank lines in range (10): 2197, 2201, 2206, 2210, 2215, 2218, 2226, 2231, 2236, 2240. Nonblank count check: 46 − 10 = 36, matches rows above (36).

Per-class MATCH vs A71PANELNODE1: status lines 2195/2199/2205/2234 `status = "okay";` (§3 of A71PANELNODE1); node-opens `&mdp {` :2198, `&dsi0 {` :2202, `panel@0 {` :2207, `&dsi0_out {` :2227, `&mdss_dsi0_phy {` :2232, `&mdss_dsi1_phy {` :2237; panel properties 2208-compatible / 2209-reg / 2211-2214 gpios+supplies / 2216-2217 pinctrl; endpoints 2220-2221 + 2228-2229 reciprocal; closes 2196/2200/2222-2225/2230/2235/2239. No line class drifted; no headline.

## 3. Subnode table — panel@0 children (2207-2224)

| depth under panel@0 | name+label | line | verbatim |
|---|---|---|---|
| direct child | `port` (no label) | 2219 | `port {` |
| child of port | `panel_in: endpoint` | 2220 | `panel_in: endpoint {` |
| property of panel_in | `remote-endpoint` | 2221 | `remote-endpoint = <&dsi0_out>;` |

Closes: endpoint `};` :2222, port `};` :2223, panel@0 `};` :2224. No other subnodes in panel@0 2207-2224; every other line in span is a property (2208, 2209, 2211-2214, 2216-2217) or blank (2210, 2215, 2218).

Segment token actuals (lines containing token / occurrences, within 2195-2240): `port {` 1/1 (:2219), `endpoint {` 1/1 (:2220; plain substring `endpoint` 3/3 at :2220+:2221+:2228 via `remote-endpoint`), `panel_in` 2/2 (:2220, :2228), `remote-endpoint` 2/2 (:2221, :2228), `dsi0_out` 2/2 (:2221, :2227).

## 4. Status table — 6 rows

| # | label (open line) | span checked | status line verbatim or ABSENT |
|---|---|---|---|
| 1 | `&mdss {` (:2194, context before segment) | 2194-2196 | `status = "okay";` (:2195) |
| 2 | `&mdp {` (:2198) | 2198-2200 | `status = "okay";` (:2199) |
| 3 | `&dsi0 {` (:2202) | 2202-2225 | `status = "okay";` (:2205) |
| 4 | `&dsi0_out {` (:2227) | 2227-2230 | ABSENT |
| 5 | `panel@0 {` (:2207) | 2207-2224 | ABSENT |
| 6 | `&mdss_dsi0_phy {` (:2232) | 2232-2235 | `status = "okay";` (:2234) |

Arithmetic: 6 rows = 4 okay + 2 ABSENT + 0 other/disabled. MATCH A71PANELNODE1 §3 claims for these 6 labels (that audit's 7th row, `&mdss_dsi1_phy {` :2237-2239 ABSENT, also visible in segment §2 but outside this 6-row table). Segment status-line total: 4, all `status = "okay";` at 2195, 2199, 2205, 2234.

## 5. Harness / cleanup

`scripts/test-panelblock1.py` (stdlib only, ≤30s): live re-read board DTS — sha/size/lines MATCH, segment 2195-2240 all 36 nonblank lines verbatim + 10 blank lines, audit contains every segment line, subnode asserts (`port {` :2219, `panel_in: endpoint {` :2220, token counts port/endpoint/panel_in/remote-endpoint/dsi0_out), 6-row status table asserts (okay ×4 at 2195/2199/2205/2234, ABSENT in panel@0 2207-2224 and &dsi0_out 2227-2230), audit tokens, scratch-absent check. `--seed` flips `PANELBLOCK-SEGMENT-NAMED` → `PANELBLOCK-SEGMENT-NAMEX` in scratch copy under `tmp/phase-panelblock1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-panelblock1-harness.log`), seed FAIL rc1 (`logs/phase-panelblock1-seed.log`), post-cleanup PASS rc0 (`logs/phase-panelblock1-harness-postclean.log`).

Scratch `tmp/phase-panelblock1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTS untouched; no modifications outside deliverables (`PANELBLOCK1-AUDIT.md`, `scripts/test-panelblock1.py`, `logs/phase-panelblock1-*.log`).

## Verdict

PANELBLOCK-SEGMENT-NAMED — board DTS `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` sha MATCH (59218, `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, 2454 lines); segment 2195-2240 = 46 lines, 36 nonblank quoted verbatim in §2, 10 blank, all MATCH A71PANELNODE1 per line class, no drift; panel@0 subnodes: `port {` :2219 (unlabeled, direct child), `panel_in: endpoint {` :2220 (child of port, `remote-endpoint = <&dsi0_out>;` :2221) — token actuals port 1/1, endpoint{ 1/1 (plain endpoint substring 3/3), panel_in 2/2, remote-endpoint 2/2, dsi0_out 2/2 in segment; status table 6 rows = 4× `status = "okay";` (&mdss :2195, &mdp :2199, &dsi0 :2205, &mdss_dsi0_phy :2234) + 2× ABSENT (panel@0, &dsi0_out), arithmetic MATCH A71PANELNODE1. Gaps: none in segment scope; &mdss open line 2194 sits just before segment start 2195.
