// Phase-3b fragment: WLAN (via AMSS/QWLN) + Bluetooth (UART) for A71.
// Include inside \_SB of acpi/a71.dsl (see PHASE3B.md). Every resource
// traces to acpi/extra-AUDIT.md. Compile-checked by
// scripts/test-extra-acpi.sh (merged copy in tmp/phase3b/).
//
// WLAN shape (traced, do not "simplify" into an ACPI WLAN device):
// Moorea WLAN INF binds QCMS\VEN_QCOM&DEV_142B&SUBSYS_* — a bus child
// created by qcsubsys from the AMSS parent (qcsubsys7150.inf
// AMSS_Children Desktop\0 _HID="QCOM142B"). There is NO ACPI
// QCOM142B device on surya/a52q either. The DSDT part is AMSS
// (QCOM141E) + its QWLN child carrying the WLAN MMIO/IRQs.
// BT shape: BTH0 (QCOM1471) referencing the UAR4 GENI SE3 UART via
// UartSerialBusV2 (surya pattern). a71.dsl UARD is the SE8 debug
// UART and is not reused.
//
// TODO(phase4): real PEP0/GLNK/PILC/RPEN/RFS0/SSDD bodies, AMSS _DEP
// completion, WRST _STA (needs \_SB.SOID/PLST from surya). The phase-2
// PEP0 stub in a71.dsl is reused as-is; no PEP0 methods invented here.
Scope (\_SB)
{
    // GENI SE3 HS-UART (BT transport). MMIO/IRQ/GPIO41 traced in
    // extra-AUDIT.md (surya UAR4 verbatim; A71 SE3 traced via
    // overlay r07 fragment@27 + sdmmagpie-qupv3 SE3 node).
    Device (UAR4)
    {
        Name (_HID, "QCOM1418")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, 0x04)
        Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })
        Name (_CCA, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x0088C000, 0x00004000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                { 0x027C }
                GpioInt (Edge, ActiveLow, Exclusive, PullDown, 0x0000,
                    "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
                { 41 }
            })
            Return (RBUF)
        }
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // Bluetooth UART transport (Moorea qcbtfmuart7150.inf:
    // ACPI\VEN_QCOM&DEV_1471&SUBSYS_SEC07150 after phase-2 patch).
    Device (BTH0)
    {
        Name (_HID, "QCOM1471")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (0x03) { \_SB.PEP0, \_SB.PMIC, \_SB.UAR4 })
        Name (_PRW, Package (0x02) { Zero, Zero })
        Name (_S4W, 0x02)
        Name (_S0W, 0x02)
        Method (_CRS, 0, NotSerialized)
        {
            Name (PBUF, ResourceTemplate ()
            {
                UartSerialBusV2 (0x0001C200, DataBitsEight, StopBitsOne,
                    0xC0, LittleEndian, ParityTypeNone, FlowControlHardware,
                    0x0020, 0x0020, "\\_SB.UAR4",
                    0x00, ResourceConsumer, , Exclusive,
                    )
            })
            Return (PBUF)
        }
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // Modem subsystem parent for the QCMS bus (qcsubsys binds here and
    // creates the QCOM142B WLAN child). _SUB alias added vs sisters
    // (they carry none on AMSS) so SEC07150 propagates to the QCMS
    // child ID. _DEP trimmed to devices present in a71.dsl; sisters
    // also list GLNK/PILC/RFS0/RPEN/SSDD (absent phase-2) — TODO.
    Device (AMSS)
    {
        Name (_HID, "QCOM141E")
        Alias (\_SB.PSUB, _SUB)
        Name (_CCA, Zero)
        Name (_DEP, Package (One) { \_SB.PEP0 })
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x012A }
            })
            Return (RBUF)
        }

        // WLAN resource holder consumed via the AMSS/QCMS drivers.
        // No _HID (sisters have none; QCOM142B lives on the QCMS
        // child, not in ACPI).
        Device (QWLN)
        {
            Name (_ADR, Zero)
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })
            Name (_PRW, Package (0x02) { Zero, Zero })
            Name (_S0W, 0x02)
            Name (_S4W, 0x02)
            Name (_PRR, Package (One) { \_SB.AMSS.QWLN.WRST })
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x18800000, 0x00800000)
                    Memory32Fixed (ReadWrite, 0x0C250000, 0x00000010)
                    Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01BE }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01BF }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, ExclusiveAndWake, ,, )
                    { 0x01C0 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C1 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C2 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C3 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C4 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C5 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C6 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C7 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C8 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C9 }
                })
                Return (RBUF)
            }
            PowerResource (WRST, 0x05, 0x0000)
            {
                Method (_ON, 0, NotSerialized) {}
                Method (_OFF, 0, NotSerialized) {}
                Method (_RST, 0, NotSerialized) {}
            }
        }
    }

    // LTE coexistence stub (Moorea QcLteCoexMgr7150.inf binds plain
    // ACPI\QCOM145F). Surya creates this via Scope(\_SB) inside AMSS.
    Device (COEX)
    {
        Name (_HID, "QCOM145F")
        Alias (\_SB.PSUB, _SUB)
    }
}
