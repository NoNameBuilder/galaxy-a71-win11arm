# Speaker amplifier (TI TAS2562) Windows driver hunt — NEGATIVE, zero-scope fragment (phase-spkamp)

Lane DT (host-only, no device). Scratch `tmp/phase-spkamp/` only,
clones removed at lane end (harness embedded fallback covers reruns).
Deliverables: `acpi/extra-spkamp.dsl` (ZERO-SCOPE, comments only),
`scripts/test-spkamp.py`, this audit,
`logs/phase-spkamp-{dt,inf,tasctx,atoll,sister,fw,ext,harness,seed,iasl}.log`.
No existing DSL edited. Sources: DT below, Silicium-ACPI@d95abf48
sister DSDTs, Moorea BSP@3a2f39b (109 INFs), Lahaina BSP@ef400d18
(160 INFs), Atoll BSP@eb16012e (55 INFs).

**Verdict: NEGATIVE. No Windows INF binds the speaker-amp HID in
any searched WoA BSP, so no SPK1 device is emitted.** The amp chip
is TI TAS2562 (proven, below); the missing piece is a Windows
driver, not ACPI shape. Adding an unbound SPK1 (sister shape or
A71-retargeted) would produce an orphan ACPI device with no
driver — the same state surya is already in.

## Amp chip evidence (A71 DT)

| Fact | Mainline `sm7150-samsung-a715f.dts` | Stock overlay r07 (`sm7150-sec-a71-eur-overlay-r07.dts`) |
|---|---|---|
| Node | `tas2562: tas2562@4c` :1928 | `tas2562@4c` :4614 (fragment@81) |
| Compatible | `"ti,tas2562"` :1929 | `"ti,tas2562"` :4616 |
| I2C address | `reg = <0x4c>` :1930 (single) | `reg = <0x4c>` :4617, `ti,left-channel = <0x4c>`, `ti,channels = <1>` (mono) |
| Bus | `&i2c0` SE0, `qupv3_se0_amp_i2c` comment :1919; SE0 = `i2c@880000` reg `0x0880000/0x4000` IRQ601 (sm7150.dtsi:2141-2144), stock 100 kHz (`qcom,clk-freq-out = <0x186a0>`) | same bus (target i2c@0x880000) |
| Reset / enable | No shutdown gpio in mainline node; comment :1935-1943: stock `ti,reset-gpio` is TLMM8, shared with touch reset; driver tolerates NULL | `ti,reset-gpio = <&tlmm 8 0>` :4621; pinctrl `tas2562_rst_default` pins gpio8 :4914-4930 |
| IRQ | — (mainline node omits IRQ; defaults) | `ti,irq-gpio = <&tlmm 0x59 0>` :4622 = TLMM89; pinctrl `tas2562_int_default` pins gpio89 :4899-4912 |
| Audio path | `sound-dai = <&tas2562>` ×2 (:2246, :2261) over SECONDARY MI2S RX/TX (AFE ports 0x1002/0x1003); `ti,imon-slot-no = <0>`, `ti,vmon-slot-no = <2>` (I/V sense) | `ti,port_id = <0x1002>` (SECONDARY_MI2S_RX), `ti,asi-format = <0>`, `ti,iv-width = <0xc>`, `ti,vbat-mon = <1>`; Samsung adaptation `amp-rx-port-id = <0x1002>` :4636ff |
| Model alternatives | `tas2521`: 0 hits in a71.dts, overlay r07, sm7150.dtsi (INVENTORY `tas2562/tas2521?` resolved: **tas2562 only**) | same node; no second amp address |

INVENTORY.md speaker row (`ti,tas2562 @0x4c`, enumerated) confirmed
exactly. `wsa881x` in that row is the QRD-generic macro/slave
population, not populated on A71 (no wsa node enabled in a71.dts;
speaker path is WCD937x RX over SoundWire for mic/handset side,
TAS2562 over MI2S for the loudspeaker).

## Sister SPK1 (Silicium-ACPI@d95abf48, clone-verified)

surya (`Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:41382-41419`,
full ASL in `logs/phase-spkamp-sister.log`):

```
\_SB.SPK1  _HID "TAS256X"  _UID Zero  _SUB=PSUB
           _DEP { \_SB.GIO0, \_SB.IC10 }
           _CRS: I2cSerialBusV2 0x004C "\\_SB.IC10" 400kHz 7-bit
                 I2cSerialBusV2 0x004D "\\_SB.IC10"
                 GpioInt Level ActiveLow { 0x5B }  (91)
                 GpioInt Level ActiveLow { 0x08 }  (8)
```

