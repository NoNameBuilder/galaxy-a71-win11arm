// Phase-VFE0 fragment: ISP/VFE0 for A71 (SM7150) -- NEGATIVE RESULT.
// Include inside \_SB (Scope-wrapped) on top of
// acpi/merged4/a71-merged4.dsl. Evidence: acpi/VFE0-AUDIT.md;
// harness: scripts/test-vfe0-acpi.py.
//
// RESULT: NEGATIVE / zero-scope. NO VFE0 Device, _HID or _CRS is
// emitted by this file. The union hypothesis (sister windows are
// an aggregate union of stock DT camss-child regs) was tested
// window-by-window against stock sdmmagpie-camera.dtsi regs plus
// pil_camera_mem (sdmmagpie.dtsi): only 3/11 surya sister windows
// are subset of that union (0xAC48000 exact single-node,
// 0xACC4000 union-covered only via adjacent csid-lite0,
// 0x8AB00000 pil_camera_mem exact vs stock). The other 8/11 fall
// into gaps claimed by no DT reg in either file. Full per-window
// table: VFE0-AUDIT.md. A comment-only fragment is emitted so the
// merged image proves 0/dup0 with VFE0 deliberately absent.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya SM7150, :41866):
//   VFE0 QCOM1428 _UID 0x16, _DEP {MMU0,PEP0,CAMP}, _CRS 11
//   windows + 10 IRQs, PERF, no _STA (default present). a52q
//   (:52686) QCOM0828 same _DEP/_UID, 9 windows (no FD window,
//   VFE lengths 0x5000 not 0x6200, DRAM 0x97A00000) -- window
//   sets are NOT identical across sisters, so no fixed contract
//   can be borrowed from a52q either. Neither _DEP (all three
//   targets present once extra-camp.dsl lands) nor _STA is the
//   blocker; the _CRS subset-of-union gate is.
//
// No adjusted/clamped windows are emitted: clamping each sister
// window to its DT-union subranges would split several windows
// (e.g. 0xAC00000/0x20000 over cam_a5's three disjoint regs) and
// whether qccamisp7150.sys tolerates lengths/content other than
// the sister blocks is unknown from BSP text (driver-contract
// risk, VFE0-AUDIT.md). DEFER stands.
