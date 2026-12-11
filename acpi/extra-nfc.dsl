// Phase-nfc fragment: NFC controller for Galaxy A71.
// RESULT: zero devices added (NEGATIVE). This file intentionally
// contains no Scope/Device/_CRS. See acpi/NFC-AUDIT.md and
// scripts/test-nfc-acpi.py for the exhaustive proof.
//
// Gates that failed (all must pass to ship NFCD):
//   1. Driver gate: Moorea BSP windows_silicon_qcom_moorea
//      @3a2f39b (109 INFs, 120 normalized ACPI HIDs) has no
//      NFC/NCI/NXP INF: NXP1001, ACPINXP1001, NFC, pn547,
//      qcnfc, nq-nci = 0 hits in every INF (NCI substring hits
//      are "Dependencies" only). BSP README lists NFC under
//      "Currently non functional chipset features". The sister
//      surya HID NXP1001 therefore binds nothing in Windows.
//   2. Controller gate: surya NFCD (_HID NXP1001) attaches to
//      \_SB.IC10 (0xA8C000). A71 SE2 NFC bus is \_SB.I2C3 in
//      merged5 (0x888000, IRQ635). Verbatim sister copy would
//      put the chip on the wrong GENI SE; retargeting is an
//      A71 invention, not a sister trace.
//   3. Resource gate: surya _CRS/NFCP/NFCF pins 37/12/36 and
//      addr 0x28 match A71 stock nq@28 exactly, but NFCS pin
//      0x16 (22) is in no A71 DT NFC node, and A71 has two
//      populations sharing 37/12/36: nq@28 (0x28, clkreq31,
//      esepwr94) vs pn547@2B (0x2B, clk_req31, pwr_req94,
//      pvdd65). Picking one addr/extras silently is forbidden.
//   4. Sister gate: a52q (Samsung SM7150-class sister) has no
//      NFCD/NXP1001 at all (0 hits); surya-only, not common.
//
// Revisit only when: an INF binding the chosen HID is found
// and staged, the per-unit population (nq@28 vs pn547@2B) is
// resolved for the target unit, and the NFCS pin22 + SE2
// controller retarget are driver-traced. Until then NFC is
// expected dead in Windows; merged6 must not add NFCD.
