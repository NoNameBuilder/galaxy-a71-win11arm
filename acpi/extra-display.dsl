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
