// MERGED CANDIDATE (phase-merge rehearsal, host-only, NOT for flashing).
// Base: acpi/a71-perfect.dsl. Fragments inserted before \_SB close:
//   extra-wlan-bt/extra-amss-deps/extra-usb-sdc-fix verbatim;
//   extra-pep0 trimmed (duplicates of perfect dropped, MERGE-REPORT.md);
//   extra-gpu _CLS by replacement, MMU1 dropped (duplicate).
// extra-power.dsl is intentionally empty (zero methods, see its header).
// patches/a71-dsl-gpio-completion.patch applied after build (offset-only).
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
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.GIO0 })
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
                    // UFS device reset: TLMM119, active-low (mainline
                    // &ufs_mem_hc reset-gpios; stock dev-reset states
                    // pull-down, drive low/high). See acpi/GPIO-AUDIT.md.
                    GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
                    { 119 }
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
            // MERGED: _CLS Package(0x04) removed; replaced by
            // Scope (\_SB.GPU0) Package(0x03) after \_SB close
            // (extra-gpu.dsl apply-by-replacement; see MERGE-REPORT.md).
            Name (_HRV, 0x7C)
            Device (MON0)
            {
                Method (_ADR, 0, NotSerialized) { Return (Zero) }
            }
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

        // ---- MERGED: acpi/extra-wlan-bt.dsl (verbatim) ----
