// Corrected DSDT for Samsung Galaxy A71 (SM-A715F, SM7150).
// Copy of phase-2 acpi/a71.dsl with proven fixes only; see
// acpi/PERFECT-AUDIT.md for line-by-line old vs perfect + sources.
// Primary evidence: stock live FDT (hakios tmp/live.dts), mainline
// sm7150.dtsi / pm6150(+l).dtsi, stock overlay r07, Silicium-ACPI
// surya (SM7125) + a52q (SM7325) pattern DSDTs, Moorea BSP INFs.
// Touch, charger/fuel-gauge, GPU accel, camera, audio, sensors,
// fingerprint children: deliberately absent (conflicts preserved).
// PSUB choice: "SEC07150" (SEC + SM7150 family suffix, cf. IDP07150 /
// QRD07150 / IDP07180 on sisters). Moorea INF patch adds SUBSYS_SEC07150.
DefinitionBlock ("", "DSDT", 2, "QCOMM ", "SDM7150 ", 0x00000003)
{
    Scope (\_SB)
    {
        Name (PSUB, "SEC07150")
        Name (SVMJ, 0xFFFF)

        // Power Episode. Honest stub: HID/CID + _SUB + wakeup _CRS +
        // GEPT/ROST only. Sister thermal/power method bodies (THTZ,
        // INTR, PGDS, CxMD...) encode IDP reference tables and the
        // SYSM/CLUS CPU hierarchy; not transferred (PERFECT-AUDIT.md).
        // _CRS IRQs are SM7150 dtsi lines (see PERFECT-AUDIT.md).
        Device (PEP0)
        {
            Name (_HID, "QCOM1419")
            Name (_CID, "PNP0D80")
            Method (_SUB, 0, NotSerialized) { Return (\_SB.PSUB) }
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
                })
                Return (RBUF)
            }
            Method (GEPT, 0, NotSerialized)
            {
                Return (One)
            }
            Name (ROST, Zero)
        }

        Device (ABD)
        {
            Name (_DEP, Package (One)  // _DEP: Dependencies
            {
                \_SB.PEP0
            })
            Name (_HID, "QCOM1427")  // _HID: Hardware ID
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)  // _UID: Unique ID
            OperationRegion (ROP1, GenericSerialBus, Zero, 0x0100)
            Name (AVBL, Zero)
            Method (_REG, 2, NotSerialized)  // _REG: Region Availability
            {
                If ((Arg0 == 0x09))
                {
                    AVBL = Arg1
                }
            }
        }

        Device (SPMI)
        {
            Name (_HID, "QCOM140C")
            Name (_CID, "PNP0CA2")
            Name (_UID, One)
            Name (_CCA, Zero)
            // Arbiter window: surya/a52q _CRS + CONF verbatim (identical
            // on SM7125/SM7325). All SM7150 dtsi arbiter regs
            // (core 0xC440000, chnls 0xC600000, obsrvr 0xE600000,
            // intr 0xE700000, cnfg 0xC40A000) lie inside this window.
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
                                /* 0000 */  0x00, 0x01, 0x01, 0x01, 0xFF, 0x00, 0x02, 0x00,  // ........
                                /* 0008 */  0x0A, 0x07, 0x04, 0x07, 0x01, 0xFF, 0x10, 0x01,  // ........
                                /* 0010 */  0x00, 0x01, 0x0C, 0x40, 0x00, 0x00, 0x02, 0x80,  // ...@....
                                /* 0018 */  0x00, 0x00                                       // ..
                            })
                            Return (XBUF) /* \_SB_.SPMI.CONF.XBUF */
                        }
        }

        Device (SCM0)
        {
            Name (_HID, "QCOM140B")
            Name (_UID, Zero)
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        Device (PMIC)
        {
            Name (_DEP, Package (One) { \_SB.SPMI })
            Name (_HID, "QCOM142E")
            Name (_CID, "PNP0CA3")
            Alias (\_SB.PSUB, _SUB)
            Method (_STA, 0, NotSerialized) { Return (0x0B) }
            Method (PMCF, 0, NotSerialized)
            {
            Name (CFG0, Package (0x04)
            {
            0x03,
            Package (0x02)
            {
            Zero,
            One
            },

            Package (0x02)
            {
            0x10,
            0x10
            },

            Package (0x02)
            {
            0x04,
            0x05
            }
            })
            Return (CFG0) /* \_SB_.PMIC.PMCF.CFG0 */
            }
        }

        // PMIC GPIO controller (PM6150L). _CRS IRQ omitted: A71 dtsi
        // gives no standalone GIC line for it (SPMI peripheral IRQ).
        Device (PM01)
        {
            Name (_HID, "QCOM1430")
            Name (_UID, One)
            Alias (\_SB.PSUB, _SUB)
            Name (_DEP, Package (One) { \_SB.PMIC })
            Method (_STA, 0, NotSerialized) { Return (0x0B) }
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Shared, ,, )
                    {
                        0x00000201,
                    }
                })
                Return (RBUF) /* \_SB_.PM01._CRS.RBUF */
            }
            Method (_DSM, 4, NotSerialized)
            {
                If ((Arg0 == ToUUID ("4f248f40-d5e2-499f-834c-27758ea1cd3f")))
                {
                    If ((Arg2 == Zero)) { Return (Buffer (One) { 0x03 }) }
                    ElseIf ((Arg2 == One)) { Return (Package (0x02) { Zero, One }) }
                }
                Return (Buffer (One) { 0x00 })
            }
        }

        Device (PMAP)
        {
            Name (_HID, "QCOM142F")
            Alias (\_SB.PSUB, _SUB)
            Name (_DEP, Package (0x03) { \_SB.PMIC, \_SB.ABD, \_SB.SCM0 })
            Method (_STA, 0, NotSerialized) { Return (0x0B) }
            Method (GEPT, 0, NotSerialized)
            {
                Return (0x02) /* \_SB_.PMAP.GEPT.DATA */
            }
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (RBUF, Buffer (0x02)
                {
                     0x79, 0x00                                       // y.
                })
                Return (RBUF) /* \_SB_.PMAP._CRS.RBUF */
            }        }

        Device (PRTC)
        {
            Name (_HID, "ACPI000E" /* Time and Alarm Device */)  // _HID: Hardware ID
            Name (_DEP, Package (0x01)  // _DEP: Dependencies
            {
                \_SB.PMAP
            })
            Method (_STA, 0, NotSerialized)  // _STA: Status
            {
                Return (0x0B)
            }

            Method (_GCP, 0, NotSerialized)  // _GCP: Get Capabilities
            {
                Return (0x04)
            }

            Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)
            {
                Connection (
                    I2cSerialBusV2 (0x0002, ControllerInitiated, 0x00000000,
                        AddressingMode7Bit, "\\_SB.ABD",
                        0x00, ResourceConsumer, , Exclusive,
                        )
                ), 
                AccessAs (BufferAcc, AttribRawBytes (0x18)), 
                FLD0,   192
            }

            Method (_GRT, 0, NotSerialized)  // _GRT: Get Real Time
            {
                Name (BUFF, Buffer (0x1A){})
                CreateField (BUFF, 0x10, 0x80, TME1)
                CreateField (BUFF, 0x90, 0x20, ACT1)
                CreateField (BUFF, 0xB0, 0x20, ACW1)
                BUFF = FLD0 /* \_SB_.PRTC.FLD0 */
                Return (TME1) /* \_SB_.PRTC._GRT.TME1 */
            }

            Method (_SRT, 1, NotSerialized)  // _SRT: Set Real Time
            {
                Name (BUFF, Buffer (0x32){})
                CreateByteField (BUFF, Zero, STAT)
                CreateField (BUFF, 0x10, 0x80, TME1)
                CreateField (BUFF, 0x90, 0x20, ACT1)
                CreateField (BUFF, 0xB0, 0x20, ACW1)
                ACT1 = Zero
                TME1 = Arg0
                ACW1 = Zero
                BUFF = FLD0 = BUFF /* \_SB_.PRTC._SRT.BUFF */
                If ((STAT != Zero))
                {
                    Return (One)
                }

                Return (Zero)
            }
        }

        // TLMM GPIO controller. Base/len from stock live FDT
        // (pinctrl@3400000 reg 0x3400000/0xDC2000, SPI208); the old
        // 0x03500000/0x300000 came from mainline sm7150.dtsi west
        // bank and does not match stock A71 hardware. Sister extra
        // IRQs/_AEI pin117 are SM7125/SM7325 wake routing, omitted.
        Device (GIO0)
        {
            Name (_HID, "QCOM140D")
            Name (_UID, Zero)
            Alias (\_SB.PSUB, _SUB)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x03400000, 0x00DC2000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Shared, ,, )
                    { 240 }
                })
                Return (RBUF)
            }
            Method (OFNI, 0, NotSerialized)
            {
                Name (RBUF, Buffer (0x02) { "w" })
                Return (RBUF)
            }
        }

        // APPS SMMU (single instance on SM7150; surya MMU1 is SM7125-only).
        Device (MMU0)
        {
            Name (_HID, "QCOM1409")
            Name (_UID, Zero)
            Alias (\_SB.PSUB, _SUB)
            Alias (\_SB.SVMJ, _HRV)
            Name (_DEP, Package (One) { \_SB.PEP0 })
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x15000000, 0x00100000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 97 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 128 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 129 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 130 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 131 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 132 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 133 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 134 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 135 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 136 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 137 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 138 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 139 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 140 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 141 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 142 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 143 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 144 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 145 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 146 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 147 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 148 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 149 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 150 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 213 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 214 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 215 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 216 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 217 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 218 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 219 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 220 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 221 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 222 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 223 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 224 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 347 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 348 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 349 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 350 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 351 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 352 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 353 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 354 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 355 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 356 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 357 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 358 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 359 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 360 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 361 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 362 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 363 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 364 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 365 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 366 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 367 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 368 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 369 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 370 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 371 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 372 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 373 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 374 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 375 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 430 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 431 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 432 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 433 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 434 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 435 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 436 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 437 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 438 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 439 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 440 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 441 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 442 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 443 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 444 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 445 }
                })
                Return (RBUF)
            }
        }

        // Adreno SMMU (SM7150 dtsi adreno_smmu): surya MMU1 analog.
        Device (MMU1)
        {
            Name (_HID, "QCOM1409")
            Name (_UID, One)
            Alias (\_SB.PSUB, _SUB)
            Alias (\_SB.SVMJ, _HRV)
            Name (_DEP, Package (One) { \_SB.PEP0 })
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x05040000, 0x00010000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 261 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 263 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 396 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 397 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 398 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 399 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 400 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 401 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 402 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 403 }
                })
                Return (RBUF)
            }
        }

        // UFS host controller. Length 0x14000 mirrors surya/a52q (covers
        // HC + PHY aperture); dtsi splits HC 0x3000 @1D84000, PHY @1D87000.
        Device (UFS0)
        {
            Name (_DEP, Package (One) { \_SB.PEP0 })
            Name (_HID, "QCOM24A5")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x01D84000, 0x00014000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 297 }
                })
                Return (RBUF)
            }
            Device (DEV0)
            {
                Method (_ADR, 0, NotSerialized) { Return (0x08) }
                Method (_RMV, 0, NotSerialized) { Return (Zero) }
            }
        }

        // microSD (SDC2). Card-detect TLMM GPIO88 from A71 dts sdhc2 node.
        Device (SDC2)
        {
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.GIO0 })
            Name (_HID, "QCOM2466")
            Name (_UID, One)
            Name (_CCA, Zero)
            Alias (\_SB.PSUB, _SUB)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x08804000, 0x00001000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 236 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 254 }
                    GpioInt (Edge, ActiveHigh, Exclusive, PullDefault, 0x0000,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
                    { 88 }
                })
                Return (RBUF)
            }
            // _DIS/_SRS/_PRS dropped: optional methods; _DIS alone
            // triggered iasl 3141, _SRS alone triggers the _PRS half.
        }

        // Type-C UCSI stub so URS0 _DEP resolves (mirror surya UCS0).
        Device (UCS0)
        {
            Name (_HID, "QCOM14A9")
            Name (_DEP, Package (One) { \_SB.PEP0 })
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
        }

        // DWC3 USB controller (URS0) + host child (mirror surya/a52q).
        // A71 wiring is USB2-only (stock r06: maximum-speed high-speed,
        // QMP PHY disabled); controller enumeration unchanged.
        Device (URS0)
        {
            Name (_HID, "QCOM1497")
            Name (_CID, Package (0x02) { "PNP0CA1", "QCOMFFE1" })
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Name (_CCA, Zero)
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.UCS0 })
            Name (_CRS, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x0A600000, 0x000FFFFF)
            })
            Device (USB0)
            {
                Name (_ADR, Zero)
                Name (_S0W, 0x03)
                Name (_CRS, ResourceTemplate ()
                {
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Shared, ,, )
                    { 0xA5 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Shared, ,, )
                    { 0xA2 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, SharedAndWake, ,, )
                    { 0x206 }
                    Interrupt (ResourceConsumer, Edge, ActiveHigh, SharedAndWake, ,, )
                    { 0x208 }
                    Interrupt (ResourceConsumer, Edge, ActiveHigh, SharedAndWake, ,, )
                    { 0x209 }
                })
                Device (RHUB)
                {
                    Name (_ADR, Zero)
                    Device (PRT1)
                    {
                        Name (_ADR, One)
                        Name (_UPC, Package (0x04) { One, 0x09, Zero, Zero })
                        Name (_PLD, Package (0x01)
                        {
                            ToPLD (
                                PLD_Revision     = 0x2,
                                PLD_IgnoreColor  = 0x1,
                                PLD_Red          = 0x0,
                                PLD_Green        = 0x0,
                                PLD_Blue         = 0x0,
                                PLD_Width        = 0x0,
                                PLD_Height       = 0x0,
                                PLD_UserVisible  = 0x1,
                                PLD_Dock         = 0x0,
                                PLD_Lid          = 0x0,
                                PLD_Panel              = "BACK",
                                PLD_VerticalPosition   = "CENTER",
                                PLD_HorizontalPosition = "LEFT",
                                PLD_Shape              = "VERTICALRECTANGLE",
                                PLD_GroupOrientation   = 0x0,
                                PLD_GroupToken         = 0x0,
                                PLD_GroupPosition      = 0x0,
                                PLD_Bay                = 0x0,
                                PLD_Ejectable          = 0x0,
                                PLD_EjectRequired      = 0x0,
                                PLD_CardCageNumber     = 0x0,
                                PLD_Reference          = 0x0,
                                PLD_Rotation           = 0x0,
                                PLD_Order              = 0x0,
                                PLD_VerticalOffset     = 0xFFFF,
                                PLD_HorizontalOffset   = 0xFFFF)
                        })
                    }
                }
                Method (_STA, 0, NotSerialized) { Return (0x0F) }
                Method (_DSM, 4, NotSerialized)
                {
                    If ((Arg0 == ToUUID ("ce2ee385-00e6-48cb-9f05-2edb927c4899")))
                    {
                        If ((Arg2 == Zero))
                        {
                            If ((Arg1 == Zero)) { Return (Buffer (One) { 0x1D }) }
                            Return (Buffer (One) { 0x01 })
                        }
                        ElseIf ((Arg2 == 0x02)) { Return (Zero) }
                        ElseIf ((Arg2 == 0x03)) { Return (Zero) }
                        ElseIf ((Arg2 == 0x04)) { Return (0x02) }
                    }
                    Return (Buffer (One) { 0x00 })
                }
            }
        }

        // Debug UART (GENI SE8, ttyHS8). No wake GpioInt: A71 dts uart0
        // node defines none (surya pin 0x2D is surya-specific, omitted).
        Device (UARD)
        {
            Name (_HID, "QCOM1418")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x09)
            Name (_DEP, Package (0x01) { \_SB.PEP0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00A88000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 387 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }


        // GENI SPI on SE1 (stock ese_spi child; controller only).
        Device (SPI2)
        {
            Name (_HID, "QCOM140F")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x02)
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00884000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 634 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        // GENI I2C on SE2 (stock NFC pn547 bus; controller only).
        Device (I2C3)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x03)
            Name (_DEP, Package (0x01) { \_SB.PEP0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00888000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 635 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        // GENI SPI on SE6 (stock fingerprint etspi bus; controller only).
        Device (SP07)
        {
            Name (_HID, "QCOM140F")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x07)
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00A80000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 385 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        // GENI I2C controllers enabled on A71 (no child devices in phase 2:
        // SE7 touch child has three conflicting populations, see AUDIT.md).
        Device (I2C1)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, One)
            Name (_DEP, Package (0x01) { \_SB.PEP0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00880000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 633 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        Device (I2C8)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x08)
            Name (_DEP, Package (0x01) { \_SB.PEP0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00A84000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 386 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        Device (IC10)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x0A)
            Name (_DEP, Package (0x01) { \_SB.PEP0 })
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x00A8C000, 0x00004000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 388 }
                })
                Return (RBUF)
            }
            Method (_STA, 0, NotSerialized) { Return (0x0F) }
        }

        // Display/GPU placeholder only (mirror surya GPU0 header). No GPU
        // acceleration claimed; basic display path is UEFI GOP/simplefb
        // (framebuffer @0x9C000000 in A71 dts). DXKM INF carries a
        // SUBSYS_SEC07150 line (see patches/) but bind is unproven.
        Device (GPU0)
        {
            Name (_HID, "QCOM143A")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })
            Name (_HRV, 0x7C)
            Device (MON0)
            {
                Method (_ADR, 0, NotSerialized) { Return (Zero) }
            }
            // GPU0 MDSS window + _DOD stub (proposed, GPU0CRS lane;
            // see acpi/GPU0CRS-AUDIT.md). Window/IRQ traced: sisters
            // surya:30050-30061 / a52q:41635-41646
            // (0x0AE00000+0x151000, IRQ 0x73); A71 DT mdss reg
            // <0 0x0AE00000 0 0x1000> (sm7150.dtsi:1571), IRQ
            // <GIC_SPI 83 IRQ_TYPE_LEVEL_HIGH> (dtsi:1584; GIC_SPI=0,
            // IRQ_TYPE_LEVEL_HIGH=4) -> ACPI 83+32=115 (0x73)
            // Level/ActiveHigh. Only this window/IRQ: other sister
            // GPU0 windows/IRQs deferred. No _DEP (sister chain needs
            // IMM0/IMM1/PILC/RPEN/TREE, absent here) and no GpioIo
            // (sister pin 0x21 != A71 panel TLMM11/10; deferred).
            Method (_CRS, 0, NotSerialized)
            {
                Name (ABUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }
                })
                Return (ABUF)
            }
            // TODO _DOD stub: sister _DOD Package {0x24321} is the
            // AVS0 camera child _ADR (surya:38609-38615), not a panel
            // ID; no AVS0/panel child exists here. Zero placeholder
            // keeps sister shape until a real display child is traced.
            Name (_DOD, Package (0x01) { Zero })
        }

        Device (ADC1)
        {
            Name (_DEP, Package (0x02)  // _DEP: Dependencies
            {
                \_SB.SPMI, 
                \_SB.PMIC
            })
            Name (_HID, "QCOM1412")  // _HID: Hardware ID
            Name (_UID, Zero)  // _UID: Unique ID
            Alias (\_SB.PSUB, _SUB)
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (INTB, ResourceTemplate ()
                {
                    GpioInt (Edge, ActiveHigh, ExclusiveAndWake, PullUp, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,
                        RawDataBuffer (0x01)  // Vendor Data
                        {
                            0x02
                        })
                        {   // Pin list
                            0x0020
                        }
                    GpioInt (Edge, ActiveHigh, ExclusiveAndWake, PullUp, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,
                        RawDataBuffer (0x01)  // Vendor Data
                        {
                            0x02
                        })
                        {   // Pin list
                            0x0028
                        }
                })
                Name (NAM, Buffer (0x0A)
                {
                    "\\_SB.SPMI"
                })
                Name (VUSR, Buffer (0x0C)
                {
                    /* 0000 */  0x8E, 0x13, 0x00, 0x01, 0x00, 0xC1, 0x02, 0x00,  // ........
                    /* 0008 */  0x31, 0x01, 0x00, 0x00                           // 1...
                })
                Name (VBTM, Buffer (0x0C)
                {
                    /* 0000 */  0x8E, 0x13, 0x00, 0x01, 0x00, 0xC1, 0x02, 0x00,  // ........
                    /* 0008 */  0x35, 0x01, 0x00, 0x00                           // 5...
                })
                Concatenate (VUSR, NAM, Local1)
                Concatenate (VBTM, NAM, Local2)
                Concatenate (Local1, Local2, Local3)
                Concatenate (Local3, INTB, Local0)
                Return (Local0)
            }

            Method (ADDV, 0, NotSerialized)
            {
                Return (Package (0x02)
                {
                    One, 
                    One
                })
            }

            Method (GENP, 0, NotSerialized)
            {
                Return (Package (0x07)
                {
                    Zero, 
                    0x70E4, 
                    0x001C9C38, 
                    0x0007A120, 
                    0x43, 
                    Zero, 
                    Zero
                })
            }

            Method (VGIO, 0, NotSerialized)
            {
                Return (Package (0x04)
                {
                    Package (0x02)
                    {
                        One, 
                        Buffer (0x04)
                        {
                             0x12, 0x32, 0x52, 0x72                           // .2Rr
                        }
                    }, 

                    Package (0x02)
                    {
                        0x04, 
                        Buffer (0x04)
                        {
                             0x13, 0x33, 0x53, 0x73                           // .3Ss
                        }
                    }, 

                    Package (0x02)
                    {
                        0x05, 
                        Buffer (0x04)
                        {
                             0x14, 0x34, 0x54, 0x74                           // .4Tt
                        }
                    }, 

                    Package (0x02)
                    {
                        0x06, 
                        Buffer (0x04)
                        {
                             0x15, 0x35, 0x55, 0x75                           // .5Uu
                        }
                    }
                })
            }

            Method (VTGN, 0, NotSerialized)
            {
                Return (Package (0x06)
                {
                    0x02, 
                    0x02, 
                    0x70E4, 
                    0x001C9C38, 
                    Zero, 
                    Zero
                })
            }
        }

        Device (ADC2)
        {
            Name (_DEP, Package (0x02)  // _DEP: Dependencies
            {
                \_SB.SPMI, 
                \_SB.PMIC
            })
            Name (_HID, "QCOM1412")  // _HID: Hardware ID
            Name (_UID, One)  // _UID: Unique ID
            Alias (\_SB.PSUB, _SUB)
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (INTB, ResourceTemplate ()
                {
                    GpioInt (Edge, ActiveHigh, ExclusiveAndWake, PullUp, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,
                        RawDataBuffer (0x01)  // Vendor Data
                        {
                            0x02
                        })
                        {   // Pin list
                            0x01D0
                        }
                    GpioInt (Edge, ActiveHigh, ExclusiveAndWake, PullUp, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,
                        RawDataBuffer (0x01)  // Vendor Data
                        {
                            0x02
                        })
                        {   // Pin list
                            0x01D8
                        }
                })
                Name (NAM, Buffer (0x0A)
                {
                    "\\_SB.SPMI"
                })
                Name (VUSR, Buffer (0x0C)
                {
                    /* 0000 */  0x8E, 0x13, 0x00, 0x01, 0x00, 0xC1, 0x02, 0x04,  // ........
                    /* 0008 */  0x31, 0x01, 0x00, 0x00                           // 1...
                })
                Name (VBTM, Buffer (0x0C)
                {
                    /* 0000 */  0x8E, 0x13, 0x00, 0x01, 0x00, 0xC1, 0x02, 0x04,  // ........
                    /* 0008 */  0x35, 0x01, 0x00, 0x00                           // 5...
                })
                Concatenate (VUSR, NAM, Local1)
                Concatenate (VBTM, NAM, Local2)
                Concatenate (Local1, Local2, Local3)
                Concatenate (Local3, INTB, Local0)
                Return (Local0)
            }

            Method (ADDV, 0, NotSerialized)
            {
                Return (Package (0x02)
                {
                    One, 
                    One
                })
            }

            Method (GENP, 0, NotSerialized)
            {
                Return (Package (0x07)
                {
                    Zero, 
                    0x70E4, 
                    0x001C9C38, 
                    0x0007A120, 
                    0x43, 
                    Zero, 
                    0x02
                })
            }

            Method (VGIO, 0, NotSerialized)
            {
                Return (Package (0x04)
                {
                    Package (0x02)
                    {
                        0x05, 
                        Buffer (0x04)
                        {
                             0x12, 0x32, 0x52, 0x72                           // .2Rr
                        }
                    }, 

                    Package (0x02)
                    {
                        0x06, 
                        Buffer (0x04)
                        {
                             0x13, 0x33, 0x53, 0x73                           // .3Ss
                        }
                    }, 

                    Package (0x02)
                    {
                        0x07, 
                        Buffer (0x05)
                        {
                             0x14, 0x34, 0x54, 0x74, 0x94                     // .4Tt.
                        }
                    }, 

                    Package (0x02)
                    {
                        0x0A, 
                        Buffer (0x05)
                        {
                             0x15, 0x35, 0x55, 0x75, 0x95                     // .5Uu.
                        }
                    }
                })
            }

            Method (VTGN, 0, NotSerialized)
            {
                Return (Package (0x06)
                {
                    0x02, 
                    0x02, 
                    0x70E4, 
                    0x001C9C38, 
                    Zero, 
                    0x02
                })
            }
        }

        // Processor aggregator (sister pattern; _OST feeds PEP0.ROST).
        Device (AGR0)
        {
            Name (_HID, "ACPI000C")
            Name (_PUR, Package (0x02) { One, Zero })
            Method (_OST, 3, NotSerialized) { \_SB.PEP0.ROST = Arg2 }
        }

        // Volume-up button on PM6150L GPIO2 (A71 dts gpio-keys, active-low).
        // Volume-down is PON resin (KEY_VOLUMEDOWN in A71 dts), not a PMIC
        // GPIO pin: omitted, see AUDIT.md. _DSD entry shape mirrors
        // surya/a52q BTNS volume-up entry; semantics unverified on A71.
        Device (BTNS)
        {
            Name (_HID, "ACPI0011")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    GpioInt (Edge, ActiveLow, ExclusiveAndWake, PullDown, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,)
                    { 2 }
                })
                Return (RBUF)
            }
            Name (_DSD, Package (0x02)
            {
                ToUUID ("fa6bd625-9ce8-470d-a2c7-b3ca36c4282e"),
                Package (0x01)
                {
                    Package (0x05) { Zero, Zero, One, 0x0C, 0xE9 }
                }
            })
        }

        // CPUs: presence only (no _LPI/_MAT in phase 2; MADT comes from
        // Moorea common APIC table). 2xA76 + 6xA55 per INVENTORY.md.
        Device (CPU0) { Name (_HID, "ACPI0007") Name (_UID, Zero)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU1) { Name (_HID, "ACPI0007") Name (_UID, One)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU2) { Name (_HID, "ACPI0007") Name (_UID, 0x02)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU3) { Name (_HID, "ACPI0007") Name (_UID, 0x03)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU4) { Name (_HID, "ACPI0007") Name (_UID, 0x04)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU5) { Name (_HID, "ACPI0007") Name (_UID, 0x05)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU6) { Name (_HID, "ACPI0007") Name (_UID, 0x06)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
        Device (CPU7) { Name (_HID, "ACPI0007") Name (_UID, 0x07)
            Method (_STA, 0, NotSerialized) { Return (0x0F) } }
    }
}
