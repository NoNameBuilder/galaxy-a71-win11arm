# UKE UFS SM7150 TODO source hunt (downstream kernel, host-only)

Lane CA (replacement parallel). Evidence hunt only — no code edits this lane,
no device touched. Scratch `tmp/phase-uketodo/` only (clones removed at lane
end; recreate commands at end). Deliverables: this file,
`scripts/test-uke-todo.py`, `logs/phase-uketodo-*.log`.
Baseline (read-only): `acpi/UKE-PORT-AUDIT.md` (lane BR port, TODO table),
`acpi/UKE-UFS-AUDIT.md` (lane BK work-list W1-W14), `patches/uke-ufs-sm7150-port.patch`
(BR patch — W1,W3,W4,W5,W6,W9,W11,W13 already ported there; not re-ported here).

## Verdict per TODO (FOUND = exact values ready for port2; ABSENT = proven 0-hit)

| Item | Verdict | Boot rank |
|---|---|---|
| W2 writable window | PARTIAL-FOUND (project GPT formula) / ABSENT in kernels (see sub-records) | 4 — write-gating, not read-boot |
| W7 PHY/clock/GDSC | FOUND (values+sequence) / ABSENT Windows mechanism | 1 — gating |
| W8 device reset GPIO | FOUND (pin+timing) / ABSENT Windows mechanism in UFS0 | 3 — conditional gating |
| W10 ICE | FOUND (v3 reg seq) / ABSENT UFSDxe boot-LUN state | 2 — conditional data-gating |
| W12 rebuild ARM64 | FOUND (recipe) / NOT-RUN (no MSVC/WDK on Linux host) | 5 — ship-gating |
| W14 INF cosmetics | FOUND (exact strings to replace) | 6 — cosmetic, non-critical |

Boot-critical FOUND count (full FOUND items in ranks 1,2,3,5): **4** (W7, W10,
W8, W12). W2 is PARTIAL, W14 FOUND but non-critical. Details and sub-absences
below — the FOUND values do not by themselves prove the Windows/UFSDxe
handoff assumptions (W7/W10 mechanism records).

## Sources exhausted (repo + commit + paths)

| # | Source | Repo / commit | Paths searched |
|---|---|---|---|
| S1 | Mainline (host) | `/home/signalss/a71-mainline/linux-mainline` v6.18.66 (Makefile VERSION=6 PATCHLEVEL=18 SUBLEVEL=66; no .git) | `drivers/ufs/host/ufs-qcom.{c,h}`, `drivers/ufs/core/ufshcd-crypto.c`, `include/ufs/ufshci.h`, `drivers/soc/qcom/ice.c`, `drivers/phy/qualcomm/phy-qcom-qmp-ufs.c` + `phy-qcom-qmp-pcs-ufs-v3.h`, `arch/arm64/boot/dts/qcom/sm7150.dtsi`, `sm7150-samsung-a71.dts`, `include/dt-bindings/clock/qcom,sm7150-gcc.h`, `drivers/clk/qcom/gcc-sm7150.c` |
| S2 | Lineage downstream (host) | `LineageOS/android_kernel_samsung_a71@c8f7691c7ad8b51d58beb1ac49ff1c40d5926d85` (`/home/signalss/a71-mainline/linux-android`) | `drivers/scsi/ufs/ufs-qcom.{c,h}`, `ufshcd-crypto-qti.c`, `ufshcd.c`, `drivers/phy/qualcomm/phy-qcom-ufs-qmp-v3.{c,h}`, `phy-qcom-ufs-i.h`, `drivers/crypto/msm/ice.c`, `iceregs.h`, `arch/arm64/boot/dts/qcom/sdmmagpie.dtsi`, `sdmmagpie-pinctrl.dtsi`, `arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` |
| S3 | Stock SM7150 (sparse clone, deleted at end) | `pascua28/android_kernel_samsung_sm7150@c6dd1801af68f108819e8b88cc1d6a831afec093` (GitHub search `sm7150+kernel+samsung` = 8 hits; this repo chosen as distinct stock tree) | same UFS/PHY/crypto paths as S2 (sparse) |
| S4 | Stock DT (decompiled, host) | `/home/signalss/a71-mainline/stock-a71.dts` (sdmmagpie FDT dump) | `ufsice@1d90000`, `ufsphy_mem@1d87000`, `ufshc@1d84000`, `ufs_dev_reset_*` nodes |
| S5 | UKE driver (sparse clone, deleted at end) | `MuxYang/uke-woa-repository@7051f4a6b0376fd01fc9b2f9d90ec65c7d826060` | `drivers/uke-ufs/build.py`, `uke_ufs.inf`, `src/uke_ufs_storport.c` |
| S6 | Project (host) | this repo | `scripts/make-gpt.py`, `config/a71.env`, `acpi/perfect3/a71-perfect3.dsl` UFS0/GIO0/PEP0, `out/a71-esp-rehearsal.img` GPT (sfdisk) |
| S7 | BR patch (read-only) | `patches/uke-ufs-sm7150-port.patch` | all hunks (already-ported list above) |

