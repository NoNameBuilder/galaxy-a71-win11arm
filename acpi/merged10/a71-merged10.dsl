// MERGED7 CANDIDATE (phase-merge7, host-only, NOT for flashing).
// Base: acpi/merged6/a71-merged6.dsl sha256 428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8 (3420 lines; MERGE6-REPORT.md).
// Order: merged6 -> gpu-imm transplant -> extra-audio verbatim -> extra-sensors NEGATIVE skip -> extra-touchwin TSC1 transplant.
// GPUIMM (DK lane, patches/gpu-imm-complete.patch sha 7f29e09a358e84d3cd4ddb3eaf9884315b76a797c57ce058e2b947b619b80154): IMM0/IMM1 header-only QCOM149B + GPU0 _DEP 10-target sister set in this copy (real patch applied cleanly (rc=0, no .rej) on merged6 copy in tmp; see build log).
// Audio (CT lane, acpi/extra-audio.dsl): verbatim ARPD QCOM148A _DEP {ADSP,ARPC} in this copy.
// Sensors (DM lane, acpi/extra-sensors.dsl): ZERO-SCOPE NEGATIVE, deliberately NOT added (SEN2 from merged6 retained).
// Touchwin (CY lane, acpi/extra-touchwin.dsl): TSC1 STFT556A transplant before IC10 in this copy (ST @0x49 population only).
// SDslot (DJ lane): NEGATIVE zero-scope verified, no SDC1 device. PWRBTN (DF lane): NEGATIVE comment-only patch verified, no-op.
// Collisions in this copy ONLY: GPU0 _DEP added once (merged6 GPU0 had none, comment only); no sensor names added (SEN2 retained once). See MERGE7-REPORT.md.
// See MERGE7-REPORT.md. Original merged6/merged5/perfect3 header follows.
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
        // SUBSYS completeness (phase-subsys, NEGATIVE: no Alias added).
        // Every device present here whose INF carries a
        // SUBSYS_SEC07150 Models line (only GPU0/QCOM143A in this
        // DSDT) already resolves _SUB=SEC07150 via
        // the PSUB _SUB alias; all other devices bind by plain
        // HID. SEC07150 devices absent from perfect2 (BT/AMSS/PILC/
        // PDSR/ADSP/CDSP/WLAN-child) live in merged2, already
        // aliased there. Proof: acpi/SUBSYS-AUDIT.md,
        // scripts/test-subsys-acpi.py. This comment is the whole
        // patch -- see patches/subsys-complete.patch header.
        Name (PSUB, "SEC07150")
        Name (SOID, 0xFFFFFFFF)
        Name (PLST, 0xFFFFFFFF)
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
            Name (_HRV, 0x0001)
            // DEP-AUDIT: sister {MMU1} restored cumulative + PEP0
            // (proven entry kept; see acpi/DEP-AUDIT.md).
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU1 })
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
            Name (_HRV, 0x0001)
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

        // MERGED6 manual transplant: patches/ucs0-complete.patch (CW lane; sister shim state+methods, no pin104)
        // Type-C UCSI shim state (mirror surya/a52q _SB names; values
        // byte-identical surya:42634-42652 = a52q:53554-53572, HDFL is
        // sister-External surya:26/a52q:53 defined here for this
        // single-DSDT build). Moorea qcusbcucsi7150 driver evaluates
        // UCS0 CCVL/MUXV/DPVL/HPDM/HSEN (sys strings).
        Name (HPDS, Zero)
        Name (CCST, Buffer (One) { 0x02 })
        Name (HSFL, Buffer (One) { 0x01 })
        Name (DPPN, 0x0D)
        Name (MUXC, Buffer (One) { 0x00 })
        Name (HDFL, Zero)
        // UCS0: Moorea INF binds ACPI\QCOM14A9 only. No standard
        // UCSI device (no USBC000/ACPI0016 INF, no DT MMIO block;
        // surya/a52q have none, a52q PMGK is _STA Zero + External).
        // NO _CRS GpioIo: sister pin 0x68=104 is A71 fuel-gauge IRQ
        // (a71dts interrupts<104> + pins gpio104; r07 fuel_int 0x68),
        // and PM6150 Type-C is SPMI typec@1500/pdphy@1700 with no
        // A71 TLMM pin traced -- copying 104 would claim FG IRQ.
        Device (UCS0)
        {
            Name (_HID, "QCOM14A9")
            Name (_DEP, Package (One) { \_SB.PEP0 })
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Method (CCOT, 2, NotSerialized)
            {
                \_SB.CCST = Arg0
                \_SB.HSFL = Arg1
            }
            Method (CCVL, 0, NotSerialized) { Return (\_SB.CCST) }
            Method (MUXV, 0, NotSerialized) { Return (\_SB.MUXC) }
            Method (DPVL, 0, NotSerialized) { Return (\_SB.DPPN) }
            Method (HPDM, 0, NotSerialized) { Return (\_SB.HPDS) }
            Method (HSEN, 0, NotSerialized) { Return (\_SB.HSFL) }
        }

        // Sister HPDF (surya:42711-42720 = a52q:53631-53640): PEP/GPU
        // side writer of the shim state above; GPU0 exists here.
        Method (HPDF, 5, NotSerialized)
        {
            \_SB.MUXC = Arg0
            \_SB.CCST = Arg1
            \_SB.DPPN = Arg2
            \_SB.HDFL = Arg3
            \_SB.HPDS = Arg4
            Notify (\_SB.GPU0, \_SB.DPPN)
            Notify (\_SB.UCS0, 0xA0)
        }

        // MERGED5 manual transplant: patches/charger-complete.patch (CH lane, comment-only; no device added)
        // Charger/fuel-gauge: deliberately absent (CHARGER-AUDIT.md).
        // Stock overlay has two board-rev populations: r00-r05
        // s2mu107 (FG @0x3B on i2c-gpio TLMM42/43, IRQ TLMM104);
        // r06/r07 merged result s2mu106 (FG @0x3B on i2c-gpio
        // TLMM101/102, IRQ TLMM104; MFD @0x3D, IRQ TLMM68; USB-PD
        // @0x3C, IRQ TLMM32; PCA9468 @0x57, IRQ TLMM57). Neither bus
        // is a GENI SE and no Moorea INF binds an s2mu106/107 HID,
        // so no device is added rather than silently picking a
        // population. No _BIF/_BST: neither sister DSDT has a
        // PNP0C0A battery-class device.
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
        // MERGED6 manual transplant: patches/touch-complete.patch (CG lane, comment-only NEGATIVE; no device added)
        // Touch child: NEGATIVE (phase-touch; see acpi/TOUCH-AUDIT.md).
        // DT-traced populations on this bus (SE7 qupv3_se7_i2c @0xA84000):
        //   sec,sec_ts @0x48 irq TLMM9 LevelLow, no reset-gpio (r07 frag88)
        //   st,fts @0x49 irq TLMM9 LevelLow, reset TLMM8 High (r07 frag35)
        //   synaptics,dsx-i2c @0x20 irq TLMM9, reset TLMM8 (r07 frag35)
        // Per-unit IC unknowable host-side. Sisters emit one TSC1, single
        // board-specific _HID, no _CID (surya NTTS36672C SPI; a52q
        // STFT556A I2C 0x49); Moorea BSP ships no touch INF (109 INFs,
        // 0 touch HIDs). No traced ACPI _HID for any A71 population;
        // addrs differ per IC so single-device _CID probe-all cannot
        // work, and 3x Exclusive pin-9 children would conflict. Child
        // stays absent until a _HID + Windows touch driver are traced.
        // Controller only (I2C8 below).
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
            // DEP-AUDIT: a52q sister {PEP0,QGP1} restored (QGP1 present).
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.QGP1 })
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

        // MERGED7: acpi/extra-touchwin.dsl Device(TSC1) transplant (CY lane, STFT556A @0x49; recipe: before IC10)
        Device (TSC1)
        {
            Name (_HID, "STFT556A")  // _HID: Hardware ID (FingerTipS556A.inf binds ACPI\STFT556A)
            Alias (\_SB.PSUB, _SUB)
            Name (_DEP, Package (0x03)  // _DEP: Dependencies (a52q verbatim)
            {
                \_SB.GIO0,
                \_SB.I2C8,
                \_SB.PEP0
            })
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (RBUF, ResourceTemplate ()
                {
                    I2cSerialBusV2 (0x0049, ControllerInitiated, 0x00061A80,
                        AddressingMode7Bit, "\\_SB.I2C8",
                        0x00, ResourceConsumer, , Exclusive,
                        )
                    GpioInt (Level, ActiveLow, Exclusive, PullUp, 0x0000,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                        )
                        {   // Pin list — IRQ TLMM9 (A71 DT, all populations)
                            0x0009
                        }
                    // Reset TLMM8 (A71 DT st,reset-gpio, ACTIVE_HIGH).
                    // Sister a52q/a52sxq omit reset; descriptor form
                    // traced in LG mh2 TSC1 GpioIo. PullDown = idle-low
                    // = deasserted for ACTIVE_HIGH.
                    GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                        )
                        {   // Pin list
                            0x0008
                        }
                })
                Return (RBUF) /* \_SB_.TSC1._CRS.RBUF */
            }
            Method (_S1D, 0, NotSerialized)  // _S1D: S1 Device State (sister verbatim)
            {
                Return (0x03)
            }
            Method (_S2D, 0, NotSerialized)  // _S2D: S2 Device State
            {
                Return (0x03)
            }
            Method (_S3D, 0, NotSerialized)  // _S3D: S3 Device State
            {
                Return (0x03)
            }
        }

