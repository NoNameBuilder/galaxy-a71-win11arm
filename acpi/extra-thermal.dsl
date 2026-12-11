// Phase-thermal fragment: TZ thermal zones for A71 (SM7150).
// Insert at DefinitionBlock level in a71.dsl (after the \_SB scope,
// before the final '}'), after extra-pep0.dsl — see
// acpi/THERMAL-AUDIT.md for integration recipe and per-zone verdicts.
// Compile-checked by scripts/test-thermal-acpi.py (merged copy in
// tmp/phase-thermal/). Every trip constant traces to the A71 DT
// (sm7150-samsung-a71.dts thermal_zones); conversion rule in audit.
//
// Shapes: sister DSDTs Silicium-ACPI@d95abf4 surya (SM7125, QCOM14xx
// HIDs) + a52q (SM7125, QCOM08xx HIDs): ThermalZone TZx under \_SB
// with _HID/_UID/_TZD, TPSV Name + _PSV, _TZP=0, _DEP {PEP0}.
// Moorea7150 INFs bind the 14xx set, so surya HIDs are used.
// Neither sister has _TMP (0 hits) or _DSD sensor packages: temp
// delivery is qcpep-driver private (PEP0.THTZ get/set callback).
// All zones below are therefore STUB-DATA-ONLY: _TMP stub returns
// Zero (TODO phase4, needs qcpep7150 semantics + Samsung
// sensor->zone table). _TC1/_TC2/_TSP/_MTL/_CRT omitted: sister
// values are IDP constants with no A71 DT trace (DT hysteresis /
// polling-delay units do not map to TTC/TTSP without driver docs).
// TPSV = converted FIRST passive trip of the DTZONE zone (audit
// conversion: tenthsK = millicelsius/100 + 2730, whole degC only).
Scope (\_SB)
{
    // DTZONE cpu-0-0-thermal
    // Sister TZ1 (surya:42758): QCOM145C UID1, _TZD {PEP0}.
    // DT: tsens0/1, polling-passive 250, trips 110000/115000.
    ThermalZone (TZ1)
    {
        Name (_HID, "QCOM145C")
        Name (_UID, One)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x01) { \_SB.PEP0 })
        Name (TPSV, 0x0EF6)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ1.TPSV) }
        // TODO(phase4): _TMP real body needs qcpep private temp
        // delivery + Samsung sensor->zone table (see audit).
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }

    // DTZONE cpu-1-0-thermal
    // Sister TZ3 (surya:42819): QCOM145D UID1, _TZD {PEP0}.
    // DT: tsens0/9, polling-passive 250, trips 110000/115000.
    ThermalZone (TZ3)
    {
        Name (_HID, "QCOM145D")
        Name (_UID, One)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x01) { \_SB.PEP0 })
        Name (TPSV, 0x0EF6)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ3.TPSV) }
        // TODO(phase4): _TMP stub, see TZ1.
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }

    // DTZONE gpuss-0-thermal
    // Sister TZ5 (surya:42862): QCOM149D UID0, _TZD {GPU0}.
    // DT: tsens0/13, polling-passive 250, trips 95000/115000.
    // TPSV 0x0E60 equals sister value (95C in both sources).
    ThermalZone (TZ5)
    {
        Name (_HID, "QCOM149D")
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x01) { \_SB.GPU0 })
        Name (TPSV, 0x0E60)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ5.TPSV) }
        // TODO(phase4): _TMP stub, see TZ1.
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }

    // DTZONE mdm-core-thermal
    // Sister TZ9 (surya:42946): QCOM149E UID0, _TZD {AMSS,MPTM}.
    // AMSS/MPTM absent from a71.dsl bases: _TZD downgraded to
    // {PEP0} (sister TZ1/TZ3 shape), flagged in audit.
    // DT: tsens1/6, trips 115000/125000.
    ThermalZone (TZ9)
    {
        Name (_HID, "QCOM149E")
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x01) { \_SB.PEP0 })
        Name (TPSV, 0x0F28)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ9.TPSV) }
        // TODO(phase4): _TMP stub, see TZ1.
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }

    // DTZONE cpuss-0-thermal
    // Sister TZ15 (surya:43001): QCOM1462 UID0, _TZD all CPUs
    // under SYSM.CLUS (absent here): flat \_SB.CPU0-7 substitute,
    // flagged ADAPT in audit. DT: tsens0/7, trips 115000/125000.
    ThermalZone (TZ15)
    {
        Name (_HID, "QCOM1462")
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x08)
        {
            \_SB.CPU0, \_SB.CPU1, \_SB.CPU2, \_SB.CPU3,
            \_SB.CPU4, \_SB.CPU5, \_SB.CPU6, \_SB.CPU7
        })
        Name (TPSV, 0x0F28)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ15.TPSV) }
        // TODO(phase4): _TMP stub, see TZ1.
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }

    // DTZONE cpuss-1-thermal
    // Sister TZ18 (surya:43156): QCOM1465 UID0, _TZD all CPUs:
    // flat substitute as TZ15. DT: tsens0/8, trips 115000/125000.
    ThermalZone (TZ18)
    {
        Name (_HID, "QCOM1465")
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x08)
        {
            \_SB.CPU0, \_SB.CPU1, \_SB.CPU2, \_SB.CPU3,
            \_SB.CPU4, \_SB.CPU5, \_SB.CPU6, \_SB.CPU7
        })
        Name (TPSV, 0x0F28)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ18.TPSV) }
        // TODO(phase4): _TMP stub, see TZ1.
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }

    // DTZONE cwlan-thermal
    // Sister TZ40 (surya:43297): QCOM144B UID0, _TZD {COEX}.
    // COEX absent from a71.dsl bases: _TZD downgraded to {PEP0}.
    // DT: tsens1/1, trips 115000/125000.
    ThermalZone (TZ40)
    {
        Name (_HID, "QCOM144B")
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Name (_TZD, Package (0x01) { \_SB.PEP0 })
        Name (TPSV, 0x0F28)
        Method (_PSV, 0, NotSerialized) { Return (\_SB.TZ40.TPSV) }
        // TODO(phase4): _TMP stub, see TZ1.
        Method (_TMP, 0, NotSerialized) { Return (Zero) }
        Name (_TZP, Zero)
        Method (_DEP, 0, NotSerialized)
        {
            Return (Package (0x01) { \_SB.PEP0 })
        }
    }
}
