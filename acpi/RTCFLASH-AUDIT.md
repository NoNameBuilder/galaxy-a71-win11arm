# A71 RTC / camera-flash / vibrator / LED leftover audit (phase-rtcflash)

Host-only audit. No existing DSL edited. Sister DSDTs cloned to scratch
`tmp/phase-rtcflash/Silicium-ACPI` @
`d95abf48088db3ee186d9c218d924fdfecd0673d` and Moorea BSP to
`tmp/phase-rtcflash/moorea` @
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (logs
`logs/phase-rtcflash-clone.log`, `logs/phase-rtcflash-bsp-scan.log`),
then scratch removed. Reproduce: `python3 scripts/test-rtcflash.py`
(INF set mode 1 = live clone if present, else mode 2 = in-repo
`out/driver-manifest.json`, else mode 3 = embedded fallback constants
clone-verified pre-cleanup; mode is printed by the harness).

DT sources (first existing wins, harness prints paths):
`../a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/pm6150.dtsi`,
`pm6150l.dtsi`, `sm7150.dtsi`, `sm7150-samsung-a71.dts`;
`../a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`;
optional `../a71-mainline/stock-a71.dts` (decompiled stock FDT).
`RTCFLASH_DTDIR` env overrides the DT root.

## UNKNOWN-12 identification

`acpi/DEVICE-GAP-AUDIT.md` classifies 12 sister-only paths UNKNOWN:
`\_SB.ARPD`, `\_SB.BAM5`, `\_SB.BAMF`, `\_SB.CDI`, `\_SB.FMSL`,
`\_SB.HWN0`, `\_SB.HWN1`, `\_SB.SOCP`, `\_SB.SSVC`,
`\_SB.URS0.UFN0`, `\_SB.URS0.UFN0.RHUB`, `\_SB.URS0.UFN0.RHUB.PRT1`.
This lane's leftovers among them are **HWN0 and HWN1** only.
Camera flash (`\_SB.CAMF`) is the DEFERRED-BY-DESIGN row there
(DEVICE-GAP-AUDIT.md:70), not UNKNOWN. RTC (`PRTC`) and vibrator
hardware produce no sister-only row at all: PRTC is already in the
A71 union (merged6), and no sister ships a VIB-named device.

## merged6 baseline (parse)

Note: during this audit the parallel merge lane renamed
`acpi/merged6/a71-merged6.dsl` → `acpi/merged7/a71-merged7.dsl`;
PRTC/PMAP/ABD verified present in merged7 (PRTC line 212) and the
harness resolves merged6 first, else merged7 (stated in output).

`acpi/merged6/a71-merged6.dsl`: `\_SB.PRTC` present once
(PRTC is PMAP's sibling, not its child — PMAP closes first;
`_DEP {\_SB.PMAP}` links them)
(line 213, HID `ACPI000E`, `_STA 0x0B`, `_DEP {\_SB.PMAP}`,
`_GRT`/`_SRT` over `Field (\_SB.ABD.ROP1, ...)` I2C addr 0x0002);
`\_SB.PMAP` QCOM142F (line 194, `_DEP {PMIC, ABD, SCM0}`, dummy
end-tag-only `_CRS` buffer `0x79, 0x00`); `\_SB.ABD` QCOM1427
(line 71, `OperationRegion (ROP1, GenericSerialBus, ...)`, `_REG`
space 0x09). Zero devices named FLASH*/VIB*/HWN*/CAMF/RTC* outside
PRTC; `PNP0B00` 0 hits; no `HWNL`/`HWNH` names; `PM02` absent
(only `PM01`, line 165).

## Sister shapes (Silicium-ACPI@d95abf4, clone-verified)

- surya (`Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`): PMAP:392
  QCOM142F, PRTC:426 ACPI000E (body identical to merged6 incl. I2C
  field on `\_SB.ABD.ROP1`), HWN0:41340 QCOM146D (`\_SB.HWNL` Name
  Zero :41339 gates `_STA`), HWN1:43409 QCOM146E (`\_SB.HWNH` Name
  Zero :43408 gates `_STA`; `_CRS` GpioInt pin 0x0E00 on
  `\_SB.PM02`; `HAPI`/`HAPC` config methods), CAMF:41659 QCOM1406
  `_UID 0x1A`, `_DEP {MPCS}`, `_STA Return (Zero)` (:41667-41670),
  SCFG sensor bin `truly_imx476`.
- a52q (`Platforms/Samsung/a52q/Decompiled/DSDT.dsl`): PMAP:466
  QCOM082F, PRTC:500 ACPI000E, HWN0:52181 QCOM086D, HWNS:53134
  SECHWN (GpioIo pin 0x39 on GIO0, a52q-only), HWN1:54329 QCOM086E
  (same HAPI/HAPC shape), CAMF:52462 QCOM0806 `_STA Return (0x0F)`
  (:52470-52473) — sisters disagree on CAMF enablement.