// Phase-taswin fragment: speaker amplifier SPK1 for A71 (SM7150).
// RESULT: POSITIVE for exactly ONE device — \_SB.SPK1, _HID TAS256X
// (supersedes the SPKAMP lane zero-scope NEGATIVE; evidence and
// per-repo verdicts in acpi/TASWIN-AUDIT.md, harness
// scripts/test-taswin.py, logs/phase-taswin-*.log).
//
// Why positive now (beyond-BSP search, DZ lane):
//   * Windows INF found: woa-miatoll/tas256X_win@f195c26
//     tas256X_win/tas256X_win.inf:27 binds ACPI\TAS256X (Media class,
//     KMDF SPB client). No BSP INF binds it (Moorea/Lahaina/Atoll
//     0 hits, SPKAMP lane) — the driver lives in the miatoll WoA
//     community repo, source only (no prebuilt .sys/.cat release).
//   * Driver parses _CRS generically (Device.c OnPrepareHardware:
//     CmResourceTypeConnection serial-I2C + CmResourceTypeInterrupt;
//     >=1 of each required; second pair selects dual-speaker mode),
//     so one A71 descriptor set needs no driver resource changes.
//   * Sister constructs (Silicium-ACPI@d95abf4): surya \_SB.SPK1
//     TAS256X _DEP {GIO0,IC10}; miatoll AUDD.SPK1 single 0x4C IRQ
//     pin 0x21 _DEP {GIO0,IC10,AFT1}; vayu dual 0x4C/0x4D pins
//     0x5B/0x5A. A71 form below is the surya top-level placement
//     retargeted to A71 DT (miatoll placement is impossible: A71
//     merged7 deliberately has no ADSP.ADCM.AUDD container).
//
// A71 DT retarget (exact; overlay r07 + mainline a71.dts):
//   * I2C 0x004C single address (mono, ti,channels=1) on SE0 —
//     merged7 \_SB.I2C1 (0x00880000/0x4000, IRQ633). Bus speed
//     0x000186A0 = 100 kHz stock SE0 (overlay qcom,clk-freq-out;
//     sisters use 400 kHz on their own buses — A71 DT value kept).
//   * IRQ TLMM89 (ti,irq-gpio <&tlmm 0x59 0>): GpioInt Level/
//     ActiveLow per all three sisters and stock techpack
//     tas2562-regmap.c:1091 IRQF_TRIGGER_FALLING (DT flags field
//     is unused by that driver). Sister pins 0x5B/0x5A/0x21 and
//     surya pin 0x08-as-IRQ are NOT copied (91 = A71 hall sensor).
//   * Reset TLMM8 (ti,reset-gpio, shared with touch reset):
//     emitted as GpioIo Shared (not surya's GpioInt shape — the
//     tas driver would take a second GpioInt as InterruptB; and
//     not Exclusive — merged7 TSC1 already holds the sole
//     Exclusive pin-8 claim). The tas driver ignores GpioIo
//     resources entirely (OnPrepareHardware default case; reset
//     is a software register write), so this descriptor records
//     DT truth and is removable in one line if the Resource Hub
//     rejects the mixed Exclusive/Shared pin-8 pairing.
//
// Deliberately NOT emitted:
//   * \_SB.AFT1 (AFLT0001 AudFilter companion, miatoll form): its
//     _DEP target \_SB.ADSP.ADCM.AUDD does not exist in A71
//     merged7 (containers deferred by AUDIO lane), and the tas
//     driver powers the amp in EvtDeviceD0Entry without the
//     AudFilter callback. Follow-on only, with the AUDD container
//     decision. SPK1 _DEP therefore omits AFT1 (surya form).
//   * Second I2C address 0x004D / second IRQ: A71 is single mono
//     TAS2562; dual-speaker mode would also fail the driver's
//     TAS2564 chip-ID check on the B context.
//
// Driver adaptation residuals (build-time, not ACPI — see audit):
// restore CsAudio callback impl from tas2557_win origin (dropped
// in this fork, link step), verify rx mode (single path hardcodes
// STEREO_DOWNMIX=3; A71 mono slot mapping may need MONO_LEFT/
// RIGHT), IV slot/width (DT imon0/vmon2, iv-width 12 vs driver
// hardcoded 16-bit), 24/16 format + 48 kHz defaults, then build
// ARM64 and sign. The INF binds ACPI\TAS256X regardless.
//
// Merge recipe: insert this Scope (\_SB) block anywhere inside
// \_SB after Device (I2C1)/Device (GIO0) (anchor used by harness:
// before Device (IC10), same slot as the touchwin fragment), or
// append inside the DefinitionBlock after the \_SB scope closes
// (harness snapshot form; appending after the DefinitionBlock's
// final brace is outside it and iasl aborts 6126). Compile with
// `iasl -vw 6035`: TAS256X is a 7-char HID with non-hex suffix,
// which iasl flags (6035) but stock Xiaomi DSDTs carry verbatim
// and the INF binds as ACPI\TAS256X. No other namespace change.

