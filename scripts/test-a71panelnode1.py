#!/usr/bin/env python3
"""A71PANELNODE1 harness: live board DTS panel/dsi/mdss nodes (stdlib).
--seed flips verdict token in scratch copy -> FAIL rc1, scratch removed.
ponytail: line-grep + counts only, no dtc/build resolution."""
import hashlib, os, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "A71PANELNODE1-AUDIT.md")
DTS = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"
VENDOR = "/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung/S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi"
SCRATCH = os.path.join(ROOT, "tmp/phase-a71panelnode1")
SIZE, SHA = 59218, "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
COUNTS = {"panel": (12, 13), "dsi": (6, 6), "mdss": (4, 4), "amb667": (1, 1), "s6e3fa9": (1, 1)}
NODE = [(704, "* Both DSI PHYs run from the shared PM6150 0.9 V rail (pm6150_l4),"),
 (771, "* Panel OCTA rails. Stock models these as GPIO-controlled fixed"),
 (778, "panel_vddi: fixed_reg_octa_vddi {"), (786, "panel_vddr: fixed_reg_octa_vddr {"),
 (796, "* dvdd (rail generated off-SoC, as panel rails above)."),
 (1539, "panel_default: panel-default-state {"),
 (1930, "* blocks deferred queue before mdss/panel. Re-enable once diagnosed. */"),
 (2194, "&mdss {"), (2202, "&dsi0 {"), (2207, "panel@0 {"),
 (2213, "vddi-supply = <&panel_vddi>;"), (2214, "vddr-supply = <&panel_vddr>;"),
 (2217, "pinctrl-0 = <&panel_default>;"), (2220, "panel_in: endpoint {"),
 (2221, "remote-endpoint = <&dsi0_out>;"), (2227, "&dsi0_out {"),
 (2228, "remote-endpoint = <&panel_in>;"), (2232, "&mdss_dsi0_phy {"),
 (2237, "&mdss_dsi1_phy {")]
PANEL = [(2202, "&dsi0 {"), (2204, "vdda-supply = <&pm6150l_l3>;"),
 (2205, 'status = "okay";'), (2207, "panel@0 {"),
 (2208, 'compatible = "samsung,s6e3fa9-amb667um06";'), (2209, "reg = <0>;"),
 (2211, "reset-gpios = <&tlmm 11 GPIO_ACTIVE_HIGH>;"),
 (2212, "te-gpios = <&tlmm 10 GPIO_ACTIVE_HIGH>;"),
 (2213, "vddi-supply = <&panel_vddi>;"), (2214, "vddr-supply = <&panel_vddr>;"),
 (2216, 'pinctrl-names = "default";'), (2217, "pinctrl-0 = <&panel_default>;"),
 (2219, "port {"), (2220, "panel_in: endpoint {"),
 (2221, "remote-endpoint = <&dsi0_out>;"), (2222, "};"), (2223, "};"),
 (2224, "};"), (2225, "};"), (2227, "&dsi0_out {"),
 (2228, "remote-endpoint = <&panel_in>;"), (2229, "data-lanes = <0 1 2 3>;")]
STATUS_OK = [(2194, "&mdss {"), (2195, 'status = "okay";'), (2198, "&mdp {"),
 (2199, 'status = "okay";'), (2202, "&dsi0 {"), (2205, 'status = "okay";'),
 (2232, "&mdss_dsi0_phy {"), (2234, 'status = "okay";')]
VENDOR_SPOT = [(48, 'qcom,mdss-dsi-panel-type = "dsi_cmd_mode";'),
 (1197, "qcom,mdss-dsi-panel-width = <1080>;"),
 (1198, "qcom,mdss-dsi-panel-height = <2400>;"),
 (35, "qcom,mdss-dsi-panel-clockrate = <1200000000>;"),
 (1211, "qcom,mdss-dsi-panel-clockrate = <1176500000>;")]
TOKENS = ["A71PANELNODE-NAMED", SHA, "59218", DTS, "2454",
 "panel_lines=12 panel_occ=13 dsi_lines=6 dsi_occ=6 mdss_lines=4 mdss_occ=4 amb667_lines=1 amb667_occ=1 s6e3fa9_lines=1 s6e3fa9_occ=1",
 'compatible = "samsung,s6e3fa9-amb667um06";', "reg = <0>;", "panel@0 {",
 "panel_in: endpoint {", "qcom,samsung-panel-class", 'status = "okay";',
 "&mdss {", "&dsi0 {", "&mdss_dsi0_phy {", "remote-endpoint = <&dsi0_out>;",
 "remote-endpoint = <&panel_in>;", "dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi",
 "qcom,mdss-dsi-panel-width = <1080>;", "qcom,mdss-dsi-panel-height = <2400>;",
 "2207-2224", "2202-2225"]
def check(audit_path, seed=False):
    fails = []
    def ok(c, m):
        print(("PASS " if c else "FAIL ") + m)
        if not c: fails.append(m)
    ok(os.path.exists(DTS), "board dts exists")
    data = open(DTS, "rb").read() if os.path.exists(DTS) else b""
    ok(len(data) == SIZE, f"size {SIZE} got={len(data)}")
    ok(hashlib.sha256(data).hexdigest() == SHA, f"sha256 MATCH got={hashlib.sha256(data).hexdigest()}")
    lines = data.decode(errors="replace").splitlines()
    ok(len(lines) == 2454, f"total lines 2454 got={len(lines)}")
    for tok, (nl, occ) in COUNTS.items():
        got_l = sum(1 for l in lines if tok in l.lower())
        got_o = sum(l.lower().count(tok) for l in lines)
        ok((got_l, got_o) == (nl, occ), f"CI {tok} lines={got_l} occ={got_o} exp={nl}/{occ}")
    for n, t in NODE + PANEL + STATUS_OK:
        ok(lines[n-1].strip() == t, f"line{n} verbatim {t!r} got={lines[n-1].strip()!r}")
    ok(sum(l.lower().count("qcom,samsung-panel-class") for l in lines) == 0,
       "qcom,samsung-panel-class count 0")
    ok("status" not in "\n".join(lines[2206:2224]), "panel@0 2207-2224 no status line")
    ok("status" not in "\n".join(lines[2236:2239]), "&mdss_dsi1_phy 2237-2239 no status line")
    ok("status" not in "\n".join(lines[2226:2230]), "&dsi0_out 2227-2230 no status line")
    ok(os.path.exists(VENDOR), "vendor dtsi exists")
    if os.path.exists(VENDOR):
        vl = open(VENDOR, errors="replace").read().splitlines()
        for n, t in VENDOR_SPOT:
            ok(vl[n-1].strip() == t, f"vendor line{n} verbatim {t!r} got={vl[n-1].strip()!r}")
    for t in TOKENS: ok(t in open(audit_path).read(), f"audit token {t!r}")
    if not seed: ok(not os.path.exists(SCRATCH), "scratch absent")
    return fails
def main():
    if "--seed" in sys.argv:
        sd = os.path.join(SCRATCH, "seed"); os.makedirs(sd, exist_ok=True)
        copy = os.path.join(sd, "A71PANELNODE1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("A71PANELNODE-NAMED", "A71PANELNODE-NAMEX"))
        fails = check(copy, seed=True)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(SCRATCH))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
