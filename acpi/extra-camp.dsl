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