Scope (\_SB)
{
        Device (SPK1)
        {
            Name (_HID, "TAS256X")  // _HID: Hardware ID (tas256X_win.inf binds ACPI\TAS256X)
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Name (_DEP, Package (0x02)  // _DEP: Dependencies (surya form; AFT1 absent on A71, see header)
            {
                \_SB.GIO0,
                \_SB.I2C1
            })
            Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings
            {
                Name (RBUF, ResourceTemplate ()
                {
                    I2cSerialBusV2 (0x004C, ControllerInitiated, 0x000186A0,
                        AddressingMode7Bit, "\\_SB.I2C1",
                        0x00, ResourceConsumer, , Exclusive,
                        )
                    GpioInt (Level, ActiveLow, Exclusive, PullNone, 0x0000,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                        )
                        {   // Pin list — IRQ TLMM89 (A71 DT ti,irq-gpio 0x59)
                            0x0059
                        }
                    // Reset TLMM8 (A71 DT ti,reset-gpio; shared net,
                    // TSC1 holds sole Exclusive claim). TAS driver
                    // ignores GpioIo; SoftwareReset register write
                    // is its reset path. PullDown = idle-low =
                    // deasserted for ACTIVE_HIGH reset.
                    GpioIo (Shared, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                        )
                        {   // Pin list
                            0x0008
                        }
                })
                Return (RBUF) /* \_SB_.SPK1._CRS.RBUF */
            }
        }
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

        // IOMMU companions (GPUIMM lane; sister-exact header-only).
        // surya:30004-30016 (SM7150): HID QCOM149B, _SUB alias, _UID.
        // No _CRS/_STA/_DEP/_HRV in either sister (a52q:41589-41601
        // same shape, SM7125 HID QCOM089B) and no DT node: DT has only
        // two SMMUs (apps_smmu = MMU0, adreno_smmu = MMU1). Distinct
        // from MMU0/MMU1 (QCOM1409 / qcsmmu7150.inf): Moorea BSP
        // qciommu7150.inf binds plain ACPI\QCOM149B (no REV line),
        // so no _HRV needed. Inventing _CRS here would duplicate the
        // MMU0/MMU1 windows. See acpi/GPUIMM-AUDIT.md.
        Device (IMM0)
        {
            Name (_HID, "QCOM149B")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
        }

        Device (IMM1)
        {
            Name (_HID, "QCOM149B")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, One)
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
            // GPUIMM: sister _DEP restored verbatim (surya:30033-30045
            // / a52q:41618-41630, 10 targets). All 10 present now:
            // IMM0/IMM1 added above; MMU0/MMU1/PEP0/PMIC/PILC/RPEN/
            // TREE/SCM0 already in merged5. See acpi/GPUIMM-AUDIT.md.
            Name (_DEP, Package (0x0A)
            {
                \_SB.MMU0,
                \_SB.MMU1,
                \_SB.IMM0,
                \_SB.IMM1,
                \_SB.PEP0,
                \_SB.PMIC,
                \_SB.PILC,
                \_SB.RPEN,
                \_SB.TREE,
                \_SB.SCM0
            })
            // GPU0 MDSS window + _DOD stub (proposed, GPU0CRS lane;
            // see acpi/GPU0CRS-AUDIT.md). Window/IRQ traced: sisters
            // surya:30050-30061 / a52q:41635-41646
            // (0x0AE00000+0x151000, IRQ 0x73); A71 DT mdss reg
            // <0 0x0AE00000 0 0x1000> (sm7150.dtsi:1571), IRQ
            // <GIC_SPI 83 IRQ_TYPE_LEVEL_HIGH> (dtsi:1584; GIC_SPI=0,
            // IRQ_TYPE_LEVEL_HIGH=4) -> ACPI 83+32=115 (0x73)
            // Level/ActiveHigh. Only this window/IRQ: other sister
            // GPU0 windows/IRQs deferred. _DEP restored above
            // (GPUIMM lane); no GpioIo (sister pin 0x21 != A71 panel
            // TLMM11/10; deferred).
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
            // DPCC (gpu175 landing): verbatim surya GPU0 body; \_SB.CCST at merged9 L493.
            Method (DPCC, 2, NotSerialized)
            {
                Return (\_SB.CCST)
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

        // MERGED4: BTNS manual transplant from patches/btns-pon-complete.patch (BP vs perfect3);
        // merged3 single-pin btns-complete BTNS replaced below. See MERGE4-REPORT.md.
        // Buttons on PM01 (QCOM1430, qcpmicgpio7150): index 0 pin 0
        // power (emulated PON KPDPWR, ExclusiveAndWake), index 1 pin 2
        // volume-up (PM6150L GPIO2 ACTIVE_LOW, DT bias-pull-up ->
        // PullUp), index 2 pin 1 volume-down (emulated PON RESIN,
        // Exclusive). Pins 0/1: driver-emulated PON per surya and the
        // 15/15 sister corpus (PM01 _DSM1 {0, 1}); no Qualcomm text
        // names pin0=KPDPWR on 7150 -- corpus inference, worst case
        // inert. Supersedes a71-dsl-btns-complete.patch for BTNS:
        // apply this INSTEAD, never both. No _AEI/_Lxx (sisters none;
        // HidInterrupt.sys consumes the GpioInts). See
        // acpi/BTNSPON-AUDIT.md and acpi/PON-WIN-AUDIT.md.
        Device (BTNS)
        {
            Name (_HID, "ACPI0011")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    GpioInt (Edge, ActiveBoth, ExclusiveAndWake, PullDown, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,)
                    { 0x0000 }
                    GpioInt (Edge, ActiveLow, ExclusiveAndWake, PullUp, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,)
                    { 0x0002 }
                    GpioInt (Edge, ActiveBoth, Exclusive, PullDown, 0x0000,
                        "\\_SB.PM01", 0x00, ResourceConsumer, ,)
                    { 0x0001 }
                })
                Return (RBUF)
            }
            Name (_DSD, Package (0x02)
            {
                ToUUID ("fa6bd625-9ce8-470d-a2c7-b3ca36c4282e"),
                Package (0x04)
                {
                    Package (0x05) { Zero, One, Zero, One, 0x0D },
                    Package (0x05) { One, Zero, One, One, 0x81 },
                    Package (0x05) { One, One, One, 0x0C, 0xE9 },
                    Package (0x05) { One, 0x02, One, 0x0C, 0xEA }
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

        // ---- MERGED3: acpi/extra-wlan-bt.dsl (verbatim) ----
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
    // child ID. _DEP restored (WIFI-AUDIT/AMSS-AUDIT step 2): sister
    // {GLNK,PILC,RFS0,RPEN,SSDD} (surya:29382-29389) + PEP0 cumulative.
    Device (AMSS)
    {
        Name (_HID, "QCOM141E")
        Alias (\_SB.PSUB, _SUB)
        Name (_CCA, Zero)
        Name (_DEP, Package (0x06) { \_SB.PEP0, \_SB.GLNK, \_SB.PILC, \_SB.RFS0, \_SB.RPEN, \_SB.SSDD })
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
                Method (_STA, 0, NotSerialized)
                {
                    If (((\_SB.SOID == 0x0194) && (\_SB.PLST == One)))
                    {
                        Return (Zero)
                    }
                    Else
                    {
                        Return (0x0F)
                    }
                }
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

        // ---- MERGED3: acpi/extra-amss-deps.dsl (verbatim + amss-pilc-subsys temp patch) ----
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

    // PILC (peripheral image loader controller). No _DEP/_CRS/_DSM
    // in sisters. Sister Scope _SUB method (surya:29638-29646)
    // returns \_SB.PSUB by default; its SOID==0x01EF -> "IDPA7150"
    // branch is dead (SOID never assigned, stays 0xFFFFFFFF; SOID
    // absent in a71.dsl). Alias reproduces the default branch with
    // A71 PSUB=SEC07150 -- see acpi/PILC-AUDIT.md.
    Device (PILC)
    {
        Name (_HID, "QCOM14DF")
        Alias (\_SB.PSUB, _SUB)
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
        Method (_STA, 0, NotSerialized)
        {
            If (((\_SB.SOID == 0x0194) && (\_SB.PLST == One)))
            {
                Return (Zero)
            }
            Else
            {
                Return (0x0B)
            }
        }
    }
}

        // ---- MERGED3: acpi/extra-usb-sdc-fix.dsl (verbatim) ----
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

        // ---- MERGED3: acpi/extra-storage.dsl (verbatim; SDC2 _CID PNP0D40) ----
// Phase-storage fragment: UFS0/SDC2 Windows driver binding.
// POSITIVE for SDC2 only (doc-proven inbox _CID); UFS0 untouched.
// See acpi/STORAGE-AUDIT.md; proof: scripts/test-storage-acpi.py.
//
// Evidence summary:
//   1. No INF in Moorea BSP @3a2f39b (109 INFs, UTF-16 decoded)
//      binds QCOM24A5 (UFS0) or QCOM2466 (SDC2): 0 hits for
//      24A5/2466/ufshc/sdhci/storahci/stornvme/UASP/inbox in INFs.
//   2. UFS0: a real StorPort miniport INF exists outside the BSP —
//      uke_ufs.inf (MuxYang/uke-woa-repository @7051f4a) binds
//      ACPI\QCOM24A5 directly, so no _CID addition is needed or
//      proven for UFS0. Its hwinit is SM7675-targeted; SM7150
//      applicability is a driver-port question, not an ACPI one.
//      No sister UFS0 _DSM/_DMA/GRT exists to copy (surya/a52q/
//      sweet UFS0 all lack _DSM; Microsoft documents no UFS _CID).
//   3. SDC2: no INF anywhere found binds ACPI\QCOM2466 (GitHub
//      code search extension:inf = 0 hits). But Microsoft Learn
//      "Other ACPI Namespace Objects" (SD host controllers section)
//      documents the Windows inbox SDA-standard driver contract:
//      vendor _HID + _UID + _CID PNP0D40 + _CRS. The inbox sample
//      INF (microsoft/Windows-driver-samples sd/miniport/sdhc/
//      sdhc.inx:33) models ACPI\PNP0D40. perfect2 SDC2 has _HID
//      QCOM2466 + _UID + _CRS but NO _CID, so the inbox driver
//      cannot match it today. This fragment adds exactly that
//      doc-proven _CID. Whether the generic inbox driver tolerates
//      the MSM SDCC register/clock behavior needs a device test;
//      that risk is recorded, not solved, here.
//
// Insert inside \_SB (or at DefinitionBlock root; absolute path).
Scope (\_SB.SDC2)
{
    Name (_CID, "PNP0D40")
}

        // ---- MERGED3: acpi/extra-power.dsl (verbatim; comment-only zero-scope) ----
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

        // ---- MERGED3: acpi/extra-pep0.dsl (trimmed vs perfect3; pep0-thtz-table temp patch applied) ----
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
        // THTZ sensor->zone ground truth (phase-thtz, see
        // acpi/THTZ-MAP.md). Numbering verdict: sister/qcpep
        // THTZ Arg0 is the TZ NUMBER (1,3,5,9,15,18,40 below),
        // NOT a DT sensor channel. DT channel is S2ZN element
        // [2] with controller element [1] (0=tsens0, 1=tsens1);
        // never equate Arg0 with channel (TZ3 Arg0=3 ->
        // tsens0/9, TZ40 Arg0=40 -> tsens1/1; only TZ1 coincides).
        // S2ZN is A71-new in sister PEP0 Package style (surya
        // THTZ itself contains no Package); qcpep reading of
        // S2ZN is unproven. THTZ dispatch below is the sister
        // encoding (surya:563-1534, a52q:830-1801), restricted
        // to the 7 zones of extra-thermal.dsl and Arg3==0
        // (_PSV/TPSV): those TZs define no TTSP/TTC1/TTC2/TCRT
        // Names, so sister Arg3=1..4 branches return 0xFFFF
        // here. All other Arg0 stub 0xFFFF (sister sentinel):
        // sister-only 7,16,17,19,20,21,22,38,41,99 and the 25
        // DT zones with no TZ device (listed in THTZ-MAP.md).
        Name (S2ZN, Package (0x07)
        {
            Package (0x03) { One, Zero, One },  // TZ1 cpu-0-0-thermal tsens0/1
            Package (0x03) { 0x03, Zero, 0x09 },  // TZ3 cpu-1-0-thermal tsens0/9
            Package (0x03) { 0x05, Zero, 0x0D },  // TZ5 gpuss-0-thermal tsens0/13
            Package (0x03) { 0x09, One, 0x06 },  // TZ9 mdm-core-thermal tsens1/6
            Package (0x03) { 0x0F, Zero, 0x07 },  // TZ15 cpuss-0-thermal tsens0/7
            Package (0x03) { 0x12, Zero, 0x08 },  // TZ18 cpuss-1-thermal tsens0/8
            Package (0x03) { 0x28, One, One }  // TZ40 cwlan-thermal tsens1/1
        })
        Method (THTZ, 4, NotSerialized)
        {
            If ((Arg0 == One))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ1.TPSV = Arg1
                        Notify (\_SB.TZ1, 0x81)
                    }
                    Return (\_SB.TZ1._PSV ())
                }
                Return (0xFFFF)
            }
            ElseIf ((Arg0 == 0x03))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ3.TPSV = Arg1
                        Notify (\_SB.TZ3, 0x81)
                    }
                    Return (\_SB.TZ3._PSV ())
                }
                Return (0xFFFF)
            }
            ElseIf ((Arg0 == 0x05))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ5.TPSV = Arg1
                        Notify (\_SB.TZ5, 0x81)
                    }
                    Return (\_SB.TZ5._PSV ())
                }
                Return (0xFFFF)
            }
            ElseIf ((Arg0 == 0x09))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ9.TPSV = Arg1
                        Notify (\_SB.TZ9, 0x81)
                    }
                    Return (\_SB.TZ9._PSV ())
                }
                Return (0xFFFF)
            }
            ElseIf ((Arg0 == 0x0F))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ15.TPSV = Arg1
                        Notify (\_SB.TZ15, 0x81)
                    }
                    Return (\_SB.TZ15._PSV ())
                }
                Return (0xFFFF)
            }
            ElseIf ((Arg0 == 0x12))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ18.TPSV = Arg1
                        Notify (\_SB.TZ18, 0x81)
                    }
                    Return (\_SB.TZ18._PSV ())
                }
                Return (0xFFFF)
            }
            ElseIf ((Arg0 == 0x28))
            {
                If ((Arg3 == Zero))
                {
                    If (Arg2)
                    {
                        \_SB.TZ40.TPSV = Arg1
                        Notify (\_SB.TZ40, 0x81)
                    }
                    Return (\_SB.TZ40._PSV ())
                }
                Return (0xFFFF)
            }
            Return (0xFFFF)
        }
    }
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

        // ---- MERGED3: acpi/extra-thermal.dsl (verbatim) ----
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
        Method (_STA, 0, NotSerialized)
        {
            If ((\_SB.SOID == 0x01EF))
            {
                Return (Zero)
            }
            Else
            {
                Return (0x0F)
            }
        }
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
        Method (_DEP, 0, NotSerialized)  // DEP-AUDIT: sister {PEP0,ADC1,ADC2}
        {
            Return (Package (0x03) { \_SB.PEP0, \_SB.ADC1, \_SB.ADC2 })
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
        Method (_DEP, 0, NotSerialized)  // DEP-AUDIT: sister {PEP0,ADC1,ADC2}
        {
            Return (Package (0x03) { \_SB.PEP0, \_SB.ADC1, \_SB.ADC2 })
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

        // ---- MERGED3: acpi/extra-abd.dsl (verbatim) ----
// Phase-abd fragment: PEP0 episode Field (FLD0) for Galaxy A71.
// RESULT: exactly one traced piece shipped — Field FLD0 over ABD.ROP1
// inside PEP0, byte-identical to both sisters (surya:1606-1616,
// a52q:1873-1883, Silicium-ACPI@d95abf4). Its target region
// \_SB.ABD.ROP1 already exists in acpi/a71-perfect.dsl (ABD device
// L50-68, verbatim surya ABD; qcabd.inf binds QCOM1427, see
// PERFECT-AUDIT.md), so this fragment must NOT redeclare ABD or PEP0.
//
// NEGATIVE (nothing else traced for A71 — see acpi/ABD-AUDIT.md):
//   * No _PS0/_PS3 episode writers: sister writers NFCD (surya only),
//     CAMS, CAMF, TSC1 have no device in a71-perfect.dsl. The episode
//     buffer bytes (STAT/DVAL/DEID, qcpep7150-private) map to no
//     DT-traced RPMH rail/GDSC/clock, so no writer body is invented.
//   * No \_SB.ESNL / \_SB.DBFL: writer prerequisites with no writer.
//   * No SYSM/CLUS containers: sister SYSM>CLUS>CPU0-7 hierarchy would
//     duplicate perfect's flat \_SB.CPU0-7 (perfect-lane restructure);
//     CLUS D2 pair (5900/3000) has no A71 DT level, and the container
//     _LPI entry-register integers (0x20/0x40/0xB300) have no PSCI
//     domain-id trace in sm7150.dtsi (psci node: arm,psci-1.0/smc,
//     one cluster_pd, no idle-states, no domain ids).
//
// FLD0 alone is inert until a writer device lands: declaring a
// BufferAcc field over a GenericSerialBus region performs no access;
// sister writers guard every store with If (\_SB.ABD.AVBL).
// Compile-checked by scripts/test-abd-acpi.py (merged with an
// a71-perfect.dsl snapshot in tmp/phase-abd/harness/).
Scope (\_SB.PEP0)
{
    Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)
    {
        Connection (
            I2cSerialBusV2 (0x0001, ControllerInitiated, 0x00000000,
                AddressingMode7Bit, "\\_SB.ABD",
                0x00, ResourceConsumer, , Exclusive,
                )
        ),
        AccessAs (BufferAcc, AttribRawBytes (0x15)),
        FLD0,   168
    }
}

        // ---- MERGED3: acpi/extra-display.dsl (verbatim; comment-only zero-scope) ----
// Phase-display fragment: MDP/DSI display ACPI device for Galaxy A71.
// RESULT: NEGATIVE — zero devices added. This file intentionally
// contains no Scope, Device, _HID or _CRS. Evidence:
// acpi/DISPLAY-AUDIT.md; harness scripts/test-display-acpi.py.
//
// Why no device: neither sister DSDT (Silicium-ACPI@d95abf4 surya
// SM7150, a52q SM7125) defines an MDP, DSI, DSS or DISP device. The
// MDSS register window (0x0AE00000), its interrupt (0x73 = SPI 83+32)
// and the display-output list (_DOD) all live inside GPU0
// (surya QCOM143A, a52q QCOM083A) on the sisters, and the Moorea
// SM7150 reference IORT likewise names only \_SB.GPU0. A71's perfect
// DSDT keeps GPU0 header-only by design: the sister GPU0 _CRS bases
// disagree with the A71 DT and its _DEP chain (IMM0/IMM1/PILC/RPEN/
// TREE) is unsatisfiable here (acpi/GPU-AUDIT.md).
//
// Windows display path on A71 today is therefore not an ACPI display
// device: UEFI DisplayDxe GOP drives the S6E3FA9 panel directly
// (1080x2400 cmd-mode, 4 lanes), the DT simple-framebuffer hands the
// kernel the boot splash, and the Moorea DXKM INF binds only
// ACPI\VEN_QCOM&DEV_143A (GPU0) — bind on A71 still unproven. An
// invented MDP/DISP node would match no INF, reuse a HID nobody
// defined, and claim the same 0x0AE00000 window as GPU0._CRS.
//
// Traced but deliberately NOT emitted (no device to attach to; see
// acpi/GPIO-AUDIT.md deferred #1): panel reset TLMM11, TE TLMM10,
// OCTA rails TLMM69 (vddi) / TLMM64 (vddr), ub-con-det TLMM66.
// Revisit only with a real display-device contract: stock SM7150
// QRD/IDP Windows-BSP ACPI (or retail A71 stock ACPI) showing the
// device name, HID and _CRS shape, plus an INF that matches it.

        // ---- MERGED3: acpi/extra-tmp.dsl (verbatim; comment-only zero-scope) ----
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

        // ---- MERGED3: acpi/extra-gpu-clean.dsl (verbatim; comment-only, delta 0 vs perfect3) ----
// extra-gpu-clean.dsl -- deduped replacement for acpi/extra-gpu.dsl.
// Delta vs perfect2 (perfect + cls-fix + gpu0-crs) is ZERO: every code
// element of the original fragment is already present, identically or
// equivalently, in the base. This file therefore contains no ASL
// statements; appending it changes nothing (comment-only include).
// Do NOT append acpi/extra-gpu.dsl itself: its GPU0 _CLS Scope and its
// MMU1 device both collide with base objects (iasl Error 6074).
// Element-by-element evidence: acpi/GPU-CLEAN-AUDIT.md.
// Verified by: scripts/test-gpu-clean.py.

        // ---- MERGED4: acpi/extra-adspcdsp.dsl (verbatim; ARPC/ADSP/CDSP) ----
// Phase-ADSPCDSP fragment: ADSP/CDSP subsystem devices for A71
// (SM7150). Include inside \_SB AFTER acpi/extra-amss-deps.dsl
// (see acpi/ADSPCDSP-AUDIT.md). Compile-checked by
// scripts/test-adspcdsp.py against a temp merged2 copy.
//
// Why: Moorea qcsubsys7150.inf binds plain ACPI\QCOM141D/QCOM1423
// (SUBSYS_Device_ADSP / SUBSYS_Device), and the extension INFs
// qcsubsys_ext_adsp7150.inf / qcsubsys_ext_cdsp7150.inf carry
// &SUBSYS_SEC07150 Models lines for DEV_141D/DEV_1423 whose
// install sections copy the DSP firmware/.so files and register
// AdspImagePath/CdspImagePath. No A71 DSL (perfect3/merged2)
// contains these devices, so both the base binding and the ext
// sections are inert today. The PIL_Device_Ext (DEV_14DF) and
// PDSR_Device_JSN_EXT (DEV_14DC) sections of the same ext INFs
// already bind via PILC/PDSR in merged2 and are not duplicated
// here. There is no SAM0/PROXY device in any A71 DSL and AMSS
// (QCOM141E) cannot match DEV_141D/DEV_1423.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya, SM7150):
//   ADSP surya:29221-29249, CDSP surya:29594-29624 (a52q:
//   40724/41097 same shapes; SM7125 HIDs QCOM081D/QCOM0823 are
//   NOT used -- they would not match Moorea 7150 INF Models).
// _DEP (sister verbatim): {PEP0, PILC, GLNK, IPC0, RPEN, SSDD,
// ARPC}; ARPC (surya:39210-39220) is emitted first as the traced
// closure so every _DEP target resolves in merged2+fragment.
// _CRS: single wdog Interrupt, Edge -- ADSP 0xC2 (SPI162+32,
// sm7150.dtsi:2369 "wdog"), CDSP 0x262 (SPI578+32, :2516);
// identical in surya and a52q. No Memory32Fixed: neither sister
// emits the PIL region in ACPI (0x97F00000+0x2800000 ADSP /
// 0x96100000+0x1E00000 CDSP stay PIL registry values via the
// patched ext INFs; DT memory-region owns them in DT terms).
// _STA 0x0F verbatim from sisters. _SUB: Alias reproduces the
// sister default (surya CDSP Alias in-device; ADSP Scope Method
// returning \_SB.PSUB, surya:29667) with A71 PSUB=SEC07150 --
// same adaptation as PILC/AMSS in extra-amss-deps (merged2).
// Nested sister ADSP children (SLM1/ADCM/AUDD/MBHC/QCRT,
// surya:29251-29377) are deliberately NOT copied: audio-codec
// lane territory, not needed for subsystem-load binding.
Scope (\_SB)
{
    // ARPC (ADSP RPC transport). _DEP closure for ADSP/CDSP;
    // HID also binds Moorea qcadsprpc7150.inf (plain QCOM1460).
    Device (ARPC)
    {
        Name (_DEP, Package (0x03) { \_SB.MMU0, \_SB.GLNK, \_SB.SCM0 })
        Name (_HID, "QCOM1460")
        Alias (\_SB.PSUB, _SUB)
    }

    // ADSP (audio DSP). Base qcsubsys creates \Device\SUBSYS_ADSP
    // + slim6/audio children from this device; ext_adsp copies
    // qcadsp7150.mbn/.so + AdspImagePath onto it.
    Device (ADSP)
    {
        Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.PILC, \_SB.GLNK, \_SB.IPC0, \_SB.RPEN, \_SB.SSDD, \_SB.ARPC })
        Name (_HID, "QCOM141D")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000000C2 }
            })
            Return (RBUF)
        }
    }

    // CDSP (compute DSP). Ext_cdsp copies qccdsp7150.mbn/.so +
    // CdspImagePath onto it; compute path itself is optional
    // (FastRPC), enumeration is not.
    Device (CDSP)
    {
        Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.PILC, \_SB.GLNK, \_SB.IPC0, \_SB.RPEN, \_SB.SSDD, \_SB.ARPC })
        Name (_HID, "QCOM1423")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x00000262 }
            })
            Return (RBUF)
        }
    }
}