GitHub repo search (2026-12-11 lane CA): `android_kernel_samsung_a71` = 13
repos (LineageOS, crdroidandroid, geekmaster21, a71-aosp, R0Xofficial,
sm6150-Samsung, a71-devs, faizauthar12, Haky86, +5 device variants);
`sm7150 kernel samsung` = 8 repos. S2 vs S3 distinctness (sha256[:12]):
`ufs-qcom.c` lineage `5eb6db88102f` (75109 B, 2804 lines) vs stock
`519a9f097f84` (63539 B, 2392 lines) — different trees; but
`ufshcd-crypto-qti.c` identical `848fe1603fc9` (363 lines),
`phy-qcom-ufs-qmp-v3.h` identical `9ca31cf08e6d` (317 lines),
`phy-qcom-ufs-qmp-v3.c` identical `2509220ee595` (235 lines),
`iceregs.h` identical `12d19a8dabbe` (159 lines); sdmmagpie UFS DTS chunk
(ufs_ice+ufsphy+ufshc, 135 lines) sha256 `e8191945f20f` **identical** in S2/S3
(whole-file diff is unrelated coresight/memory nodes). Power-up sequence and
150 MHz core_clk_ctrl case present in both (S3 `ufs-qcom.c:265,603`). So S3
adds no new UFS values over S2 — recorded as searched, not distinct for UFS.

Full query log: `logs/phase-uketodo-hunt.log` (30 SEARCH lines, repo+path+query+hits).

## Search log summary (query → hits; full lines in hunt log)

| Query (files) | Hits |
|---|---|
| S1 `7150` in `ufs-qcom.{c,h}`, `ufshcd-crypto.c`, `ufshci.h`, `soc/qcom/ice.c` | 0 |
| S1 `7150` in `phy-qcom-qmp-ufs.c` | 13 (sm7150 tables/cfg/compat only) |
| S2/S3 `7150\|sdmmagpie` in `ufs-qcom.{c,h}`, `phy-qcom-ufs-qmp-v3.c`, `ice.c` | 0 (generic QMP-v3, no SM7150-specific branch) |
| S2 `power_up_sequence\|calibrate_phy\|start_serdes\|is_pcs_ready` in `ufs-qcom.c` | found (S2:268,284,300,307) |
| S2 `MPHY_TX_FSM_STATE\|TX_FSM_HIBERN8\|0xD002` in `ufs-qcom.{c,h}` | found (`0x41`,`0x1`,`0xD002`) |
| S1/S2 `device_reset\|dev-reset-assert\|usleep_range(10, 15)` | found (timing both trees) |
| S1/S2 `bLogicalBlockSize` in UFS core/host | 0 / 0 |
| S2 `gpt\|writeallow\|1048610` in `ufs-qcom.c,ufshcd.c` | 0 |
| perfect3 UFS0 block (lines 407-430) `gcc\|1d87000\|1d90000\|gpio\|gdsc\|phy` (6 queries) | 0 each |

---

## W2 — writable A71 window

Definition (`UKE-UFS-AUDIT.md:171`, quoted): "ReadOnlyMode 1→**0** for boot
disk; replace Pad7 LBA window with A71 GPT-derived LUN0 window; parameterize
block-size gate | A71 window exact LBAs **NO-SOURCE** (derive from image GPT +
runtime unit desc in port lane)". BR status (`UKE-PORT-AUDIT.md:39`):
pre-V4 fail-safe `ReadOnlyMode=1`, Pad7 window hw>=4 only, TODO-NO-SOURCE.

### FOUND (project-local, parameterized — not a stock constant)

`scripts/make-gpt.py` (this repo): `SECTOR = 512`, GPT gap 34 sectors,
`esp_first = 34`, `esp_mib` default 512, `win_first = esp_last + 1`,
`win_last = total - 34 - 1`, `total = size_mib * 1024 * 1024 // 512`.
`config/a71.env`: `IMAGE_SIZE_MIB=32768`, `ESP_SIZE_MIB=512`.
Computed for the configured image (512-byte sectors):

- ESP = [34, 1048609], Windows first LBA (512 B) = 1048610
- Windows last LBA (512 B) = 67108829 (total 67108864 sectors for 32768 MiB)
- Windows first byte offset = 1048610*512 = 536888320

Alignment warning (port2 blocker, FOUND by computation): first Windows byte
536888320 is **not** 4096-aligned (536888320 % 4096 = 1024; = 131076.25
4096-blocks). uke's write gate works in native logical blocks (BR patch
`UkeUfsUnitHasWriteGeometry`, exponent-12 gate). A 512-sector GPT window
cannot be expressed exactly as a 4096-block window. Port2 must either build
a 4096-aligned GPT (partition start at a 1 MiB / 4096-block boundary on the
target presentation) or confirm the device presents 512 B blocks — do not
hardcode 1048610 as a 4K-block LBA.

Variability proof: on-disk rehearsal image `out/a71-esp-rehearsal.img`
(768 MiB, `sfdisk -d` this lane) has ESP start=34 size=1048576 (same start)
but Windows size=524288 sectors — window ends differ per image build. The
window is a build parameter (already plumbed as uke registry params
`WriteAllowLun/WriteAllowStartLba/WriteAllowEndLba`), not a fixed constant.

### ABSENT sub-records (proven 0-hit in kernels)

- ABSENT-RECORD W2-KERNEL-GPT hits=0 — query `gpt|writeallow|1048610` in S2
  `drivers/scsi/ufs/ufs-qcom.c,ufshcd.c` = 0 hits (hunt log). No kernel tree
  defines an A71 GPT window; expected — GPT lives in the flashed image.
- ABSENT-RECORD W2-UNITDESC hits=0 — query `bLogicalBlockSize` in S2
  `ufshcd.c,ufs-qcom.c` = 0 and S1 `drivers/ufs/core/ufshcd.c,include/ufs/ufshci.h`
  = 0. A71 Samsung unit-descriptor exponent is device-reported at runtime;
  no source constant exists in either kernel. Port2: read desc at runtime,
  keep fail-closed RO gate when exponent != 12 (existing TODO U4).

