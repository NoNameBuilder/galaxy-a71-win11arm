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

## Why Windows has nothing to bind today

1. The DSDT has no PCIe root complex and no ICNSS node at all (0 occurrences of
   `PNP0A08`/`PNP0A03`), so Windows never enumerates the endpoint.
2. Windows has no in-box Qualcomm PCIe host controller driver for this SoC.
3. The WLAN driver package that exists publicly (`woa-drivers`,
   `components/SDM845/Device/Generic/WLAN/qcwlan850.sys`) is the SDM845
   build: 2.4 MB driver plus a `bdwlan.*` board-data set that belongs to those
   phones. The A71's own `bdwlan` lives on its Android `vendor`/`persist`
   partitions, which are not dumped in this project.
4. The supplies above are PM6150/PM8150 rails that our ACPI does not describe,
   and the firmware file layout (`bdwlan.bin`, `bdwlan.b*`, `bdwlan.qor`) is
   device specific.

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
