// Phase-sdslot fragment: \_SB.SDC1 (supposed microSD slot) — NEGATIVE.
// ZERO-SCOPE: this file intentionally defines no Device, Scope, Name,
// or Method. Evidence: acpi/SDSLOT-AUDIT.md; proof:
// scripts/test-sdslot-acpi.py. Insert inside \_SB of a merged copy
// (comment-only, compiles anywhere); merged7 must NOT add an SDC1
// device from this fragment.
//
// Per-item reasons (task asked for SDC1 @0x8804000 slot fragment if
// DT+sister+INF aligned; they do not align — the slot is SDC2):
//
//   1. Merged state: acpi/merged5 + acpi/merged6 contain NO
//      Device (SDC1) (grep count 0 in both). Device (SDC2) is
//      present and complete: _HID QCOM2466, _UID One,
//      _CRS Memory32Fixed 0x08804000/0x1000, Interrupts 236+254,
//      GpioInt card-detect TLMM88, _CID PNP0D40 (extra-storage),
//      _PRS/_SRS (extra-usb-sdc-fix). Nothing to add for the slot.
//
//   2. DT map (brief hypothesis inverted, corrected by all three
//      DT sources): the microSD slot controller is SDCC2 =
//      sdhc2/sdhc_2 at 0x8804000 (mainline sm7150.dtsi:2007
//      reg 0x08804000/0x1000, SPI 204/222 hc/pwr; board
//      sm7150-samsung-a71.dts &sdhc2 status okay, cd-gpios TLMM88
//      ACTIVE_HIGH, vmmc pm6150l_l9, vqmmc pm6150l_l6). Stock base
//      DTB sdhci@8804000 bus-width 4, SDR modes; stock r07 overlay
//      fragment@33 cd TLMM69 then fragment@104 cd TLMM88 (final),
//      status ok. SDCC1 = sdhc_1 at 0x7C4000 is the eMMC host:
//      mainline sm7150.dtsi:480 stub-only (reg 0x7c4000/0x400, no
//      compatible/interrupts/status); stock base node is a full
//      eMMC node (hc/cmdq/ice windows, bus-width 8, HS400,
//      qcom,nonremovable, status disabled) and stock r07
//      fragment@32 (status ok) is overridden by the later
//      fragment@103 (status disabled). A71 ships no eMMC (UFS0 is
//      the boot device, INVENTORY.md). No DT node exists at
//      0x8800000 in any source (0 hits).
//
//   3. Sister shape (Silicium-ACPI @d95abf4, surya:150-204 /
//      a52q:186-240): SDC1 = QCOM24BF, _UID Zero, _CRS
//      0x007C4000/0x1000 + Interrupt 0x2A1 (673 = SPI641+32, matches
//      stock sdhc_1 hc_irq 0x281), child Device (EMMC) _ADR 8,
//      _STA gated on \_SB.STOR == 2 (eMMC-SKU topology selector;
//      sister default STOR=0xABCABCAB, A71 merged has no STOR at
//      all), empty _DIS. Copying it would fabricate an eMMC host
//      A71 does not populate, with an unsatisfiable _STA guard.
//
//   4. INF bind (Moorea BSP Project-Aloha/windows_silicon_qcom_
//      moorea @3a2f39b, 109 INFs UTF-16-decoded): 0 hits for
//      QCOM24BF, 24BF, QCOM2466, 2466, PNP0D40, SDHC, sdhci-msm,
//      QCOM24A5. There is NO shared SDHC INF binding SDC1/SDC2 by
//      _UID/_SUB — neither HID has a vendor INF. SDC2's proven
//      path is the Windows inbox SDA driver via _CID PNP0D40
//      (Microsoft Learn + sdhc.inx ACPI\PNP0D40 model), already
//      merged. SDC1 has neither hardware nor INF: no bind exists
//      to align to.
//
//   5. Card-detect: handled on SDC2 (GpioInt Edge/ActiveHigh/
//      Exclusive/PullDefault TLMM88 in merged _CRS, matching DT
//      cd-gpios ACTIVE_HIGH). SDCC1/eMMC is nonremovable — no
//      card-detect GPIO exists to express.
//
// Consequence: no SDC1 device is correct for A71. Removable
// storage in Windows rides SDC2 (already present); its remaining
// risk is driver-level (inbox sdhc.sys tolerance of MSM SDCC),
// not ACPI completeness. See SDSLOT-AUDIT.md.
