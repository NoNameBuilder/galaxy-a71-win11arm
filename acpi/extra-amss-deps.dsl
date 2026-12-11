// Phase-AMSS fragment: AMSS dependency chain for A71 (SM7150).
// Include inside \_SB alongside acpi/extra-wlan-bt.dsl (see
// acpi/AMSS-AUDIT.md). Every device/_DEP/_CRS traces there; no
// invented addresses. Compile-checked by scripts/test-amss-acpi.py.
//
// Supplies the _DEP targets trimmed from AMSS in extra-wlan-bt.dsl
// (GLNK/PILC/RFS0/RPEN/SSDD, surya:29382-29389) plus their transitive
// closure (IPC0/PDSR/TFTP), in dependency-first order. Device names
// are exactly as sister _DEP packages expect. HIDs are the surya
// (SM7150/Morea) spellings; a52q SM7125 spellings (QCOM04xx/08xx)
// would not match Moorea 7150 INFs and are not used.
//
// Deliberately NOT copied: RFS0 _CRS (sister values are dummy
// placeholders overwritten from \_SB.RMTB/RFMB/... names that are
// never assigned in either sister DSDT -- see AMSS-AUDIT.md), and
// sister Scope _STA/_SUB methods needing \_SB.SOID/\PLST names
// absent from a71.dsl. PIL/TZ firmware loading stays unproven.
Scope (\_SB)
{
    // RPEN (Reset Protection Enabler). No _DEP/_CRS in sisters.
    Device (RPEN)
    {
        Name (_HID, "QCOM14E0")
        Alias (\_SB.PSUB, _SUB)
    }

    // GLNK (GLink transport). _CRS IRQs are the SM7150 SMP2P +
    // GLINK-edge SPIs (451/172/576 + 449/170/574, +32 = ACPI),
    // identical in mainline sm7150.dtsi and sdmmagpie.dtsi;
    // a52q SMP2P values differ (SM7125) and are not used.
    Device (GLNK)
    {
        Name (_DEP, Package (One) { \_SB.RPEN })
        Name (_HID, "QCOM148D")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001E3 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000000CC }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x00000260 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001E1 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000000CA }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x0000025E }
            })
            Return (RBUF)
        }
    }

    // IPC0 (IPC router over GLNK). No _CRS in sisters.
    Device (IPC0)
    {
        Name (_DEP, Package (One) { \_SB.GLNK })
        Name (_HID, "QCOM140E")
        Alias (\_SB.PSUB, _SUB)
    }

    // PILC (peripheral image loader controller). No _DEP/_CRS in
    // sisters; the SOID-based Scope _SUB method is not copied
    // (\_SB.SOID absent in a71.dsl, and it returns IDPA7150).
    Device (PILC)
    {
        Name (_HID, "QCOM14DF")
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // PDSR (protection-domain service registry). No _CRS in sisters.
    Device (PDSR)
    {
        Name (_HID, "QCOM14DC")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (0x03) { \_SB.PEP0, \_SB.GLNK, \_SB.IPC0 })
    }

    // TFTP (firmware transport over IPC0). No _CRS in sisters;
    // no TFTP node exists in A71 DT (Windows-side transport).
    Device (TFTP)
    {
        Name (_HID, "QCOM148B")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (One) { \_SB.IPC0 })
    }

    // SSDD (combined-subsystem grouping, qcsubsys binds QCOM1422).
    // No _CRS in sisters.
    Device (SSDD)
    {
        Name (_HID, "QCOM1422")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (0x03) { \_SB.GLNK, \_SB.PDSR, \_SB.TFTP })
    }

    // RFS0 (remote filesystem). Header only (ADAPT): sister _CRS
    // is a dummy placeholder (0x88888888/0x99999999/... overwritten
    // from \_SB.RMTB/RMTX/RFMB/RFMS/RFAB/RFAS, never assigned in
    // surya/a52q) and no A71-traced 3-region map exists, so no
    // _CRS is emitted. Sister Scope _STA (needs SOID/PLST) omitted.
    Device (RFS0)
    {
        Name (_DEP, Package (One) { \_SB.IPC0 })
        Name (_HID, "QCOM1417")
        Alias (\_SB.PSUB, _SUB)
    }
}