Port2 action: compute window from the actual flashed image GPT (in device
logical blocks), pass via existing INF/registry window params, set
ReadOnlyMode=0 only with a valid aligned window. Pad7 constants
(32455424..61949946, BR patch hw>=4 only) must not be reused pre-V4.

## W7 — PHY / clock / GDSC bring-up

Definition (`UKE-UFS-AUDIT.md:176`, quoted): "Decide PHY/clock bring-up:
prove stock UFSDxe leaves QMPv3 PHY+clocks live across uke Stop→HCE cycle,
else implement SM7150 sequence | Windows mechanism **NO-SOURCE** (perfect2
has no GCC/PHY resource; only _DEP PEP0); tune tables sourced mainline
phy-qcom-qmp-ufs.c:431,450,1440,2206 + DT clocks sm7150.dtsi:1149-1188".

### FOUND — PHY tune tables (mainline, SM7150-specific + reused)

Mainline re-check (`grep 7150` all UFS host/phy files, S1): host files 0 hits
(no SM7150 branch in `ufs-qcom.c/h` — missed-by-BR sweep result: nothing in
host driver is SM7150-specific); phy file 13 hits, all in
`drivers/phy/qualcomm/phy-qcom-qmp-ufs.c` at lines 431,450,1198,1440-1461,
2183,2206-2207. BR cited 431/450/1440/2206 — **no additional SM7150 entries
missed** (2183 is the sc7180 compat alias reusing the same cfg).

`sm7150_ufsphy_cfg` (S1 `phy-qcom-qmp-ufs.c:1440-1465`): `.lanes = 1`,
`.max_supported_gear = UFS_HS_G3`, serdes = `sdm845_ufsphy_serdes`,
tx = `sdm845_ufsphy_tx`, rx = `sm7150_ufsphy_rx`, pcs = `sm7150_ufsphy_pcs`,
hs_b serdes = `sdm845_ufsphy_hs_b_serdes`, `.regs = ufsphy_v3_regs_layout`,
`.no_pcs_sw_reset = true`. Compatible `qcom,sm7150-qmp-ufs-phy` (:2206) and
`qcom,sc7180-qmp-ufs-phy` → same cfg (:2183).

SM7150-specific RX table (16 entries, S1:432-447) — `NAME, value` verbatim:
QSERDES_V3_RX_SIGDET_LVL, 0x24; QSERDES_V3_RX_SIGDET_CNTRL, 0x0f;
QSERDES_V3_RX_SIGDET_DEGLITCH_CNTRL, 0x1e; QSERDES_V3_RX_RX_INTERFACE_MODE, 0x40;
QSERDES_V3_RX_UCDR_FASTLOCK_FO_GAIN, 0x0b; QSERDES_V3_RX_RX_TERM_BW, 0x5b;
QSERDES_V3_RX_RX_EQU_ADAPTOR_CNTRL2, 0x06; QSERDES_V3_RX_RX_EQU_ADAPTOR_CNTRL3, 0x04;
QSERDES_V3_RX_RX_EQU_ADAPTOR_CNTRL4, 0x1b; QSERDES_V3_RX_UCDR_SVS_SO_GAIN_HALF, 0x04;
QSERDES_V3_RX_UCDR_SVS_SO_GAIN_QUARTER, 0x04; QSERDES_V3_RX_UCDR_SVS_SO_GAIN, 0x04;
QSERDES_V3_RX_UCDR_SO_SATURATION_AND_ENABLE, 0x5b; QSERDES_V3_RX_UCDR_PI_CONTROLS, 0x81;
QSERDES_V3_RX_UCDR_FASTLOCK_COUNT_LOW, 0x80; QSERDES_V3_RX_RX_MODE_00, 0x59.

SM7150-specific PCS table (8 entries, S1:451-458):
QPHY_V3_PCS_UFS_RX_SIGDET_CTRL2, 0x6f; QPHY_V3_PCS_UFS_TX_LARGE_AMP_DRV_LVL, 0x0f;
QPHY_V3_PCS_UFS_TX_SMALL_AMP_DRV_LVL, 0x02; QPHY_V3_PCS_UFS_RX_SYM_RESYNC_CTRL, 0x03;
QPHY_V3_PCS_UFS_TX_MID_TERM_CTRL1, 0x43; QPHY_V3_PCS_UFS_RX_SIGDET_CTRL1, 0x0f;
QPHY_V3_PCS_UFS_RX_MIN_HIBERN8_TIME, 0xff; QPHY_V3_PCS_UFS_MULTI_LANE_CTRL1, 0x02.