Other TAS256X sisters differ (`logs/phase-spkamp-sister.log`
scan): miatoll `\_SB.ADSP.ADCM.AUDD.SPK1` (0x4C only, pin 0x21,
_DEP adds AFT1), vayu `\_SB.ADSP.SLM1.ADCM.AUDD.SPK1` (0x4C/0x4D,
pins 0x5B/0x5A, controller I2C8). Non-TI sisters use per-chip
HIDs instead (alioth CS35L41, lisa GTFA9873, mh2 10133541), which
shows `TAS256X` is the stock-QC placeholder HID for TI-amp
boards — a DSDT convention, not evidence of a binding driver.

A71 retarget check against surya shape: addr 0x4C matches,
0x4D absent (single mono amp); pin 91 ≠ A71 (a71.dts:739
`gpios = <&tlmm 91 GPIO_ACTIVE_LOW>` is the hall sensor);
pin 8 matches reset TLMM8 but as GpioInt IRQ shape it is wrong
kind (reset is an output pulse, shared with touch reset);
controller IC10 is surya's bus — A71 SE0 controller in merged7
is `\_SB.I2C1` (0x00880000/0x4000, IRQ 633 = 601+32,
merged7:739-750). So even the _CRS would need full retarget
(0x4C on I2C1, IRQ pin 89), and it would still have no driver.

## INF search (per-source HID verdicts)

UTF-16-decode grep over every `*.inf` (case-insensitive), plus
whole-tree binary grep and filename scan. Full tables:
`logs/phase-spkamp-inf.log`, `logs/phase-spkamp-atoll.log`,
`logs/phase-spkamp-tasctx.log`.

| Source (repo @ commit) | INFs | TAS256X | TAS2562 | TAS2521 | CS35L41/WSA881 | Tas-named files | Verdict |
|---|---|---|---|---|---|---|---|
| Moorea SM7150 `windows_silicon_qcom_moorea@3a2f39bc` | 109 | 0 | 0 | 0 | 0 / 0 | 0 | **NO-INF** |
| Lahaina SM8350 `windows_silicon_qcom_lahaina_downstream@ef400d18` | 160 | 0 | 0 | 0 | 0 / 0 | 0 | **NO-INF** |
| Atoll SM7125 `Atoll-Drivers@eb16012e` (surya/a52q driver set) | 55 | 0 | 0 | 0 | 0 / 0 | 0 | **NO-INF** |
| Sister DSDTs (Silicium-ACPI@d95abf48) | — | surya/miatoll/vayu HID present | — | — | — | — | HID present, **unbound** |

Re-verification of the CT claim: Moorea `tas` substring hits are
8 occurrences in 5 files, all false positives (`IMSDATASvc`,
`NeverSetAsDefaultEndpoint`, `HostAsName`, `BamDataSize` —
`logs/phase-spkamp-tasctx.log`). Whole-tree `grep -ri TAS256X /
TAS2562` (binary included) is 0 files in all three clones.

Audio-chain positive controls (grep demonstrably reads the INFs):
Moorea binds `ADSP\QCOM1424` (qcadcm), `ADCM\QCOM1425` +
`AUDD\QCOM1437` (qcauddev), `AUDD\QCOM142C` (qcaudminiport),
`ACPI\QCOM148A` (qcadsprpcd) — CT chain intact. Lahaina audio
services are `qcadcm8350`, `QCAUD` (miniport binds
`AUCD\QCOM1A29`), `qcaucd8350`, `AudioService8350`,
`qcadsprpc(d)8350`, `qcslimbus8350` (`logs/phase-spkamp-ext.log`):
no speaker-amp service class at all; on Lahaina the buddy amp
(WCD938x/WSA-class) is firmware-side behind ADSP APR/SoundWire
like the codec, with 0 `938/WSA/WCD9/SWR` INF hits. Atoll ships
even less: ADCM/`qcslimbus7180`/`qcauddev7180` chain only, no
AudMiniport INF in the 55 (surya Windows status likewise marks
speakers ❌, RESEARCH.md sister sweep — consistent with SPK1
existing in DSDT but binding nothing).

One speaker-adjacent registry fact (Moorea extension,
`qcauddev_ext7150.inf:49-51`): `AUDD\ExtSpeakerReg
ExternalSpeakerCodec=0`, `ExtSpeakerDevId\1 DEVID=0x45`. This is
miniport endpoint-device-id provisioning behind the AUDD PDO,
not a TAS driver or INF bind.

## Programming model / firmware bins