// MERGED7: acpi/extra-audio.dsl verbatim (CT lane, ARPD QCOM148A _DEP {ADSP,ARPC})
// Phase-audio fragment: ARPD ACPI device for A71 (SM7150).
// Include inside \_SB (Scope-wrapped, like extra-auds.dsl /
// extra-adspcdsp.dsl) on top of acpi/merged5/a71-merged5.dsl,
// AFTER the extra-adspcdsp block (ARPD _DEP targets \_SB.ADSP
// and \_SB.ARPC live there). Evidence: acpi/AUDIO-AUDIT.md;
// harness: scripts/test-audio-acpi.py; logs/phase-audio-*.log.
//
// POSITIVE (1 device):
//   ARPD surya:39222 QCOM148A, _DEP {ADSP,ARPC}, no _CRS/_STA;
//   Moorea qcadsprpcd7150.inf:46,49 binds plain ACPI\QCOM148A.
//   DEVICE-GAP-AUDIT \_SB.ARPD UNKNOWN revisited: its premise
//   ("cannot confirm population beyond ADSP presence") is now
//   satisfied -- ADSP/ARPC are in merged5.
//
// NEGATIVE (no device emitted here; per-device evidence in
// AUDIO-AUDIT.md classification table):
//   \_SB.BAM5, \_SB.SPK1, \_SB.CDI, \_SB.ADSP.SLM1,
//   \_SB.ADSP.ADCM, \_SB.ADSP.ADCM.AUDD, ...AUDD.MBHC,
//   ...AUDD.QCRT. Null-HID containers fail INF match (drivers
//   bind registry-created child PDOs ADSP\QCOM1410/1424 ->
//   ADCM\QCOM1425 -> AUDD\QCOM142C/1437); SPK1 has no TAS256X
//   INF in the Moorea 7150 BSP and its sister GpioInt pin 91
//   is the A71 hall-sensor pin, not the tas2562 IRQ (gpio89);
//   BAM5 sister window exceeds every A71 DT slim window and
//   slim_aud is disabled on A71 (tavil slave disabled, active
//   codec is SoundWire WCD937x).
//
// Codec hardware (WCD937x over SoundWire, TX/RX/VA macros,
// TAS2562 over MI2S) has NO ACPI device in either sister
// (0 hits): it is enumerated behind ADSP firmware (APR/Q6),
// not via ACPI. Do not invent codec HIDs here.
Scope (\_SB)
{
    // ARPD (ADSP RPC daemon). Sister surya:39222-39231 verbatim
    // shape. _SUB alias is sister-faithful but inert for
    // matching: qcadsprpcd7150.inf has only plain
    // ACPI\QCOM148A Models lines, no &SUBSYS_ line (same
    // situation as BS ARPC in merged5). No _CRS in sister
    // (DT subset check vacuous); DT audio channel evidence is
    // sm7150.dtsi remoteproc_adsp + apr_audio_svc.
    Device (ARPD)
    {
        Name (_DEP, Package (0x02)
        {
            \_SB.ADSP,
            \_SB.ARPC
        })
        Name (_HID, "QCOM148A")  // _HID: Hardware ID
        Alias (\_SB.PSUB, _SUB)
    }
}

        // ---- MERGED4: acpi/extra-auds-clean.dsl (verbatim (CC clean lane; supersedes extra-auds.dsl)) ----