Reused sdm845 serdes table (36 entries, S1:353-388), compact verbatim:
QSERDES_V3_COM_SYS_CLK_CTRL, 0x02; QSERDES_V3_COM_BIAS_EN_CLKBUFLR_EN, 0x04;
QSERDES_V3_COM_BG_TIMER, 0x0a; QSERDES_V3_COM_PLL_IVCO, 0x07;
QSERDES_V3_COM_CMN_CONFIG, 0x06; QSERDES_V3_COM_SYSCLK_EN_SEL, 0xd5;
QSERDES_V3_COM_RESETSM_CNTRL, 0x20; QSERDES_V3_COM_CLK_SELECT, 0x30;
QSERDES_V3_COM_HSCLK_SEL, 0x00; QSERDES_V3_COM_LOCK_CMP_EN, 0x01;
QSERDES_V3_COM_VCO_TUNE_CTRL, 0x00; QSERDES_V3_COM_CORE_CLK_EN, 0x00;
QSERDES_V3_COM_VCO_TUNE_MAP, 0x04; QSERDES_V3_COM_SVS_MODE_CLK_SEL, 0x05;
QSERDES_V3_COM_VCO_TUNE_INITVAL1, 0xff; QSERDES_V3_COM_VCO_TUNE_INITVAL2, 0x00;
QSERDES_V3_COM_DEC_START_MODE0, 0x82; QSERDES_V3_COM_CP_CTRL_MODE0, 0x06;
QSERDES_V3_COM_PLL_RCTRL_MODE0, 0x16; QSERDES_V3_COM_PLL_CCTRL_MODE0, 0x36;
QSERDES_V3_COM_INTEGLOOP_GAIN0_MODE0, 0x3f; QSERDES_V3_COM_INTEGLOOP_GAIN1_MODE0, 0x00;
QSERDES_V3_COM_VCO_TUNE1_MODE0, 0xda; QSERDES_V3_COM_VCO_TUNE2_MODE0, 0x01;
QSERDES_V3_COM_LOCK_CMP1_MODE0, 0xff; QSERDES_V3_COM_LOCK_CMP2_MODE0, 0x0c;
QSERDES_V3_COM_DEC_START_MODE1, 0x98; QSERDES_V3_COM_CP_CTRL_MODE1, 0x06;
QSERDES_V3_COM_PLL_RCTRL_MODE1, 0x16; QSERDES_V3_COM_PLL_CCTRL_MODE1, 0x36;
QSERDES_V3_COM_INTEGLOOP_GAIN0_MODE1, 0x3f; QSERDES_V3_COM_INTEGLOOP_GAIN1_MODE1, 0x00;
QSERDES_V3_COM_VCO_TUNE1_MODE1, 0xc1; QSERDES_V3_COM_VCO_TUNE2_MODE1, 0x00;
QSERDES_V3_COM_LOCK_CMP1_MODE1, 0x32; QSERDES_V3_COM_LOCK_CMP2_MODE1, 0x0f.

Reused tx (3, S1:396-398): QSERDES_V3_TX_LANE_MODE_1, 0x06;
QSERDES_V3_TX_RES_CODE_LANE_OFFSET_TX, 0x04; QSERDES_V3_TX_RES_CODE_LANE_OFFSET_RX, 0x07.
HS-B override (1, S1:392): QSERDES_V3_COM_VCO_TUNE_MAP, 0x44 (apply for Rate-B,
the uke default HSSeries=2; downstream `phy_cal_table_rate_B` is exactly this
single write, S2 `phy-qcom-ufs-qmp-v3.h:313-315`; rate_A header at :220).

Regulators (S1:1198-1200 `sm7150_ufsphy_vreg_l`): vdda-phy init_load_uA = 62900,
vdda-pll init_load_uA = 18300. Cross-confirmed by stock A71 overlay r07
(S2 `sm7150-sec-a71-eur-overlay-r07.dts:2772-2774`): compatible
`qcom,ufs-phy-qmp-v3`, `vdda-phy-max-microamp = <0xf5b4>` (=62900),
`vdda-pll-max-microamp = <0x477c>` (=18300); HC supplies (fragment@30):
`vcc-voltage-level = <0x2d0370 0x2d2a80>` (=2950000..2960000 uV),
`vccq2-voltage-level = <0x1b7740 0x1b7740>` (=1800000 uV),
vcc/vccq2 max 0x927c0 (=600000 uA) — on real hardware these rails are owned by
PMIC/UFSDxe handoff, not something port2 should re-drive blindly.

### FOUND — downstream PHY sequence (generic v3, applies to sdmmagpie)

S2/S3 `drivers/scsi/ufs/ufs-qcom.c` `ufs_qcom_power_up_sequence` (S2:268-315,
S3:265-312): (1) assert PHY reset — `ufs_qcom_assert_reset` sets CFG1 bit1
(`MASK_UFS_PHY_SOFT_RESET 0x2`, `OFFSET 1`, S2 `ufs-qcom.h:193-201`, CFG1=0xDC);
(2) `usleep_range(1000, 1100)`; (3) calibrate = write rate_A table, then
2nd-lane table only if lanes==2 (skip on A71 1-lane), then rate_B override
`QSERDES_COM_VCO_TUNE_MAP, 0x44` if Rate-B (S2 `phy-qmp-v3.c:20-41`);
(4) deassert reset (CFG1 bit1 clear); (5) `usleep_range(1000, 1100)`;
(6) start serdes: `UFS_PHY_PHY_START` (PHY_OFF(0x00)=0xC00, S2
`phy-qcom-ufs-qmp-v3.h:56`) clear bit0 then set bit0 (`MASK_SERDES_START 0x1`,
`OFFSET_SERDES_START 0x0`, S2 `phy-qcom-ufs-i.h:54,59`; `.c:122-133`);
(7) poll PCS ready: `UFS_PHY_PCS_READY_STATUS` = PHY_OFF(0x160)=0xD60, mask
0x1, step 10 us, timeout 1000000 us (`.c:134-145`); (8) `QUNIPRO_SEL` per
capability. HCE notify PRE_CHANGE runs power-up then enables lane clocks
`tx_lane0_sync_clk`/`rx_lane0_sync_clk` (S2 `ufs-qcom.c:139-177,402-407`);
link-startup pre-change enables RX LineCfg (`.c:632`), post-change disables
it for UniPro 1.41 (`.c:696`). MPHY FSM check values (both trees):
`MPHY_TX_FSM_STATE 0x41`, `TX_FSM_HIBERN8 0x1` (S1 `ufs-qcom.h:13-14`;
S2 `ufs-qcom.h:23-25` adds `MPHY_RX_FSM_STATE 0xC1`, debug-only use there).
No SM7150-specific MPHY register writes exist beyond the tables above
(S2/S3 `7150` in phy+host = 0 hits) — "oCS values" in downstream are debug
register offsets only (`UFS_UFS_DBG_RD_REG_OCSC = 0x800`, S2 `ufs-qcom.h:88`),
not init values.

