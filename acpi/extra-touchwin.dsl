// Phase-touchwin fragment: Windows touch child for Galaxy A71 (SE7/I2C8).
// RESULT: POSITIVE for exactly ONE population — ST FTS @0x49 (TSC1,
// _HID STFT556A). SEC Y771 @0x48 and Synaptics DSX @0x20 are NOT emitted
// (see acpi/TOUCHWIN-AUDIT.md for per-population verdicts; harness
// scripts/test-touchwin.py).
//
// Merge recipe: insert the Device (TSC1) block below into the existing
// Scope (\_SB) of perfect3/merged5 immediately before Device (IC10)
// (anchor verified by harness; _SB.GIO0/_SB.I2C8/_SB.PEP0/_SB.PSUB all
// already exist in both bases). No other namespace change.
//
// Evidence for the emitted device (full log in TOUCHWIN-AUDIT.md):
//   * Driver INF found: FingerTipS556A.inf binds ACPI\STFT556A
//     (HIDClass KMDF) in TWO independent Samsung WoA packs —
//     arminask/windows_oem_samsung_a52q@f4c7f13
//     Drivers/Touch/SamsungA52sxq_FingerTipS556A.inf and
//     Project-Aloha/windows_oem_samsung_a52sxq@da4c28f
//     Drivers/Touch/FingerTipS556A.inf (both decoded, bind line cited
//     in audit). Vendor-protocol driver: the IC does not speak
//     HID-over-I2C, so no _CID PNP0C50 form is used (Microsoft HID-
//     over-I2C spec binds inbox HidI2c.sys to PNP0C50 only; sisters
//     likewise emit vendor _HID with _CID count 0).
//   * Sister construct (Silicium-ACPI@d95abf4): a52q TSC1
//     (_HID STFT556A, _DEP {GIO0,I2C8,PEP0}, I2cSerialBusV2 0x0049 on
//     \\_SB.I2C8 @400kHz, GpioInt Level/ActiveLow/Exclusive/PullUp
//     pin 9) — copied verbatim below. a52sxq TSC1 identical; the
//     arminask WoA-Docs bring-up guide (SM7325/a52sxq, DT node
//     compatible "stm,stm_ts" reg 0x49 fw fts5cu56a_a52sxq.bin)
//     shows the same construct.
//   * A71 DT match (TOUCH-AUDIT truth): ST population st,fts /
//     st,stmfts @0x49 on SE7 (= ACPI I2C8, QCOM1411, already correct
//     in perfect3/merged5), IRQ TLMM9 LEVEL_LOW. Address, controller
//     and IRQ pin/type are DT-exact.
//   * Reset: GpioIo pin 8 added per A71 DT (r07 st,reset-gpio TLMM8
//     flags 0x0; mainline reset-gpios TLMM8 ACTIVE_HIGH). Sisters
//     a52q/a52sxq emit NO reset descriptor (their driver works
//     without one — see audit residual); the GpioIo descriptor form
//     is sister-traced in LG mh2 TSC1 (SNPTSTCM _CRS carries a
//     GpioIo reset pin). PullDown = idle-low = deasserted for the
//     DT ACTIVE_HIGH reset. If FingerTipS556A.sys never claims it,
//     the descriptor is inert (resource superset), not a conflict:
//     pin 8 on GIO0 is unclaimed in perfect3/merged5.
//   * _S1D/_S2D/_S3D Return(0x03): sister-verbatim three objects.
//
// Deliberately NOT emitted (no traced basis — audit §verdicts):
//   * SEC Y771 (samsung,s6sy761 @0x48): Windows driver DOES exist —
//     S6SY761Touch.inf binds ACPI\SCSY0761 (ntdevlabs/
//     exynos9810-woa@6e2cacf, GPL port of Linux sec_ts; its Star2Lte
//     DSDT TSP0 construct is Exynos9810-form: GIC Interrupt + MMIO
//     window, not SM7150-class GpioInt/I2C8 form) — but a second
//     TSC device would double-claim GpioInt pin 9 Exclusive with no
//     traced arbitration/probe-all precedent in any sister DSDT
//     (all single-TSC1). Emitting both silently picks an arbiter
//     winner per unit population. Deferred until pin-9 sharing
//     semantics are traced; driver source is public and the HID/
//     address/IRQ-type map is recorded in the audit.
//   * Synaptics DSX @0x20: NEGATIVE. No Windows INF binds any DSX
//     part (code search synaptics_dsx extension:inf = 0; Renegade
//     WOA-Drivers SynapticsTouch.inf_ binds MSHW1003/NOKIA_TOUCH
//     Lumia HID-I2C parts, different protocol/part). LG mh2 TSC1
//     SNPTSTCM @0x20 has no found INF (searches = 0) and part
//     identity vs A71 DSX ("s3908", untraced) is unproven.
//   * _PS0/_PS3 PEP0 episode writer (sister TSC1 PGID/DBUF/FLD0
//     stores): omitted. merged5 PEP0 has FLD0 (Phase-abd) but no
//     LPXC TSC1 entry; the A71 rail-vote strings for ST supplies
//     (pm6150_l10/pm6150l_l7) are untraced and the ABD lane
//     precedent is "no writer body is invented". Without _PS3 the
//     device stays in D0 (touch usable whenever the OS runs; no
//     suspend power episode). Unblock = traced A71 LPXC TSC1 entry.

Scope (\_SB)
{
        Device (TSC1)
        {
            Name (_HID, "STFT556A")  // _HID: Hardware ID (FingerTipS556A.inf binds ACPI\STFT556A)
            Alias (\_SB.PSUB, _SUB)
            Name (_DEP, Package (0x03)  // _DEP: Dependencies (a52q verbatim)
            {
                \_SB.GIO0,
                \_SB.I2C8,
                \_SB.PEP0
            })
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (RBUF, ResourceTemplate ()
                {
                    I2cSerialBusV2 (0x0049, ControllerInitiated, 0x00061A80,
                        AddressingMode7Bit, "\\_SB.I2C8",
                        0x00, ResourceConsumer, , Exclusive,
                        )
                    GpioInt (Level, ActiveLow, Exclusive, PullUp, 0x0000,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                        )
                        {   // Pin list — IRQ TLMM9 (A71 DT, all populations)
                            0x0009
                        }
                    // Reset TLMM8 (A71 DT st,reset-gpio, ACTIVE_HIGH).
                    // Sister a52q/a52sxq omit reset; descriptor form
                    // traced in LG mh2 TSC1 GpioIo. PullDown = idle-low
                    // = deasserted for ACTIVE_HIGH.
                    GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                        )
                        {   // Pin list
                            0x0008
                        }
                })
                Return (RBUF) /* \_SB_.TSC1._CRS.RBUF */
            }
            Method (_S1D, 0, NotSerialized)  // _S1D: S1 Device State (sister verbatim)
            {
                Return (0x03)
            }
            Method (_S2D, 0, NotSerialized)  // _S2D: S2 Device State
            {
                Return (0x03)
            }
            Method (_S3D, 0, NotSerialized)  // _S3D: S3 Device State
            {
                Return (0x03)
            }
        }
}
