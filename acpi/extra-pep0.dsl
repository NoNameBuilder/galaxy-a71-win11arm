// Phase-pep0 fragment: PEP0 + PMIC/SPMI + CPU _LPI for A71.
// Insert at DefinitionBlock level in a71.dsl (after the \_SB scope,
// before the final '}') — see acpi/PEP0-AUDIT.md.
// Compile-checked by scripts/test-pep0-acpi.py (merged copy in
// tmp/phase-pep0/). Every value traces to PEP0-AUDIT.md; honest
// stubs are marked TODO. No charger control methods (out of scope).
//
// Shapes: sister DSDTs Silicium-ACPI@d95abf4 surya (SM7125, Moorea
// 14xx HID set) + a52q (SM7125, 08xx HID set). Moorea7150 INFs bind
// the 14xx/plain HIDs, so 14xx values are used. _LPI latencies are
// A71 DT values (android sdmmagpie-pm.dtsi), not sister copies.
// TODO(phase4): TZ thermal zones + THTZ body (needs A71 sensor
// mapping), INTR/STND real bodies, DPRF/DMRF/MPRF/MMRF external
// values (DPP0/MPP0 live in a sister SSDT, absent here), ABD device
// + PEP0 FLD0 field, SYSM/CLUS container _LPI (needs CPU hierarchy
// restructure owned by the a71-perfect lane). Overlap with
// acpi/a71-perfect.dsl is mapped in PEP0-AUDIT.md: do not merge
// both into one DSDT without dropping the duplicated scopes.
Scope (\_SB)
{
    // PEP0 completion methods (device stub lives in a71.dsl).
    Scope (\_SB.PEP0)
    {
        Name (_DEP, Package (One) { \_SB.PMIC })
        Method (_SUB, 0, NotSerialized)
        {
            If ((\_SB.PSUB == "SEC07150"))
            {
                Return ("SEC07150")
            }
            Return (\_SB.PSUB)
        }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Level, ActiveHigh, ExclusiveAndWake, ,, ) { 538 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, ExclusiveAndWake, ,, ) { 540 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, ExclusiveAndWake, ,, ) { 539 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, ExclusiveAndWake, ,, ) { 541 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 37 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 421 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 64 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 65 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 613 }
            })
            Return (RBUF)
        }
        Method (GEPT, 0, NotSerialized)
        {
            Name (BUFF, Buffer (0x04) {})
            CreateByteField (BUFF, Zero, STAT)
            CreateWordField (BUFF, 0x02, DATA)
            DATA = One
            Return (DATA)
        }
        Name (ROST, Zero)
        Method (NPUR, 1, NotSerialized)
        {
            \_SB.AGR0._PUR [One] = Arg0
            Notify (\_SB.AGR0, 0x80)
        }
        // TODO(phase4): INTR real package (sister addresses are
        // SM7125 peripheral map, semantics driver-private).
        Method (INTR, 0, NotSerialized) { Return (Zero) }
        // TODO(phase4): STND real list (sister STNX names DM*/XM*
        // dummy domains; no such devices in a71.dsl).
        Method (STND, 0, NotSerialized) { Return (Zero) }
        Method (CTPM, 0, NotSerialized)
        {
            Name (CTPN, Package (0x02) { "CORE_TOPOLOGY", 0x08 })
            Return (CTPN)
        }
        Name (DCVS, Zero)
        Method (PGDS, 0, NotSerialized) { Return (DCVS) }
        // PEP regulator/clock resource IDs (RPMH strings, no
        // voltages in ACPI: sisters have no regulator
        // PowerResources). Surya list + LDO6_A (present in A71
        // DT). a52q-only LDO*_P / FIXED_VREG1 excluded: A71 DT
        // has no third PMIC. See PEP0-AUDIT.md regulator table.
        Name (PPPP, Package (0x34)
        {
            Package (0x01) { "PPP_RESOURCE_ID_SMPS1_A" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS2_A" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS3_A" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS4_A" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS5_A" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS1_C" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS2_C" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS7_C" },
            Package (0x01) { "PPP_RESOURCE_ID_SMPS8_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO1_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO2_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO3_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO4_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO5_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO6_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO7_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO8_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO9_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO10_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO11_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO12_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO13_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO14_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO15_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO16_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO17_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO18_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO19_A" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO1_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO2_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO3_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO4_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO5_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO6_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO7_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO8_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO9_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO10_C" },
            Package (0x01) { "PPP_RESOURCE_ID_LDO11_C" },
            Package (0x01) { "PPP_RESOURCE_ID_CXO_BUFFERS_BBCLK1_A" },
            Package (0x01) { "PPP_RESOURCE_ID_CXO_BUFFERS_BBCLK2_A" },
            Package (0x01) { "PPP_RESOURCE_ID_CXO_BUFFERS_BBCLK3_A" },
            Package (0x01) { "PPP_RESOURCE_ID_CXO_BUFFERS_DIVCLK1_A" },
            Package (0x01) { "PPP_RESOURCE_ID_CXO_BUFFERS_DIVCLK2_A" },
            Package (0x01) { "PPP_RESOURCE_ID_CXO_BUFFERS_DIVCLK1_C" },
            Package (0x01) { "PPP_RESOURCE_ID_BUCK_BOOST1_C" },
            Package (0x01) { "PPP_RESOURCE_ID_PMIC_GPIO_DV1" },
            Package (0x01) { "PPP_RESOURCE_ID_PMIC_GPIO_DV2" },
            Package (0x01) { "PPP_RESOURCE_ID_PMIC_GPIO_DV3" },
            Package (0x01) { "PPP_RESOURCE_ID_TLMM_GPIO_DV1" },
            Package (0x01) { "PPP_RESOURCE_ID_TLMM_GPIO_DV2" },
            Package (0x01) { "PPP_RESOURCE_ID_TLMM_GPIO_DV3" }
        })
        Method (PPPM, 0, NotSerialized) { Return (PPPP) }
        Name (PRRP, Package (0x1B)
        {
            "PPP_RESOURCE_RANGE_INFO_SMPS_A",
            "PPP_RESOURCE_ID_SMPS1_A",
            "PPP_RESOURCE_ID_SMPS5_A",
            "PPP_RESOURCE_RANGE_INFO_SMPS_C",
            "PPP_RESOURCE_ID_SMPS1_C",
            "PPP_RESOURCE_ID_SMPS8_C",
            "PPP_RESOURCE_RANGE_INFO_LDO_A",
            "PPP_RESOURCE_ID_LDO1_A",
            "PPP_RESOURCE_ID_LDO19_A",
            "PPP_RESOURCE_RANGE_INFO_LDO_C",
            "PPP_RESOURCE_ID_LDO1_C",
            "PPP_RESOURCE_ID_LDO11_C",
            "PPP_RESOURCE_RANGE_INFO_CXO_BUFFERS_A",
            "PPP_RESOURCE_ID_CXO_BUFFERS_BBCLK1_A",
            "PPP_RESOURCE_ID_CXO_BUFFERS_DIVCLK2_A",
            "PPP_RESOURCE_RANGE_INFO_CXO_BUFFERS_C",
            "PPP_RESOURCE_ID_CXO_BUFFERS_DIVCLK1_C",
            "PPP_RESOURCE_ID_CXO_BUFFERS_DIVCLK1_C",
            "PPP_RESOURCE_RANGE_INFO_BUCK_BOOST_C",
            "PPP_RESOURCE_ID_BUCK_BOOST1_C",
            "PPP_RESOURCE_ID_BUCK_BOOST1_C",
            "PPP_RESOURCE_RANGE_INFO_PMIC_GPIO_DV",
            "PPP_RESOURCE_ID_PMIC_GPIO_DV1",
            "PPP_RESOURCE_ID_PMIC_GPIO_DV3",
            "PPP_RESOURCE_RANGE_INFO_TLMM_GPIO_DV",
            "PPP_RESOURCE_ID_TLMM_GPIO_DV1",
            "PPP_RESOURCE_ID_TLMM_GPIO_DV3"
        })
        Method (PPRR, 0, NotSerialized) { Return (PRRP) }
        Name (FPDP, Zero)
        Method (FPMD, 0, NotSerialized) { Return (FPDP) }
        // TODO(phase4): DPRF/DMRF/MPRF/MMRF return sister SSDT
        // values DPP0/DPP1/MPP0/MPP1; no source in a71.dsl.
        Method (DPRF, 0, NotSerialized) { Return (Zero) }
        Method (DMRF, 0, NotSerialized) { Return (Zero) }
        Method (MPRF, 0, NotSerialized) { Return (Zero) }
        Method (MMRF, 0, NotSerialized) { Return (Zero) }
        // TODO(phase4): THTZ real body needs \_SB.TZ* ThermalZone
        // devices (absent phase-2; sensor mapping is Samsung
        // firmware table, see PEP0-AUDIT.md). 0xFFFF is the
        // sister unknown-zone sentinel.
        Method (THTZ, 4, NotSerialized) { Return (0xFFFF) }
        // TODO(phase4): PEP0 Field FLD0 over \_SB.ABD.ROP1 needs
        // ABD device (QCOM1427, qcabd7150); not added here.
    }

    // SPMI arbiter completion (device stub in a71.dsl).
    Scope (\_SB.SPMI)
    {
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x0C400000, 0x02800000)
            })
            Return (RBUF)
        }
        Method (CONF, 0, NotSerialized)
        {
            Name (XBUF, Buffer (0x1A)
            {
                0x00, 0x01, 0x01, 0x01, 0xFF, 0x00, 0x02, 0x00,
                0x0A, 0x07, 0x04, 0x07, 0x01, 0xFF, 0x10, 0x01,
                0x00, 0x01, 0x0C, 0x40, 0x00, 0x00, 0x02, 0x80,
                0x00, 0x00
            })
            Return (XBUF)
        }
    }

    // PMIC config: LSIDs {0,1}=PM6150, {4,5}=PM6150L in A71 DT.
    Scope (\_SB.PMIC)
    {
        Method (PMCF, 0, NotSerialized)
        {
            Name (CFG0, Package (0x04)
            {
                0x03,
                Package (0x02) { Zero, One },
                Package (0x02) { 0x10, 0x10 },
                Package (0x02) { 0x04, 0x05 }
            })
            Return (CFG0)
        }
    }

    // PMIC GPIO controller (PM6150L). IRQ 0x201 = SPI481+32,
    // the SPMI arbiter periph irq in sm7150.dtsi.
    Scope (\_SB.PM01)
    {
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Level, ActiveHigh, Shared, ,, )
                { 0x201 }
            })
            Return (RBUF)
        }
        Method (_DSM, 4, NotSerialized)
        {
            If ((Arg0 == ToUUID ("4f248f40-d5e2-499f-834c-27758ea1cd3f")))
            {
                If ((Arg2 == Zero))
                {
                    Return (Buffer (One) { 0x03 })
                }
                ElseIf ((Arg2 == One))
                {
                    Return (Package (0x02) { Zero, One })
                }
            }
            Return (Buffer (One) { 0x00 })
        }
    }

    // PMIC apps (PMAP). Base device lacks _STA; sisters carry it.
    // _DEP stays base {PMIC}: sister ABD entry needs ABD device.
    Scope (\_SB.PMAP)
    {
        Method (_STA, 0, NotSerialized) { Return (0x0B) }
        Method (GEPT, 0, NotSerialized)
        {
            Name (BUFF, Buffer (0x04) {})
            CreateByteField (BUFF, Zero, STAT)
            CreateWordField (BUFF, 0x02, DATA)
            DATA = 0x02
            Return (DATA)
        }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, Buffer (0x02) { 0x79, 0x00 })
            Return (RBUF)
        }
    }

    // Processor aggregator (sister pattern, both sisters
    // identical). _OST feeds PEP0.ROST defined above.
    Device (AGR0)
    {
        Name (_HID, "ACPI000C")
        Name (_PUR, Package (0x02) { One, Zero })
        Method (_OST, 3, NotSerialized) { \_SB.PEP0.ROST = Arg2 }
    }

    // CPU _LPI: C1/C3/C4 per cluster. MinResidency = DT
    // min-residency-us, WakeLatency = DT exit-latency-us
    // (sdmmagpie-pm.dtsi; mainline sm7150.dtsi has no idle
    // states). Entry FFixedHW addresses are the sister pattern
    // (WFI sentinel / PSCI state in low bits). Sister C2
    // (400/100, mode 2) excluded: no DT level traces it.
    // CPU0-5 = Silver (DT pm-cpu@0), CPU6-7 = Gold (pm-cpu@1).
    Scope (\_SB.CPU0)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 60, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver0.C1" },
            Package (0x0A) { 1774, 901, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver0.C3" },
            Package (0x0A) { 4001, 915, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver0.C4" }
        })
    }
    Scope (\_SB.CPU1)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 60, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver1.C1" },
            Package (0x0A) { 1774, 901, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver1.C3" },
            Package (0x0A) { 4001, 915, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver1.C4" }
        })
    }
    Scope (\_SB.CPU2)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 60, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver2.C1" },
            Package (0x0A) { 1774, 901, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver2.C3" },
            Package (0x0A) { 4001, 915, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver2.C4" }
        })
    }
    Scope (\_SB.CPU3)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 60, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver3.C1" },
            Package (0x0A) { 1774, 901, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver3.C3" },
            Package (0x0A) { 4001, 915, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver3.C4" }
        })
    }
    Scope (\_SB.CPU4)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 60, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver4.C1" },
            Package (0x0A) { 1774, 901, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver4.C3" },
            Package (0x0A) { 4001, 915, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver4.C4" }
        })
    }
    Scope (\_SB.CPU5)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 60, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver5.C1" },
            Package (0x0A) { 1774, 901, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver5.C3" },
            Package (0x0A) { 4001, 915, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoSilver5.C4" }
        })
    }
    Scope (\_SB.CPU6)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 66, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoGold0.C1" },
            Package (0x0A) { 2207, 1244, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoGold0.C3" },
            Package (0x0A) { 5555, 1854, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoGold0.C4" }
        })
    }
    Scope (\_SB.CPU7)
    {
        Name (_LPI, Package (0x06)
        {
            Zero, Zero, 0x03,
            Package (0x0A) { 121, 66, One, Zero, Zero, Zero,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x00000000FFFFFFFF, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoGold1.C1" },
            Package (0x0A) { 2207, 1244, One, One, Zero, One,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000003, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoGold1.C3" },
            Package (0x0A) { 5555, 1854, One, One, Zero, 0x02,
                ResourceTemplate () { Register (FFixedHW, 0x20, 0x00, 0x0000000040000004, 0x03,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                ResourceTemplate () { Register (SystemMemory, 0x00, 0x00, 0x0000000000000000,) },
                "KryoGold1.C4" }
        })
    }
}
