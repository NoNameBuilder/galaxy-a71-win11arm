// Phase-SECTOUCH fragment: ZERO-SCOPE NEGATIVE for Galaxy A71 (SM7150)
// SEC Y771 touch child. NO Device() is emitted here.
// Evidence: acpi/SECTOUCH-AUDIT.md; harness: scripts/test-sectouch.py.
// Do NOT add a TSC2 device from this file at merged7/merged8; it is a
// comment-only regression guard refuting the "exclusive populations =>
// emit-safe" hypothesis. Driver exists (below); device emit does not.
//
// SEC Y771 candidate (DRIVER-FOUND, device NO-EMIT):
//   * Driver: S6SY761Touch.inf binds ACPI\SCSY0761 (HIDClass, KMDF 1.15,
//     service S6SY761Touch, SPB transport) -- ntdevlabs/exynos9810-woa
//     @6e2cacf15f6 drivers/S6SY761Touch/S6SY761Touch.inf, re-verified
//     in lane clone. README: "Not deployed or hardware-qualified"
//     (retained v24 baseline, unsigned catalog).
//   * DT form (would-be _CRS): sec,sec_ts @0x48 on SE7 (\_SB.I2C8),
//     IRQ TLMM9 Level/ActiveLow, NO reset-gpio (r07 frag88
//     touchscreen@48; mainline samsung,s6sy761 touchscreen@48) --
//     hence no reset GpioIo, unlike ST TSC1 (reset TLMM8).
//   * Traced Windows construct is Exynos9810-form only (Star2Lte DSDT
//     TSP0: I2cSerialBusV2 0x0048 on \_SB.I2C0, GIC Interrupt 76
//     Level/ActiveLow Exclusive + MMIO window) -- no SM7150-class
//     GpioInt sister form exists.
//
// Why zero devices (full proof in audit):
//   * Pin-9 double-claim is REAL in one ACPI config. r07 frag35+88+147
//     are fragments of ONE dtbo (all target qupv3_se7_i2c, symbols
//     r07:8251), applied cumulatively: final merged DT enables
//     ST+Synaptics+SEC together (frag147 disables only Imagis/Melfas).
//     touch= is a kernel-cmdline probe gate (input.h __setup "touch";
//     ST/Syn check_assigned_tp, SEC ungated probes+fails), NOT a
//     per-population .dtbo selection. One DSDT ships to all units:
//     TSC1 (ST, already in merged7) + a TSC2 (SEC) would both claim
//     GpioInt pin 9 Exclusive on \_SB.GIO0 -- PnP arbitration picks a
//     winner by enumeration order, not by populated IC.
//   * No _STA population gating available: \_SB.SOID/\PLST are never
//     assigned in merged6/merged7 (dead branches documented there);
//     touch= has no traced ACPI field. Inventing one is forbidden.
//   * No Shared-GpioInt dual-touch precedent in searched WoA DSDTs
//     (Silicium 27 DSDTs: 11 single-TSC1, _CID 0, Exclusive). Switching
//     TSC1 to Shared would break CY sister-verbatim form untraced.
//   * _CID probe-all impossible: one _CRS I2C address reaches one IC
//     (SEC 0x48 != ST 0x49).
//
// Revisit triggers (audit "exact missing artifacts"): traced Shared/
// dual-claim precedent or _STA board-ID signal + hardware-qualified
// signed S6SY761Touch deployment on an SEC-population A71 unit.
Scope (\_SB)
{
    // Intentionally empty: zero-scope negative (see header).
}