// Phase-3b fragment: WLAN (via AMSS/QWLN) + Bluetooth (UART) for A71.
// Include inside \_SB of acpi/a71.dsl (see PHASE3B.md). Every resource
// traces to acpi/extra-AUDIT.md. Compile-checked by
// scripts/test-extra-acpi.sh (merged copy in tmp/phase3b/).
//
// WLAN shape (traced, do not "simplify" into an ACPI WLAN device):
// Moorea WLAN INF binds QCMS\VEN_QCOM&DEV_142B&SUBSYS_* — a bus child
// created by qcsubsys from the AMSS parent (qcsubsys7150.inf
// AMSS_Children Desktop\0 _HID="QCOM142B"). There is NO ACPI
// QCOM142B device on surya/a52q either. The DSDT part is AMSS
// (QCOM141E) + its QWLN child carrying the WLAN MMIO/IRQs.
// BT shape: BTH0 (QCOM1471) referencing the UAR4 GENI SE3 UART via
// UartSerialBusV2 (surya pattern). a71.dsl UARD is the SE8 debug
// UART and is not reused.
//
// TODO(phase4): real PEP0/GLNK/PILC/RPEN/RFS0/SSDD bodies, AMSS _DEP
// completion, WRST _STA (needs \_SB.SOID/PLST from surya). The phase-2
// PEP0 stub in a71.dsl is reused as-is; no PEP0 methods invented here.
Scope (\_SB)
{
    // GENI SE3 HS-UART (BT transport). MMIO/IRQ/GPIO41 traced in
    // extra-AUDIT.md (surya UAR4 verbatim; A71 SE3 traced via
    // overlay r07 fragment@27 + sdmmagpie-qupv3 SE3 node).
    Device (UAR4)
    {
        Name (_HID, "QCOM1418")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, 0x04)
        Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })
        Name (_CCA, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x0088C000, 0x00004000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                { 0x027C }
                GpioInt (Edge, ActiveLow, Exclusive, PullDown, 0x0000,
                    "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
                { 41 }
            })
            Return (RBUF)
        }
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // Bluetooth UART transport (Moorea qcbtfmuart7150.inf:
    // ACPI\VEN_QCOM&DEV_1471&SUBSYS_SEC07150 after phase-2 patch).
    Device (BTH0)
    {
        Name (_HID, "QCOM1471")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (0x03) { \_SB.PEP0, \_SB.PMIC, \_SB.UAR4 })
        Name (_PRW, Package (0x02) { Zero, Zero })
        Name (_S4W, 0x02)
        Name (_S0W, 0x02)
        Method (_CRS, 0, NotSerialized)
        {
            Name (PBUF, ResourceTemplate ()
            {
                UartSerialBusV2 (0x0001C200, DataBitsEight, StopBitsOne,
                    0xC0, LittleEndian, ParityTypeNone, FlowControlHardware,
                    0x0020, 0x0020, "\\_SB.UAR4",
                    0x00, ResourceConsumer, , Exclusive,
                    )
            })
            Return (PBUF)
        }
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // Modem subsystem parent for the QCMS bus (qcsubsys binds here and
    // creates the QCOM142B WLAN child). _SUB alias added vs sisters
    // (they carry none on AMSS) so SEC07150 propagates to the QCMS
    // child ID. _DEP trimmed to devices present in a71.dsl; sisters
    // also list GLNK/PILC/RFS0/RPEN/SSDD (absent phase-2) — TODO.
    Device (AMSS)
    {
        Name (_HID, "QCOM141E")
        Alias (\_SB.PSUB, _SUB)
        Name (_CCA, Zero)
        Name (_DEP, Package (One) { \_SB.PEP0 })
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x012A }
            })
            Return (RBUF)
        }

        // WLAN resource holder consumed via the AMSS/QCMS drivers.
        // No _HID (sisters have none; QCOM142B lives on the QCMS
        // child, not in ACPI).
        Device (QWLN)
        {
            Name (_ADR, Zero)
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })
            Name (_PRW, Package (0x02) { Zero, Zero })
            Name (_S0W, 0x02)
            Name (_S4W, 0x02)
            Name (_PRR, Package (One) { \_SB.AMSS.QWLN.WRST })
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x18800000, 0x00800000)
                    Memory32Fixed (ReadWrite, 0x0C250000, 0x00000010)
                    Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01BE }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01BF }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, ExclusiveAndWake, ,, )
                    { 0x01C0 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C1 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C2 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C3 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C4 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C5 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C6 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C7 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C8 }
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 0x01C9 }
                })
                Return (RBUF)
            }
            PowerResource (WRST, 0x05, 0x0000)
            {
                Method (_ON, 0, NotSerialized) {}
                Method (_OFF, 0, NotSerialized) {}
                Method (_RST, 0, NotSerialized) {}
            }
        }
    }

    // LTE coexistence stub (Moorea QcLteCoexMgr7150.inf binds plain
    // ACPI\QCOM145F). Surya creates this via Scope(\_SB) inside AMSS.
    Device (COEX)
    {
        Name (_HID, "QCOM145F")
        Alias (\_SB.PSUB, _SUB)
    }
}

        // ---- MERGED: acpi/extra-amss-deps.dsl (verbatim) ----
