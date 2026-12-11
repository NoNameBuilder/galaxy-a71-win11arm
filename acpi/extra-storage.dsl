// Phase-storage fragment: UFS0/SDC2 Windows driver binding.
// POSITIVE for SDC2 only (doc-proven inbox _CID); UFS0 untouched.
// See acpi/STORAGE-AUDIT.md; proof: scripts/test-storage-acpi.py.
//
// Evidence summary:
//   1. No INF in Moorea BSP @3a2f39b (109 INFs, UTF-16 decoded)
//      binds QCOM24A5 (UFS0) or QCOM2466 (SDC2): 0 hits for
//      24A5/2466/ufshc/sdhci/storahci/stornvme/UASP/inbox in INFs.
//   2. UFS0: a real StorPort miniport INF exists outside the BSP —
//      uke_ufs.inf (MuxYang/uke-woa-repository @7051f4a) binds
//      ACPI\QCOM24A5 directly, so no _CID addition is needed or
//      proven for UFS0. Its hwinit is SM7675-targeted; SM7150
//      applicability is a driver-port question, not an ACPI one.
//      No sister UFS0 _DSM/_DMA/GRT exists to copy (surya/a52q/
//      sweet UFS0 all lack _DSM; Microsoft documents no UFS _CID).
//   3. SDC2: no INF anywhere found binds ACPI\QCOM2466 (GitHub
//      code search extension:inf = 0 hits). But Microsoft Learn
//      "Other ACPI Namespace Objects" (SD host controllers section)
//      documents the Windows inbox SDA-standard driver contract:
//      vendor _HID + _UID + _CID PNP0D40 + _CRS. The inbox sample
//      INF (microsoft/Windows-driver-samples sd/miniport/sdhc/
//      sdhc.inx:33) models ACPI\PNP0D40. perfect2 SDC2 has _HID
//      QCOM2466 + _UID + _CRS but NO _CID, so the inbox driver
//      cannot match it today. This fragment adds exactly that
//      doc-proven _CID. Whether the generic inbox driver tolerates
//      the MSM SDCC register/clock behavior needs a device test;
//      that risk is recorded, not solved, here.
//
// Insert inside \_SB (or at DefinitionBlock root; absolute path).
Scope (\_SB.SDC2)
{
    Name (_CID, "PNP0D40")
}