PHY aperture layout (S2 `phy-qcom-ufs-qmp-v3.h:17-32`): COM_BASE 0x000,
TX_BASE(n)=0x400+0x400*n, RX_BASE(n)=0x600+0x400*n, PHY_BASE 0xC00.
Within uke's perfect3 mapping (0x01D84000 + 0x14000, S6
`a71-perfect3.dsl:407-429`; uke maps `r.RangeLength` as MmioLength, S5
`uke_ufs_storport.c:26-37`): PHY at file offset +0x3000 (0x1D87000),
ICE at +0xC000 (0x1D90000) — **reachable in the existing mapping, no _CRS
change needed for PHY/ICE MMIO**. GCC at 0x00100000 is **not** covered.

### FOUND — clocks / frequencies / GDSC / HC reset

Downstream sdmmagpie HC (S2 `sdmmagpie.dtsi:2349-2386`; S3 chunk identical;
S4 stock DTS `ufshc@1d84000` same values in hex): compat `qcom,ufshc`,
reg `0x1d84000 0x3000` + ICE `0x1d90000 0x8000`, IRQ 265, lanes=1,
`dev-ref-clk-freq = <0>` (19.2 MHz comment), `resets = GCC_UFS_PHY_BCR`,
clock-names (8): core_clk, bus_aggr_clk, iface_clk, core_clk_unipro,
core_clk_ice, ref_clk, tx_lane0_sync_clk, rx_lane0_sync_clk;
freq-table-hz pairs: core 50000000/200000000, bus_aggr 0/0, iface 0/0,
unipro 37500000/150000000, **ice 75000000/300000000**, ref 0/0, tx/rx sync 0/0.
Mainline DT (S1 `sm7150.dtsi:1131-1173`) has only 7 clocks — **core_clk_ice
missing there** (BR cited this 7-clock list); port2 must use the 8-clock
downstream list for ICE. Mainline interconnects (S1:1141-1145):
`MASTER_UFS_MEM→SLAVE_EBI_CH0` ("ufs-ddr"), `MASTER_AMPSS_M0→SLAVE_UFS_MEM_CFG`
("cpu-ufs") — no downstream equivalent (msm-bus votes instead); Windows
equivalent mechanism absent (see below).

GCC constants (S1 `include/dt-bindings/clock/qcom,sm7150-gcc.h:125-140,165,176`):
GCC_UFS_MEM_CLKREF_CLK=113, GCC_UFS_PHY_AHB_CLK=114, GCC_UFS_PHY_AXI_CLK=115,
GCC_UFS_PHY_ICE_CORE_CLK=118, GCC_UFS_PHY_PHY_AUX_CLK=121,
GCC_UFS_PHY_RX_SYMBOL_0_CLK=124, GCC_UFS_PHY_TX_SYMBOL_0_CLK=125,
GCC_UFS_PHY_UNIPRO_CORE_CLK=126, GCC_UFS_PHY_BCR=3, UFS_PHY_GDSC=1.
(**Warning:** S2 sdmmagpie IDs differ — AXI=126, ICE=129, UNIPRO=137 —
numeric DT IDs are per-tree; port2 must use names/frequencies, never IDs.)
GCC register offsets (S1 `drivers/clk/qcom/gcc-sm7150.c`): base 0x00100000
(`sm7150.dtsi:862-864`, size 0x1f0000); `GCC_UFS_PHY_BCR` reg 0x77000 (:2914,
abs 0x0177000); `ufs_phy_gdsc` gdscr 0x77004 (:2672-2678, abs 0x0177004);
AXI src cmd_rcgr 0x77020, ICE src 0x77048, UNIPRO src 0x77060 (freq tables
:790-864 confirm 200 MHz / 300 MHz / 150 MHz maxima above).
PHY clocks (S2 `sdmmagpie.dtsi:2332-2347`): names ref_clk_src/ref_clk/
ref_aux_clk = RPMH_CXO (19.2 MHz), GCC_UFS_MEM_CLKREF_CLK, GCC_UFS_PHY_PHY_AUX_CLK;
mainline names ref/ref_aux/qref are the same three sources permuted
(S1 `sm7150.dtsi:1177-1188`). HC vendor regs found (already-ported context,
not TODO): `REG_UFS_RETRY_TIMER_REG 0xD0`, CFG1 0xDC, HW_VERSION 0xE4
(S2 `ufs-qcom.h:56-64`); DME attr `DME_VS_CORE_CLK_CTRL 0xD002` (S2 :174,
S1 `ufs-qcom.h:165`). No other 0xD0xx vendor *register* exists in either
tree (0xD00 in S1 is the MCQ debug block, hw-independent).

### ABSENT sub-record (Windows mechanism)

