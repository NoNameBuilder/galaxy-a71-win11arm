// Phase-ponwin fragment: PON power / volume-down via PM01-emulated
// GpioInt pins in BTNS (POSITIVE, traced construct). See
// acpi/PON-WIN-AUDIT.md; proof: scripts/test-pon-win.py.
//
// What this is: Scope (\_SB.BTNS) replacement _CRS + _DSD adding the
// two PON keys as PM01 GpioInt pins 0 (power, KPDPWR) and 1
// (volume-down, RESIN), keeping the existing A71 volume-up entry
// (PM01 pin 2, verbatim from acpi/perfect2/a71-perfect2.dsl BTNS) at
// interrupt index 1. No new device, no invented HID: BTNS/ACPI0011
// already exists in perfect2 and is bound by the Windows in-box
// generic-buttons driver (HidInterrupt.sys; Microsoft "ACPI Button
// Device" doc). PM01 needs no change: perfect2 PM01 (QCOM1430,
// qcpmicgpio7150) already carries the GPIO _DSM whose function-1
// ActiveBoth-high pin list is {0, 1} — exactly these two pins.
//
// Merge recipe: transplant the Method (_CRS) and Name (_DSD) below
// INTO the existing Device (BTNS) in perfect2, REPLACING its current
// single-entry _CRS/_DSD (duplicate definitions otherwise). The
// BTNS-lane bias patch (PullDown -> PullUp on the volume-up GpioInt,
// patches/a71-dsl-btns-complete.patch) still applies on top of the
// volume-up entry kept verbatim here.
//
// Evidence (PON-WIN-AUDIT.md for full search log):
//   * No SPMI-irq-style PON ACPI device or PON INF exists anywhere
//     searched (548 BSP INFs + 27 Silicium DSDTs + Lumia ASL: PON /
//     resin / kpdpwr = 0 in every Windows INF/DSDT body). The proven
//     Windows path is driver-emulated PON: qcpmicgpio presents the
//     PMIC PON KPDPWR/RESIN interrupts as PM01 GpioInt pins, consumed
//     by BTNS/ACPI0011. Chain (Fold3 annotation, below): SPMI
//     arbiter (qcspmi) -> PMIC core (qcpmic) -> PM01 (qcpmicgpio)
//     -> BTNS (in-box hidinterrupt).
//   * surya (Silicium-ACPI @d95abf4, Xiaomi/surya DSDT BTNS): _CRS[0]
//     PM01 pin 0x0000 ExclusiveAndWake/PullDown = power (_DSD control
//     interrupt 0, usage 0x01/0x81 System Power Down), _CRS[2] PM01
//     pin 0x0001 Exclusive/PullDown = volume-down (interrupt 2,
//     0x0C/0xEA). surya PM01 is QCOM1430 with _DSM1 {0, 1} — identical
//     HID/driver/_DSM to A71 perfect2 PM01. surya DT (mainline
//     sm7125-xiaomi-common.dtsi + pm6150.dtsi, same PMIC set as A71):
//     power = PON pwrkey irq <0 0x8 0 EDGE_BOTH>, volume-down =
//     &pm6150_resin irq <0 0x8 1 EDGE_BOTH> KEY_VOLUMEDOWN, volume-up
//     = PM6150L GPIO2. No GPIO0/1 key exists in surya DT — pins 0/1
//     in qcpmicgpio7150 ACPI space are the emulated PON interrupts.
//   * Fold3 (agcarbajo/Port-Windows-11-Galaxy-Z-Fold3 @4deac2f9,
//     uefi/acpi/buttons.asl, buttons marked working): explicit
//     annotation "Interrupt 0 (KPDPWR)", "Interrupt 2 (RESIN)",
//     "Interrupt 1 (PM8350 GPIO6)" with the same chain comment and
//     PM01 pins 7/6 on the 8350 family (_DSM1 {7, 6}). Same mechanism,
//     sibling PMIC family; 7150-family pin pair is {0, 1} per surya.
//   * Corpus pattern (15/15 full Silicium DSDTs with BTNS+PM01):
//     PM01 _DSM function-1 package always equals {BTNS pin0, BTNS
//     pin2} (power, volume-down) — {0, 1} or {7, 6} by family — and
//     never the volume-up pin. Per Microsoft GPIO _DSM doc,
//     function 1 lists ActiveBoth pins asserted high: the emulated
//     PON pins, not the real volume-up GPIO (asserted low).
//   * A71 DT matches surya DT key-for-key: pm6150.dtsi PON pwrkey
//     <0 0x8 0>, resin <0 0x8 1> (A71 &pm6150_resin KEY_VOLUMEDOWN),
//     PM6150L GPIO2 volume-up (perfect2 BTNS pin 2, kept verbatim).
//
// Caveat kept honest: no Qualcomm source text names pin0=KPDPWR for
// 7150 (qcpmicgpio7150.sys is closed; strings show no PON). The
// mapping is traced by identical-platform correlation (surya: same
// HID QCOM1430, same _DSM1 {0,1}, same DT PON wiring) plus the
// Fold3 explicit annotation for the sibling family. If qcpmicgpio7150
// does not emulate PON on A71 silicon stepping, pins 0/1 are inert
// (no fake hardware is claimed in DT terms: no GPIO0/1 is asserted
// to exist on PM6150L).

Scope (\_SB.BTNS)
{
    Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
    {
        Name (RBUF, ResourceTemplate ()
        {
            // Index 0: Power button — PM01 pin 0 (emulated PON KPDPWR,
            // surya BTNS _CRS[0] verbatim).
            GpioInt (Edge, ActiveBoth, ExclusiveAndWake, PullDown, 0x0000,
                "\\_SB.PM01", 0x00, ResourceConsumer, ,)
            {   // Pin list
                0x0000
            }
            // Index 1: Volume-up button — A71 perfect2 entry verbatim
            // (PM6150L GPIO2 via PM01). BTNS-lane PullUp bias patch
            // applies on top at merge; encoding 2 kept, not surya's
            // 0x0209 (unresolved in prior audits, separate lane).
            GpioInt (Edge, ActiveLow, ExclusiveAndWake, PullDown, 0x0000,
                "\\_SB.PM01", 0x00, ResourceConsumer, ,)
            {   // Pin list
                0x0002
            }
            // Index 2: Volume-down button — PM01 pin 1 (emulated PON
            // RESIN, surya BTNS _CRS[2] verbatim).
            GpioInt (Edge, ActiveBoth, Exclusive, PullDown, 0x0000,
                "\\_SB.PM01", 0x00, ResourceConsumer, ,)
            {   // Pin list
                0x0001
            }
        })
        Return (RBUF) /* \_SB_.BTNS._CRS.RBUF */
    }

    Name (_DSD, Package (0x02)  // _DSD: Device-Specific Data
    {
        ToUUID ("fa6bd625-9ce8-470d-a2c7-b3ca36c4282e") /* Generic Buttons Device */,
        Package (0x04)
        {
            // Collection: Generic Desktop / Portable Device Control
            Package (0x05) { Zero, One, Zero, One, 0x0D },

            // Control: interrupt 0 = power (PM01 pin 0, KPDPWR)
            Package (0x05) { One, Zero, One, One, 0x81 },

            // Control: interrupt 1 = volume-up (PM01 pin 2)
            Package (0x05) { One, One, One, 0x0C, 0xE9 },

            // Control: interrupt 2 = volume-down (PM01 pin 1, RESIN)
            Package (0x05) { One, 0x02, One, 0x0C, 0xEA }
        }
    })
}
