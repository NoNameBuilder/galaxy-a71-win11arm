// Phase-ADSPCDSP fragment: ADSP/CDSP subsystem devices for A71
// (SM7150). Include inside \_SB AFTER acpi/extra-amss-deps.dsl
// (see acpi/ADSPCDSP-AUDIT.md). Compile-checked by
// scripts/test-adspcdsp.py against a temp merged2 copy.
//
// Why: Moorea qcsubsys7150.inf binds plain ACPI\QCOM141D/QCOM1423
// (SUBSYS_Device_ADSP / SUBSYS_Device), and the extension INFs
// qcsubsys_ext_adsp7150.inf / qcsubsys_ext_cdsp7150.inf carry
// &SUBSYS_SEC07150 Models lines for DEV_141D/DEV_1423 whose
// install sections copy the DSP firmware/.so files and register
// AdspImagePath/CdspImagePath. No A71 DSL (perfect3/merged2)
// contains these devices, so both the base binding and the ext
// sections are inert today. The PIL_Device_Ext (DEV_14DF) and
// PDSR_Device_JSN_EXT (DEV_14DC) sections of the same ext INFs
// already bind via PILC/PDSR in merged2 and are not duplicated
// here. There is no SAM0/PROXY device in any A71 DSL and AMSS
// (QCOM141E) cannot match DEV_141D/DEV_1423.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya, SM7150):
//   ADSP surya:29221-29249, CDSP surya:29594-29624 (a52q:
//   40724/41097 same shapes; SM7125 HIDs QCOM081D/QCOM0823 are
//   NOT used -- they would not match Moorea 7150 INF Models).
// _DEP (sister verbatim): {PEP0, PILC, GLNK, IPC0, RPEN, SSDD,
// ARPC}; ARPC (surya:39210-39220) is emitted first as the traced
// closure so every _DEP target resolves in merged2+fragment.
// _CRS: single wdog Interrupt, Edge -- ADSP 0xC2 (SPI162+32,
// sm7150.dtsi:2369 "wdog"), CDSP 0x262 (SPI578+32, :2516);
// identical in surya and a52q. No Memory32Fixed: neither sister
// emits the PIL region in ACPI (0x97F00000+0x2800000 ADSP /
// 0x96100000+0x1E00000 CDSP stay PIL registry values via the
// patched ext INFs; DT memory-region owns them in DT terms).
// _STA 0x0F verbatim from sisters. _SUB: Alias reproduces the
// sister default (surya CDSP Alias in-device; ADSP Scope Method
// returning \_SB.PSUB, surya:29667) with A71 PSUB=SEC07150 --
// same adaptation as PILC/AMSS in extra-amss-deps (merged2).
// Nested sister ADSP children (SLM1/ADCM/AUDD/MBHC/QCRT,
// surya:29251-29377) are deliberately NOT copied: audio-codec
// lane territory, not needed for subsystem-load binding.
Scope (\_SB)
{
    // ARPC (ADSP RPC transport). _DEP closure for ADSP/CDSP;
    // HID also binds Moorea qcadsprpc7150.inf (plain QCOM1460).
    Device (ARPC)
    {
        Name (_DEP, Package (0x03) { \_SB.MMU0, \_SB.GLNK, \_SB.SCM0 })
        Name (_HID, "QCOM1460")
        Alias (\_SB.PSUB, _SUB)
    }

    // ADSP (audio DSP). Base qcsubsys creates \Device\SUBSYS_ADSP
    // + slim6/audio children from this device; ext_adsp copies
    // qcadsp7150.mbn/.so + AdspImagePath onto it.
    Device (ADSP)
    {
        Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.PILC, \_SB.GLNK, \_SB.IPC0, \_SB.RPEN, \_SB.SSDD, \_SB.ARPC })
        Name (_HID, "QCOM141D")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000000C2 }
            })
            Return (RBUF)
        }
    }

    // CDSP (compute DSP). Ext_cdsp copies qccdsp7150.mbn/.so +
    // CdspImagePath onto it; compute path itself is optional
    // (FastRPC), enumeration is not.
    Device (CDSP)
    {
        Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.PILC, \_SB.GLNK, \_SB.IPC0, \_SB.RPEN, \_SB.SSDD, \_SB.ARPC })
        Name (_HID, "QCOM1423")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x00000262 }
            })
            Return (RBUF)
        }
    }
}