- ABSENT-RECORD W7-WINDOWS-MECH hits=0 — perfect3 UFS0 block
  (`a71-perfect3.dsl:407-430`) queries `gcc|1d87000|1d90000|gpio|gdsc|phy`
  = 0 hits each; _DEP is PEP0 only and PEP0 is a stub (no clock program,
  :23-52). No source proves UFSDxe leaves PHY+GCC live across uke's
  Stop→HCE cycle, and no Windows-side GCC/GDSC programming mechanism is
  sourced. Port2 options (decision needed there, values above are ready):
  (a) rely on UFSDxe handoff + only re-run PHY calibrate/start_serdes via
  existing +0x3000 mapping (no GCC pokes); or (b) add GCC aperture to _CRS
  and toggle BCR/GDSC at 0x0177000/0x0177004. Option (a) is the smaller
  diff and matches uke's current assumption (BR TODO comment).

## W8 — device reset GPIO119

Definition (`UKE-UFS-AUDIT.md:177`, quoted): "Device reset: keep QUERY
DEVICE_INIT path; GPIO119 pulse only if device test shows need | Windows
GPIO mechanism **NO-SOURCE** (no GPIO in perfect2 UFS0 _CRS)".

### FOUND — pin, polarity, pulse timing (all trees agree)

- Pin: TLMM 119, ACTIVE_LOW — S1 `sm7150-samsung-a71.dts:1413`
  `reset-gpios = <&tlmm 119 GPIO_ACTIVE_LOW>` on `&ufs_mem_hc` (supplies
  pm6150_l19/l12 at :1409-1414).
- Stock/downstream pinctrl (S2 `sdmmagpie-pinctrl.dtsi:24-71`; S4 stock DTS
  `ufs_dev_reset_assert/deassert` same): pins="ufs_reset", bias-pull-down,
  drive-strength <8> (HDRV field 3 = 3.1 mA per header comment :27-48),
  assert = output-low, deassert = output-high.
- Pulse timing: assert, `usleep_range(10, 15)`, deassert,
  `usleep_range(10, 15)` — S2 `ufshcd.c:1074-1101` (`ufshcd_reset_device`,
  comment: device must detect >=1us RST_n pulse, keep low >=10us) and
  S1 `ufs-qcom.c:1940-1959` (identical values; comment at :1948-1951).
  Suspend path additionally asserts reset for `usleep_range(10000, 11000)`
  (10 ms) — S1 `ufs-qcom.c:744-757`. Both drivers treat the GPIO as
  optional (`-EOPNOTSUPP`/no-op when absent: S1 :1944-1946, S2
  `ufshcd_device_reset_ctrl` returns 0 without pinctrl, `ufshcd.c:1040-1045`).

### ABSENT sub-record (Windows mechanism)

- ABSENT-RECORD W8-WINDOWS-GPIO hits=0 — perfect3 UFS0 block GPIO query = 0
  (see W7 record); UFS0 _DEP is PEP0 only (:409). Pattern exists elsewhere
  in the same DSL (SDC2 _DEP includes `\_SB.GIO0`, :434, with a GpioInt
  *input* pin 88 at :447-450; GIO0 device TLMM @0x03400000 at :256-277) —
  but no GpioIo *output* reset resource for UFS0 is sourced. Port2: add
  GpioIo(GPIO119, ActiveLow/output) + _DEP GIO0 to UFS0 in DSDT lane, or
  keep QUERY DEVICE_INIT-only (current uke path) and treat GPIO as the
  fallback if device test shows need — exactly the audit's condition.

## W10 — ICE (inline crypto engine)

Definition (`UKE-UFS-AUDIT.md:179`, quoted): "ICE: determine whether A71
stock UFSDxe enables ICE for boot LUN; if yes port must configure ICE
before LUN access | exact reg seq **NO-SOURCE in this lane** (mainline call
site ufs-qcom.c:611-612 + DT node sm7150.dtsi:1198-1206 are the pointers)".

### FOUND — ICE v3 register sequence (mainline + downstream agree)

Identity: ICE @0x1D90000 size 0x8000 (uke offset +0xC000, see W7), compat
`qcom,ice` downstream (S2 `sdmmagpie.dtsi:2309-2330`, op-freq 300000000,
`qcom,enable-ice-clk`) / `qcom,sm7150-inline-crypto-engine` mainline
(S1 `sm7150.dtsi:1198-1206`, clocks GCC_UFS_PHY_ICE_CORE_CLK +
GCC_UFS_PHY_AHB_CLK, GDSC UFS_PHY_GDSC). HC clock core_clk_ice 75→300 MHz
(W7). Downstream force-mem note: ICE config/keys retained when core_clk_ice
off, other RAMs NORETAIN (S2 `ufs-qcom.c:376-391`) — relevant if port2
touches clock gating; uke does not gate clocks, note only.

Enable sequence for ICE v3 (the SM7150 case; v1/v2 CONTROL/RESET writes in
S2 `ice.c:407-434` are **not** executed for v3 — early return at
`ice.c:398-400` "Starting ICE v3 enabling is done at storage controller"):

1. Read `QCOM_ICE_REGS_VERSION` 0x0008 (S1 `drivers/soc/qcom/ice.c:33`;
   S2 `iceregs.h:36`), major = bits 31:24 must be 3 (S1 ice.c:109-133
   supports major 3/4; fuse check `QCOM_ICE_REG_FUSE_SETTING` 0x0010,
   bits 0/1/2 must be 0, else ICE unusable — S1:126-144).
