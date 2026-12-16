# Wi-Fi on the A71 under Windows: facts and blockers

No Wi-Fi driver exists in this project. This note records what the hardware is
and what would have to appear before Windows can use it.

## Hardware (from the phone's own device tree)

    icnss@18800000   compatible "qcom,icnss"
                     reg 0x18800000 + 0x800000, 0xa0000000 + 0x10000000,
                         0xb0000000 + 0x10000
                     interrupts SPI 0x19e .. 0x1a9 (twelve)
                     supplies: cx-mx 0.64 V, 1.8 V XO, 1.3 V RFA, 3.3 V CH0

    bluetooth@...    compatible "qca,wcn3990"

The WLAN part is a Qualcomm integrated connectivity block (WCN3990 family)
reached over PCIe through the ICNSS/CNSS firmware loader, not a PCIe device
that exists at reset. It has to be powered, its firmware loaded and the PCIe
link trained before any PCIe function appears.

## What now exists in the tree

1. `vendor/drivers` carries the Moorea SM7150 WLAN package `qcwlan7150.inf` /
   `.sys` with `bdwlan.bin`, `WLANMDSP.MBN` and `Data.msc`, plus the
   Bluetooth UART driver with its firmware TLVs/BINs and the combined
   subsystem driver `qcsubsys7150` that registers the QCMS `QCOM142B` WLAN
   child. The old SDM845 `qcwlan850` note is superseded.
2. `acpi/merged10/a71-merged10.dsl` describes AMSS (`QCOM141E`), its QWLN
   resource holder, UAR4 (`QCOM1418`) and BTH0 (`QCOM1471`); the WLAN MSA
   carve is reserved. `acpi/WLANWIN-AUDIT.md` records the bind mapping.
3. `scripts/a71-stage-hwdrivers.py` stages the 12-package WLAN/BT closure
   with byte-equal vendor files and regenerated test-signed catalogs; H42
   checks it and `install.cmd` adds it with `dism /Add-Driver /ForceUnsigned`.
4. Still **NOT-EVIDENCED**: no Windows runtime has created the QCMS child,
   bound `qcwlan7150.sys`, loaded `WLANMDSP.MBN`/`bdwlan.bin`, or brought up
   Wi-Fi or Bluetooth. The driver strings still name 12 legacy `.bin` files
   (`bdwlctl.bin`, `codeswap.bin`, `otp*.bin`, `utf*.bin`, `qca61x4.bin`,
   `fakeBoardData_AR6320.bin`, `qwlan30.bin`, `bdwlan30.bin`) that are absent
   from `vendor/`; whether the WCN3990 path needs them is unresolved. The PIL
   load path and the Android-supplied board data are unproven.

## What bringing it up would take

- ACPI: PCIe root complex node, ICNSS child, the four supply rails, the twelve
  interrupts.
- Firmware: a Windows PCIe host driver for SM7150 plus the load path for the
  WCN3990 firmware; then `qcwlan850.sys` bound to the resulting PCIe function.
- Board data: the A71's own `bdwlan.bin` and friends, extracted from the phone's
  vendor partition.

None of these exist in this tree. Wi-Fi is therefore NOT-EVIDENCED, and it is
not a one-night change: it is a PCIe + firmware-loader bring-up comparable in
size to the UFS work.

## First cheap check when the phone can be read

`adb shell "ls -l /vendor/firmware"` (or the same on the Android side, if it is
ever booted again) would show whether the A71 ships `bdwlan.bin` and which
`qcwlan` firmware files it expects. Until that dump exists, nothing can be
staged.
