// Phase-SSVC fragment: SSVC for A71 (SM7150). Include inside
// \_SB in merged6 on acpi/merged5/a71-merged5.dsl base, AFTER the
// DBUS fragment (merged5 already carries QDIG; see
// acpi/SSVC-AUDIT.md). Compile-checked by
// scripts/test-ssvc-acpi.py against a temp merged5 copy.
//
// Why: SSVC is absent from merged5/merged4 (merged5 header counts it
// only in comments), while the Moorea BSP INF binds it by plain
// ACPI HID:
//   SSVC  QCOM1491 qcshutdownsvc.inf:39 (ACPI\QCOM1491)
// No &SUBSYS_ Models line exists for 1491 in the 109 Moorea INFs
// (clone scan 0 hits; manifest subsys_lines [] for this INF), so
// the sister Alias(\_SB.PSUB,_SUB) is deliberately NOT copied
// (DBUS-lane precedent: plain-HID bind never consults _SUB).
//
// Sister pattern (Silicium-ACPI@d95abf4 surya, SM7150):
//   Device (SSVC) surya:41326-41338: _DEP {IPC0,QDIG},
//   _HID QCOM1491, Alias PSUB _SUB, _CID ACPIQCOM1491, _UID Zero;
//   no _CRS, no _STA, no _DSM. a52q:52167 same shape with SM7125
//   HID QCOM0491 / _CID ACPIQCOM0491 -- NOT used (matches no
//   Moorea 7150 INF).
//
// DT trace: no per-service AP node (ssvc/1491/shutdownsvc = 0 hits
// in sm7150.dtsi, sm7150-samsung-a71.dts, sdmmagpie.dtsi,
// stock-a71.dts; the only 'shutdown' hits are the MPSS PIL
// 'shutdown-ack' IRQ name and tas2562 comment, not this device).
// Transport is the modem firmware channel via its _DEP chain:
// IPC0 (IPC router over GLNK) + QDIG (DiagRouter over GLNK), both
// present in merged5; beneath them remoteproc_mpss/glink-edge
// modem edge sm7150.dtsi:2601,2630, enabled a71.dts:2009 -- same
// firmware-service standard as the DBUS lane's six services.
// No _CRS is emitted: sister has none and no DT window/IRQ exists
// to validate one against.
//
// Semantics (INF-evidenced only): qcshutdownsvc.inf installs the
// user-mode UMDF driver qcshutdownsvc.dll (ServiceBinary :82,
// UmdfService ShutdownSvc :73); DevDesc "Qualcomm(R) Shutdown
// Service" (:102), MediaDescription "Qualcomm Shutdown Service
// Device" (:100). No acronym expansion beyond these strings.
Scope (\_SB)
{
    // SSVC (Shutdown Service). Header-only in sisters.
    Device (SSVC)
    {
        Name (_DEP, Package (0x02) { \_SB.IPC0, \_SB.QDIG })
        Name (_HID, "QCOM1491")
        Name (_CID, "ACPIQCOM1491")
        Name (_UID, Zero)
    }
}
