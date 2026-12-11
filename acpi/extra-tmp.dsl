// Phase-tmp fragment: real _TMP bodies for A71 thermal zones.
// RESULT: NEGATIVE — zero methods added. This file intentionally
// contains no Scope blocks (same precedent as acpi/extra-power.dsl).
// See acpi/TMP-AUDIT.md for the full search log and verdict.
//
// Why no body is emitted:
//
//   1. No public WoA ACPI source defines _TMP for a Qualcomm
//      thermal zone. Exhaustive grep (scripts/test-tmp-path.py,
//      logs/phase-tmp-pyharness.log) over Silicium-ACPI @d95abf4
//      (185 .dsl/.asl files, all platforms + Silicon/Qualcomm
//      Moorea common + Common/) finds _TMP = 0 hits, ADCTM = 0,
//      TSENS = 0 in ASL, while ThermalZone = 491 and _PSV = 919
//      hits prove the corpus really contains thermal zones.
//      Moorea BSP windows_silicon_qcom_moorea @3a2f39b ships
//      0 .asl/.dsl files at all (INFs + binaries only). Every
//      sister zone carries trips (_PSV/_TSP/_TC1/_TC2/_CRT via
//      PEP0.THTZ) and no temperature-read method: temp delivery
//      is qcpep-driver private, not ASL.
//
//   2. extra-pep0.dsl exposes no temperature-read op to call:
//      PEP0 _CRS carries only wake IRQs (tsens uplow/critical
//      538-541, LMH 64/65), THTZ is the trip get/set callback
//      (Arg0 = TZ number, Notify 0x81 on set), INTR/STND/DPRF/
//      DMRF/MPRF/MMRF are stubs, and there is no FLD0/ABD field
//      in this base. A body reading tsens MMIO (0x0c263000 /
//      0x0c265000) or ADC-TM5 over SPMI would be invented
//      semantics, with invented register offsets, scaling and
//      valid-bit handling — rejected here, per THERMAL-AUDIT.
//
//   3. The hardware blocks exist in DT (tsens0/tsens1 in
//      sm7150.dtsi, ADC-TM5 in pm6150.dtsi/pm6150l.dtsi, LMH in
//      sm7150.dtsi) and qcpep7150.sys evidently reads TSENS
//      itself out-of-band (internal Tsens_GetTemp strings), but
//      no shipped artifact names the ASL-to-qcpep call, the
//      TZ-number-to-sensor-channel map for _TMP, or any IOCTL.
//
// The 7 zones in acpi/extra-thermal.dsl therefore keep their
// stub _TMP bodies returning Zero. That is NOT thermal
// protection: OSPM sees 0 K, no passive/critical trip can fire
// from temperature, and Windows throttling via PEP stays dead
// until real bodies land (TMP-AUDIT.md safety note).
//
// Compile-checked by scripts/test-tmp-path.py (merged copy in
// tmp/phase-tmp/). Revisit only when qcpep7150 source/header
// (or a stock A71 ACPI dump with a real _TMP body) names the
// temperature-read op; then copy that body per zone under
// Scope (\_SB.TZx) for TZ1/TZ3/TZ5/TZ9/TZ15/TZ18/TZ40.
