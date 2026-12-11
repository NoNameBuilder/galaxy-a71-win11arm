// Phase-RTCFLASH fragment: ZERO-SCOPE NEGATIVE for A71 (SM7150)
// RTC / camera-flash / vibrator / LED ACPI leftovers. NO Device() here.
// Evidence: acpi/RTCFLASH-AUDIT.md; harness: scripts/test-rtcflash.py.
// Do NOT add devices from this file at merged8; comment-only guard.
// Revisit trigger per device is named in the audit.
//
// Why zero devices (one line per candidate; full proof in audit):
//   RTC-PRTC     ALREADY-IN-MERGED6: \_SB.PRTC ACPI000E (_GRT/_SRT
//                over \_SB.ABD.ROP1 GenericSerialBus field, PMAP
//                QCOM142F, ABD QCOM1427) -- identical in both sisters;
//                re-adding duplicates PRTC. No _CRS on PRTC in any
//                DSDT; no Moorea INF binds ACPI000E (0/109).
//   FLASH-CAMF   NEGATIVE-SISTER-DISABLED-NO-INF: sister CAMF
//                QCOM1406/QCOM0806, surya _STA Zero / a52q _STA 0x0F,
//                _DEP MPCS (absent in merged6), 0/109 INFs bind either
//                HID. Verbatim copy binds nothing.
//   FLASH-PM6150L NEGATIVE-NO-DRIVER: DT+stock hardware proven
//                (PM6150L led@d300 qpnp-flash-led-v2, flash_0/1 on,
//                flash_2 disabled) but no sister ACPI device and no
//                Moorea INF HID exists for it.
//   FLASH-S2MU107 NEGATIVE-CONFLICT-POPULATION: stock overlay r07
//                second flash population (s2mu107-fled @I2C 0x74,
//                flash/torch GPIOs); 0 sister devices, 0 INFs.
//   AW36515      NEGATIVE-NO-HARDWARE: 0 hits in every DT source and
//                every Moorea INF searched. Not on A71 evidence.
//   VIBRATOR-HWN1 NEGATIVE-NO-INF: sister HWN1 QCOM146E/QCOM086E is
//                the haptic shape (HAPI/HAPC, GpioInt _CRS on PM02 --
//                merged6 has PM01 only), _STA gated on \_SB.HWNH==0
//                default-off, 0/109 INFs bind 146E. DT population
//                itself conflicts (PM6150 LDO @5300 vs PM6150L LPG
//                PWM samsung_vib) -- preserved, not resolved.
//   HWN0-LED     NEGATIVE-DEFERRED-LED-LANE: notification LPG tri-LED
//                (DT &pm6150l_lpg led@1/2/3 + qchwnled7150.inf binds
//                QCOM146D -- traced), but sister _STA gated on
//                \_SB.HWNL (default Zero, absent in merged6); verbatim
//                copy is inert, altered _STA unproven. Not flash.
//   HWNS-LED     NEGATIVE-NO-SM7150-INF: a52q-only SECHWN (Samsung
//                notification LED GPIO); 0 SM7150 Moorea INFs.
//
// UNKNOWN-12 (DEVICE-GAP-AUDIT.md) rows touching this lane: HWN0 and
// HWN1 only. CAMF flash is the DEFERRED row there, not UNKNOWN.
//
// Sister proof (Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d,
// clone-verified pre-cleanup; harness re-parses live clone if present):
// surya PMAP:392 QCOM142F + PRTC:426 ACPI000E, HWN0:41340 QCOM146D,
// HWN1:43409 QCOM146E, CAMF:41659 QCOM1406 _STA Zero. a52q PMAP:466
// QCOM082F + PRTC:500 ACPI000E, HWN0:52181 QCOM086D, HWNS:53134 SECHWN,
// HWN1:54329 QCOM086E, CAMF:52462 QCOM0806 _STA 0x0F. PNP0B00 and the
// RTC identifier: 0 hits in both sister DSDTs (no PEP0/GLNK RTC _DSM).
Scope (\_SB)
{
    // Intentionally empty: zero-scope negative (see header).
}
