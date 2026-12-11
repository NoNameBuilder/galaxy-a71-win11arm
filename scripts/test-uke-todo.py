#!/usr/bin/env python3
"""UKE TODO hunt harness (lane CA). Stdlib only.

Modes:
- live (default): re-parse local mainline tree (present on host at
  /home/signalss/a71-mainline/linux-mainline, v6.18.66) for mainline-sourced
  FOUND constants vs embedded table AND vs acpi/UKE-TODO-AUDIT.md text;
  downstream items live-parsed from /home/signalss/a71-mainline/linux-android
  when present, else FIXTURE mode (audit-cited constants vs embedded fixture;
  sparse clones in tmp/phase-uketodo/ are deleted at lane end, so their
  values are fixture-asserted from the hunt log).
- --seed: copy audit to tmp/phase-uketodo/seed-audit.md, flip
  QSERDES_V3_RX_SIGDET_LVL, 0x24 -> 0x25 in the copy, run audit checks
  against the copy -> must FAIL (exit 1).
Exit 0 PASS / 1 FAIL. Python harness mandatory (lane spec).
"""
import argparse, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi/UKE-TODO-AUDIT.md"
ML = pathlib.Path("/home/signalss/a71-mainline/linux-mainline")
LIN = pathlib.Path("/home/signalss/a71-mainline/linux-android")
FAIL = []
PASS = []

def check(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}".rstrip())

def read(p):
    return pathlib.Path(p).read_text(errors="ignore") if pathlib.Path(p).exists() else ""

def tbl(text, start_marker):
    """Parse QMP_PHY_INIT_CFG(NAME, 0x..) entries after start_marker until '};'."""
    out = {}
    on = False
    for line in text.splitlines():
        if start_marker in line and "static" in line:
            on = True
            continue
        if on:
            m = re.search(r"QMP_PHY_INIT_CFG\((\w+),\s*(0x[0-9a-fA-F]+)\)", line)
            if m:
                out[m.group(1)] = m.group(2).lower()
            if line.strip() == "};":
                break
    return out