// Phase-ARPC clean fragment: deduped copy of acpi/extra-auds.dsl
// (BV lane, ARPC/AUDS/QSM/SEN2) for merged4. Include inside \_SB
// (Scope-wrapped, like extra-auds.dsl / extra-adspcdsp.dsl) on top of
// acpi/merged3/a71-merged3.dsl, AFTER acpi/extra-adspcdsp.dsl (BS).
// Evidence: acpi/AUDS-AUDIT.md (BV), acpi/ARPC-AUDIT.md (CC dedup);
// harness: scripts/test-arpc-dedup.py.
//
// Changes vs extra-auds.dsl (everything else verbatim):
//   (a) ARPC device REMOVED. BS extra-adspcdsp.dsl already emits the
//       canonical ARPC as ADSP/CDSP _DEP closure: identical
//       _DEP {MMU0,GLNK,SCM0} and _HID QCOM1460, no _CRS/_STA in either
//       copy, plus sister `Alias (\_SB.PSUB, _SUB)` that BV lacks.
//       BV has no extra traced element BS lacks. Keeping both fails
//       iasl Error 6074 (Name already exists \_SB.ARPC) -- reproduced
//       logs/phase-arpc-repro.log. BS ARPC is sole copy at merged4.
//   (b) SEN2 _DEP restored to full sister form
//       {\_SB.IPC0,\_SB.ADSP,\_SB.ARPC} (surya SEN2) from BV trimmed
//       {\_SB.IPC0,\_SB.ARPC}. Full form compiles only with BS ADSP
//       present (BV trimmed because merged3 alone has no ADSP:
//       iasl Error 6084 \_SB.ADSP, acpi/AUDS-AUDIT.md SEN2 row).
//       \_SB.ARPC now resolves via the BS copy above.
//
// _SUB: AUDS/QSM/SEN2 still carry no _SUB Alias (BV decision, AUDS-
// AUDIT.md): none of their Moorea INFs has an &SUBSYS_ Models line
// for QCOM14D2/QCOM1420/QCOM146C, so plain HID/_CID binds. ARPC's
// _SUB arrives with the BS copy (sister-faithful, inert for its
// plain-QCOM1460 INF -- see ARPC-AUDIT.md).
Scope (\_SB)
{
    // AUDS (Qualcomm Audio Service). Header-only in sisters.
    // Codec hardware is DT-side (wcd937x_tx/rx + sound node,
    // sm7150-samsung-a71.dts:2071/2088/2136); no sister _CRS/_DEP
    // exists to trace. Moorea AudioService7150.inf binds plain
    // ACPI\QCOM14D2 (SYSTEM service, NO_DRV -- see AUDS-AUDIT.md
    // audio-path consequence). This device alone gives no audio
    // output: WCD/ADSP path rides the BS/audio lanes.
    Device (AUDS)
    {
        Name (_HID, "QCOM14D2")
        Name (_UID, Zero)
    }

    // QSM (ADSP service manager, qcsubsys SERVICEMANAGER).
    // _CRS window 0x97F00000/0x600000 is inside DT adsp_mem
    // reg 0x97F00000/0x2800000 (sm7150.dtsi:304-305); surya base
    // used, not a52q 0x9A800000 (SM7125). _DEP targets all
    // present in merged3. Moorea qcsubsys7150.inf binds plain
    // ACPI\QCOM1420.
    Device (QSM)
    {
        Name (_HID, "QCOM1420")
        Name (_DEP, Package (0x04) { \_SB.GLNK, \_SB.IPC0, \_SB.PILC, \_SB.RPEN })
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite,
                    0x97F00000,
                    0x00600000,
                    )
            })
            Return (RBUF)
        }
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // SEN2 (SSC sensor device via ADSP). HID QCOM149F has no INF;
    // _CID QCOM146C binds Moorea qcSensors7150.inf (plain
    // ACPI\QCOM146C). DT trace is stock-only: ssc_core
    // (sm7150-sec-a71-eur-overlay-r07.dts:5698-5700); mainline
    // sm7150.dtsi / a71.dts have no ssc/slpi node (SM7150 SSC runs
    // on ADSP). No sister _CRS. _DEP is the FULL sister list
    // {IPC0,ADSP,ARPC} (restored in this clean fragment; compiles
    // at merged4 because BS supplies ADSP + ARPC).
    Device (SEN2)
    {
        Name (_DEP, Package (0x03) { \_SB.IPC0, \_SB.ADSP, \_SB.ARPC })
        Name (_HID, "QCOM149F")
        Name (_CID, "QCOM146C")
    }
}

        // ---- MERGED4: acpi/extra-ipa.dsl (verbatim; GSI/TREE/IPA) ----
// Phase-IPA fragment: IPA + GSI cellular data-plane devices for A71
// (SM7150). Include inside \_SB AFTER acpi/extra-amss-deps.dsl
// (merged3 order: wlan-bt, amss-deps, usb-sdc-fix, storage, power,
// pep0, thermal, abd, display/tmp/gpu-clean, then this fragment;
// dependency-first inside the fragment: GSI + TREE before IPA --
// see acpi/IPA-AUDIT.md). Compile-checked by
// scripts/test-ipa-acpi.py against a temp merged3 copy.
//
// Why: Moorea BSP binds each device by its own plain ACPI HID --
// qcipa7150.inf Models ACPI\QCOM1470 (2 lines, TI + plain) and
// qcgsi7150.inf ACPI\QCOM1483 (2 lines); neither INF carries a
// SUBSYS_ line, so no INF patch is needed and the _SUB alias below
// is the harmless sister pattern (PnP also generates a
// &SUBSYS_SEC07150 ID matching no Models line; plain-HID match
// binds -- SUBSYS-AUDIT.md). IPA is NOT created by the qcsubsys/
// AMSS proxy (that creates the QCMS WLAN child QCOM142B under
// AMSS); IPA/GSI each need their own ACPI device, exactly as on
// surya/a52q. AMSS (merged3) remains the modem-control/subsystem
// parent; IPA/GSI are the data plane it does not cover.
//
// Sister pattern (Silicium-ACPI@d95abf4, surya SM7125-family
// spelling kept -- it is the Moorea/SM7150 HID; a52q QCOM0870/
// QCOM0883/QCOM0876 are SM7125 spellings and would not bind):
//   IPA  surya:39289-39318  HID QCOM1470, _UID Zero, Alias _SUB,
//        _DEP {PEP0,RPEN,TREE,MMU0,GSI,GLNK,IPC0}, Scope _STA 0x0F.
//   GSI  surya:39328-39352  HID QCOM1483, _UID Zero, Alias _SUB,
//        _DEP {PEP0}, Scope _STA 0x0F.
//   TREE surya:39029-39054  HID QCOM1476, _UID Zero, Alias _SUB,
//        _STA 0x0F -- emitted header-only (ADAPT, see below) as
//        the _DEP closure so the sister IPA _DEP resolves
//        verbatim; same treatment as RFS0 in extra-amss-deps and
//        ARPC in extra-adspcdsp.
// _CRS is A71 DT-traced, NOT sister-verbatim (conflicts in
// IPA-AUDIT.md): mainline sm7150-samsung-a71.dts ipa node
// (:896-915) reg ipa-reg 0x1E40000+0x7000, ipa-shared
// 0x1E47000+0x2000, gsi 0x1E04000+0x2C000; interrupts SPI311
// EDGE_RISING -> ACPI 343 Edge (IPA, = sister 0x157), SPI432
// LEVEL_HIGH -> ACPI 464 Level (GSI; sister says Edge -- DT
// wins, cf. extra-gpu.dsl "DT wiring wins over sister copy").
// Stock sdmmagpie.dtsi ipa_hw (:2760-2766) agrees on the gsi
// window and on SPI311/432, but has no 0x1E40000 reg (its
// ipa-base 0x1E00000+0x34000 ends at 0x1E34000); sister windows
// IPA 0x1E40000+0x1FFFF / GSI 0x1E00000+0x30000 are therefore
// NOT copied. DT node status=disabled pending RPMH BCM "IP0"
// verification (a71.dts:889-895) stays an on-device gate --
// enumeration here does not claim IPA clocks vote live.
// Firmware regions (pil_ipa_fw_mem 0x9A900000+0x10000 /
// pil_ipa_gsi_mem 0x9A910000+0x5000, runtime overlay) are NOT
// ACPI _CRS: they are PIL-TZ loads (stock qcom,ipa_fws pas-id
// 15) already carved Reserv in the FD stack (MEMMAP-RESERVED).
//
// TREE header-only rationale: sister TREE _CRS is a placeholder
// -- Memory32Fixed 0xDEADBEEF/0xBEEFDEAD overwritten from
// \_SB.TCMA/\TCML, constants defined once (surya:100-101) and
// never assigned anywhere in either sister DSDT (grep proof in
// IPA-AUDIT.md). No A71 DT node traces a TCMA/TCML value, so no
// _CRS is emitted (RFS0 precedent); HID/_UID/_SUB/_STA verbatim.
// QcTrEE7150.inf binds plain ACPI\QCOM1476 if the driver starts.
Scope (\_SB)
{
    // GSI (Generic System Interface bus). _DEP {PEP0} verbatim;
    // PEP0 present in merged3.
    Device (GSI)
    {
        Name (_DEP, Package (One) { \_SB.PEP0 })
        Name (_HID, "QCOM1483")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                // DT "gsi" reg (mainline A71 + stock gsi-base agree).
                Memory32Fixed (ReadWrite, 0x01E04000, 0x0002C000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                { 0x000001D0 }
            })
            Return (RBUF)
        }
    }

    // TREE (TrEE/TZ secure services). Header only -- see header.
    Device (TREE)
    {
        Name (_HID, "QCOM1476")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // IPA (wireless data offload). _DEP verbatim sister; every
    // target present in merged3+this fragment (GSI/TREE above,
    // PEP0/RPEN/MMU0/GLNK/IPC0 in merged3).
    Device (IPA)
    {
        Name (_DEP, Package (0x07) { \_SB.PEP0, \_SB.RPEN, \_SB.TREE, \_SB.MMU0, \_SB.GSI, \_SB.GLNK, \_SB.IPC0 })
        Name (_HID, "QCOM1470")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                // DT "ipa-reg" + "ipa-shared" regs (contiguous
                // 0x1E40000+0x9000; emitted as the two DT regs).
                Memory32Fixed (ReadWrite, 0x01E40000, 0x00007000)
                Memory32Fixed (ReadWrite, 0x01E47000, 0x00002000)
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x00000157 }
            })
            Return (RBUF)
        }
    }
}

        // ---- MERGED4: acpi/extra-bam.dsl (verbatim; BAM1/BAME/QGP0/QGP1/LLC) ----
