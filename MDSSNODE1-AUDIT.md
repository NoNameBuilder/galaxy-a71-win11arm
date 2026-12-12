# MDSSNODE1-AUDIT — `sm7150.dtsi` mdss + dsi0 node blocks vs MDSS descriptor

Lane MDSSNODE1. LIGHT: no builds, no device, no network, no QEMU. Python stdlib read only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-mdssnode1/`, removed by seed run, verified absent (§5). DTSI read-only (§1).

Read first: SM7150DTSI1-AUDIT.md (node lines 1992/2177 + compatibles verbatim); MDSSDESC1-AUDIT.md §Task1 line 54: `  {"MDSS", 0x0AE00000, 0x00134000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` at `MemoryMapLib.c:107`.

Verdict: **MDSSNODE-BLOCKS-NAMED** — mdss + dsi0 blocks named live (§2–§3); reg compare vs descriptor computed (§4); gaps: both `status = "disabled"`, panel-ref NONE on `dsi0_out`, mdss top-level reg size `0x1000` vs descriptor `0x134000` delta `0x133000` (children carve span).

## 1. Live file spot — sha MATCH

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` |
| size | 96217 |
| sha256 | `17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471` |
| total lines | 3798 |

Spot MATCH SM7150DTSI1 §1 (size/sha/lines identical). Node starts confirmed: `mdss_mdp: mdss: display-subsystem@ae00000 {` line 1992, `mdss_dsi0: dsi0: dsi@ae94000 {` line 2177.

## 2. mdss block, dtsi:1992-2040 (quoted lines verbatim, stripped)

| line | verbatim |
|---|---|
| sm7150.dtsi:1992 | `mdss_mdp: mdss: display-subsystem@ae00000 {` |
| sm7150.dtsi:1993 | `compatible = "qcom,sm7150-mdss";` |
| sm7150.dtsi:1994 | `reg = <0 0x0ae00000 0 0x1000>;` |
| sm7150.dtsi:1995 | `reg-names = "mdss";` |
| sm7150.dtsi:2012 | `ranges;` |
| sm7150.dtsi:2013 | `status = "disabled";` |

`ranges;` present (bare, no value) line 2012. Child context inside range: line 2015 `mdp: display-controller@ae01000 {`, compat 2016 `"qcom,sm7150-dpu"`, reg 2017-2018 `<0 0x0ae01000 0 0x8f000>, <0 0x0aeb0000 0 0x2008>` — child regs carve descriptor span, not counted as mdss top reg (§4).

## 3. dsi0 block, dtsi:2177-2215 (quoted lines verbatim, stripped)

| line | verbatim |
|---|---|
| sm7150.dtsi:2177 | `mdss_dsi0: dsi0: dsi@ae94000 {` |
| sm7150.dtsi:2178 | `compatible = "qcom,sm7150-dsi-ctrl",` |
| sm7150.dtsi:2179 | `"qcom,mdss-dsi-ctrl";` |
| sm7150.dtsi:2180 | `reg = <0 0x0ae94000 0 0x400>;` |
| sm7150.dtsi:2198 | `phys = <&mdss_dsi0_phy>;` |
| sm7150.dtsi:2199 | `phy-names = "dsi";` |
| sm7150.dtsi:2202 | `status = "disabled";` |

Ports subnode (≤10 quoted; 2204–2211 + classification spot 2215–2218 just past prescribed segment end):

| line | verbatim |
|---|---|
| sm7150.dtsi:2204 | `ports {` |
| sm7150.dtsi:2208 | `port@0 {` |
| sm7150.dtsi:2210 | `dsi0_in: endpoint {` |
| sm7150.dtsi:2211 | `remote-endpoint = <&mdp_intf1_out>;` |
| sm7150.dtsi:2215 | `port@1 {` |
| sm7150.dtsi:2217 | `dsi0_out: endpoint {` |
| sm7150.dtsi:2218 | `};` |

Panel reference class: **panel-ref NONE** — sole `remote-endpoint` token in 2177-2215 is line 2211 `<&mdp_intf1_out>` (dsi0_in, MDP→DSI direction); outbound `dsi0_out` endpoint (2217-2218, empty body) carries no `remote-endpoint` token. No panel node wired in dtsi; board dts must add it (consistent SM7150DTSI1 §4: sole `panel` hit comment line 449).

## 4. Reg compare arithmetic (computed from literals)

Descriptor (MDSSDESC1 §Task1, `MemoryMapLib.c:107`): base `0x0AE00000`, size `0x00134000` (=`0x134000`).

| compare | dtsi literal | descriptor literal | equal? | delta (computed) |
|---|---|---|---|---|
| mdss reg base | `0x0ae00000` (line 1994) | `0x0AE00000` | EQUAL | `0x0ae00000-0x0AE00000 = 0x0` |
| mdss reg size | `0x1000` (line 1994) | `0x134000` | N | `0x134000-0x1000 = 0x133000` |
| dsi0 offset vs mdss base (extra) | `0x0ae94000-0x0ae00000 = 0x94000` | inside `0x134000` span | inside | `0x94000 < 0x134000` |

Top-level mdss reg is header-only `0x1000`; descriptor span `0x134000` covers child blocks (mdp at +`0x1000`, dsi0 at +`0x94000`). Base equality exact.

## 5. Harness / cleanup

`scripts/test-mdssnode1.py` (stdlib only, ≤30s): live re-read DTSI — exists/size 96217/sha256 `17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471`, 3798 lines, §2/§3 verbatim lines incl. `ranges;`, dsi0_out-empty/no-remote-endpoint check, reg parse + §4 arithmetic asserts (base delta `0x0`, size delta `0x133000`, dsi0 offset `0x94000`), audit tokens, scratch-absent check. `--seed` flips `MDSSNODE-BLOCKS-NAMED` → `MDSSNODE-BLOCKS-NAMEX` in scratch copy under `tmp/phase-mdssnode1/seed/`, FAILs rc1, scratch removed by seed run itself. Results: normal PASS rc0 (`logs/phase-mdssnode1-harness.log`), seed FAIL rc1 (`logs/phase-mdssnode1-seed.log`), post-cleanup PASS rc0 (`logs/phase-mdssnode1-harness-postclean.log`).

Scratch `tmp/phase-mdssnode1/` created only by seed run, removed by it, verified absent after seed and post-cleanup PASS. Read-only DTSI untouched; no modifications outside deliverables (`MDSSNODE1-AUDIT.md`, `scripts/test-mdssnode1.py`, `logs/phase-mdssnode1-*.log`).

## Verdict

MDSSNODE-BLOCKS-NAMED — DTSI sha spot MATCH; mdss line 1992 `compatible = "qcom,sm7150-mdss";` `reg = <0 0x0ae00000 0 0x1000>;` `ranges;` `status = "disabled";`; dsi0 line 2177 `compatible = "qcom,sm7150-dsi-ctrl",` `"qcom,mdss-dsi-ctrl";` `reg = <0 0x0ae94000 0 0x400>;` `phys = <&mdss_dsi0_phy>;` `status = "disabled";`; panel-ref NONE (`dsi0_out` empty, sole remote-endpoint `<&mdp_intf1_out>` line 2211); base EQUAL delta `0x0`, size delta `0x133000` vs descriptor `0x0AE00000`/`0x00134000`. Gaps: both nodes disabled, panel unwired in dtsi.
