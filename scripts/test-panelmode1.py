#!/usr/bin/env python3
"""PANELMODE1 harness: live re-grep asserts PANELMODE1-AUDIT.md actuals (stdlib only).
--seed flips PANELMODE-COMPARE-NAMED in a scratch copy -> FAIL rc1 (expected).
Scratch tmp/phase-panelmode1/ self-cleaned every run.
"""
import argparse, os, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-panelmode1"
AUDIT = ROOT / "PANELMODE1-AUDIT.md"
CHECKS = []

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def lines(p): return p.read_text(errors="replace").splitlines()
def at(p, n):  # 1-based line, stripped
    ls = lines(p)
    return ls[n - 1].strip() if 1 <= n <= len(ls) else ""
def has(p, needle): return any(needle in l for l in lines(p))
def text(p): return p.read_text(errors="replace")

SAM = pathlib.Path("/home/signalss/a71-mainline/linux-android/drivers/gpu/drm/msm/samsung")
UM06 = SAM / "S6E3FA9_AMB667UM06/dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi"
UM07 = SAM / "S6E3FA9_AMB667UM07/dsi_panel_S6E3FA9_AMB667UM07_fhd_octa_cmd.dtsi"
AMS = SAM / "S6E3FA9_AMS667UK01/dsi_panel_S6E3FA9_AMS667UK01_fhd_octa_cmd.dtsi"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    if args.seed:
        seed = SCRATCH / "seed" / "PANELMODE1-AUDIT.md"; seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_text(audit_text.replace("PANELMODE-COMPARE-NAMED", "PANELMODE-SEEDFLIP"))
        audit_text = seed.read_text(errors="replace")
        print(f"SEED flipped PANELMODE-COMPARE-NAMED in {seed}")

    # 1. Primary UM06 dtsi: node + top-level fields (exact lines)
    check("UM06 node :13-18", at(UM06, 13) == "&mdss_mdp {" and "ss_dsi_panel_S6E3FA9_AMB667UM06_FHD" in at(UM06, 14)
          and at(UM06, 18) == "qcom,mdss-dsi-bpp = <24>;")
    check("UM06 porches top :20-27", at(UM06, 20) == "qcom,mdss-dsi-h-pulse-width = <121>;" and at(UM06, 21) == "qcom,mdss-dsi-h-back-porch = <122>;"
          and at(UM06, 22) == "qcom,mdss-dsi-h-front-porch = <120>;" and at(UM06, 23) == "qcom,mdss-dsi-h-sync-skew = <0>;"
          and at(UM06, 25) == "qcom,mdss-dsi-v-pulse-width = <2>;" and at(UM06, 26) == "qcom,mdss-dsi-v-back-porch = <16>;"
          and at(UM06, 27) == "qcom,mdss-dsi-v-front-porch = <248>;")
    check("UM06 borders/framerate/clock top :29-35", all(x == "qcom,mdss-dsi-" + k + " = <0>;" for x, k in
          [(at(UM06, 29), "h-left-border"), (at(UM06, 30), "h-right-border"), (at(UM06, 31), "v-top-border"), (at(UM06, 32), "v-bottom-border")])
          and at(UM06, 34) == "qcom,mdss-dsi-panel-framerate = <60>;" and at(UM06, 35) == "qcom,mdss-dsi-panel-clockrate = <1200000000>;")
    check("UM06 mode/swap tokens :48/:59/:92", at(UM06, 48) == 'qcom,mdss-dsi-panel-type = "dsi_cmd_mode";'
          and at(UM06, 59) == 'qcom,mdss-dsi-color-order = "rgb_swap_rgb";' and at(UM06, 92) == "samsung,support_factory_panel_swap;")
    check("UM06 fhd active :1192-1198", at(UM06, 1192) == "qcom,mdss-dsi-display-timings {" and at(UM06, 1193) == "fhd {"
          and at(UM06, 1197) == "qcom,mdss-dsi-panel-width = <1080>;" and at(UM06, 1198) == "qcom,mdss-dsi-panel-height = <2400>;")
    check("UM06 fhd porches/clock :1200-1211", at(UM06, 1200) == "qcom,mdss-dsi-h-pulse-width = <121>;" and at(UM06, 1201) == "qcom,mdss-dsi-h-back-porch = <122>;"
          and at(UM06, 1202) == "qcom,mdss-dsi-h-front-porch = <120>;" and at(UM06, 1205) == "qcom,mdss-dsi-v-pulse-width = <2>;"
          and at(UM06, 1206) == "qcom,mdss-dsi-v-back-porch = <16>;" and at(UM06, 1207) == "qcom,mdss-dsi-v-front-porch = <248>;"
          and at(UM06, 1209) == "qcom,mdss-dsi-panel-framerate = <60>;" and at(UM06, 1211) == "qcom,mdss-dsi-panel-clockrate = <1176500000>;")
    t06 = text(UM06).lower()
    check("UM06 negatives hactive/vactive/video/rotat/flip/mirror/clock-timing =0, panel-width x1",
          t06.count("hactive") == 0 and t06.count("vactive") == 0 and t06.count("video") == 0 and t06.count("rotat") == 0
          and t06.count("flip") == 0 and t06.count("mirror") == 0 and "clock-timing" not in t06
          and text(UM06).count("panel-width") == 1 and text(UM06).count("dsi_cmd_mode") == 1
          and text(UM06).count("rgb_swap_rgb") == 1 and text(UM06).count("support_factory_panel_swap") == 1)

    # 2. Variant nodes UM07 / AMS (per-node table)
    check("UM07 node/width/height/clock", "AMB667UM07" in at(UM07, 14) and at(UM07, 964) == "qcom,mdss-dsi-panel-width = <1080>;"
          and at(UM07, 965) == "qcom,mdss-dsi-panel-height = <2400>;" and at(UM07, 35) == "qcom,mdss-dsi-panel-clockrate = <1200000000>;"
          and at(UM07, 978) == "qcom,mdss-dsi-panel-clockrate = <1176500000>;" and at(UM07, 48) == 'qcom,mdss-dsi-panel-type = "dsi_cmd_mode";'
          and at(UM07, 20) == "qcom,mdss-dsi-h-pulse-width = <121>;" and at(UM07, 27) == "qcom,mdss-dsi-v-front-porch = <248>;")
    check("AMS node/width/height/clock(no split)", "AMS667UK01" in at(AMS, 14) and at(AMS, 879) == "qcom,mdss-dsi-panel-width = <1080>;"
          and at(AMS, 880) == "qcom,mdss-dsi-panel-height = <2400>;" and at(AMS, 37) == "qcom,mdss-dsi-panel-clockrate = <1200000000>;"
          and at(AMS, 893) == "qcom,mdss-dsi-panel-clockrate = <1200000000>;" and at(AMS, 50) == 'qcom,mdss-dsi-panel-type = "dsi_cmd_mode";'
          and at(AMS, 22) == "qcom,mdss-dsi-h-pulse-width = <121>;" and at(AMS, 29) == "qcom,mdss-dsi-v-front-porch = <248>;")

    # 3. GOP side (GOPMODE1 sources)
    hdr = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h")
    dsc = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
    check("GraphicsOutput.h :67/:71/:76/:85", "HorizontalResolution;" in at(hdr, 67) and "VerticalResolution;" in at(hdr, 71)
          and "PixelFormat;" in at(hdr, 76) and "PixelsPerScanLine;" in at(hdr, 85))
    check("a71.dsc dead Pcd :88-90", at(dsc, 88).endswith("PcdFrameBufferWidth|1080") and at(dsc, 89).endswith("PcdFrameBufferHeight|2400")
          and at(dsc, 90).endswith("PcdFrameBufferColorDepth|32"))
    check("a71.dsc live pin :116-117 + quirk", at(dsc, 116).endswith("PcdVideoHorizontalResolution|4096")
          and at(dsc, 117).endswith("PcdVideoVerticalResolution|1080") and has(dsc, "QueryMode(0) = {4096,1080}")
          and has(dsc, "see HRes=4096, VRes=width(1080), PixelFormat=height(2400)"))

    # 4. Hakios board.dts + mainline panel@0 + UniXNU sweep + overlay r07
    board = pathlib.Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/board.dts")
    check("hakios board.dts panel-mode/model, no timings", 'panel-mode = "command";' in at(board, 16)
          and at(board, 221) == 'model = "S6E3FA9_AMB667UM06";' and "panel-width" not in text(board) and "h-pulse-width" not in text(board))
    inc = pathlib.Path("/home/signalss/a71/hakios/drivers/board/panel_s6e3fa9_init.inc")
    check("hakios init.inc:4 links vendor dtsi :1225-1264", has(inc, "dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi:1225-1264"))
    ml = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
    check("mainline panel@0 compatible, fb 1080/2400, no dtsi timings", at(ml, 2205) == "panel@0 {"
          and at(ml, 2206) == 'compatible = "samsung,s6e3fa9-amb667um06";' and at(ml, 58) == "width = <1080>;"
          and at(ml, 59) == "height = <2400>;" and "panel-width" not in text(ml) and "h-pulse-width" not in text(ml))
    hits = 0
    for root in ["/home/signalss/a71/UniXNU", "/home/signalss/a71/UniXNU-sweet"]:
        for dp, ds, fs in os.walk(root):
            ds[:] = [d for d in ds if d not in (".git", "node_modules")]
            for f in fs:
                if os.path.splitext(f)[1] in (".dts", ".dtsi", ".c", ".h", ".inc", ".toml"):
                    try:
                        if "S6E3FA9" in open(os.path.join(dp, f), errors="ignore").read():
                            hits += 1
                    except OSError:
                        pass
    check("UniXNU/UniXNU-sweet S6E3FA9 files = 0", hits == 0, f"hits={hits}")
    ov = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    def hexv(n):
        s = at(ov, n).split("<")[1].split(">")[0].strip()
        return int(s, 16)
    check("overlay r07 hex = 1080/2400/1176500000 (fhd) + cmd", "AMB667UM06" in at(ov, 7272)
          and hexv(7429) == 1080 and hexv(7430) == 2400 and hexv(7439) == 1176500000 and hexv(7288) == 1200000000)

    # 5. Audit tokens (live audit, or flipped scratch copy under --seed)
    for tok in ["PANELMODE-COMPARE-NAMED", "DTSI_W=1080", "DTSI_H=2400", "GOP_H=4096", "GOP_V=1080", "GOP_PF=2400",
                "DEAD_W=1080", "DEAD_H=2400", "HACTIVE_TOKEN=0", "CMD_MODE=1", "VIDEO_MODE_TOKEN=0", "ROTATE_TOKEN=0",
                "qcom,mdss-dsi-panel-width = <1080>;", "qcom,mdss-dsi-panel-height = <2400>;",
                'qcom,mdss-dsi-panel-type = "dsi_cmd_mode";', "PcdVideoHorizontalResolution|4096", "PcdFrameBufferWidth|1080",
                "ss_dsi_panel_S6E3FA9_AMB667UM06_FHD", "ss_dsi_panel_S6E3FA9_AMB667UM07_FHD", "ss_dsi_panel_S6E3FA9_AMS667UK01_FHD"]:
        check(f"audit token {tok}", tok in audit_text)

    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH, ignore_errors=True)
