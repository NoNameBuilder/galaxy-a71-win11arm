#!/usr/bin/env python3
"""SM7150DTSI1 harness: live sm7150.dtsi display/GPU census re-grep (stdlib),
audit tokens. --seed flips token in scratch copy -> FAIL rc1, scratch removed.
ponytail: line-grep census only, no dtc/build resolution."""
import hashlib, os, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "SM7150DTSI1-AUDIT.md")
DTSI = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
SIZE = 96217
SHA = "17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471"
COUNTS = {"mdss": 54, "dsi": 30, "adreno": 7, "gpu": 25, "kgsl": 1, "panel": 1}
STARTS = [
 (331, "pil_gpu_mem: gpu_mem: gpu@9a915000 {"), (455, "mdss_dsi1: dsi@ae96000 {"),
 (460, "mdss_dsi0_pll: dsi-pll@ae94a00 {"), (465, "mdss_dsi1_pll: dsi-pll@ae96a00 {"),
 (474, "qcom,dsi-display {"), (478, "qcom,dsi-display-secondary {"),
 (1788, "gpu_speed_bin: gpu-speed-bin@41a0 {"), (1803, "gpu: gpu@5000000 {"),
 (1832, "gpu_opp_table: opp-table {"), (1954, "gpucc: clock-controller@5090000 {"),
 (1992, "mdss_mdp: mdss: display-subsystem@ae00000 {"),
 (2092, "mdss_dp: sde_dp: displayport-controller@ae90000 {"),
 (2138, "mdss_dp_in: endpoint {"), (2146, "mdss_dp_out: endpoint {"),
 (2177, "mdss_dsi0: dsi0: dsi@ae94000 {"), (2210, "dsi0_in: endpoint {"),
 (2217, "dsi0_out: endpoint {"), (2222, "dsi_opp_table: opp-table {"),
 (2242, "mdss_dsi_phy0: mdss_dsi0_phy: phy@ae94400 {"),
 (2256, "mdss_dsi_phy1: mdss_dsi1_phy: phy@ae96400 {"),
]
COMPATS = [  # (lineno, stripped) within +-3 of an mdss/dsi/gpu start, live-recomputed
 (1804, 'compatible = "qcom,adreno-618.0", "qcom,adreno";'),
 (1833, 'compatible = "operating-points-v2";'),
 (1955, 'compatible = "qcom,sm7150-gpucc";'),
 (1993, 'compatible = "qcom,sm7150-mdss";'),
 (2093, 'compatible = "qcom,sm7150-dp", "qcom,sm8350-dp";'),
 (2178, 'compatible = "qcom,sm7150-dsi-ctrl",'),
 (2223, 'compatible = "operating-points-v2";'),
 (2243, 'compatible = "qcom,dsi-phy-10nm";'),
 (2257, 'compatible = "qcom,dsi-phy-10nm";'),
]
PANEL = [(449, "* never mux) and briefly sets cd-gpios to tlmm69 (panel")]
TOKENS = ["SM7150DTSI-NODES-NAMED", SHA, "96217", DTSI, "3798",
 'mdss_mdp: mdss: display-subsystem@ae00000 {', "gpu: gpu@5000000 {",
 "mdss_dsi0: dsi0: dsi@ae94000 {", 'compatible = "qcom,sm7150-mdss";',
 'compatible = "qcom,adreno-618.0", "qcom,adreno";',
 'compatible = "qcom,sm7150-dsi-ctrl",', '"qcom,mdss-dsi-ctrl";',
 'compatible = "qcom,dsi-phy-10nm";', 'compatible = "qcom,sm7150-gpucc";',
 'compatible = "qcom,sm7150-dp", "qcom,sm8350-dp";',
 "* never mux) and briefly sets cd-gpios to tlmm69 (panel",
 'reg-names = "kgsl_3d0_reg_memory", "cx_mem", "cx_dbgc";',
 "panel-display node present", "mdss 54", "dsi 30", "adreno 7", "gpu 25", "kgsl 1", "panel 1"]
def check(audit_path):
    fails = []
    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: fails.append(msg)
    ok(os.path.exists(DTSI), "dtsi exists")
    data = open(DTSI, "rb").read() if os.path.exists(DTSI) else b""
    ok(len(data) == SIZE, f"size {SIZE} got={len(data)}")
    ok(hashlib.sha256(data).hexdigest() == SHA, "sha256")
    lines = data.decode(errors="replace").splitlines()
    ok(len(lines) == 3798, f"total lines 3798 got={len(lines)}")
    low = [l.lower() for l in lines]
    for t, n in COUNTS.items():
        got = sum(1 for l in low if t in l)
        ok(got == n, f"token {t} count {n} got={got}")
    for n, txt in STARTS:
        ok(lines[n-1].strip() == txt, f"node start line{n} verbatim")
    live_starts = [(i+1, l.strip()) for i, l in enumerate(lines)
                   if l.rstrip().endswith("{") and any(t in low[i] for t in ("mdss", "dsi", "gpu"))]
    ok(live_starts == STARTS, f"live mdss/dsi/gpu starts count={len(live_starts)}==20 verbatim")
    live_comp = []
    for n, _ in STARTS:
        for j in range(max(0, n-4), min(len(lines), n+3)):
            if "compatible" in low[j] and (j+1, lines[j].strip()) not in live_comp:
                live_comp.append((j+1, lines[j].strip()))
    ok(sorted(live_comp) == sorted(COMPATS), f"compat +-3 count={len(live_comp)}==9 verbatim")
    ok(lines[2178].strip() == '"qcom,mdss-dsi-ctrl";', "line2179 continuation verbatim")
    ok(lines[1916].strip() == 'compatible = "qcom,adreno-gmu-618.0", "qcom,adreno-gmu";', "line1917 gmu compat note")
    ok(lines[1967].strip() == "adreno_smmu: iommu@5040000 {", "line1968 adreno_smmu start")
    ok(lines[1807].strip() == 'reg-names = "kgsl_3d0_reg_memory", "cx_mem", "cx_dbgc";', "line1808 kgsl sole hit")
    panel_hits = [(i+1, l.strip()) for i, l in enumerate(lines) if "panel" in low[i]]
    ok(panel_hits == PANEL, f"panel hits count={len(panel_hits)}==1 verbatim")
    for t in ("panel-display", "panel_display", "display-panel"):
        ok(not any(t in l for l in low), f"{t} zero hits (panel-display node N)")
    text = open(audit_path).read()
    for t in TOKENS: ok(t in text, f"audit token {t!r}")
    return fails
def main():
    if "--seed" in sys.argv:
        seed_dir = os.path.join(ROOT, "tmp/phase-sm7150dtsi1/seed"); os.makedirs(seed_dir, exist_ok=True)
        copy = os.path.join(seed_dir, "SM7150DTSI1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("SM7150DTSI-NODES-NAMED", "SM7150DTSI-NODES-NAMEX"))
        fails = check(copy)
        shutil.rmtree(os.path.join(ROOT, "tmp/phase-sm7150dtsi1"), ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(os.path.join(ROOT, "tmp/phase-sm7150dtsi1")))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