// Phase-AMSS fragment: AMSS dependency chain for A71 (SM7150).
// Include inside \_SB alongside acpi/extra-wlan-bt.dsl (see
// acpi/AMSS-AUDIT.md). Every device/_DEP/_CRS traces there; no
// invented addresses. Compile-checked by scripts/test-amss-acpi.py.
//
// Supplies the _DEP targets trimmed from AMSS in extra-wlan-bt.dsl
// (GLNK/PILC/RFS0/RPEN/SSDD, surya:29382-29389) plus their transitive
// closure (IPC0/PDSR/TFTP), in dependency-first order. Device names
// are exactly as sister _DEP packages expect. HIDs are the surya
// (SM7150/Morea) spellings; a52q SM7125 spellings (QCOM04xx/08xx)
// would not match Moorea 7150 INFs and are not used.
//
// Deliberately NOT copied: RFS0 _CRS (sister values are dummy
// placeholders overwritten from \_SB.RMTB/RFMB/... names that are
// never assigned in either sister DSDT -- see AMSS-AUDIT.md), and
// sister Scope _STA/_SUB methods needing \_SB.SOID/\PLST names
// absent from a71.dsl. PIL/TZ firmware loading stays unproven.
Scope (\_SB)
{
    // RPEN (Reset Protection Enabler). No _DEP/_CRS in sisters.
    Device (RPEN)
    {
        Name (_HID, "QCOM14E0")
        Alias (\_SB.PSUB, _SUB)
    }

    // GLNK (GLink transport). _CRS IRQs are the SM7150 SMP2P +
    // GLINK-edge SPIs (451/172/576 + 449/170/574, +32 = ACPI),
    // identical in mainline sm7150.dtsi and sdmmagpie.dtsi;
    // a52q SMP2P values differ (SM7125) and are not used.
    Device (GLNK)
    {
        Name (_DEP, Package (One) { \_SB.RPEN })
        Name (_HID, "QCOM148D")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001E3 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000000CC }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x00000260 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001E1 }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000000CA }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x0000025E }
            })
            Return (RBUF)
        }
    }

    // IPC0 (IPC router over GLNK). No _CRS in sisters.
    Device (IPC0)
    {
        Name (_DEP, Package (One) { \_SB.GLNK })
        Name (_HID, "QCOM140E")
        Alias (\_SB.PSUB, _SUB)
    }

    // PILC (peripheral image loader controller). No _DEP/_CRS in
    // sisters; the SOID-based Scope _SUB method is not copied
    // (\_SB.SOID absent in a71.dsl, and it returns IDPA7150).
    Device (PILC)
    {
        Name (_HID, "QCOM14DF")
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // PDSR (protection-domain service registry). No _CRS in sisters.
    Device (PDSR)
    {
        Name (_HID, "QCOM14DC")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (0x03) { \_SB.PEP0, \_SB.GLNK, \_SB.IPC0 })
    }

    // TFTP (firmware transport over IPC0). No _CRS in sisters;
    // no TFTP node exists in A71 DT (Windows-side transport).
    Device (TFTP)
    {
        Name (_HID, "QCOM148B")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (One) { \_SB.IPC0 })
    }

    // SSDD (combined-subsystem grouping, qcsubsys binds QCOM1422).
    // No _CRS in sisters.
    Device (SSDD)
    {
        Name (_HID, "QCOM1422")
        Alias (\_SB.PSUB, _SUB)
        Name (_DEP, Package (0x03) { \_SB.GLNK, \_SB.PDSR, \_SB.TFTP })
    }

    // RFS0 (remote filesystem). Header only (ADAPT): sister _CRS
    // is a dummy placeholder (0x88888888/0x99999999/... overwritten
    // from \_SB.RMTB/RMTX/RFMB/RFMS/RFAB/RFAS, never assigned in
    // surya/a52q) and no A71-traced 3-region map exists, so no
    // _CRS is emitted. Sister Scope _STA (needs SOID/PLST) omitted.
    Device (RFS0)
    {
        Name (_DEP, Package (One) { \_SB.IPC0 })
        Name (_HID, "QCOM1417")
        Alias (\_SB.PSUB, _SUB)
    }
}

        // ---- MERGED: acpi/extra-usb-sdc-fix.dsl (verbatim) ----
