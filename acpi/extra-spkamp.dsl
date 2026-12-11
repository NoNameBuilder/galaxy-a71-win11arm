// Phase-spkamp fragment: speaker amplifier SPK1 for A71 (SM7150).
// ZERO-SCOPE NEGATIVE. This file intentionally contains no device.
//
// Gate (all must hold to emit SPK1): a Windows INF binding the
// sister TAS256X HID exists in a WoA BSP, and an exact A71 DT
// resource trace exists. Evidence: acpi/SPKAMP-AUDIT.md;
// harness: scripts/test-spkamp.py; logs/phase-spkamp-*.log.
//
// INF hunt result: no INF for the TAS256X HID (nor TAS2562,
// TAS2521, CS35L41, WSA881 strings) in Moorea SM7150 BSP
// (109 INFs, Project-Aloha/windows_silicon_qcom_moorea
// 3a2f39bc), Lahaina SM8350 BSP (160 INFs,
// windows_silicon_qcom_lahaina_downstream ef400d18), or
// Atoll SM7125 BSP (55 INFs, Project-Aloha/Atoll-Drivers
// eb16012e, the surya sister driver set). Whole-tree binary
// grep for the TAS256 strings is also 0 in all three clones,
// and no tas-named file ships in any of them. The sister
// surya DSDT does carry a TAS256X device (Silicium-ACPI
// d95abf48, surya:41382), but nothing binds it on Windows
// either: surya Windows status marks speakers unsupported.
//
// A71 DT trace (for the record, not emitted): TI TAS2562 mono
// smart amp, single I2C address 0x4C on GENI SE0 (i2c0
// 0x0880000, 100 kHz stock), reset TLMM8 (shared with touch
// reset), IRQ TLMM89 (0x59), AFE port 0x1002 SECONDARY MI2S.
// Sister surya resources (dual address 0x4C/0x4D, GpioInt
// pins 91 and 8, controller IC10) do not trace to A71: pin
// 91 is the A71 hall sensor, address 0x4D is absent, and
// the A71 SE0 controller in merged7 is the I2C1 device.
//
// Consequence: speaker stays silent in Windows until a TI
// TAS2562-class Windows driver exists. The speaker endpoint
// may still enumerate behind the AUDD miniport PDO, but amp
// reset/register programming has no driver. BT and USB
// audio do not depend on this chip and are unaffected.
//
// merged8 note: add nothing from this file. Revisit only
// when a TAS256X-binding Windows INF is found; the retarget
// values above are recorded in SPKAMP-AUDIT.md.
