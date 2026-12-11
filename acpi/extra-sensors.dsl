// Phase-SENSORS fragment: ZERO-SCOPE NEGATIVE for A71 (SM7150)
// sensor-hub ACPI devices beyond SEN2. NO Device() is emitted here.
// Evidence: acpi/SENSORS-AUDIT.md; harness: scripts/test-sensors-acpi.py.
// Do NOT add devices from this file at merged7; it is a comment-only
// regression guard. If a future Windows per-chip sensor INF appears,
// revisit with that INF's HID (see audit "revisit trigger").
//
// Why zero devices (one line per candidate; full proof in audit):
//   SEN2          ALREADY-IN-MERGED6 (QCOM149F/_CID QCOM146C, full
//                 sister _DEP {IPC0,ADSP,ARPC}, no _CRS) -- not re-added.
//   accel/gyro/mag NEGATIVE-SSC-HOSTED: no AP DT chip node (mainline
//                 sm7150.dtsi + a715f and stock overlay r07 all 0 hits
//                 for lsm6/bmi/bma/mpu/accel/gyro/magnet), no sister
//                 ACPI device, no per-chip Moorea INF HID. Moorea
//                 qcSensors7150.inf registers virtual sensors
//                 "accel","gyro","mag" (etc.) under the single SEN2
//                 endpoint via libadsprpc.dll FastRPC to ADSP.
//   a96t3x6@21 / a96t3x6_sub@20 (ABOV proximity/light, stock overlay
//                 r07 i2c-gpio bus i2c@17 cell-index 0x11, reg 0x21/0x20)
//                 NEGATIVE-NO-WINDOWS-DRIVER: AP-visible I2C chips, but
//                 0 sister ALS/proximity ACPI devices and 0 Moorea INFs
//                 bind any HID for them (token A96T = 0/109 INFs).
//                 "ambient_light"/"proximity" exist only as SEN2
//                 virtuals; whether A71 ADSP SSC firmware populates
//                 them from this AP-bus chip is unproven (audit risk).
//   hall (TLMM91) / certify_hall (TLMM93)
//                 NEGATIVE-NO-WINDOWS-DRIVER: GPIO keys in both DTs,
//                 no sister hall ACPI device, no INF; "lid_angle"
//                 virtual under SEN2 is the only Windows surface.
//   barometer     NEGATIVE-NO-DT-CHIP: 0 DT hits, and "pressure" is
//                 absent from the active REGISTERED_SENSORS list
//                 (qcSensors7150.inf:94; it appears only in the :95
//                 comment complete-list). No chip + no registration.
//
// Sister proof (Silicium-ACPI@d95abf4, both DSDTs): the complete
// sensor-name set is {SEN2} only -- surya:42221 QCOM149F/QCOM146C,
// a52q:53034 QCOM089F/QCOM086C. Zero SNS*/SHUB*/ALS*/ACC*/GYR* devices
// in either sister (acpi/devicegap-fixture.json machine parse in
// harness). SEN2 has no _CRS in either sister, hence no _CRS exists
// to DT-trace for any sensor device; harness _CRS-subset check is
// vacuous over this fragment and asserts SEN2-in-merged6 has none.
Scope (\_SB)
{
    // Intentionally empty: zero-scope negative (see header).
}