// Phase-BAM fragment: BAM1/BAME/QGP0/QGP1/LLC DMA + system-cache
// devices for A71 (SM7150). Include inside \_SB AFTER
// acpi/extra-amss-deps.dsl (needs \_SB.PSUB; LLC _DEP needs
// \_SB.PEP0). See acpi/BAM-AUDIT.md; proof:
// scripts/test-bam-acpi.py. No DSL edited by this lane.
//
// Verdicts (all ADD-FRAGMENT; no PROXY-COVERED / NO-DRIVER /
// DT-ABSENT cases in scope, so no zero-scope negatives):
//   BAM1 QCOM140A _UID 1   cryptobam/qcrypto BAM pipe
//   BAME QCOM140A _UID 0x0E CoreSight TMC-ETR BAM window (debug)
//   QGP0 QCOM1493 _UID 0   GPI DMA engine wrap0 (gpi_dma0)
//   QGP1 QCOM1493 _UID 1   GPI DMA engine wrap1 (gpi_dma1)
//   LLC  QCOM148C          LLCC broadcast window (driver-backed)
//
// Sister pattern (Silicium-ACPI@d95abf4, surya SM7150 / a52q
// SM7125): BAM1 surya:26984, BAME surya:27076, QGP0 surya:40903,
// QGP1 surya:40934, LLC surya:29675 (a52q:38265/38311/51937/
// 51964/41236). SM7150 HIDs (QCOM14xx) used, not a52q QCOM08xx --
// the latter would not match Moorea 7150 INF Models. Every
// device carries Alias(\_SB.PSUB,_SUB) exactly as in sisters;
// A71 PSUB=SEC07150. Moorea INFs bind the plain HID with no
// SUBSYS constraint (qckmbam7150.inf:38 ACPI\QCOM140A,
// qcgpi7150.inf:38 ACPI\QCOM1493, qcsyscache7150.inf:41
// ACPI\QCOM148C), so _SUB is pattern-faithful, not load-bearing.
//
// DT trace (mainline sm7150.dtsi / stock sdmmagpie*.dtsi):
//   BAM1  mem 0x1DC4000/0x24000 = stock qcrypto crypto-bam-base
//         (sdmmagpie.dtsi:2517-2521, IRQ SPI272 :2522); mainline
//         cryptobam reg 0x1DC4000/0x1C000 SPI272 level
//         (sm7150.dtsi:1213-1216) -- same base/IRQ, shorter len.
//         IRQ 0x130 = SPI272+32. Trigger Level per DT (surya
//         Edge / a52q Level diverge; DT LEVEL_HIGH wins).
//   BAME  mem 0x6064000/0x15000 = tmc_etr bam-base exact
//         (sdmmagpie-coresight.dtsi:105-111). IRQ 0xC7 (SPI167)
//         has no DT owner in searched DTs; both sisters agree
//         (EDK2 value) -- flagged untraced in BAM-AUDIT.md.
//   QGP0  mem 0x804000/0x50000 inside gpi_dma0 0x800000/0x60000
//         (sm7150.dtsi:1859-1869, SPI244-251); IRQs 0x114/116/118
//         = SPI244/246/248, subset of DT list, Level (DT agrees).
//   QGP1  mem 0xA04000/0x50000 inside gpi_dma1 0xA00000/0x60000
//         (sm7150.dtsi:1876-1886, SPI279-284,293,294); surya IRQs
//         0x138/13A/13C = SPI280/282/284 subset. a52q QGP1 IRQs
//         (0x2A5/2A8/2A9) are SM7125 values, NOT copied.
//   LLC   mem 0x9600000/0x50000 = mainline llcc_broadcast_base
//         (sm7150.dtsi:2058-2063, 3-window reg; stock single
//         window 0x9200000/0x450000 sdmmagpie.dtsi:1507-1510
//         also contains it). IRQ 0x266 (SPI582): no DT
//         interrupts property on either LLCC node; both sisters
//         agree -- flagged untraced. _HRV: sister aliases
//         \_SB.SVMJ (=0xFFFF sentinel in merged3), so merged3
//         MMU convention Name(_HRV,0x0001) used instead.
// No _STA in sisters for these five; none added (default 0x0F).
Scope (\_SB)
{
    // BAM1: crypto BAM (QCE pipe pair rx/tx in DT terms).
    // Moorea has no QCE/crypto INF (109 INFs searched @3a2f39b);
    // this binds qckmbam7150.inf only. See BAM-AUDIT.md.
    Device (BAM1)
    {
        Name (_HID, "QCOM140A")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, One)
        Name (_CCA, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x01DC4000, 0x00024000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000130 }
            })
            Return (RBUF)
        }
    }

    // BAME: CoreSight TMC-ETR BAM window. Debug only; no QDSS
    // consumer in A71 DSDTs. qckmbam binds by _UID 0x0E.
    Device (BAME)
    {
        Name (_HID, "QCOM140A")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, 0x0E)
        Name (_CCA, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x06064000, 0x00015000)
            })
            Return (RBUF)
        }
    }

    // QGP0: GPI DMA wrap0. Serialized per sisters.
    Device (QGP0)
    {
        Name (_HID, "QCOM1493")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Name (_CCA, Zero)
        Method (_CRS, 0, Serialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x00804000, 0x00050000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000114 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000116 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000118 }
            })
            Return (RBUF)
        }
    }

    // QGP1: GPI DMA wrap1. Serialized per sisters.
    Device (QGP1)
    {
        Name (_HID, "QCOM1493")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, One)
        Name (_CCA, Zero)
        Method (_CRS, 0, Serialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x00A04000, 0x00050000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000138 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000013A }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000013C }
            })
            Return (RBUF)
        }
    }

    // LLC: last-level cache controller, broadcast window only
    // (sister _CRS verbatim; llcc0/llcc1 bases stay unclaimed,
    // as in both sisters). _DEP {PEP0} verbatim from sisters.
    Device (LLC)
    {
        Name (_DEP, Package (0x01) { \_SB.PEP0 })
        Name (_HID, "QCOM148C")
        Alias (\_SB.PSUB, _SUB)
        Name (_HRV, 0x0001)
        Method (_CRS, 0, NotSerialized)
        {
            Return (ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x09600000, 0x00050000)
            })
        }
    }
}

        // ---- MERGED4: acpi/extra-rmnt.dsl (verbatim; present at build snapshot) ----