2. Wait BIST done: `QCOM_ICE_REGS_BIST_STATUS` 0x0070, mask 0xF0000000
   (bits 31:28), poll step 50 us — mainline `readl_poll_timeout(...,50,5000)`
   (S1 ice.c:207-210, define :40); downstream count
   `QCOM_ICE_MAX_BIST_CHECK_COUNT 100` × udelay(50) (S2 `ice.c:56,368-380`).
3. Low-power: `QCOM_ICE_REGS_ADVANCED_CONTROL` 0x1000 |= 0x7000 (both trees:
   S1 ice.c:170-174 `regval |= 0x7000`; S2 ice.c:287-303 same).
4. Optimization: read 0x1000, `regval |= 0xd807100`, udelay(5), write,
   udelay(5) (S1 ice.c:182-188; S2 ice.c:330-348, value 0xD807100 for
   major>=2 at :338).
5. (Mainline only, HWKM: skipped unless wrapped keys opted in — S1
   ice.c:270-277 `qcom_ice_enable` = low-power + optimization + hwkm_init
   (no-op without HWKM) + BIST wait. No CONTROL-register write for v3 in
   either tree.)

Call context: mainline calls `ufs_qcom_ice_enable` + allocator at HCE
POST_CHANGE (`ufs-qcom.c:611-612`, exact BR-cited site) → `qcom_ice_enable`
only if `UFSHCD_CAP_CRYPTO` (S1 :159-163). Crypto capability gate: read
`REG_UFS_CCAP` 0x100 / `REG_UFS_CRYPTOCAP` 0x104 arrays (S1
`include/ufs/ufshci.h:59-60`; S2 `ufshci.h:80`, same reg-offsets), mode
supported = AES-256-XTS only (`UFS_CRYPTO_ALG_AES_XTS` + key_size 256,
S1 `ufs-qcom.c:187-218`; downstream identical filter S2
`ufshcd-crypto-qti.c:296-306`, KSM ops at :108-140, init reads ICE resource
by name `ufs_ice` at :315-340). **Allocator trap:** regs
`REG_UFS_MEM_ICE_CONFIG 0x260C` = `ICE_ALLOCATOR_TYPE 2` and
`REG_UFS_MEM_ICE_NUM_CORE 0x2664` = bytes {28, 28, 15, 13} (NUM_RX_R1W0/
NUM_TX_R0W1/NUM_RX_R1W1/NUM_TX_R1W1, S1 `ufs-qcom.h:86-87,200-227`) are
written **only when host caps include ICE_CONFIG, which is set only for
`hw_ver.major >= 0x5`** (S1 `ufs-qcom.c:1157`,
`ufs-qcom.h:154-155`). SM7150 pre-v5 ⇒ do not port the allocator writes;
port2 must gate them identically if ever added (the 0x2600 block is inside
the 0x3000 HC window, but writing it on pre-v5 silicon is unproven).

Per-request note: downstream init puts ICE in Global Bypass and enables
per-request (S2 `ice.c:1004-1007` comment); `crypto_enable` per UTRD is
only set when a keyslot is programmed (S2 `ufshcd-crypto-qti.c:341-363`).
A bypass-only Windows driver that never programs keyslots therefore does
not need keyslot CRYPTOCFG writes (mainline base 0x4040/stride 0x80,
S1 ice.c:45-48) — but see absent record next.

### ABSENT sub-record (UFSDxe state)

- ABSENT-RECORD W10-UFSDXE-ICE hits=0 — no UFSDxe source/binary in S1/S2/S3
  trees (kernel trees only; grep `UFSDxe` in S1/S2 UFS paths = 0 — hunt log
  project refs are audit comments only). Nothing proves whether stock
  UFSDxe programmed a key on the boot LUN or left ICE in bypass. Risk
  stands as BR stated: if UFSDxe enabled ICE-with-key on boot LUN, uke
  bypass-only access corrupts/fails crypto; if bypass (expected for a raw
  Windows boot partition, unproven), no ICE code needed beyond step 1-4
  being unnecessary. Port2 must decide by device test or by reading CCAP
  at runtime and refusing to write (RO) when crypto is advertised+enabled
  by firmware — do not guess.

## W12 — rebuild ARM64 .sys/.cat

Definition (`UKE-UFS-AUDIT.md:181`, quoted): "Rebuild ARM64 .sys + .cat on
Windows (MSVC 14.51/WDK 10.0.26100), update host-test fixtures if window
constants move | build recipe exact | build.py:15-24, 77-154".

### FOUND — exact recipe (S5 @7051f4a, re-verified this lane)

`drivers/uke-ufs/build.py`: env gates `UKE_MSVC_DIR` must point to MSVC
toolset dir (:15-17), `UKE_WDK_ROOT` (:20-24), `VERSION = '10.0.26100.0'`
(:25); step 1 x64 host test `cl.exe` Hostx64/x64 (:77) over
`tests/uke_ufs_host_test.c` + `src/uke_ufs_codec.c` (:86-95); step 2 ARM64
`cl.exe` Hostx64/arm64 `/kernel /D_ARM64_` from the 3 .c files →
`out/arm64/uke_ufs_unsigned.sys` (:112-133); step 2b asserts imports ==
`['storport.sys']` via dumpbin (:136-145); step 3 InfVerif + Inf2Cat
`/os:10_VB_ARM64` → `uke_ufs.cat` (:148-160); manifest records
`signing: unsigned`, `physical_verified: False` (:162-175). BR build
instructions (`UKE-PORT-AUDIT.md:76-84`) match this exactly; no new
constants found in S1-S4 (kernel trees contain no Windows build recipe —
expected). Status: **NOT-RUN** — no MSVC/WDK on this Linux host (same as
BR); run on a Windows host per recipe, then sign (unsigned output must not
be claimed boot-ready; BR :81-84). Not boot-*code* critical, but
ship-gating: no .sys/.cat = no boot driver at all.