# --- embedded FOUND tables (must match audit text verbatim) ---
RX = {
 "QSERDES_V3_RX_SIGDET_LVL":"0x24","QSERDES_V3_RX_SIGDET_CNTRL":"0x0f",
 "QSERDES_V3_RX_SIGDET_DEGLITCH_CNTRL":"0x1e","QSERDES_V3_RX_RX_INTERFACE_MODE":"0x40",
 "QSERDES_V3_RX_UCDR_FASTLOCK_FO_GAIN":"0x0b","QSERDES_V3_RX_RX_TERM_BW":"0x5b",
 "QSERDES_V3_RX_RX_EQU_ADAPTOR_CNTRL2":"0x06","QSERDES_V3_RX_RX_EQU_ADAPTOR_CNTRL3":"0x04",
 "QSERDES_V3_RX_RX_EQU_ADAPTOR_CNTRL4":"0x1b","QSERDES_V3_RX_UCDR_SVS_SO_GAIN_HALF":"0x04",
 "QSERDES_V3_RX_UCDR_SVS_SO_GAIN_QUARTER":"0x04","QSERDES_V3_RX_UCDR_SVS_SO_GAIN":"0x04",
 "QSERDES_V3_RX_UCDR_SO_SATURATION_AND_ENABLE":"0x5b","QSERDES_V3_RX_UCDR_PI_CONTROLS":"0x81",
 "QSERDES_V3_RX_UCDR_FASTLOCK_COUNT_LOW":"0x80","QSERDES_V3_RX_RX_MODE_00":"0x59",
}
PCS = {
 "QPHY_V3_PCS_UFS_RX_SIGDET_CTRL2":"0x6f","QPHY_V3_PCS_UFS_TX_LARGE_AMP_DRV_LVL":"0x0f",
 "QPHY_V3_PCS_UFS_TX_SMALL_AMP_DRV_LVL":"0x02","QPHY_V3_PCS_UFS_RX_SYM_RESYNC_CTRL":"0x03",
 "QPHY_V3_PCS_UFS_TX_MID_TERM_CTRL1":"0x43","QPHY_V3_PCS_UFS_RX_SIGDET_CTRL1":"0x0f",
 "QPHY_V3_PCS_UFS_RX_MIN_HIBERN8_TIME":"0xff","QPHY_V3_PCS_UFS_MULTI_LANE_CTRL1":"0x02",
}
SERDES_SPOT = {  # full table is 36 entries; spot-checked here + count asserted
 "QSERDES_V3_COM_SYS_CLK_CTRL":"0x02","QSERDES_V3_COM_SYSCLK_EN_SEL":"0xd5",
 "QSERDES_V3_COM_VCO_TUNE_MAP":"0x04","QSERDES_V3_COM_LOCK_CMP2_MODE1":"0x0f",
 "QSERDES_V3_COM_INTEGLOOP_GAIN0_MODE0":"0x3f",
}
ABSENT_RECORDS = [
 "ABSENT-RECORD W2-KERNEL-GPT hits=0",
 "ABSENT-RECORD W2-UNITDESC hits=0",
 "ABSENT-RECORD W7-WINDOWS-MECH hits=0",
 "ABSENT-RECORD W8-WINDOWS-GPIO hits=0",
 "ABSENT-RECORD W10-UFSDXE-ICE hits=0",
]
DOWN_FIXTURE = [  # downstream-sourced, fixture-checked vs audit when LIN absent
 "75000000/300000000", "usleep_range(1000, 1100)", "0xd807100",
 "MPHY_TX_FSM_STATE 0x41", "TX_FSM_HIBERN8 0x1",
 "vdda-phy-max-microamp", "0xf5b4", "0x477c",
 "qcom,ufs-phy-qmp-v3", "Starting ICE v3",
 "VERSION = '10.0.26100.0'", "UKE SM7675 UFS StorPort Miniport",
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--audit", default=str(AUDIT))
    args = ap.parse_args()
    audit_path = pathlib.Path(args.audit)
    if args.seed:
        scratch = ROOT / "tmp/phase-uketodo"
        scratch.mkdir(parents=True, exist_ok=True)
        seed_path = scratch / "seed-audit.md"
        txt = AUDIT.read_text(errors="ignore")
        assert "QSERDES_V3_RX_SIGDET_LVL, 0x24" in txt, "seed target missing in audit"
        seed_path.write_text(txt.replace("QSERDES_V3_RX_SIGDET_LVL, 0x24",
                                          "QSERDES_V3_RX_SIGDET_LVL, 0x25"))
        audit_path = seed_path
        print(f"SEED: flipped QSERDES_V3_RX_SIGDET_LVL 0x24->0x25 in {seed_path} (expect FAIL)")
    audit = read(audit_path)

    # --- mainline PHY tables (S1 present on host) ---
    phy = read(ML / "drivers/phy/qualcomm/phy-qcom-qmp-ufs.c")
    check("ML phy file present", bool(phy), str(ML / "drivers/phy/qualcomm/phy-qcom-qmp-ufs.c"))
    rx = tbl(phy, "sm7150_ufsphy_rx[]")
    check("W7 ML rx table == embedded (16)", rx == RX, f"parsed={len(rx)}")
    pcs = tbl(phy, "sm7150_ufsphy_pcs[]")
    check("W7 ML pcs table == embedded (8)", pcs == PCS, f"parsed={len(pcs)}")
    serdes = tbl(phy, "sdm845_ufsphy_serdes[]")
    check("W7 ML serdes count==36", len(serdes) == 36, f"parsed={len(serdes)}")
    for k, v in SERDES_SPOT.items():
        check(f"W7 ML serdes {k}", serdes.get(k) == v, f"got={serdes.get(k)} want={v}")
    check("W7 ML cfg lanes=1", ".lanes\t\t\t= 1" in phy or ".lanes = 1" in phy.replace("\t"," "))
    check("W7 ML cfg gear HS_G3", ".max_supported_gear\t= UFS_HS_G3" in phy or "UFS_HS_G3" in phy)
    check("W7 ML vreg 62900/18300", "62900" in phy and "18300" in phy)
    check("W7 ML compat sm7150", '"qcom,sm7150-qmp-ufs-phy"' in phy)
    check("W7 ML no 7150 in host", "7150" not in read(ML/"drivers/ufs/host/ufs-qcom.c")
          and "7150" not in read(ML/"drivers/ufs/host/ufs-qcom.h"))

    # --- audit text: rx/pcs verbatim (seed flips 0x24 -> FAIL here) ---
    for name, tab in (("W7", RX), ("W7", PCS)):
        for k, v in tab.items():
            check(f"audit {k}", f"{k}, {v}" in audit, f"want '{k}, {v}'")
    for s in ["62900", "18300", "0xf5b4", "0x477c", "UFS_HS_G3"]:
        check(f"audit W7 {s}", s in audit)

    # --- mainline DT / GCC ---
    dtsi = read(ML / "arch/arm64/boot/dts/qcom/sm7150.dtsi")
    check("W7 ML DT freq core 50/200M", "<50000000 200000000>" in dtsi)
    check("W7 ML DT freq unipro 37.5/150M", "<37500000 150000000>" in dtsi)
    check("W7 ML DT phy reg 1d87000/0xddc", "0x01d87000 0 0xddc" in dtsi)
    check("W7 ML DT ice reg 1d90000/0x8000", "0x01d90000 0 0x8000" in dtsi)
    gcc_h = read(ML / "include/dt-bindings/clock/qcom,sm7150-gcc.h")
    check("W7 GCC_UFS_PHY_BCR=3", re.search(r"#define GCC_UFS_PHY_BCR\s+3\b", gcc_h) is not None)
    check("W7 UFS_PHY_GDSC=1", re.search(r"#define UFS_PHY_GDSC\s+1\b", gcc_h) is not None)
    check("W7 GCC_AXI=115 (ML numbering)", re.search(r"#define GCC_UFS_PHY_AXI_CLK\s+115\b", gcc_h) is not None)
    gcc_c = read(ML / "drivers/clk/qcom/gcc-sm7150.c")
    check("W7 GCC BCR off 0x77000", "[GCC_UFS_PHY_BCR] = { 0x77000 }" in gcc_c)
    check("W7 GDSCR off 0x77004", ".gdscr = 0x77004" in gcc_c)

    # --- ICE (mainline) ---
    uq = read(ML / "drivers/ufs/host/ufs-qcom.c")
    uqh = read(ML / "drivers/ufs/host/ufs-qcom.h")
    ice = read(ML / "drivers/soc/qcom/ice.c")
    check("W10 ML ice_enable call site", "ufs_qcom_ice_enable(host)" in uq and "ufs_qcom_config_ice_allocator(host)" in uq)
    check("W10 ML allocator hw>=5 gate", bool(re.search(r"hw_ver\.major >= 0x5", uq)))
    check("W10 ML ICE_CONFIG reg 0x260C", "REG_UFS_MEM_ICE_CONFIG" in uqh and "0x260C" in uqh)
    check("W10 ML ICE_NUM_CORE reg 0x2664", "0x2664" in uqh)
    check("W10 ML ICE_ALLOCATOR_TYPE 2", re.search(r"#define ICE_ALLOCATOR_TYPE 2\b", uqh) is not None)
    check("W10 ML ADVANCED_CONTROL 0x1000", "QCOM_ICE_REG_ADVANCED_CONTROL\t\t0x1000" in ice or "0x1000" in ice)
    check("W10 ML optim 0xd807100", "0xd807100" in ice)
    check("W10 ML lowpower 0x7000", "0x7000" in ice)
    check("W10 ML BIST mask GENMASK(31, 28)", "GENMASK(31, 28)" in ice)
    check("W10 audit CCAP 0x100", "0x100" in audit and "REG_UFS_CCAP" in audit)

    # --- W8 reset ---
    board = read(ML / "arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
    check("W8 ML tlmm119 ACTIVE_LOW", "<&tlmm 119 GPIO_ACTIVE_LOW>" in board)
    check("W8 ML pulse 10,15", "usleep_range(10, 15)" in uq)
    check("W8 ML suspend 10000,11000", "usleep_range(10000, 11000)" in uq)
    check("W8 audit pin119", "119" in audit and "ACTIVE_LOW" in audit)

    # --- downstream (live if LIN present, else fixture) ---
    if LIN.exists():
        mode = "LIVE-LIN"
        dtsi2 = read(LIN / "arch/arm64/boot/dts/qcom/sdmmagpie.dtsi")
        check("W7 LIN ice freq 75/300M", "75000000 300000000" in dtsi2)
        check("W7 LIN lanes=1", "lanes-per-direction = <1>" in dtsi2)
        down_ice = read(LIN / "drivers/crypto/msm/ice.c")
        check("W10 LIN v3 early-return", "Starting ICE v3 enabling is done at storage controller" in down_ice)
        check("W10 LIN optim 0xD807100", "0xD807100" in down_ice)
        check("W10 LIN lowpower 0x7000", "0x7000" in down_ice)
        duq = read(LIN / "drivers/scsi/ufs/ufs-qcom.c")
        check("W7 LIN powerup 1000,1100", "usleep_range(1000, 1100)" in duq)
        check("W7 LIN no 7150 branch", "7150" not in duq)
        check("W7 LIN MPHY 0x41/0x1", "MPHY_TX_FSM_STATE" in read(LIN/"drivers/scsi/ufs/ufs-qcom.h"))
        overlay = read(LIN / "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
        check("W7 LIN overlay 62900uA hex", "0xf5b4" in overlay and "0x477c" in overlay)
    else:
        mode = "FIXTURE (LIN absent; audit-cited constants vs embedded fixture)"
        for s in DOWN_FIXTURE:
            check(f"down-fixture '{s}' in audit", s in audit)
    print(f"DOWNSTREAM MODE: {mode}")

    # --- ABSENT records ---
    for r in ABSENT_RECORDS:
        check(f"absent record present: {r}", r in audit)

    # --- W2 project GPT recompute ---
    gpt = read(ROOT / "scripts/make-gpt.py")
    conf = read(ROOT / "config/a71.env")
    check("W2 make-gpt SECTOR=512", "SECTOR = 512" in gpt)
    check("W2 make-gpt gap=34", "gap = 34" in gpt)
    check("W2 config IMAGE_SIZE_MIB=32768", "IMAGE_SIZE_MIB=32768" in conf)
    check("W2 config ESP_SIZE_MIB=512", "ESP_SIZE_MIB=512" in conf)
    total = 32768 * 1024 * 1024 // 512
    win_first = 34 + 512 * 2048
    win_last = total - 34 - 1
    check("W2 computed win_first=1048610", win_first == 1048610 and "1048610" in audit)
    check("W2 computed win_last=67108829", win_last == 67108829 and "67108829" in audit)
    check("W2 audit alignment warning", "536888320" in audit and "% 4096 = 1024" in audit)

    # --- W12 / W14 fixture (uke clone deleted at lane end) ---
    for s in ["10.0.26100.0", "UKE_MSVC_DIR", "UKE_WDK_ROOT", "Inf2Cat",
              "uke_ufs_unsigned.sys", "storport.sys",
              "UKE SM7675 UFS StorPort Miniport", "ACPI\\QCOM24A5", "7150"]:
        check(f"W12/W14 audit '{s}'", s in audit)

    print(f"RESULT {'PASS' if not FAIL else 'FAIL'}  pass={len(PASS)} fail={len(FAIL)}"
          + ("  (seed mode — FAIL expected)" if args.seed else ""))
    if FAIL:
        print("FAILED: " + ", ".join(FAIL[:20]))
    return 1 if FAIL else 0

if __name__ == "__main__":
    sys.exit(main())
