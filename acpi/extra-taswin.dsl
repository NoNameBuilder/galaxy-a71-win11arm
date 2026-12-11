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
