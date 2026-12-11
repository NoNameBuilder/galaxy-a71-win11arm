# Galaxy A71 (SM-A715F) hardware inventory

Evidence levels: **declared** (named in DT/firmware/docs),
**enumerated** (bus address/IRQ/regulator/clock named exactly),
**driver-bound** (a driver targets it), **exercised** (seen working
on hardware in cited project). Conflicts preserved, not resolved.

Sources (commits in RESEARCH.md): hakios `a71/docs/hardware-baseline.md`
(measured on stock firmware), LineageOS kernel overlay
`sm7150-sec-a71-eur-overlay-r07.dts`, mainline `sm7150-samsung-a715f.dts`,
LineageOS device trees `proprietary-files.txt`.

## SoC / CPU / memory

| Component | Detail | Level |
|---|---|---|
| SoC | SM7150-AA Snapdragon 730, Kryo 470 2×A76 2.2 GHz + 6×A55 1.8 GHz, Adreno 618/GMU | declared |
| RAM | 6 GiB described for SKUs (8 GiB SKU pending measurement — conflict preserved) | declared |
| Storage | 128 GB UFS 2.1 HS-G3 ×1 lane | declared |
| DRAM map | `0x80000000`; FD at `0x9FC00000` + `0x300000`; display reserve `0x9C000000` + `0x1800000`; kernel reserve `0x80000000` + `0x22B00000` | enumerated (stock XBL) |

## Display

- Panel `S6E3FA9_AMB667UM06_FHD`, 1080×2400 AMOLED, cmd-mode, 4 DSI
  lanes, `lcd_id 0xC14400`; reset TLMM GPIO11, TE GPIO10. **enumerated**,
  hakios DisplayDxe GOP exercised (with pinned `{4096,1080}` QueryMode
  quirk in `a71.dsc`).
- Overlay also lists many alternate panel nodes (sw43404, sharp, truly,
  visionox, nt35695b...) — board-population variants, not A71 EUR r07.
  **declared**, do not conflate.
- GPU Adreno 618: firmware `a618_gmu.bin`/`a630_gmu.bin` in proprietary
  list; Windows GPU driver in Moorea BSP targets `ACPI\QCOM143A` but
  sister Mu-Silicium status marks GPU ❌ in Windows. **driver-bound on
  QRD/IDP only; not exercised on A71.**

## Touch — CONFLICT preserved

- hakios baseline (measured): Samsung SEC Y771 `sec,sec_ts`, I2C `0x48`
  on `qupv3_se7_i2c` (GENI `0xA84000`), SDA/SCL TLMM 6/7, IRQ GPIO9,
  AVDD GPIO56 3.3 V, DVDD PM6150 GPIO4, 4096×4096, fw
  `tsp_sec/y771_a71_1l.bin`. **exercised** by hakios kernel.
- Overlay fragment@35 sets `qcom,i2c-touch-active = "st,fts"` with
  `st_fts@49` (ST FTS, IRQ GPIO9, reset GPIO8) plus a Synaptics
  `synaptics_dsx@20` node; fragment@88 carries the `sec,sec_ts@48` node
  itself. Multiple touch-controller populations exist across A71
  revisions; which one a given unit has is decided by board ID at
  runtime. **enumerated**, selection logic = bootloader/board-ID, not
  derived here. Windows needs a driver for the populated part only.

## Storage / SD / USB

| Component | Detail | Level |
|---|---|---|
| UFS HC | `0x1D84000`, PHY `0x1D87000`, SPI 265; debug UART `ttyHS8 0xA88000` SPI 355 | enumerated |
| UFS critical note | phoenix UFSDxe resets phone `TZBSP_ERR_FATAL_SMMU_FAULT`; must use A71 stock UFSDxe from XBL DXE volume (GUID `0D35CD8E-97EA-4F9A-96AF-0F0D89F76567`). `EnableUfsIOC=0`, `UfsSmmuConfigForOtherBootDev=0` | exercised (hakios) |
| USB3 DWC3 | `0x0A600000`, USB-C with PD (`qcom,dp-usbpd-detection`) | enumerated; Renegade: SM7150 USB=W, PD=P |
| microSD | `sdhci` controller present (mainline a715f enables it) | driver-bound (mainline/Lineage) |

## PMIC / power

- PM6150 + PM6150L (`qcom,pm6150-rpmh-regulators`, `pm6150l-…`).
  **enumerated** in mainline a715f dts.