// Phase-RMNT fragment: RMNT/RVRM/CCID/GPS/MBRG/RMAT modem-service
// devices for A71 (SM7150). Include inside \_SB (Scope-wrapped, like
// extra-auds.dsl) on top of acpi/merged3/a71-merged3.dsl.
// Evidence: acpi/RMNT-AUDIT.md; harness: scripts/test-rmnt-acpi.py.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya SM7150; a52q SM7125
// HIDs QCOM08A1/QCOM08A8/QCOM08A7/QCOM0872/QCOM0807/QCOM0808 NOT
// used -- they do not match Moorea 7150 INF Models):
//   RMNT surya:41256 QCOM14A1, header-only; Scope _STA 0x0F :41286-41292
//   MBRG surya:41262 QCOM1407, header-only; Scope _STA 0x0F :41294-41300
//   RMAT surya:41268 QCOM1408, header-only; Scope _STA 0x0F :41302-41308
//   CCID surya:41280 QCOM14A7, header-only; Scope _STA 0x0F :41318-41324
//   GPS  surya:40873 QCOM1472, _DEP {\_SB.GLNK}, _UID Zero;
//        Scope _STA conditional :40884-40901 (see below)
//   RVRM surya:43660 QCOM14A8, header-only; Scope _STA 0x0F :43690-43696
// No sister _CRS on any of the six; no _DEP except GPS. None is a
// zero-stub (_STA Zero): every sister _STA returns 0x0F (GPS: Else
// branch, below). Header-only binds the plain-HID Moorea service
// driver, which opens its GLINK/IPC channel to MPSS itself
// (same shape as TFTP/RPEN already in merged3).
//
// _SUB: sisters carry `Alias (\_SB.PSUB, _SUB)` on all six; kept
// verbatim. None of the six Moorea INFs has a &SUBSYS_SEC07150
// Models line (all bind plain ACPI\QCOMxxxx), so _SUB is never
// consulted for matching; plain HID binds.
//
// GPS _STA collapsed: sister returns Zero only when
// \_SB.SOID==0x0194/0x0154 with \_SB.PLST conditions
// (surya:40888-40895), Else 0x0F. merged3 defines no \_SB.SOID/
// \_SB.PLST (SOID never assigned, stays 0xFFFFFFFF -- merged3:1329-1330),
// so the Zero branches are dead on A71 and the Else value 0x0F is
// emitted directly (precedent: RFS0/PILC comment merged3:1370).
//
// DT trace (common): all six are MPSS firmware services, no AP
// per-service node exists by design -- remoteproc_mpss
// qcom,sm7150-mpss-pas (sm7150.dtsi:2601-2635, glink-edge label
// "modem" :2630-2635), enabled sm7150-samsung-a71.dts:2005-2007,
// modem_mem reserved sm7150.dtsi:376-379. RMNT/RVRM extra: IPA
// reserved windows sm7150.dtsi:319-327, stock qcom,rmnet-ipa3
// (sdmmagpie.dtsi:2752-2753), r07 rmnet_ipa0 net_boost
// (sm7150-sec-a71-eur-overlay-r07.dts:4313).
Scope (\_SB)
{
    // RMNT (RmNetBridge, MODERN RmNet data bridge to MPSS/IPA).
    // Moorea qcrmnetbridge7150.inf:35 binds plain ACPI\QCOM14A1,
    // service RMNBRG. Useless alone for cellular data: needs the
    // IPA/GSI lane (separate) -- see RMNT-AUDIT.md.
    Device (RMNT)
    {
        Name (_HID, "QCOM14A1")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // MBRG (ModemBridge). Moorea qcmbrg7150.inf:35 binds plain
    // ACPI\QCOM1407, service MBRG.
    Device (MBRG)
    {
        Name (_HID, "QCOM1407")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // RMAT (RemoteAT, AT-command channel to MPSS). Moorea
    // qcremoteat7150.inf:36 binds plain ACPI\QCOM1408, services
    // RemoteAt + RemoteAtSrvc.exe.
    Device (RMAT)
    {
        Name (_HID, "QCOM1408")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // CCID (CCIDBridge to the MPSS UIM/SIM service; NOT a USB
    // smartcard reader -- no USB _CRS in sisters or INF).
    // Moorea qcccidbridge7150.inf:33 binds plain ACPI\QCOM14A7,
    // service CCIDBridge. A71 has physical SIM; no eSIM DT node.
    Device (CCID)
    {
        Name (_HID, "QCOM14A7")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // GPS (qcgnss location service in MPSS firmware; no AP gnss
    // DT node in sm7150.dtsi/a71.dts/r07 -- 0 hits). Moorea
    // qcgnss7150.inf:46,49 binds plain ACPI\QCOM1472 (UMDF
    // qcgnss.dll via WUDFRd). _DEP/_UID/_STA per sister GPS
    // (surya:40873-40901), _STA collapsed as explained above.
    Device (GPS)
    {
        Name (_DEP, Package (One) { \_SB.GLNK })
        Name (_HID, "QCOM1472")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized)
        {
            If (((\_SB.SOID == 0x0194) && ((\_SB.PLST == One) || (\_SB.PLST == 0x02))))
            {
                Return (Zero)
            }
            ElseIf (((\_SB.SOID == 0x0154) && (\_SB.PLST == 0x02)))
            {
                Return (Zero)
            }
            Else
            {
                Return (0x0F)
            }
        }
    }

    // RVRM (RevRmNet, reverse RmNet channel modem->host).
    // Moorea qcrevrmnet7150.inf:43 binds plain ACPI\QCOM14A8,
    // service QCrevrmnet. Sister _STA Scope surya:43690-43696.
    Device (RVRM)
    {
        Name (_HID, "QCOM14A8")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }
}

    // MERGED5: acpi/extra-camp.dsl verbatim (CK lane, present at build; inserted before vfe/dbus)
// Phase-CAMP fragment: CAMP camera platform for A71 (SM7150).
// Include inside \_SB (Scope-wrapped) on top of
// acpi/merged4/a71-merged4.dsl. Evidence: acpi/CAMP-AUDIT.md;
// harness: scripts/test-camp-acpi.py.
//
// RESULT: CAMP added; VFE0 deliberately NOT added (zero-scope for
// VFE0 in this lane, re-verdict in CAMP-AUDIT.md: sister _CRS
// still fails strict subset-of-stock-DT, 9/11 windows exceed DT
// node regs). No VFE0 Device, _HID or _CRS is emitted here.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya SM7150):
//   CAMP surya:41421 QCOM1435 _UID 0x1B, _DEP {PEP0,PMIC},
//     _CRS AC40000/1000 + AC42000/5000 + AC4A000/1000 +
//     AC4B000/1000, IRQs 0x1EC/0x1ED/0x1EB, PCFG, PERF
//     (CAMP_CLK1/CAMP_CLK2/NRT_UNCOMP_BANDWIDTH PSTATEs).
//     a52q:52223 same shape, SM7125 HID QCOM0835 NOT used (no
//     Moorea INF), _DEP adds \_SB.PML0 (absent on A71), _CRS
//     lengths are truncated register subsets (0x6C/0x4E8C/0xC1C).
//   _DEP verbatim surya {PEP0,PMIC}: both present in merged4,
//     no trim needed and no target invented. (Sister _DEP on
//     absent targets is the only permitted adjustment; none
//     applies here. a52q PML0 form not taken.)
//
// _STA deviation (the one intentional non-verbatim choice):
//   surya CAMP has _STA Return (Zero) (surya:41431-41434), so
//   CAMP never starts on surya and sister JPGE/VFE0 _DEP CAMP
//   chains are runtime-unsatisfiable there too. a52q CAMP has
//   _STA Return (0x0F) (a52q:52234-52237, present). This
//   fragment follows the present form (0x0F): enabling CAMP is
//   the purpose of the lane (satisfy JPGE full _DEP at merged5
//   integration; DEVICE-GAP-AUDIT CAMP row deferred pending
//   exactly this camera-lane _STA decision). Verbatim Zero
//   would make the restored JPGE _DEP nominal-only.
//
// _CRS verbatim surya == subset of stock DT (sdmmagpie-camera.
// dtsi, LineageOS android_kernel_samsung_a71):
//   0xAC40000/0x1000  qcom,cam-cpas@ac40000 reg-names
//     cam_cpas_top <0xac40000 0x1000> (:1042-1044), IRQ SPI459
//     (:1047) -> ACPI 0x1EB.
//   0xAC42000/0x5000  cam_cpas reg2 cam_camnoc
//     <0xac42000 0x6000> (:1044); also cam_vfe0/vfe1 reg2
//     (:597/:670). Window contained (shorter), not exact.
//   0xAC4A000/0x1000  cam_cci0 reg <0xac4a000 0x1000> (:151),
//     IRQ SPI460 (:155) -> 0x1EC.
//   0xAC4B000/0x1000  cam_cci1 reg <0xac4b000 0x1000> (:246),
//     IRQ SPI461 (:250) -> 0x1ED.
//   ACPI IRQs = SPI+32. No camss@ aggregate node exists in
//   stock either (per-IP nodes); mainline sm7150.dtsi carries
//   only reg-only cam_cci0/1 stubs (:510-516).
//
// No _SUB consult: qccamplatform7150.inf binds plain
// ACPI\QCOM1435 (no &SUBSYS_ Models line), so the sister
// _SUB Alias below is inert but kept verbatim (PSUB present).
//
// Binding/starting this device is an ACPI-gap closure only:
// no camera capture is expected without MPCS/CAMS/CAMF/AVS0
// and VFE0 (CAMP-AUDIT.md consequence). PCFG/PERF verbatim
// surya:41472-41582 (data-only; refs no absent object).
Scope (\_SB)
{
    // CAMP (camera platform: CPAS/CAMNOC + CCI0/CCI1 windows).
    // Moorea qccamplatform7150.inf binds plain ACPI\QCOM1435,
    // Class=Camera, service qcCameraPlatform, copies
    // com.qti.tuned.default.bin.
    Device (CAMP)
    {
        Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.PMIC })
        Name (_HID, "QCOM1435")
        Name (_UID, 0x1B)
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized)
        {
            Return (0x0F)
        }

        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite,
                    0x0AC40000,
                    0x00001000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0AC42000,
                    0x00005000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0AC4A000,
                    0x00001000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0AC4B000,
                    0x00001000,
                    )
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                {
                    0x000001EC,
                }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                {
                    0x000001ED,
                }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                {
                    0x000001EB,
                }
            })
            Return (RBUF)
        }

        Method (PCFG, 0, Serialized)
        {
            Return (Package (0x01)
            {
                Package (0x09)
                {
                    0x03,
                    0x0100,
                    0x00210010,
                    Zero,
                    Zero,
                    Zero,
                    Zero,
                    Zero,
                    Zero
                }
            })
        }

        Method (PERF, 0, NotSerialized)
        {
            Name (EBUF, Package (0x01)
            {
                Package (0x05)
                {
                    "COMPONENT",
                    Zero,
                    Package (0x05)
                    {
                        "PSTATE_SET",
                        Zero,
                        Zero,
                        "CAMP_CLK1",
                        Package (0x04)
                        {
                            "PSTATE",
                            Zero,
                            0x023C3460,
                            0x0124F800
                        }
                    },
                    Package (0x05)
                    {
                        "PSTATE_SET",
                        One,
                        Zero,
                        "CAMP_CLK2",
                        Package (0x04)
                        {
                            "PSTATE",
                            Zero,
                            0x023C3460,
                            0x0124F800
                        }
                    },
                    Package (0x05)
                    {
                        "PSTATE_SET",
                        0x02,
                        One,
                        "NRT_UNCOMP_BANDWIDTH",
                        Package (0x28)
                        {
                            "PSTATE",
                            Zero,
                            0x00000002CB417800,
                            0x00000002AD741300,
                            0x000000028FA6AE00,
                            0x0000000271D94900,
                            0x00000002540BE400,
                            0x00000002363E7F00,
                            0x0000000218711A00,
                            0x00000001FAA3B500,
                            0x00000001DCD65000,
                            0x00000001BF08EB00,
                            0x00000001A13B8600,
                            0x00000001836E2100,
                            0x0000000165A0BC00,
                            0x0000000147D35700,
                            0x000000012A05F200,
                            0x000000010C388D00,
                            0xEE6B2800,
                            0xD09DC300,
                            0xC4B20100,
                            0xB8C63F00,
                            0xACDA7D00,
                            0xA0EEBB00,
                            0x9502F900,
                            0x89173700,
                            0x7D2B7500,
                            0x713FB300,
                            0x6553F100,
                            0x59682F00,
                            0x4D7C6D00,
                            0x4190AB00,
                            0x35A4E900,
                            0x29B92700,
                            0x1DCD6500,
                            0x17D78400,
                            0x11E1A300,
                            0x0BEBC200,
                            0x05F5E100,
                            Zero
                        }
                    }
                }
            })
            Return (EBUF)
        }
    }
}

    // MERGED5: acpi/extra-vfe.dsl verbatim (BW lane, JPGE only)
// Phase-VFE fragment: JPGE camera JPEG encoder for A71 (SM7150).
// Include inside \_SB (Scope-wrapped) on top of
// acpi/merged3/a71-merged3.dsl. Evidence: acpi/VFE-AUDIT.md;
// harness: scripts/test-vfe-acpi.py.
//
// RESULT: JPGE added; VFE0 deliberately NOT added (zero-scope for
// VFE0 in this lane — see VFE-AUDIT.md gates). No VFE0 Device,
// _HID or _CRS is emitted by this file.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya SM7150):
//   JPGE surya:41782 QCOM1436 _UID 0x17, _DEP {CAMP,MMU0},
//     _CRS AC4E000/4000 + AC52000/4000, IRQs 0x1FA/0x1FB, PERF
//     (JPEG0_CLK/DMA_CLK PSTATEs). No _STA (default present).
//     a52q:52601 same shape, SM7125 HID QCOM0836 NOT used (no
//     Moorea INF), lengths truncated 0x340/0x1B4 (surya used).
//   VFE0 surya:41866 QCOM1428 _UID 0x16, _DEP {MMU0,PEP0,CAMP}:
//     NOT copied. Its 11-window aggregate _CRS is not a subset
//     of the A71 DT reg windows (bases trace to 10+ stock camera
//     DT nodes, lengths systematically exceed them; the
//     0x8AB00000/0x500000 window also conflicts mainline DT
//     pil_camera_mem 0x8CB00000). Clamping to DT lengths is a
//     qccamisp7150.sys driver-contract guess with no host
//     evidence, so VFE0 stays deferred (VFE-AUDIT.md).
//
// _DEP adapted: sister {CAMP,MMU0} trimmed to {\_SB.MMU0}.
// \_SB.CAMP is absent from merged3 (and _STA Zero in surya
// itself, surya:41431-41434), so the verbatim chain cannot
// compile/satisfy; same trim precedent as extra-auds.dsl SEN2.
// Restore \_SB.CAMP at merged4/camera-lane integration when a
// CAMP device with an A71-traced _STA design exists.
//
// _CRS verbatim surya == stock DT exact: sdmmagpie-camera.dtsi
// cam_jpeg_enc reg <0xac4e000 0x4000> interrupts <0 474 0>
// (:921-928) and cam_jpeg_dma <0xac52000 0x4000> <0 475 0>
// (:944-951); ACPI IRQs = SPI+32 (0x1FA/0x1FB). Mainline
// sm7150.dtsi has no camss/jpeg node at all (0 hits).
//
// No _SUB: qccamjpege7150.inf binds plain ACPI\QCOM1436 (no
// &SUBSYS_ Models line), so _SUB is never consulted.
Scope (\_SB)
{
    // JPGE (Spectra 300 JPEG encoder + DMA). Moorea
    // qccamjpege7150.inf / qccamjpege_ffu7150.inf bind plain
    // ACPI\QCOM1436, Class=Camera. PERF verbatim surya:41815-41863
    // (data-only; refs no absent object). Binding/starting this
    // device is an ACPI-gap closure only: no camera capture is
    // expected without CAMP/MPCS/CAMS/AVS0 (VFE-AUDIT.md).
    Device (JPGE)
    {
        Name (_DEP, Package (0x02) { \_SB.CAMP, \_SB.MMU0 }) // MERGED5 manual restore (camp present)
        Name (_HID, "QCOM1436")
        Name (_UID, 0x17)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite,
                    0x0AC4E000,
                    0x00004000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0AC52000,
                    0x00004000,
                    )
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                {
                    0x000001FA,
                }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                {
                    0x000001FB,
                }
            })
            Return (RBUF)
        }

        Method (PERF, 0, NotSerialized)
        {
            Name (EBUF, Package (0x02)
            {
                Package (0x03)
                {
                    "COMPONENT",
                    Zero,
                    Package (0x05)
                    {
                        "PSTATE_SET",
                        Zero,
                        Zero,
                        "JPEG0_CLK",
                        Package (0x06)
                        {
                            "PSTATE",
                            Zero,
                            0x23C34600,
                            0x1C9C3800,
                            0x17D78400,
                            0x0BEBC200
                        }
                    }
                },

                Package (0x03)
                {
                    "COMPONENT",
                    One,
                    Package (0x05)
                    {
                        "PSTATE_SET",
                        Zero,
                        Zero,
                        "DMA_CLK",
                        Package (0x05)
                        {
                            "PSTATE",
                            Zero,
                            0x23C34600,
                            0x23C34600,
                            0x0BEBC200
                        }
                    }
                }
            })
            Return (EBUF)
        }
    }
}

    // MERGED5: acpi/extra-dbus.dsl verbatim (BZ lane, 7 devices)
