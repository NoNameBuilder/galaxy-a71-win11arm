// Phase-CAMP fix fragment: \_SB.CAMP IRQ 491 — NEGATIVE (no DSL change).
// ZERO-SCOPE: this file intentionally defines no device, scope, name or
// method. Evidence: acpi/CAMP-AUDIT.md; proof: scripts/test-camp.py.
// Insert inside \_SB of a merged copy (comment-only, compiles anywhere);
// merged8 must NOT remove, renumber or retype the CAMP 0x1EB interrupt,
// and must NOT drop the 0x0AC40000 / 0x0AC42000 windows, on the basis of
// validator FAIL "irq-complete extra-_SB.CAMP ACPI=[491] SPI=[459]".
//
// Verdict (CAMP-AUDIT.md): checker mapping/input bug, ACPI correct.
//   - ACPI CAMP (merged7 a71-merged7.dsl:3082-3124, same set in
//     merged6:2938+) carries three Edge/ActiveHigh interrupts:
//     0x1EC=492, 0x1ED=493, 0x1EB=491, for windows 0xAC40000 (CPAS),
//     0xAC42000 (CAMNOC), 0xAC4A000 (CCI0), 0xAC4B000 (CCI1).
//   - Stock DT (linux-android sdmmagpie-camera.dtsi, included by
//     sdmmagpie.dtsi:3181 and :3318) has the CPAS node
//     qcom,cam-cpas@ac40000 (:1036) with interrupts <0 459 0> (:1047);
//     459+32 = 491. CCI0 <0 460 0> (:155) -> 492, CCI1 <0 461 0>
//     (:250) -> 493. The ACPI set exactly equals the stock set.
//   - Mainline sm7150.dtsi has NO CPAS node at 0xAC40000 and no SPI 459
//     anywhere (cam_cci0/1 only, :511/:548, SPI 460/461 EDGE_RISING).
//     The checker therefore builds expected={492,493} from mainline
//     and reports 491 "extra".
//   - Checker root causes (spec in CAMP-AUDIT.md, no checker edit here):
//     (1) default_stock_dts (check-acpi.py:678-685) lists only
//     sdmmagpie.dtsi + sdmmagpie-usb.dtsi; the parser does not follow
//     the #include of sdmmagpie-camera.dtsi, so the stock set never
//     reaches 5e and the mainline fallback (:1117-1124) wins.
//     (2) 5e matches DT nodes by ANY reg base (:1105-1112), so merely
//     adding the camera file trades the FAIL for missing 497/499:
//     cam_vfe0/vfe1 also list 0xAC42000 as their second reg entry
//     (shared cam_camnoc, sdmmagpie-camera.dtsi:596-597/:669-670,
//     SPI 465/467 at :600/:673) and get dragged into CAMP's expected
//     set via CAMP's 0xAC42000 window. Fix spec: primary-window
//     (first-reg-entry) matching in 5e, see CAMP-AUDIT.md.
//
// No CAMP _CRS change is wanted. If a future merged8 build touches
// CAMP, the correct IRQ set remains {491, 492, 493} (SPI 459/460/461).
