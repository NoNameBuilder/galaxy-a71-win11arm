// Phase-AUDIOSTK fragment: SPK1/audio _DEP completeness — NEGATIVE
// (zero-scope, no DSL change). This file intentionally defines no
// device, scope, name or method. Evidence: acpi/AUDIOSTK-AUDIT.md;
// proof: scripts/test-audiostk.py (seed: deleted _DEP target FAILs).
//
// Verdict: no proven missing _DEP breaks binding in merged8.
//   - \_SB.SPK1 (merged8:906-945) ALREADY emits
//     _DEP {\_SB.GIO0, \_SB.I2C1} (merged8:911-915), exactly the two
//     _CRS producer devices (I2cSerialBusV2 on \\_SB.I2C1, GpioInt/
//     GpioIo on \\_SB.GIO0). Both targets resolve exactly once.
//   - tas256X_win is a standalone SPB client: it binds ACPI\TAS256X,
//     parses I2C+IRQ from _CRS (TASWIN-AUDIT OnPrepareHardware) and
//     powers the amp at D0 without any AUDD/ARPD/AFT1 parent.
//     Adding \_SB.ADSP.ADCM.AUDD (absent by design) or AFT1 to _DEP
//     would make the dependency unsatisfiable and block enumeration.
//   - ARPD _DEP {\_SB.ADSP, \_SB.ARPC} already sufficient; AUDS
//     header-only (no _DEP) is sister form; AUDD/AFT1 ACPI absence
//     is harmless (driver-created PDOs / optional AudFilter).
// No replacement SPK1 scope is wanted. Do not add AUDD/ARPD/AFT1 to
// SPK1 _DEP without new on-device evidence that binding, not stream
// routing, fails.