## W14 — INF cosmetics

Definition (`UKE-UFS-AUDIT.md:183`, quoted): "INF SM7675 cosmetic strings →
A71 (optional, no functional effect) | uke_ufs.inf:78-80". BR skipped it
deliberately (INF unchanged for dual-binding, `UKE-PORT-AUDIT.md:51`).

### FOUND — exact strings (S5 `uke_ufs.inf` @7051f4a)

Header comment :4 `; Clean-room SM7675 UFS StorPort Miniport INF for Xiaomi
Pad 7 (xiaomi-uke)`; [Strings] :78-80 `DiskName = "UKE SM7675 UFS Driver
Disk"`, `UkeUfs.DeviceDesc = "UKE SM7675 Universal Flash Storage Host
Controller"`, `UkeUfs.ServiceDesc = "UKE SM7675 UFS StorPort Miniport"`.
Functional INF values (unchanged by cosmetics, for port2 reference):
`ACPI\UKE0001` + plain `ACPI\QCOM24A5` (:32-33), NumLanes=2/ReadOnlyMode=1
defaults (:47-49 HW, :68-72 service) — runtime-forced pre-V4 by BR patch,
so editing them remains a dual-binding decision, not a cosmetic one.
Rank: non-critical; do in port2 only together with the W12 rebuild (INF
hash goes into catalog/manifest). No ABSENT sub-record for W14.

## Boot-criticality ranking (final)

| Rank | Item | Class | Why |
|---|---|---|---|
| 1 | W7 PHY/clock/GDSC | **gating** | No PHY train / no lane clocks ⇒ LinkStartup fails ⇒ no boot device. Values+sequence FOUND; UFSDxe-handoff assumption ABSENT-proven only as unproven (device test or option-(a) PHY re-calibrate decides). |
| 2 | W10 ICE | **conditional data-gating** | Harmless if ICE in bypass (expected, unproven); corrupts/fails boot-LUN I/O if UFSDxe left a key programmed. Reg seq FOUND; UFSDxe state ABSENT record. Read-CCAP-and-fail-closed is the safe port2 posture. |
| 3 | W8 reset GPIO | **conditional gating** | QUERY DEVICE_INIT may suffice (both Linux drivers treat GPIO optional); if device needs RST_n pulse after HCE cycle, link fails. Pin+timing FOUND; Windows GpioIo mechanism ABSENT (pattern in same DSL). |
| 4 | W2 writable window | **write-gating** | RO boot reads can work; install/GPT/hiber writes fail until window set. Formula FOUND (parameterized), kernel constants ABSENT records; 4096-alignment mismatch must be fixed in image build. |
| 5 | W12 rebuild | **ship-gating** | Recipe FOUND, NOT-RUN on Linux. No signed .sys/.cat ⇒ nothing to boot. |
| 6 | W14 INF cosmetics | cosmetic | Strings FOUND; zero functional effect. |

Port2-ready summary: W7 tables+sequence+clocks, W8 pin+timing, W10 v3
sequence (minus allocator), W12 recipe, W14 strings are copy-ready above.
Remaining unknowns are all *firmware-state* ABSENTs (UFSDxe handoff for
W7/W10, device unit-desc for W2) — those need device/runtime evidence, not
more kernel hunting.

## Harness

`python3 scripts/test-uke-todo.py` (stdlib): re-parses local mainline files
(S1 present on host) for mainline-sourced constants (PHY tables incl.
QSERDES_V3_RX_SIGDET_LVL, 0x24 spot + full rx/pcs, cfg lanes/gear, vreg
currents, DT freqs, GCC IDs/offsets, ICE/GDSC regs, reset pin+timing) vs
embedded table **and** vs this audit's text; downstream-sourced items
asserted live from S2 tree when present, else **fixture mode** (audit-cited
constants vs embedded fixture, stated in output — S2 is a host tree outside
the project and may not exist on every host; S3/S5 sparse clones are
deleted at lane end, so their values are fixture-asserted from the hunt
log); ABSENT records asserted present with `hits=0`; project GPT constants
recomputed from `scripts/make-gpt.py`+`config/a71.env`. `--seed` flips
QSERDES_V3_RX_SIGDET_LVL 0x24→0x25 in a tmp copy of the audit → must FAIL.

- Live: `logs/phase-uketodo-harness.log`
- Seed: `logs/phase-uketodo-seed.log`

Recreate scratch (deleted at lane end):

```sh
mkdir -p tmp/phase-uketodo
git clone --depth 1 --filter=blob:none --sparse https://github.com/pascua28/android_kernel_samsung_sm7150 tmp/phase-uketodo/stock-sm7150
git -C tmp/phase-uketodo/stock-sm7150 sparse-checkout set drivers/scsi/ufs drivers/phy/qualcomm drivers/crypto/msm arch/arm64/boot/dts/qcom arch/arm64/boot/dts/samsung include
git clone --depth 1 --filter=blob:none --sparse https://github.com/MuxYang/uke-woa-repository tmp/phase-uketodo/uke
git -C tmp/phase-uketodo/uke sparse-checkout set drivers/uke-ufs
git -C tmp/phase-uketodo/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
```
