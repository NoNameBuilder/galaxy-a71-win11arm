// Phase-IPA fragment: IPA + GSI cellular data-plane devices for A71
// (SM7150). Include inside \_SB AFTER acpi/extra-amss-deps.dsl
// (merged3 order: wlan-bt, amss-deps, usb-sdc-fix, storage, power,
// pep0, thermal, abd, display/tmp/gpu-clean, then this fragment;
// dependency-first inside the fragment: GSI + TREE before IPA --
// see acpi/IPA-AUDIT.md). Compile-checked by
// scripts/test-ipa-acpi.py against a temp merged3 copy.
//
// Why: Moorea BSP binds each device by its own plain ACPI HID --
// qcipa7150.inf Models ACPI\QCOM1470 (2 lines, TI + plain) and
// qcgsi7150.inf ACPI\QCOM1483 (2 lines); neither INF carries a
// SUBSYS_ line, so no INF patch is needed and the _SUB alias below
// is the harmless sister pattern (PnP also generates a
// &SUBSYS_SEC07150 ID matching no Models line; plain-HID match
// binds -- SUBSYS-AUDIT.md). IPA is NOT created by the qcsubsys/
// AMSS proxy (that creates the QCMS WLAN child QCOM142B under
// AMSS); IPA/GSI each need their own ACPI device, exactly as on
// surya/a52q. AMSS (merged3) remains the modem-control/subsystem
// parent; IPA/GSI are the data plane it does not cover.
//
// Sister pattern (Silicium-ACPI@d95abf4, surya SM7125-family
// spelling kept -- it is the Moorea/SM7150 HID; a52q QCOM0870/
// QCOM0883/QCOM0876 are SM7125 spellings and would not bind):
//   IPA  surya:39289-39318  HID QCOM1470, _UID Zero, Alias _SUB,
//        _DEP {PEP0,RPEN,TREE,MMU0,GSI,GLNK,IPC0}, Scope _STA 0x0F.
//   GSI  surya:39328-39352  HID QCOM1483, _UID Zero, Alias _SUB,
//        _DEP {PEP0}, Scope _STA 0x0F.
//   TREE surya:39029-39054  HID QCOM1476, _UID Zero, Alias _SUB,
//        _STA 0x0F -- emitted header-only (ADAPT, see below) as
//        the _DEP closure so the sister IPA _DEP resolves
//        verbatim; same treatment as RFS0 in extra-amss-deps and
//        ARPC in extra-adspcdsp.
// _CRS is A71 DT-traced, NOT sister-verbatim (conflicts in
// IPA-AUDIT.md): mainline sm7150-samsung-a71.dts ipa node
// (:896-915) reg ipa-reg 0x1E40000+0x7000, ipa-shared
// 0x1E47000+0x2000, gsi 0x1E04000+0x2C000; interrupts SPI311
// EDGE_RISING -> ACPI 343 Edge (IPA, = sister 0x157), SPI432
// LEVEL_HIGH -> ACPI 464 Level (GSI; sister says Edge -- DT
// wins, cf. extra-gpu.dsl "DT wiring wins over sister copy").
// Stock sdmmagpie.dtsi ipa_hw (:2760-2766) agrees on the gsi
// window and on SPI311/432, but has no 0x1E40000 reg (its
// ipa-base 0x1E00000+0x34000 ends at 0x1E34000); sister windows
// IPA 0x1E40000+0x1FFFF / GSI 0x1E00000+0x30000 are therefore
// NOT copied. DT node status=disabled pending RPMH BCM "IP0"
// verification (a71.dts:889-895) stays an on-device gate --
// enumeration here does not claim IPA clocks vote live.
// Firmware regions (pil_ipa_fw_mem 0x9A900000+0x10000 /
// pil_ipa_gsi_mem 0x9A910000+0x5000, runtime overlay) are NOT
// ACPI _CRS: they are PIL-TZ loads (stock qcom,ipa_fws pas-id
// 15) already carved Reserv in the FD stack (MEMMAP-RESERVED).
//
// TREE header-only rationale: sister TREE _CRS is a placeholder
// -- Memory32Fixed 0xDEADBEEF/0xBEEFDEAD overwritten from
// \_SB.TCMA/\TCML, constants defined once (surya:100-101) and
// never assigned anywhere in either sister DSDT (grep proof in
// IPA-AUDIT.md). No A71 DT node traces a TCMA/TCML value, so no
// _CRS is emitted (RFS0 precedent); HID/_UID/_SUB/_STA verbatim.
// QcTrEE7150.inf binds plain ACPI\QCOM1476 if the driver starts.
Scope (\_SB)
{
    // GSI (Generic System Interface bus). _DEP {PEP0} verbatim;
    // PEP0 present in merged3.
    Device (GSI)
    {
        Name (_DEP, Package (One) { \_SB.PEP0 })
        Name (_HID, "QCOM1483")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                // DT "gsi" reg (mainline A71 + stock gsi-base agree).
                Memory32Fixed (ReadWrite, 0x01E04000, 0x0002C000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                { 0x000001D0 }
            })
            Return (RBUF)
        }
    }

    // TREE (TrEE/TZ secure services). Header only -- see header.
    Device (TREE)
    {
        Name (_HID, "QCOM1476")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // IPA (wireless data offload). _DEP verbatim sister; every
    // target present in merged3+this fragment (GSI/TREE above,
    // PEP0/RPEN/MMU0/GLNK/IPC0 in merged3).
    Device (IPA)
    {
        Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.RPEN, \_SB.TREE, \_SB.MMU0, \_SB.GSI, \_SB.GLNK, \_SB.IPC0 })
        Name (_HID, "QCOM1470")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                // DT "ipa-reg" + "ipa-shared" regs (contiguous
                // 0x1E40000+0x9000; emitted as the two DT regs).
                Memory32Fixed (ReadWrite, 0x01E40000, 0x00007000)
                Memory32Fixed (ReadWrite, 0x01E47000, 0x00002000)
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x00000157 }
            })
            Return (RBUF)
        }
    }
}