// Phase-DBUS fragment: DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS for A71
// (SM7150). Include inside \_SB in merged4 on acpi/merged3 base
// (see acpi/DBUS-AUDIT.md). Compile-checked by
// scripts/test-dbus-acpi.py against a temp merged3 copy.
//
// Why: all seven are absent from merged3/perfect3/merged2, while
// Moorea BSP INFs bind them by plain ACPI HID (surya spellings):
//   DBUS  QCOM14CF qcdatabus7150.inf:50 (+ CHLD child DBUS\QCOM14D0
//         -> qclinklocal.wp7150.inf:44)
//   DPLB  QCOM1477 qcdplbridge7150.inf:37
//   MPTM  QCOM14AF qcsubsys7150.inf:61,79 (SUBSYS_*_AMSS_MPTM)
//   QCDB  QCOM1461 QCDiagBridge.inf:36
//   QDCI  QCOM1413 qcdiagcsi7150.inf:37
//   QDIG  QCOM1414 qcdiagrouter7150.inf:40
//   MPCS  QCOM14A4 qccammipicsi7150.inf:42
// No &SUBSYS_ Models line exists for any of the seven in the 109
// Moorea INFs (no SEC07150 line, source or patched), so the sister
// Alias(\_SB.PSUB,_SUB) is deliberately NOT copied (AUDS precedent:
// plain-HID bind never consults _SUB).
//
// Sister pattern (Silicium-ACPI@d95abf4 surya, SM7150):
//   MPTM surya:29572 _DEP{AMSS}; QDIG surya:39362 _DEP{GLNK};
//   QCDB surya:41250 header-only; DPLB surya:41274 header-only;
//   DBUS surya:43666 CHLD + _STA 0x0B, no _DEP/_CRS;
//   QDCI surya:43698 _DEP{GLNK}; MPCS surya:41733 _UID 0x18, _CRS.
//   a52q same shapes with SM7125 HIDs (QCOM08CF/0877/08AF/0461/
//   0813/0814/08A4) -- NOT used, they match no Moorea 7150 INF.
//
// DT trace: the six modem/diag devices are MPSS firmware services
// over GLINK (no per-service AP node in sm7150.dtsi/a71.dts; trace
// is remoteproc_mpss + its modem glink-edge, sm7150.dtsi:2601,2630,
// enabled at sm7150-samsung-a71.dts:2005 -- same standard as BF/ARPC).
// MPCS _CRS is DT-exact: sdmmagpie-camera.dtsi csiphy0-3 reg
// 0xACE0000/2000,0xACE2000,0xACE4000,0xACE6000 (:22,52,85,117) and
// IRQ 477,478,479,607 (:25,55,88,120) -> ACPI 0x1FD,0x1FE,0x1FF,
// 0x27F (SPI+32), identical to surya; a52q _CRS (SM7125 windows/
// IRQ 0x1ED) is NOT used.
//
// MPCS _DEP trim: sister _DEP{CAMP} is omitted (no _DEP emitted).
// CAMP is absent from merged3 and _STA-Zero in surya itself; a
// verbatim _DEP would be unsatisfiable (iasl 6084 / never starts).
// Restore _DEP{\_SB.CAMP} in merged4 only when the camera lane
// lands an enabled CAMP (SEN2-style trim precedent).
Scope (\_SB)
{
    // DBUS (DataBus). CHLD creates the DBUS\QCOM14D0 child PDO
    // that qclinklocal.wp7150.inf binds; _STA 0x0B verbatim.
    Device (DBUS)
    {
        Name (_HID, "QCOM14CF")
        Method (CHLD, 0, NotSerialized)
        {
            Return (Package (0x01)
            {
                Package (0x04)
                {
                    "DBUS\\QCOM14D0",
                    Zero,
                    0x09,
                    One
                }
            })
        }
        Method (_STA, 0, NotSerialized) { Return (0x0B) }
    }

    // DPLB (Data DPL bridge, diag/logging). Header-only in sisters.
    Device (DPLB)
    {
        Name (_HID, "QCOM1477")
    }

    // MPTM (Modem Limiting Thermal). qcsubsys SUBSYS_Device_AMSS_MPTM.
    Device (MPTM)
    {
        Name (_DEP, Package (0x01) { \_SB.AMSS })
        Name (_HID, "QCOM14AF")
    }

    // QCDB (Diag Bridge). Header-only in sisters.
    Device (QCDB)
    {
        Name (_HID, "QCOM1461")
    }

    // QDCI (Diagnostic Consumer Interface).
    Device (QDCI)
    {
        Name (_DEP, Package (0x01) { \_SB.GLNK })
        Name (_HID, "QCOM1413")
    }

    // QDIG (System Manager DiagRouter). SSVC (other lane) _DEPs on it.
    Device (QDIG)
    {
        Name (_DEP, Package (0x01) { \_SB.GLNK })
        Name (_HID, "QCOM1414")
    }

    // MPCS (Camera MIPI CSI receiver, csiphy0-3). _DEP CAMP trimmed
    // (see header); _CRS DT-exact per sdmmagpie-camera.dtsi.
    Device (MPCS)
    {
        Name (_DEP, Package (0x01) { \_SB.CAMP }) // MERGED5 manual restore (camp present)
        Name (_HID, "QCOM14A4")
        Name (_UID, 0x18)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite,
                    0x0ACE0000,
                    0x00002000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0ACE2000,
                    0x00002000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0ACE4000,
                    0x00002000,
                    )
                Memory32Fixed (ReadWrite,
                    0x0ACE6000,
                    0x00002000,
                    )
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001FD }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001FE }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x000001FF }
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )
                { 0x0000027F }
            })
            Return (RBUF)
        }
    }
}

    // MERGED6: acpi/extra-ssvc.dsl verbatim (CU lane, header-only QCOM1491 _DEP {IPC0,QDIG})
// Phase-SSVC fragment: SSVC for A71 (SM7150). Include inside
// \_SB in merged6 on acpi/merged5/a71-merged5.dsl base, AFTER the
// DBUS fragment (merged5 already carries QDIG; see
// acpi/SSVC-AUDIT.md). Compile-checked by
// scripts/test-ssvc-acpi.py against a temp merged5 copy.
//
// Why: SSVC is absent from merged5/merged4 (merged5 header counts it
// only in comments), while the Moorea BSP INF binds it by plain
// ACPI HID:
//   SSVC  QCOM1491 qcshutdownsvc.inf:39 (ACPI\QCOM1491)
// No &SUBSYS_ Models line exists for 1491 in the 109 Moorea INFs
// (clone scan 0 hits; manifest subsys_lines [] for this INF), so
// the sister Alias(\_SB.PSUB,_SUB) is deliberately NOT copied
// (DBUS-lane precedent: plain-HID bind never consults _SUB).
//
// Sister pattern (Silicium-ACPI@d95abf4 surya, SM7150):
//   Device (SSVC) surya:41326-41338: _DEP {IPC0,QDIG},
//   _HID QCOM1491, Alias PSUB _SUB, _CID ACPIQCOM1491, _UID Zero;
//   no _CRS, no _STA, no _DSM. a52q:52167 same shape with SM7125
//   HID QCOM0491 / _CID ACPIQCOM0491 -- NOT used (matches no
//   Moorea 7150 INF).
//
// DT trace: no per-service AP node (ssvc/1491/shutdownsvc = 0 hits
// in sm7150.dtsi, sm7150-samsung-a71.dts, sdmmagpie.dtsi,
// stock-a71.dts; the only 'shutdown' hits are the MPSS PIL
// 'shutdown-ack' IRQ name and tas2562 comment, not this device).
// Transport is the modem firmware channel via its _DEP chain:
// IPC0 (IPC router over GLNK) + QDIG (DiagRouter over GLNK), both
// present in merged5; beneath them remoteproc_mpss/glink-edge
// modem edge sm7150.dtsi:2601,2630, enabled a71.dts:2009 -- same
// firmware-service standard as the DBUS lane's six services.
// No _CRS is emitted: sister has none and no DT window/IRQ exists
// to validate one against.
//
// Semantics (INF-evidenced only): qcshutdownsvc.inf installs the
// user-mode UMDF driver qcshutdownsvc.dll (ServiceBinary :82,
// UmdfService ShutdownSvc :73); DevDesc "Qualcomm(R) Shutdown
// Service" (:102), MediaDescription "Qualcomm Shutdown Service
// Device" (:100). No acronym expansion beyond these strings.
Scope (\_SB)
{
    // SSVC (Shutdown Service). Header-only in sisters.
    Device (SSVC)
    {
        Name (_DEP, Package (0x02) { \_SB.IPC0, \_SB.QDIG })
        Name (_HID, "QCOM1491")
        Name (_CID, "ACPIQCOM1491")
        Name (_UID, Zero)
    }
}

    }
}