// Phase USB-SDC fragment: SDC2 _PRS/_SRS augment for A71.
// Insert inside \_SB of the PATCHED a71.dsl (patches/
// a71-dsl-usb-sdc-fix.patch applied first) — see
// acpi/USB-SDC-AUDIT.md for the full evidence table and route
// rationale. Compile proof: scripts/test-usb-sdc.py (merged copy
// in tmp/phase-usb-sdc/work/).
//
// Why a patch is also required (measured with iasl 20251212):
// Scope-added _SRS lands in the namespace (\_SB.SDC2._SRS) but
// iasl warning 3141 persists on the unpatched base — the
// _DIS/_SRS/_PRS pairing check scans the Device() body only and
// is blind to later Scope() augmentation. The patch therefore
// drops the empty _DIS; this fragment then supplies the
// _PRS/_SRS pair in the namespace. USB0 wake IRQs are NOT
// touched here: redefining \_SB.URS0.USB0._CRS via Scope() is
// Error 6074 (Name already exists in scope), so USB0 lives in
// the patch only (trace comment, numbers unchanged — they are
// already the correct PDC-translated GIC numbers, see audit).
//
// _SRS body: stub, deliberately. No sister ships _SRS at all
// (grep _SRS/_PRS over surya+a52q DSDT @d95abf4: zero hits;
// both carry the same empty _DIS wart), so there is no traced
// register programming to copy and none is invented here.
// _PRS offers exactly one possible setting — the current
// _CRS — which is truthful for SDC2's fixed resources
// (Memory32Fixed + fixed SPIs + fixed GpioInt pin), so an OS
// rebalance can only re-apply _CRS and the stub ignoring
// Arg0 is a correct no-op today.
//
// TODO: if _PRS ever offers more than the current setting,
// _SRS must validate Arg0 against it before accepting.
// ponytail: stub _SRS/_PRS; upgrade only with a traced need.
Scope (\_SB.SDC2)
{
    Method (_PRS, 0, Serialized)
    {
        Return (_CRS ())
    }
    Method (_SRS, 1, Serialized)
    {
        Return (Zero)
    }
}

        // ---- MERGED: acpi/extra-power.dsl (verbatim; intentionally empty) ----
// Phase-power fragment: per-device power methods for Galaxy A71.
// RESULT: zero methods added. This file intentionally contains no
// Scope blocks. Every candidate device in acpi/a71.dsl was checked
// against the two gates in acpi/POWER-AUDIT.md and failed at least
// one:
//
//   1. Sister pattern must exist for the SAME device in the
//      surya/a52q DSDTs (Silicium-ACPI @d95abf4). In those DSDTs the
//      only per-device power-state methods live on NFCD, CAMS, CAMF
//      and TSC1, and the only PowerResource is the empty reset
//      resource WRST under QWLN. UFS0, SDC2, URS0/USB0, UARD, the
//      GENI I2C controllers and GPU0 carry no such methods there,
//      and no device anywhere in either sister DSDT uses the
//      _PR0 form. A no-op stub would therefore be invented, not
//      transferred, so none is emitted (the one empty-body pattern
//      that does exist, WRST, belongs to QWLN, which is not a
//      device in acpi/a71.dsl and is already carried by
//      acpi/extra-wlan-bt.dsl).
//
//   2. The sister power-state bodies that do exist are PEP0 episode
//      writes: they pack a per-device PGID/DBUF buffer and store it
//      through a Field in PEP0 reached via the ABD device. Neither
//      ABD nor that PEP0 Field exists in acpi/a71.dsl (PEP0 there is
//      an HID/CID stub), and PEP0 is owned by another lane, so the
//      bodies cannot compile against this base and must not be
//      copied here. See POWER-AUDIT.md for the unblock list.
//
//   3. A71 device regulators/clocks are RPMH/GCC owned (PM6150 /
//      PM6150L RPMH regulators, GCC clocks and GDSC/RPMHPD power
//      domains in DT), not discrete ACPI-regulator or GPIO handles.
//      An empty ACPI power method would claim control it does not
//      have. No clock frequencies, voltages or delays are invented
//      anywhere in this lane, and no charger/battery device is
//      touched.
//
// Compile-checked by scripts/test-power-acpi.py (merged copy in
// tmp/phase-power/). Revisit only when the PEP0 lane lands the ABD
// device and the PEP0 episode Field, and an ACPI device matching a
// sister power-pattern device (TSC/CAM/NFC class) exists in the
// base DSDT; then transfer the sister body verbatim.
        // ---- MERGED: acpi/extra-pep0.dsl (trimmed, duplicates dropped;
        // see MERGE-REPORT.md collision table) ----
        Scope (\_SB)
        {
            Scope (\_SB.PEP0)
            {
        Name (_DEP, Package (One) { \_SB.PMIC })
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

        // MERGED extra-gpu.dsl: _CLS replacement (MMU1 block dropped -
        // duplicate of perfect MMU1, identical resources; MERGE-REPORT.md).
    }
    Scope (\_SB.GPU0)
    {
        Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })
    }
}
