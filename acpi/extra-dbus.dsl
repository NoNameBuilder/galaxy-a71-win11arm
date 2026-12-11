// Phase-DBUS fragment: DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS for A71
// (SM7150). Include inside \_SB in merged4 on acpi/merged3 base
// (see acpi/DBUS-AUDIT.md). Compile-checked by
// scripts/test-dbus-acpi.py against a temp merged3 copy.
//
// Why: all seven are absent from merged3/perfect3/merged2, while
// Moorea BSP INFs bind them by plain ACPI HID (surya spellings):
//   DBUS  QCOM14CF qcdatabus7150.inf:50 (+ CHLD child DBUS\QCOM14D0
//         -> qclinklocal.wp7150.inf:44)
//   DPLB  QCOM1477 qcdplbridge7150.inf:37
//   MPTM  QCOM14AF qcsubsys7150.inf:61,79 (SUBSYS_*_AMSS_MPTM)
//   QCDB  QCOM1461 QCDiagBridge.inf:36
//   QDCI  QCOM1413 qcdiagcsi7150.inf:37
//   QDIG  QCOM1414 qcdiagrouter7150.inf:40
//   MPCS  QCOM14A4 qccammipicsi7150.inf:42
// No &SUBSYS_ Models line exists for any of the seven in the 109
// Moorea INFs (no SEC07150 line, source or patched), so the sister
// Alias(\_SB.PSUB,_SUB) is deliberately NOT copied (AUDS precedent:
// plain-HID bind never consults _SUB).
//
// Sister pattern (Silicium-ACPI@d95abf4 surya, SM7150):
//   MPTM surya:29572 _DEP{AMSS}; QDIG surya:39362 _DEP{GLNK};
//   QCDB surya:41250 header-only; DPLB surya:41274 header-only;
//   DBUS surya:43666 CHLD + _STA 0x0B, no _DEP/_CRS;
//   QDCI surya:43698 _DEP{GLNK}; MPCS surya:41733 _UID 0x18, _CRS.
//   a52q same shapes with SM7125 HIDs (QCOM08CF/0877/08AF/0461/
//   0813/0814/08A4) -- NOT used, they match no Moorea 7150 INF.
//
// DT trace: the six modem/diag devices are MPSS firmware services
// over GLINK (no per-service AP node in sm7150.dtsi/a71.dts; trace
// is remoteproc_mpss + its modem glink-edge, sm7150.dtsi:2601,2630,
// enabled at sm7150-samsung-a71.dts:2005 -- same standard as BF/ARPC).
// MPCS _CRS is DT-exact: sdmmagpie-camera.dtsi csiphy0-3 reg
// 0xACE0000/2000,0xACE2000,0xACE4000,0xACE6000 (:22,52,85,117) and
// IRQ 477,478,479,607 (:25,55,88,120) -> ACPI 0x1FD,0x1FE,0x1FF,
// 0x27F (SPI+32), identical to surya; a52q _CRS (SM7125 windows/
// IRQ 0x1ED) is NOT used.
//
// MPCS _DEP trim: sister _DEP{CAMP} is omitted (no _DEP emitted).
// CAMP is absent from merged3 and _STA-Zero in surya itself; a
// verbatim _DEP would be unsatisfiable (iasl 6084 / never starts).
// Restore _DEP{\_SB.CAMP} in merged4 only when the camera lane
// lands an enabled CAMP (SEN2-style trim precedent).
Scope (\_SB)
{
    // DBUS (DataBus). CHLD creates the DBUS\QCOM14D0 child PDO
    // that qclinklocal.wp7150.inf binds; _STA 0x0B verbatim.
    Device (DBUS)
    {
        Name (_HID, "QCOM14CF")
        Method (CHLD, 0, NotSerialized)
        {
            Return (Package (0x01)
            {
                Package (0x04)
                {
                    "DBUS\\QCOM14D0",
                    Zero,
                    0x09,
                    One
                }
            })
        }
        Method (_STA, 0, NotSerialized) { Return (0x0B) }
    }

    // DPLB (Data DPL bridge, diag/logging). Header-only in sisters.
    Device (DPLB)
    {
        Name (_HID, "QCOM1477")
    }

    // MPTM (Modem Limiting Thermal). qcsubsys SUBSYS_Device_AMSS_MPTM.
    Device (MPTM)
    {
        Name (_DEP, Package (0x01) { \_SB.AMSS })
        Name (_HID, "QCOM14AF")
    }

    // QCDB (Diag Bridge). Header-only in sisters.
    Device (QCDB)
    {
        Name (_HID, "QCOM1461")
    }

    // QDCI (Diagnostic Consumer Interface).
    Device (QDCI)
    {
        Name (_DEP, Package (0x01) { \_SB.GLNK })
        Name (_HID, "QCOM1413")
    }

    // QDIG (System Manager DiagRouter). SSVC (other lane) _DEPs on it.
    Device (QDIG)
    {
        Name (_DEP, Package (0x01) { \_SB.GLNK })
        Name (_HID, "QCOM1414")
    }

    // MPCS (Camera MIPI CSI receiver, csiphy0-3). _DEP CAMP trimmed
    // (see header); _CRS DT-exact per sdmmagpie-camera.dtsi.
    Device (MPCS)
    {
        Name (_HID, "QCOM14A4")
        Name (_UID, 0x18)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite,
                    0x0ACE0000,
                    0x00002000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0ACE2000,
                    0x00002000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0ACE4000,
                    0x00002000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0ACE6000,
                    0x00002000,
                    )
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001FD }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001FE }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001FF }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x0000027F }
            })
            Return (RBUF)
        }
    }
}