- `PNP0B00`: 0 hits in both DSDTs. RTC identifier (`\bRTC\b`,
  `RtcAlarm`): 0 hits in both — no PEP0/GLNK RTC `_DSM` trace exists
  in either sister. SM7150 has no CMOS; the only RTC surface is PRTC.

## Moorea BSP INF evidence (109 INFs decoded @3a2f39b)

- `ACPI000E`: in **0/109** INFs. No BSP INF binds the RTC device.
- `QCOM142F` (PMAP): `Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf`
  binds `ACPI\QCOM142F`; its `RtcAlarm`/`FlashCurrentPrediction`
  registry keys are PMAP-driver subfunction settings, not separate
  RTC/flash ACPI devices.
- `QCOM146D`: `Drivers/SOC/LED/qchwnled7150.inf` binds
  `ACPI\QCOM146D` only (Class HIDClass, "Qualcomm System Manager
  HWNLED Device").
- `1406`/`0806` (CAMF), `146E` (HWN1), `SECHWN`: in **0/109** INFs.
- Word scan `\bvibrator\b`, `\bhaptic`, `AW36515`, `s2mu107`:
  **0 INFs**. No vibrator/haptic/flash-chip INF exists in the BSP.

## Per-device verdicts

| Candidate | Verdict | Evidence | Consequence if left absent |
|---|---|---|---|
| RTC-PRTC | ALREADY-IN-MERGED6 | DT: `pm6150.dtsi:145` rtc@6000 `qcom,pm8941-rtc` reg 0x6000/0x6100 IRQ `<0 0x61 1 EDGE_RISING>`; `sm7150-samsung-a71.dts:1549` `&pm6150_rtc` okay; stock-a71.dts:4291 `qcom,qpnp-rtc` rw@6000 reg 0x6000/0x100, alarm@6100 IRQ `<0 0x61 0x01 0>`; overlay r07: RTC word 0 hits (base inherits). Sisters ship identical \_SB.PRTC (above); merged6 carries it verbatim. No `_CRS` on PRTC anywhere (transport = ABD GenericSerialBus field, not DT SPMI regs — `_CRS ⊆ DT` vacuous). | Time/alarm ride PRTC `_GRT`/`_SRT` over the ABD field. If ABD/PEP0 region fails at runtime, no usable RTC device: Windows Time falls back to network sync only, RTC alarm wake dead. Not boot-blocking (sisters ship the same device). Re-adding PRTC would duplicate merged6. |
| FLASH-CAMF | NEGATIVE-SISTER-DISABLED-NO-INF | Sister CAMF QCOM1406 (surya `_STA` Zero) / QCOM0806 (a52q `_STA` 0x0F), `_DEP {MPCS}` — MPCS absent in merged6; board sensor bins (surya `truly_imx476`); 0/109 INFs bind 1406/0806. DEVICE-GAP-AUDIT.md:70 DEFERRED, must retarget not copy. | Camera flash/torch dead in Windows. Belongs to camera lane with CAMP/MPCS; merged8 must not copy CAMF verbatim. |
| FLASH-PM6150L | NEGATIVE-NO-DRIVER | Hardware proven three ways: `pm6150l.dtsi:112` led-controller@d300 `qcom,pm6150l-flash-led`; `sm7150-samsung-a71.dts:1566-1589` stock qpnp-flash-led-v2 model (flash_0/flash_1 1500 mA flash / 500 mA torch, flash_2 disabled), `&pm6150l_flash` okay led-0 src1 / led-1 src2; stock-a71.dts:4582 `qcom,qpnp-flash-led-v2` status okay reg 0xD300/0x100 IRQ names led-fault/ramp-down/ramp-up, flash_2 :4626-4639 `status = "disabled"`; overlay r07 fragment@130 :6694-6730 `qcom,flash_0`/`torch_0`/`camera-flash@0` status ok. But no sister ACPI device and no Moorea INF HID binds this chip (only PMAP subfunction keys, above). | Torch/flash dead in Windows despite proven hardware. No traced HID exists to emit; inventing one binds nothing. |
| FLASH-S2MU107 | NEGATIVE-CONFLICT-POPULATION | Stock overlay r07 :6317-6332 `flash_led` `qcom,s2mu107-fled` reg 0x74, flash-gpio TLMM 0x16, torch-gpio TLMM 0x18, status okay — a second flash population under the s2mu107 MFD, conflicting with FLASH-PM6150L above (preserved, not resolved; board/revision selection like touch). 0 sister devices, `s2mu107` in 0/109 INFs. | Same dead-flash consequence; population must be settled (board ID) before any future device design. |
| AW36515 | NEGATIVE-NO-HARDWARE | `aw36515` literal: 0 hits in pm6150/pm6150l/sm7150 dtsi, mainline a715f dts, overlay r07, stock-a71.dts, and 0/109 Moorea INFs. | Nothing. No evidence this chip is on the A71; do not design for it. |
| VIBRATOR-HWN1 | NEGATIVE-NO-INF | Sister HWN1 (above) is the only haptic-shaped ACPI device: QCOM146E/QCOM086E, HAPI/HAPC, `_STA` gated on `\_SB.HWNH` (Zero default in both sisters), `_CRS` on `\_SB.PM02` (absent in merged6 — verbatim copy dangles). 0/109 INFs bind 146E; vibrator/haptic word scan 0 INFs. DT hardware exists but conflicts: `pm6150.dtsi:170` vibrator@5300 SID1 `qcom,pm6150-vib` reg 0x5300 + `sm7150-samsung-a71.dts:1560` `&pm6150_vib` okay + stock-a71.dts:4317 `qcom,qpnp-vibrator-ldo` @5300/0x100 volt 0x325AA0, **vs** overlay r07 fragment@117 :6425-6433 `samsung,vibrator` (`samsung_vib`, COINDC, `pwms = <pm6150l_pwm 0 1000000>`, symbol :8331) driving the motor from PM6150L LPG PWM. | Haptics/vibration dead in Windows. Either DT population alone does not fix it: no INF binds any HID for either path. |
| HWN0-LED | NEGATIVE-DEFERRED-LED-LANE | Notification LPG tri-LED — fully traced but default-off: DT `pm6150l.dtsi:121` pwm/lpg node + `sm7150-samsung-a71.dts:1592-1614` `&pm6150l_lpg` okay led@1/2/3 (R/G/B, timer); overlay r07 `lpg` literal 0. BSP `qchwnled7150.inf` binds QCOM146D; sister HWN0 `_STA` gated on `\_SB.HWNL` (Zero default, absent in merged6). Verbatim copy enumerates nothing; flipping `_STA` invents enablement semantics (HWNL CFG package is an SM7125 LPG map). UNKNOWN-12 row stays open for an LED lane. This is notification LED, not camera flash. | Notification LED dead in Windows. No boot or flash impact. |
| HWNS-LED | NEGATIVE-NO-SM7150-INF | a52q-only Samsung SECHWN (GpioIo pin 0x39 on GIO0, a52q:53134); not in sister∩sister; 0 SM7150 Moorea INFs bind SECHWN. | Notification LED dead (same surface as HWN0-LED; two candidate HIDs, neither enabled). |

## Fragment and merged8 integration

`acpi/extra-rtcflash.dsl` is comment-only zero-scope: every
candidate is either already in merged6 (RTC-PRTC) or negative
(no traced HID + INF pair survives). Merging it at merged8 adds
nothing and must add nothing device-shaped. merged8 must keep the
merged6 PMAP/PRTC/ABD trio intact (PRTC `_DEP` and ABD field are
load-bearing for Windows time). Future positives require, per
device: a Moorea-class INF binding a concrete HID **and** settled
`_STA`/`_CRS` semantics from the owning lane (camera for CAMF/
FLASH-PM6150L, LED lane for HWN0/HWNS, haptics INF for HWN1) —
copying sister bodies verbatim is proven inert or dangling above.

## Files

- `acpi/extra-rtcflash.dsl` (zero-scope negative fragment)
- `acpi/RTCFLASH-AUDIT.md` (this file)
- `scripts/test-rtcflash.py` (stdlib harness; PASS/FAIL + exit code;
  `--seed` proves invented-HID detection exits 1)
- `logs/phase-rtcflash-*.log` (clone, BSP scan, harness, seed, iasl)

## Limitations

- Sister `_STA` conditions (`HWNL`/`HWNH`) are reported as written,
  not evaluated; who sets those names on retail sister firmware is
  outside BSP/sister-DSDT evidence.
- Overlay r07 is a decompiled DTBO: fragment phandle targets read
  `0xffffffff`; population claims rest on node contents + the
  `:8331` symbol line, stated per row.
- Stock-a71.dts (decompiled stock FDT) is corroboration only;
  mainline + overlay are the primary DT sources. The two vibrator
  populations and two flash populations are preserved as conflicts.
- Whether Windows binds `ACPI000E` via an inbox driver cannot be
  proven from BSP/sister evidence alone; the claim made here is
  only that both sisters and merged6 ship PRTC identically with no
  BSP INF, i.e. no BSP-side RTC device remains to add.
