// Minimal boot-critical DSDT for Samsung Galaxy A71 (SM-A715F, SM7150).
// Phase-2 scaffold: compiles with iasl; NOT proven to boot Windows.
// Every _CRS address/IRQ/GPIO traces to a source in acpi/AUDIT.md.
// Touch, charger/fuel-gauge, GPU accel, camera, audio, sensors,
// fingerprint: deliberately absent (conflicts preserved in AUDIT.md).
// PSUB choice: "SEC07150" (SEC + SM7150 family suffix, cf. IDP07150 /
// QRD07150 / IDP07180 on sisters). Moorea INF patch adds SUBSYS_SEC07150.
DefinitionBlock ("", "DSDT", 2, "QCOMM ", "SDM7150 ", 0x00000003)
{
    Scope (\_SB)
    {
        Name (PSUB, "SEC07150")
        Name (SVMJ, 0xFFFF)

        // Power Episode / PEP stub (full PEP0 in sisters carries thermal
        // methods; stub only satisfies _DEP and enumeration for now).
        Device (PEP0)
        {
            Name (_HID, "QCOM1419")
            Name (_CID, "PNP0D80")
        }

        Device (SPMI)
        {
            Name (_HID, "QCOM140C")
            Name (_CID, "PNP0CA2")
            Name (_UID, One)
            Name (_CCA, Zero)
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
        }

        Device (PMAP)
        {
            Name (_HID, "QCOM142F")
            Alias (\_SB.PSUB, _SUB)
            Name (_DEP, Package (One) { \_SB.PMIC })
        }

        // TLMM GPIO controller.
        Device (GIO0)
        {
            Name (_HID, "QCOM140D")
            Name (_UID, Zero)
            Alias (\_SB.PSUB, _SUB)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x03500000, 0x00300000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Shared, ,, )
                    { 240 }
                })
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
            Method (_DIS, 0, NotSerialized) {}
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
                Memory32Fixed (ReadWrite, 0x0A600000, 0x000FC100)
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

        // GENI I2C controllers enabled on A71 (no child devices in phase 2:
        // SE7 touch child has three conflicting populations, see AUDIT.md).
        Device (IC00)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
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

        Device (IC07)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x07)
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

        Device (IC09)
        {
            Name (_HID, "QCOM1411")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, 0x09)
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
            Name (_CLS, 0x0003000000000000)
            Name (_HRV, 0x7C)
            Device (MON0)
            {
                Method (_ADR, 0, NotSerialized) { Return (Zero) }
            }
            Name (_DEP, Package (0x04)
            {
                \_SB.MMU0,
                \_SB.PEP0,
                \_SB.PMIC,
                \_SB.SCM0
            })
            Method (_CRS, 0, NotSerialized)
            {
                Name (ABUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)
                    Memory32Fixed (ReadWrite, 0x088E0000, 0x000F4000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000073 }
                    Memory32Fixed (ReadWrite, 0x05000000, 0x0003F010)
                    Memory32Fixed (ReadWrite, 0x05060000, 0x0003F000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000014C }
                    Memory32Fixed (ReadWrite, 0x0B290000, 0x0000FFFF)
                    Memory32Fixed (ReadWrite, 0x0B490000, 0x00010000)
                    Memory32Fixed (ReadWrite, 0x05090000, 0x00009000)
                    Memory32Fixed (ReadWrite, 0x0508D000, 0x00001C00)
                    Memory32Fixed (ReadWrite, 0x0C200000, 0x0000FFFF)
                    Memory32Fixed (ReadWrite, 0x0AA00000, 0x00200000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x000000CE }
                    GpioIo (Shared, PullUp, 0x0000, 0x0000, IoRestrictionNone, "\_SB.GIO0", 0x00, ResourceConsumer, , ) { 0x0021 }
                })
                Return (ABUF)
            }
            Method (_STA, 0, NotSerialized)
            {
                Return (0x0F)
            }

Method (BLCP, 2, NotSerialized)
            {
                Name (RBUF, Buffer (0x0100){})
                Return (RBUF) /* \_SB_.GPU0.BLCP.RBUF */
            }

Method (PPCC, 2, NotSerialized)
            {
                Name (RBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                Return (RBUF) /* \_SB_.GPU0.PPCC.RBUF */
            }

Method (PLGC, 3, NotSerialized)
            {
                Name (TBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                If ((Arg1 >= SizeOf (TBUF)))
                {
                    Return (Buffer (One)
                    {
                         0x00                                             // .
                    })
                }
                Else
                {
                    Local1 = Arg1
                }

                If ((Arg2 > 0x1000))
                {
                    Local2 = 0x1000
                }
                Else
                {
                    Local2 = Arg2
                }

                If (((Local1 + Local2) > SizeOf (TBUF)))
                {
                    Local2 = (SizeOf (TBUF) - Local1)
                }

                CreateField (TBUF, (0x08 * Local1), (0x08 * Local2), RBUF)
                Return (RBUF) /* \_SB_.GPU0.PLGC.RBUF */
            }

Method (PIGC, 2, NotSerialized)
            {
                Name (RBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                Return (RBUF) /* \_SB_.GPU0.PIGC.RBUF */
            }

Method (PGRT, 2, NotSerialized)
            {
                Name (RBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                Return (RBUF) /* \_SB_.GPU0.PGRT.RBUF */
            }

Method (PBRT, 2, NotSerialized)
            {
                Name (RBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                Return (RBUF) /* \_SB_.GPU0.PBRT.RBUF */
            }

Method (HSIC, 2, NotSerialized)
            {
                Name (RBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                Return (RBUF) /* \_SB_.GPU0.HSIC.RBUF */
            }

Method (PGMT, 2, NotSerialized)
            {
                Name (TBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                If ((Arg0 >= SizeOf (TBUF)))
                {
                    Return (Buffer (One)
                    {
                         0x00                                             // .
                    })
                }
                Else
                {
                    Local0 = Arg0
                }

                If ((Arg1 > 0x1000))
                {
                    Local1 = 0x1000
                }
                Else
                {
                    Local1 = Arg1
                }

                If (((Local0 + Local1) > SizeOf (TBUF)))
                {
                    Local1 = (SizeOf (TBUF) - Local0)
                }

                CreateField (TBUF, (0x08 * Local0), (0x08 * Local1), RBUF)
                Return (RBUF) /* \_SB_.GPU0.PGMT.RBUF */
            }

Method (PWGM, 2, NotSerialized)
            {
                Name (TBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                If ((Arg0 >= SizeOf (TBUF)))
                {
                    Return (Buffer (One)
                    {
                         0x00                                             // .
                    })
                }
                Else
                {
                    Local0 = Arg0
                }

                If ((Arg1 > 0x1000))
                {
                    Local1 = 0x1000
                }
                Else
                {
                    Local1 = Arg1
                }

                If (((Local0 + Local1) > SizeOf (TBUF)))
                {
                    Local1 = (SizeOf (TBUF) - Local0)
                }

                CreateField (TBUF, (0x08 * Local0), (0x08 * Local1), RBUF)
                Return (RBUF) /* \_SB_.GPU0.PWGM.RBUF */
            }

Method (DITH, 2, NotSerialized)
            {
                Name (RBUF, Buffer (One)
                {
                     0x00                                             // .
                })
                Return (RBUF) /* \_SB_.GPU0.DITH.RBUF */
            }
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