- Mainline `sound/soc/codecs/tas2562.c` (800 lines):
  `request_firmware` ×0, `.bin` ×0 — pure I2C register
  programming (power-up sequence, TDM/I-V-sense config,
  calibration registers written by the driver).
- Stock A71 build uses the techpack `tas2562` driver
  (machine `sm6150.c` codec_name `tas2562.24-004c`, Kbuild
  `codecs/tas2562/`): also `request_firmware` ×0; calibration
  goes through `tas25xx-calib.c` → AFE smart-amp algo control
  (`afe_smartamp_algo_ctrl`), i.e. ADSP-side algo + sysfs
  calib writes, not a probe-time firmware blob.
- The separate 4.0 `tas256x` branch optionally loads
  `tas256x_reg.bin` (`CONFIG_TAS256X_REGBIN_PARSER`,
  `request_firmware_nowait`) and references
  `/persist/audio/smartamp_calib.bin` — a different driver
  lineage than the sm6150/A71 build; no `tas256*.bin` reference
  exists in the A71 DT or overlay.
- Moorea BSP `Speaker_cal.acdb` is ADSP calibration data for
  the audio endpoint, not amp firmware.

Conclusion: the amp does not need a firmware bin to be
un-silent; it needs a driver to pulse reset (TLMM8), program
registers over SE0 I2C, and sequence SECONDARY MI2S. No such
Windows driver was found in any searched BSP. (Per-chip Windows
amp projects exist for other parts — e.g. Project-Aloha
CS35L45-source and tfa987X repos for Cirrus/NXP amps — none
for TAS256x; they are not BSP INFs and do not bind TAS256X.)

## Consequence

- Speaker endpoint may enumerate via the AUDD miniport
  (`AUDD\QCOM142C` PDO, Moorea chain in merged5/6/7 audio
  blocks), but the TAS2562 will stay in shutdown/reset with
  unprogrammed registers: **speaker silent in Windows** until
  a TI amp driver (or proven ADSP-side enable) exists. TLMM8
  is shared with touch reset, so touch-controller resets may
  incidentally toggle the amp reset net — unproven on Windows
  either way.
- BT audio and USB audio are unaffected: they bind UART/BT
  (`QCOM1471`-class) and USB (`ACPI\QCOM1490`) PDOs,
  independent of the TAS2562. Headset/mic endpoints behind
  WCD937x/AUDD are likewise not gated by this chip.

## merged8 note

Add nothing. `extra-spkamp.dsl` is zero-scope; merged8 must not
gain an SPK1 device from this lane. Revisit triggers, in order:
(1) a Windows INF binding `ACPI\TAS256X` (or a TAS2562-specific
HID) appears in a BSP or a per-chip KMDF project; (2) then emit
`\_SB.SPK1` with that HID, `_CRS` = I2cSerialBusV2 0x004C on
`\_SB.I2C1` (merged7 SE0 @0x00880000) + GpioInt IRQ pin 89
(`0x59`), reset TLMM8 handled per the driver's spec (do not
copy surya's GpioInt-8 IRQ shape; TLMM8 is a shared reset
output), `_DEP {GIO0, I2C1}`. Until (1), any SPK1 is an orphan.

## Evidence index

- DT: `logs/phase-spkamp-dt.log` (mainline a71.dts:739 hall91,
  :1919-1949 tas2562 node, :2246/:2261 dai; overlay r07:4614-4636
  node+adaptation, :4899/:4914 pinctrl gpio89/gpio8; sm7150.dtsi
  :2141-2144 SE0).
- Firmware/model: `logs/phase-spkamp-fw.log` (mainline tas2562.c
  0/0, techpack tas2562 0, 4.0 tas256x_reg.bin contrast,
  sm6150.c `tas2562.24-004c`).
- Sisters: `logs/phase-spkamp-sister.log` (all SPK0/SPK1 scan,
  surya full ASL :41382-41419).
- INFs: `logs/phase-spkamp-inf.log` (Moorea 109 / Lahaina 160
  pattern counts + audio models), `logs/phase-spkamp-atoll.log`
  (Atoll 55 + whole-tree binary grep 0), `logs/phase-spkamp-tasctx.log`
  (bare-`tas` false positives), `logs/phase-spkamp-ext.log`
  (Moorea ExtSpeaker DEVID 0x45, Lahaina audio services).
- Harness: `logs/phase-spkamp-{harness,seed,iasl}.log`
  (`scripts/test-spkamp.py`, seed = invented HID must FAIL).
- Prior lane: acpi/AUDIO-AUDIT.md SPK1 row (CT NEGATIVE),
  INVENTORY.md audio row, merged7 I2C1/GIO0/IC10 devices.