- Fuel gauge/charger: `s2mu106` MFD @ `0x3D` (`samsung,s2mu106mfd`,
  IRQ GPIO 0x44), `samsung,s2mu106-charger`, `s2mu106-usbpd` @ `0x3C`,
  plus direct charger `nxp,pca9468 @0x57`, plus `qcom,smb1390` charger
  psy/slave. `s2mu107-fuelgauge@3B` nodes also present in overlay —
  alternate population, **declared**; do not merge the two.
- Battery 4500 mAh. **declared**.

## Wireless / modem

- WiFi: QCA CLD3 (`vendor/firmware/wlan/qca_cld/{bdwlan.bin,regdb.bin}`),
  Moorea BSP INF `QCOM&DEV_142B` with `SUBSYS_IDP07150/QRD07150` variants.
  **driver-bound (QRD/IDP INFs); A71 SUBSYS not present — INF edit needed.**
- Bluetooth: `apbtfw11.tlv`, BSP INF `ACPI\VEN_QCOM&DEV_1471` (same
  SUBSYS situation), UART `QCOM1418` class. **declared/driver-bound.**
- Modem/GNSS: Qualcomm MSA/IPA regions in hakios PILDxe cfg (modem
  `0x8D000000` + `0x8C00000`, ADSP `0x97F00000` + `0x2800000`, CDSP
  `0x96100000` + `0x1E00000`); `[AUTO]`/`[RETAIL]` empty in hakios (ADSP
  started by XNU driver). GPS INF `ACPI\QCOM1472` in Moorea BSP.
  **enumerated firmware regions; Windows cellular = unproven (Renegade N).**

## Audio

- `qcom,wcd937x-codec` (+ tx/rx slaves), `wsa881x` ×4 smart amps,
  `ti,tas2562 @0x4c`, rx/tx/wsa/va macros, slim/PGD, `q6audio-adaptation`.
  **enumerated**. Windows: Moorea BSP Audio INFs exist (`QCOM1425`,
  `QCOM1437`…); sisters mark speakers/mic ❌. **driver-bound on IDP only.**

## Cameras

- 6× `qcom,cam-sensor`, 5× `qcom,eeprom`, actuator, flash/torch
  (`flash_led` node). Specific sensor chips **not extracted** from DT
  (chips named via board files/vendor blobs, not in overlay text searched).
  **declared only.** Windows camera on SM7150 sisters: ❌ everywhere.

## Fingerprint / NFC / sensors / misc

- Fingerprint: optical in-display (`samsung,support-optical-fingerprint`);
  `etspi,et7xx` SPI @ `0xA80000`, chipid `ET713`, modelinfo `A715`,
  regulator `pm6150l_l7`. **enumerated.** No Windows driver known.
- NFC: `qcom,nq-nci`/`nq@28` plus `pn547@2B` (IRQ GPIO 0x25, VEN 0xC,
  FIRM 0x24, CLKREQ 0x1F) and `p61` ESE (`p61-spi_node`, se1 SPI).
  **declared/enumerated** — two NFC controller generations present
  across revisions; preserved as conflict.
- Proximity/light: `a96t3x6@21` + `a96t3x6_sub@20` (ABOV, fw
  `abov/a96t356_a71.bin`), hall + certify_hall GPIO switches,
  `ssc_core` sensor hub w/ MST GPIO. **enumerated in DT; no Windows
  sensor drivers on any sister.**
- Keys: gpio_keys vol_up/down (TLMM GPIO2 etc.). **enumerated**;
  exercised in sisters' UEFI.

## Firmware / boot-relevant

- GIC-500 `0x17A00000`/`0x17A60000` PPI9; SMMU `0x15000000`; MDSS
  `0x0AE00000`; timer 19.2 MHz. **enumerated.**
- Live FDT vs stock DTB disagree on `removed_region`/`qseecom`/`cdsp`
  regions in hakios analysis — stock kept. **conflict preserved.**

## Mainline Linux status (cheapest truth source)

`sm7150-mainline` branch `next` (`adb017e…`) has
`sm7150-samsung-a715f.dts` (467 lines): model "Samsung A71",
`compatible = "samsung,a715f", "qcom,sm7150"`, UFS/SD/USB/regulators
enabled, simple-framebuffer, ramoops. No a715f in the default `v7.2`
branch checked out here. Linux-enumerated ≠ Windows-supported; it is
the wiring map for writing the ACPI DSDT.
