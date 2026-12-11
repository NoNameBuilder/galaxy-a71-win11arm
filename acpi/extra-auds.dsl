// Phase-AUDS fragment: ARPC/AUDS/QSM/SEN2 ACPI devices for A71
// (SM7150). Include inside \_SB (Scope-wrapped, like
// extra-adspcdsp.dsl) on top of acpi/merged3/a71-merged3.dsl.
// Evidence: acpi/AUDS-AUDIT.md; harness: scripts/test-auds-acpi.py.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya SM7150; a52q SM7125
// HIDs QCOM0860/QCOM08D2/QCOM0820/QCOM089F+QCOM086C NOT used --
// they do not match Moorea 7150 INF Models):
//   ARPC surya:39210  QCOM1460, _DEP {MMU0,GLNK,SCM0}, no _CRS/_STA
//   AUDS surya:104    QCOM14D2, _UID Zero, no _DEP/_CRS/_STA
//   QSM  surya:29531  QCOM1420, _DEP {GLNK,IPC0,PILC,RPEN},
//                     _CRS 0x97F00000/0x600000, _STA 0x0F
//   SEN2 surya:42221  QCOM149F, _CID QCOM146C,
//                     _DEP {IPC0,ADSP,ARPC}, no _CRS/_STA
//
// _SUB: sisters carry `Alias (\_SB.PSUB, _SUB)` on ARPC/QSM/SEN2,
// dropped here. None of the four Moorea INFs has a
// &SUBSYS_SEC07150 Models line (qcadsprpc7150.inf:57,60
// ACPI\QCOM1460; AudioService7150.inf:36 ACPI\QCOM14D2;
// qcsubsys7150.inf:47,65 ACPI\QCOM1420;
// qcSensors7150.inf:44 ACPI\QCOM146C via _CID), so _SUB is never
// consulted for matching; plain HID/_CID binds. AUDS sister has
// no _SUB either.
//
// SEN2 _DEP trimmed to {\_SB.IPC0,\_SB.ARPC}: sister
// {\_SB.IPC0,\_SB.ADSP,\_SB.ARPC} cannot compile against merged3
// (iasl Error 6084, \_SB.ADSP absent; ADSP is the parallel BS
// lane's acpi/extra-adspcdsp.dsl). Restore \_SB.ADSP at merged4
// integration (see acpi/AUDS-AUDIT.md). ARPC below is in this
// fragment, so that target resolves standalone.
//
// ARPC overlap: extra-adspcdsp.dsl (BS lane) also emits an ARPC
// block as ADSP/CDSP _DEP closure. merged4 must keep exactly one
// ARPC (prefer the BS copy, which carries the sister _SUB Alias;
// binding is by plain QCOM1460 either way). This fragment
// standalone against merged3 has no duplicate.
Scope (\_SB)
{
    // ARPC (ADSP RPC service transport). No AP DT node of its own:
    // firmware GLINK channel apr_audio_svc (sm7150.dtsi:2401-2404,
    // under remoteproc_adsp :2365). Moorea qcadsprpc7150.inf binds
    // plain ACPI\QCOM1460. _DEP targets all present in merged3.
    Device (ARPC)
    {
        Name (_DEP, Package (0x03) { \_SB.MMU0, \_SB.GLNK, \_SB.SCM0 })
        Name (_HID, "QCOM1460")
    }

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
    // on ADSP). No sister _CRS.
    Device (SEN2)
    {
        Name (_DEP, Package (0x02) { \_SB.IPC0, \_SB.ARPC })
        Name (_HID, "QCOM149F")
        Name (_CID, "QCOM146C")
    }
}
