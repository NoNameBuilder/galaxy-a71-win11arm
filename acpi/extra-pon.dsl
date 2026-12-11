// Phase-pon fragment: PON power / volume-down buttons via PM01.
// RESULT: NEGATIVE — zero-scope fragment. This file intentionally
// contains NO Scope, Device, Method or Name blocks (same precedent
// as acpi/extra-power.dsl and acpi/extra-tmp.dsl). Nothing here is
// merged as code; the comments are the deliverable sizing evidence.
// See acpi/PON-AUDIT.md; proof: scripts/test-pon-acpi.py.
//
// Why no PM01 augmentation is emitted:
//
//   1. The only Windows driver that binds PM01 is a GPIO driver, and
//      perfect already carries its full ACPI surface for it. PM01 in
//      acpi/a71-perfect.dsl:144-171 is _HID "QCOM1430" (:146) with
//      _CRS IRQ 0x201 (:151-161) and _DSM (:162-170) for UUID
//      4f248f40-d5e2-499f-834c-27758ea1cd3f, Arg2 Zero -> Buffer
//      { 0x03 }, Arg2 One -> Package { Zero, One }. Exhaustive
//      UTF-16-aware decode of all 109 Moorea BSP INFs
//      (windows_silicon_qcom_moorea @3a2f39b) finds exactly one INF
//      binding that HID: Drivers/SOC/PMIC/GPIO/qcpmicgpio7150.inf
//      ("PMIO_Inst, ACPI\QCOM1430", Pmic GPIO Class Extension
//      Driver). No INF binds a PON device: resin 0 hits, kpdpwr 0,
//      ACPI0011 0, "power button" 0, word-boundary PON 0 across all
//      109 INFs (the only "button" hits are the audio Multi Button
//      Headset Controller in qcauddev7150.inf). The adjacent PEP0
//      HID QCOM1419 (perfect:25) binds qcpep.wp7150.inf /
//      qcpep.wd7150.inf (+ qcpepextension7150.inf); those INFs name
//      TSENS/ADC/BCL rails, no button/PON HID.
//
//   2. Sister PM01 _DSM exposes nothing else to copy. surya
//      (Silicium-ACPI @d95abf4 DSDT:342-389) and a52q (:416-463)
//      carry the identical GPIO-controller _DSM: same UUID, Arg2
//      Zero/One only, no Arg2 2+, no second UUID. Neither sister
//      DSDT contains PON, resin or kpdpwr (0 hits each). Perfect's
//      _DSM is already semantically identical, so there is no
//      missing sister subfunction to add.
//
//   3. DT proves Power/Vol- are not PM01 GPIOs at all. PM6150 PON
//      (pm6150.dtsi:43-63): pwrkey SPMI irq <0 0x8 0 IRQ_TYPE_EDGE_BOTH>
//      and resin <0 0x8 1 IRQ_TYPE_EDGE_BOTH>, neither node has a
//      gpios property; the qcom,pm8941-pwrkey.yaml binding has no
//      gpios property at all (unevaluatedProperties: false) and
//      drivers/input/misc/pm8941-pwrkey.c drives PON_KPDPWR_N_SET /
//      PON_RESIN_N_SET registers, never the GPIO API. A GpioInt on
//      PM01 for power/vol- would invent a PMIC GPIO pin that does
//      not exist in any A71 DT source.
//
// Missing piece (exact): a Windows PON client INF+driver binding a
// PON HID under the PMIC (QCOM142E, qcpmic7150.inf) that consumes
// SPMI PON interrupts 0x8:0 (kpdpwr/power) and 0x8:1 (resin/vol-),
// or an ACPI0011 buttons driver INF. Neither ships in the Moorea
// BSP @3a2f39b. Revisit only when such an INF/driver source names
// the HID and its _DSM/_CRS contract; then augment under
// Scope (\_SB.PM01) (or the PON device it names) with those exact
// values. Volume-up is separate: PM6150L GPIO2 via PM01, handled by
// patches/a71-dsl-btns-complete.patch (bias PullUp), not here.
