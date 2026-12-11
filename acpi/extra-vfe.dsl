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
        Name (_DEP, Package (0x01) { \_SB.MMU0 })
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
