# SM7150DTSI1-AUDIT — `sm7150.dtsi` display/GPU node census

Lane SM7150DTSI1. LIGHT: no builds, no device, no network, no QEMU. Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-sm7150dtsi1/`, removed and verified absent (§5). DTSI file read-only (size+sha spot §1).

Context (A71DTSINC1-AUDIT.md §1–§3 verbatim): found DTS `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` size 59218 sha256 `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, line 23 `#include "sm7150.dtsi"` same-dir Y, 10 `dt-bindings/…` same-dir N. Same-dir path located below (§1).

Verdict: SM7150DTSI-NODES-NAMED — mdss/dsi/gpu/adreno node starts + compatibles named (§2–§3); gaps: `kgsl` token only in `reg-names` (no kgsl-labelled node), `panel` only in a comment (no panel-display node) (§4).

## 1. Live file spot — size/sha (read-only)

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` |
| exists | Y |
| size | 96217 |
| sha256 | `17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471` |
| total lines | 3798 |

## 2. Token census (CI grep, line counts actuals) + node-label lines (≤20)

Count = number of lines whose lowercased text contains the token (each matching line once), over all 3798 lines.

| token (CI) | lines | node-label gap |
|---|---:|---|
| mdss | 54 | — (§2 rows) |
| dsi | 30 | — (§2 rows) |
| adreno | 7 | node start `adreno_smmu: iommu@5040000 {` line 1968 (not counted in mdss/dsi/gpu ≤20 table below; compatibles §3 note) |
| gpu | 25 | — (§2 rows) |
| kgsl | 1 | gap: no kgsl-labelled node; sole hit is `reg-names` line 1808 (quoted §4) |
| panel | 1 | gap: no panel node (§4; task 3) |

Node-label/start lines: lines ending `{` containing `mdss`/`dsi`/`gpu` (CI), 20 total, all quoted (path prefix `sm7150.dtsi:`):

| line | verbatim (stripped) |
|---|---|
| sm7150.dtsi:331 | `pil_gpu_mem: gpu_mem: gpu@9a915000 {` |
| sm7150.dtsi:455 | `mdss_dsi1: dsi@ae96000 {` |
| sm7150.dtsi:460 | `mdss_dsi0_pll: dsi-pll@ae94a00 {` |
| sm7150.dtsi:465 | `mdss_dsi1_pll: dsi-pll@ae96a00 {` |
| sm7150.dtsi:474 | `qcom,dsi-display {` |
| sm7150.dtsi:478 | `qcom,dsi-display-secondary {` |
| sm7150.dtsi:1788 | `gpu_speed_bin: gpu-speed-bin@41a0 {` |
| sm7150.dtsi:1803 | `gpu: gpu@5000000 {` |
| sm7150.dtsi:1832 | `gpu_opp_table: opp-table {` |
| sm7150.dtsi:1954 | `gpucc: clock-controller@5090000 {` |
| sm7150.dtsi:1992 | `mdss_mdp: mdss: display-subsystem@ae00000 {` |
| sm7150.dtsi:2092 | `mdss_dp: sde_dp: displayport-controller@ae90000 {` |
| sm7150.dtsi:2138 | `mdss_dp_in: endpoint {` |
| sm7150.dtsi:2146 | `mdss_dp_out: endpoint {` |
| sm7150.dtsi:2177 | `mdss_dsi0: dsi0: dsi@ae94000 {` |
| sm7150.dtsi:2210 | `dsi0_in: endpoint {` |
| sm7150.dtsi:2217 | `dsi0_out: endpoint {` |
| sm7150.dtsi:2222 | `dsi_opp_table: opp-table {` |
| sm7150.dtsi:2242 | `mdss_dsi_phy0: mdss_dsi0_phy: phy@ae94400 {` |
| sm7150.dtsi:2256 | `mdss_dsi_phy1: mdss_dsi1_phy: phy@ae96400 {` |

## 3. Compatible lines within ±3 lines of mdss/dsi/gpu node starts (≤10 quoted)

9 `compatible` lines found (all within +1 of a §2 node start); `qcom,*` strings verbatim. Line 2179 is the continuation of 2178, quoted for the second string.

| compat line | verbatim (stripped) | node start anchor |
|---|---|---|
| sm7150.dtsi:1804 | `compatible = "qcom,adreno-618.0", "qcom,adreno";` | 1803 `gpu: gpu@5000000 {` |
| sm7150.dtsi:1833 | `compatible = "operating-points-v2";` | 1832 `gpu_opp_table: opp-table {` |
| sm7150.dtsi:1955 | `compatible = "qcom,sm7150-gpucc";` | 1954 `gpucc: clock-controller@5090000 {` |
| sm7150.dtsi:1993 | `compatible = "qcom,sm7150-mdss";` | 1992 `mdss_mdp: mdss: display-subsystem@ae00000 {` |
| sm7150.dtsi:2093 | `compatible = "qcom,sm7150-dp", "qcom,sm8350-dp";` | 2092 `mdss_dp: sde_dp: displayport-controller@ae90000 {` |
| sm7150.dtsi:2178 | `compatible = "qcom,sm7150-dsi-ctrl",` | 2177 `mdss_dsi0: dsi0: dsi@ae94000 {` |
| sm7150.dtsi:2179 | `"qcom,mdss-dsi-ctrl";` | continuation of 2178 |
| sm7150.dtsi:2223 | `compatible = "operating-points-v2";` | 2222 `dsi_opp_table: opp-table {` |
| sm7150.dtsi:2243 | `compatible = "qcom,dsi-phy-10nm";` | 2242 `mdss_dsi_phy0: mdss_dsi0_phy: phy@ae94400 {` |
| sm7150.dtsi:2257 | `compatible = "qcom,dsi-phy-10nm";` | 2256 `mdss_dsi_phy1: mdss_dsi1_phy: phy@ae96400 {` |

Note (outside ±3 mdss/dsi/gpu rule, for adreno token): sm7150.dtsi:1917 `compatible = "qcom,adreno-gmu-618.0", "qcom,adreno-gmu";` under `gmu: gmu@506a000 {` (line 1916); sm7150.dtsi:1969 `compatible = "qcom,sm7150-smmu-v2", "qcom,adreno-smmu",` under `adreno_smmu: iommu@5040000 {` (line 1968). No other §2 node start has a `compatible` within ±3 lines (stub/endpoint/opp/mem nodes acquire none there).

## 4. Panel node (CI grep `panel`, ≤10 quoted)

Panel hits: 1 line total.

| line | verbatim (stripped) |
|---|---|
| sm7150.dtsi:449 | `* never mux) and briefly sets cd-gpios to tlmm69 (panel` |

panel-display node present: **N**. Basis: sole `panel` hit is a comment fragment (line 449, inside sdhc_2 pinctrl comment, lines 447–451); `panel-display` / `panel_display` / `display-panel` (CI) = 0 hits each; no node label or `compatible` contains `panel`. The `qcom,dsi-display` / `qcom,dsi-display-secondary` stubs (lines 474/478, `status = "disabled";`) are named display stubs, not panel nodes — no `panel` token in their label/compatible context.

`kgsl` sole hit (for §2 gap): sm7150.dtsi:1808 `reg-names = "kgsl_3d0_reg_memory", "cx_mem", "cx_dbgc";` under `gpu: gpu@5000000 {`.

## 5. Harness / cleanup

`scripts/test-sm7150dtsi1.py` (stdlib only, ≤30s): live re-read of DTSI — exists/size 96217/sha256 `17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471`, 3798 lines, CI token line-counts (mdss 54, dsi 30, adreno 7, gpu 25, kgsl 1, panel 1), all 20 mdss/dsi/gpu node-start lines verbatim, all 9 §3 `compatible` lines (±3 rule, recomputed live) + line 2179 continuation, panel line 449 verbatim + `panel-display`/`panel_display`/`display-panel` zero hits, and this audit's tokens. `--seed` flips `SM7150DTSI-NODES-NAMED` → `SM7150DTSI-NODES-NAMEX` in a scratch copy under `tmp/phase-sm7150dtsi1/seed/`, token check FAILs rc1, scratch copy removed by the seed run itself. Results: normal PASS rc0 (`logs/phase-sm7150dtsi1-harness.log`), seed FAIL rc1 (`logs/phase-sm7150dtsi1-seed.log`), post-cleanup PASS rc0 (`logs/phase-sm7150dtsi1-harness-postclean.log`).

Scratch `tmp/phase-sm7150dtsi1/` created only by seed run, removed by it, verified absent after seed and after post-cleanup PASS (§5 logs). Read-only DTSI untouched; no modifications outside deliverables (`SM7150DTSI1-AUDIT.md`, `scripts/test-sm7150dtsi1.py`, `logs/phase-sm7150dtsi1-*.log`).

## Verdict

SM7150DTSI-NODES-NAMED — table complete: DTSI `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` size 96217 sha256 `17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471`, 3798 lines; token line-counts mdss 54, dsi 30, adreno 7, gpu 25, kgsl 1, panel 1; 20 mdss/dsi/gpu node starts named (§2, incl. `mdss_mdp: mdss: display-subsystem@ae00000 {` line 1992, `gpu: gpu@5000000 {` line 1803, `mdss_dsi0: dsi0: dsi@ae94000 {` line 2177); compatibles within ±3 quoted (§3: `qcom,sm7150-mdss`, `qcom,adreno-618.0`/`qcom,adreno`, `qcom,sm7150-dsi-ctrl`/`qcom,mdss-dsi-ctrl`, `qcom,dsi-phy-10nm`, `qcom,sm7150-gpucc`, `qcom,sm7150-dp`/`qcom,sm8350-dp`); panel-display node N (sole panel hit comment line 449). Gaps: `kgsl` no node label (reg-names only, line 1808); `panel` no node (§4); adreno nodes `gmu`/`adreno_smmu` compatibles noted §3 outside ±3 rule.
