// Phase-ARPC clean fragment: deduped copy of acpi/extra-auds.dsl
// (BV lane, ARPC/AUDS/QSM/SEN2) for merged4. Include inside \_SB
// (Scope-wrapped, like extra-auds.dsl / extra-adspcdsp.dsl) on top of
// acpi/merged3/a71-merged3.dsl, AFTER acpi/extra-adspcdsp.dsl (BS).
// Evidence: acpi/AUDS-AUDIT.md (BV), acpi/ARPC-AUDIT.md (CC dedup);
// harness: scripts/test-arpc-dedup.py.
//
// Changes vs extra-auds.dsl (everything else verbatim):
//   (a) ARPC device REMOVED. BS extra-adspcdsp.dsl already emits the
//       canonical ARPC as ADSP/CDSP _DEP closure: identical
//       _DEP {MMU0,GLNK,SCM0} and _HID QCOM1460, no _CRS/_STA in either
//       copy, plus sister `Alias (\_SB.PSUB, _SUB)` that BV lacks.
//       BV has no extra traced element BS lacks. Keeping both fails
//       iasl Error 6074 (Name already exists \_SB.ARPC) -- reproduced
//       logs/phase-arpc-repro.log. BS ARPC is sole copy at merged4.
//   (b) SEN2 _DEP restored to full sister form
//       {\_SB.IPC0,\_SB.ADSP,\_SB.ARPC} (surya SEN2) from BV trimmed
//       {\_SB.IPC0,\_SB.ARPC}. Full form compiles only with BS ADSP
//       present (BV trimmed because merged3 alone has no ADSP:
//       iasl Error 6084 \_SB.ADSP, acpi/AUDS-AUDIT.md SEN2 row).
//       \_SB.ARPC now resolves via the BS copy above.
//
// _SUB: AUDS/QSM/SEN2 still carry no _SUB Alias (BV decision, AUDS-
// AUDIT.md): none of their Moorea INFs has an &SUBSYS_ Models line
// for QCOM14D2/QCOM1420/QCOM146C, so plain HID/_CID binds. ARPC's
// _SUB arrives with the BS copy (sister-faithful, inert for its
// plain-QCOM1460 INF -- see ARPC-AUDIT.md).
Scope (\_SB)
{
    // AUDS (Qualcomm Audio Service). Header-only in sisters.
    // Codec hardware is DT-side (wcd937x_tx/rx + sound node,
    // sm7150-samsung-a71.dts:2071/2088/2136); no sister _CRS/_DEP
    // exists to trace. Moorea AudioService7150.inf binds plain
    // ACPI\QCOM14D2 (SYSTEM service, NO_DRV -- see AUDS-AUDIT.md
    // audio-path consequence). This device alone gives no audio
    // output: WCD/ADSP path rides the BS/audio lanes.
    Device (AUDS)
    {
        Name (_HID, "QCOM14D2")
        Name (_UID, Zero)
    }

    // QSM (ADSP service manager, qcsubsys SERVICEMANAGER).
    // _CRS window 0x97F00000/0x600000 is inside DT adsp_mem
    // reg 0x97F00000/0x2800000 (sm7150.dtsi:304-305); surya base
    // used, not a52q 0x9A800000 (SM7125). _DEP targets all
    // present in merged3. Moorea qcsubsys7150.inf binds plain
    // ACPI\QCOM1420.
    Device (QSM)
    {
        Name (_HID, "QCOM1420")
        Name (_DEP, Package (0x04) { \_SB.GLNK, \_SB.IPC0, \_SB.PILC, \_SB.RPEN })
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite,
                    0x97F00000,
                    0x00600000,
                    )
            })
            Return (RBUF)
        }
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // SEN2 (SSC sensor device via ADSP). HID QCOM149F has no INF;
    // _CID QCOM146C binds Moorea qcSensors7150.inf (plain
    // ACPI\QCOM146C). DT trace is stock-only: ssc_core
    // (sm7150-sec-a71-eur-overlay-r07.dts:5698-5700); mainline
    // sm7150.dtsi / a71.dts have no ssc/slpi node (SM7150 SSC runs
    // on ADSP). No sister _CRS. _DEP is the FULL sister list
    // {IPC0,ADSP,ARPC} (restored in this clean fragment; compiles
    // at merged4 because BS supplies ADSP + ARPC).
    Device (SEN2)
    {
        Name (_DEP, Package (0x03) { \_SB.IPC0, \_SB.ADSP, \_SB.ARPC })
        Name (_HID, "QCOM149F")
        Name (_CID, "QCOM146C")
    }
}
