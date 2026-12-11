# Audio codec/I2S ACPI path audit — 1-device positive fragment (phase-audio)

Lane CT (host-only, no device). Scratch `tmp/phase-audio/` only,
cleaned at lane end (clones removed after harness run; harness
mode 2/3 fallback covers reruns without the clone).
Deliverables: `acpi/extra-audio.dsl` (POSITIVE, 1 device,
sha256 `41001334558722246d189f2ab6f8ff73786eff497afed3a723a44bf3f51451f6`),
`scripts/test-audio-acpi.py`, this audit,
`logs/phase-audio-{clone,sister,sister2,sister3,dt,dt2,dt3,inf,harness,seed,iasl}.log`.
No existing DSL edited. Sources: Silicium-ACPI@d95abf4 (surya/a52q
DSDTs), Moorea BSP@3a2f39b (109 INFs), merged5, mainline
sm7150.dtsi / sm7150-samsung-a71.dts, android sdmmagpie.dtsi /
sm7150-sec-a71-eur-overlay-r07.dts.

**Verdict: fragment is POSITIVE for exactly one device, ARPD.**
Everything else on the audio path is already in merged5, is
created by Windows drivers at runtime (registry child PDOs, not
ACPI devices), or fails the ADD bar (sister pattern + DT `_CRS`
trace + INF match). There is no ACPI codec device to add: no
WCD/TXMAC/RXMAC/I2S/SWR device exists in either sister DSDT
(0 hits, `logs/phase-audio-sister2.log`). Codec hardware is
enumerated behind ADSP firmware, not via ACPI.

## Chain (evidence)

```
\_SB.AUDS  QCOM14D2  AudioService7150.inf:36 ACPI\QCOM14D2 (NO_DRV service)   [merged5]
\_SB.ARPC  QCOM1460  qcadsprpc7150.inf:57,60 ACPI\QCOM1460                     [merged5, BS]
\_SB.ADSP  QCOM141D  qcsubsys7150.inf:46,64 ACPI\QCOM141D, _CRS IRQ 194        [merged5, BS]
  |_ qcsubsys ADSP_Children registry PDOs (qcsubsys7150.inf:307-335, NOT ACPI):
  |    Desktop\0 QCOM1410 UID0 _ADR0 "Slimbus Device 0"  (BamBaseAddr SLM1 0x62D84000 :70-76)
  |    Desktop\1 QCOM1410 UID1 _ADR1 "Slimbus Device 1"  (SLM2 BamBaseAddr 0x62E04000 :78-84)
  |    Desktop\2 QCOM1424 UID0 _ADR2 "Audio Device"
  |_ ADSP\QCOM1410 x2 -> qcslimbus7150.inf:45   (SLM1/SLM2 HW registry keys :70-85)
  |_ ADSP\QCOM1424   -> qcadcm7150.inf:40 ADCM_Device; ext qcacsp7150.inf:61-62
  |                     ADSP\VEN_QCOM&DEV_1424&SUBSYS_CLS07150/QSIP7150 (inert under SEC07150)
       |_ ADCM driver PDOs: ADCM\QCOM1425 -> qcauddev7150.inf:42 (AUDD function)
       |                    [+ ext qcauddev_ext7150.inf:37 QSIP SUBSYS]
       |_ AUDD driver PDOs:
            AUDD\QCOM1437 -> qcauddev7150.inf:43 (MBHC function)
            AUDD\QCOM142C -> qcaudminiport_Base7150.inf:43,46 (MEDIA endpoints)
                             [+ ext qcaudminiport_Extension7150.inf:23-25 CLS/QSIP SUBSYS]
\_SB.ARPD  QCOM148A  qcadsprpcd7150.inf:46,49 ACPI\QCOM148A, _DEP {ADSP,ARPC}  [THIS fragment]
Firmware side (no ACPI): ADSP audio PD via APR/Q6 (sm7150.dtsi:2596
remoteproc_adsp, :2634 apr_audio_svc) presents WCD937x SoundWire
slaves (sm7150-samsung-a71.dts:2075 codec@0,3 tx, :2092 codec@0,4 rx,
bolero :2103), TX/RX/VA macros (sm7150.dtsi:2643/2659/2706) and
TAS2562 speaker amp on SECONDARY MI2S (a71.dts:1928 tas2562@4c,
sound-dai :2246/:2261 in a71_snd:2140).
```

Sister ACPI containers mirror this tree's enumerators
(`ADCM.CHLD "ADCM\QCOM1425"` surya:29272ff; `AUDD.CHLD
"AUDD\QCOM1437","AUDD\QCOM142C"` surya:29300ff) but carry no
`_HID`: Windows binds the driver-created PDOs above, not the
ACPI shells. That is the DEVICE-GAP-AUDIT DEFERRED-BY-DESIGN
rationale, confirmed here against the Moorea 7150 INFs.

## Per-device verdicts

| Path | Verdict | Sister (surya / a52q) | DT evidence (SM7150/A71) | Moorea INF | Reason |
|---|---|---|---|---|---|
| \_SB.ARPD | ADD-FRAGMENT | surya:39222 QCOM148A `_DEP {ADSP,ARPC}`, no _CRS/_STA; a52q:50256 QCOM088A (SM7125, unused) | No own node/_CRS (subset vacuous); channel exists: sm7150.dtsi:2596 remoteproc_adsp, :2634 apr_audio_svc | qcadsprpcd7150.inf:46,49 plain `ACPI\QCOM148A` | Meets all three bars. DEVICE-GAP UNKNOWN revisited: premise "beyond ADSP presence" now satisfied in merged5 (ADSP:2313, ARPC:2303 HID lines). `_SUB` alias sister-faithful, inert (no SUBSYS Models line; cf. BS ARPC). |
| \_SB.BAM5 | NEGATIVE | surya:27007 QCOM140A UID5 _CRS 0x62D84000/0x30000 IRQ 0xC4 | sdmmagpie.dtsi:1145-1152 BAM reg 0x62D84000/0x2A000 IRQ164 but `status="disabled"` :1155; mainline sm7150.dtsi:500-504 slim stub reg 0x10000 only, no BAM/IRQ. Sister len 0x30000 exceeds both DT windows | qckmbam7150.inf:38 `ACPI\QCOM140A` | INF matches but DT trace fails: verbatim _CRS is not a subset of any A71 DT window, and the bus it serves is disabled on A71 (overlay fragment@47 tavil_codec `status="disabled"`, ovl:3967ff; active codec is SWR WCD937x). qcslimbus gets BamBaseAddr 0x62D84000 from INF registry (:76), not from this device. Defer to dma lane if slim is ever enabled. |
| \_SB.SPK1 | NEGATIVE | surya-only:41382 TAS256X `_DEP {GIO0,IC10}` _CRS I2C 0x4C/0x4D + GpioInt 91/8; absent a52q (fixture) | a71.dts:1928 tas2562@4c `reg=<0x4c>` single address; ovl:4621-4622 reset tlmm8 / irq tlmm0x59=89. Sister pin 91 is A71 hall sensor (a71.dts:739 `gpios=<&tlmm 91>`), not the amp IRQ | **none**: 0 hits for TAS256 in all 109 Moorea INFs; no tas/amp .sys in BSP tree (only ACDB Speaker_cal.acdb data) | Fails INF match outright — nothing binds TAS256X on Windows. DT also contradicts sister _CRS (pin 91 wrong, dual address wrong). _DEP targets GIO0/IC10 exist in merged5 (:275/:721) but are moot without a driver. |
| \_SB.CDI | NEGATIVE | surya:29206 QCOM1432 `_DEP {PILC,RPEN}` _STA 0x0F, no _CRS | No DT node identifies CDI hardware (no sister _CRS to trace) | qccdi7150.inf:40 `ACPI\QCOM1432` | Sister+INF pass, DT trace zero, and function is CrashDumpInjector — not the codec/I2S path. DEVICE-GAP UNKNOWN stands; defer to crashdump lane. |
| \_SB.ADSP.SLM1 | NEGATIVE | surya:29251 null-HID _ADR0 _CRS 0x62DC0000/0x2C000 IRQ 0xC3; a52q:40754 base 0x62EC0000 (SM7125, unused) | Would trace to sdmmagpie.dtsi:1148-1151 (reg 0x2C000, IRQ163; 195=163+32 ACPI numbering, cf. ADSP IRQ194=SPI162) but node `status="disabled"` :1155 and mainline stub len 0x10000 < sister len | none for the ACPI node; qcslimbus7150.inf:45 binds `ADSP\QCOM1410` | Null-HID container: INF match fails. qcslimbus binds qcsubsys registry PDOs Desktop\0/1 (qcsubsys7150.inf:310-326) with SLM1/SLM2 HW keys; sister has no SLM2 ACPI device at all (only string ref surya:14679) yet Desktop\1 exists — container is not binding-required. A71 enables no slim slave (tavil disabled). DEFERRED-BY-DESIGN confirmed. |
| \_SB.ADSP.ADCM | NEGATIVE | surya:29272 null-HID _ADR1 `_DEP {MMU0}` CHLD `"ADCM\QCOM1425"` | No DT node, no _CRS | none for the ACPI node; qcadcm7150.inf:40 binds `ADSP\QCOM1424` | Null-HID container, _ADR1 does not even match registry Desktop\2 _ADR2. Binding already works via qcsubsys PDO. SMMU IORT `\_SB.ADSP.ADCM` stays trimmed (SMMU-AUDIT.md:272 do-not-re-add until an ACPI device exists); this lane creates none. Revisit only with on-device evidence the container _CRS/_STA is required. |
| \_SB.ADSP.ADCM.AUDD | NEGATIVE | surya:29300 null-HID _ADR0 CHLD `"AUDD\QCOM1437","AUDD\QCOM142C"` _CRS GpioIo 24/51/52 + IRQ 0xA9/0xAA/0xA8 + GpioInt 192 | Untraceable: a52q sibling _CRS wholly different (pins 58/51/52, IRQ 0x148/149/147, GpioInt 256, a52q:40803ff — board-specific); A71 tlmm51 is cam_mipi_sel (ovl:5326ff), SPI136-138 have 0 hits in dtsi/a71/ovl (wcd9xxx-irq ovl:3831ff is gpio-connect 122, disabled, no AP IRQs); GpioInt 192 has no A71 DT source | none for the ACPI node; qcaudminiport_Base7150.inf:43,46 binds `AUDD\QCOM142C`, qcauddev7150.inf:42 binds `ADCM\QCOM1425` | Null-HID + _CRS cannot be retargeted from available DT (copying surya would claim camera pin 51 and invented IRQs). Driver PDOs carry the binding. |
| \_SB.ADSP.ADCM.AUDD.MBHC | NEGATIVE | surya:29358 null-HID _ADR0, _CRS dummy `Buffer {0x79,0x00}` (not a ResourceTemplate) | No DT node | none for the ACPI node; qcauddev7150.inf:43 binds `AUDD\QCOM1437` | Headset function binds via AUDD-driver PDO. The dummy _CRS carries no resources; copying it adds a shell only. |
| \_SB.ADSP.ADCM.AUDD.QCRT | NEGATIVE | surya:29371 bare _ADR1 — no HID/_CRS/_STA/CHLD | No DT node | none anywhere | Nothing to copy and nothing to bind. |

Non-path candidates, also NEGATIVE: WCD937x / TXMAC / RXMAC /
VAMACRO / SWR / I2S ACPI devices — nonexistent in both sisters
(0 hits); inventing HIDs fails the INF bar by construction.
SLM2 — no ACPI device even in sisters (above). USB Audio
QCOM1490 — INF exists (QcUSBAudio7150.inf:38) but no sister
QCOM1490 device (sisters carry USB0 DWC3, already in merged5);
USB lane scope, not LPASS codec/I2S.

## Consequence

- Chain state after merged6: AUDS service device (merged5) +
  ARPC/ADSP subsystem load (merged5) + ARPD enumeration (this
  fragment) closes the ACPI side of
  `AUDS -> ADSP/ARPC -> codec`. Everything below ADSP is
  driver-created PDOs, gated on qcsubsys/qcadcm/qcauddev/
  qcaudminiport loading, plus the ADSP PD load path (PILC),
  not on further ACPI devices.
- No codec ACPI device does **not** mean no audio endpoint in
  this stack: endpoints are miniport topologies (speaker,
  headset, mic, handset — qcaudminiport Base AddReg sections)
  bound to the `AUDD\QCOM142C` PDO the AUDD driver creates.
  Mic path: WCD937x TX over SWR2 + TX/VA macros, firmware-side.
  Speaker path: RX macro + WCD937x RX over SWR1 +
  tas2562 on SECONDARY MI2S, firmware-side for the codec.
- Load-bearing gap: TAS2562 has **no Windows driver in the
  Moorea 7150 BSP**. Speaker endpoint may enumerate via the
  miniport, but amp reset (tlmm8, shared with touch reset —
  a71.dts:1936ff) / power-on is unhandled on Windows, so the
  speaker will likely stay silent until a TI amp driver or
  ADSP-side enable is proven. ACDB speaker calibration data
  (Speaker_cal.acdb) exists in the BSP; a driver does not.
- Headset detect (MBHC): binds via `AUDD\QCOM1437` PDO; the
  ACPI containers' GpioInt resources are unverified for A71
  (above), so detect GPIO provisioning on Windows is unproven.
- Slimbus: qcslimbus PDOs bind with registry BamBaseAddr but
  A71 populates no enabled slim slave (tavil disabled; WCD937x
  is SoundWire). Idle bus master; harmless, and not a reason
  to add SLM1/BAM5.
- This fragment alone yields no endpoint: ARPD only enumerates
  the RPC-daemon device for qcadsprpcd (plain-HID bind). It is
  enumeration completeness for the ADSP RPC path, consistent
  with how ARPC/AUDS were added in merged5.

## merged6 integration

1. Take merged5, insert `acpi/extra-audio.dsl` Scope block
   inside `\_SB` after the extra-adspcdsp block (so
   `\_SB.ADSP`/`\_SB.ARPC` are defined before ARPD `_DEP`
   consumers resolve).
2. Recompile with iasl; expect 0 errors/warnings, no 6074
   (ARPD absent from merged5) / 6084 hits.
3. Rerun `python3 scripts/test-audio-acpi.py` (positive) and
   `--seed` (must FAIL). Note: harness INF mode 1 needs the
   Moorea clone at `tmp/phase-audio/moorea`; without it,
   modes 2 (manifest) / 3 (embedded fallback constants,
   stated in output) apply.
4. Do not add SLM1/ADCM/AUDD/MBHC/QCRT/BAM5/SPK1/CDI devices
   at merge time without new evidence superseding the table
   above (on-device resource failure, enabled slim slave, or
   a TAS256X Windows INF).

## Evidence index

- Sisters: surya SLM1:29251 ADCM:29272 AUDD:29300 MBHC:29358
  QCRT:29371 CDI:29206 ARPD:39222 BAM5:27007 SPK1:41382;
  a52q equivalents in fixture (`acpi/devicegap-fixture.json`).
  Logs: `phase-audio-sister{,2,3}.log`.
- Moorea INFs (UTF-16 decoded): qcsubsys7150 ADSP_Children
  :307-335; qcslimbus7150 :45,:70-85; qcadcm7150 :40;
  qcauddev7150 :42-57; qcaudminiport_Base7150 :43,46;
  qcadsprpcd7150 :46,49; AudioService7150 :36; qckmbam7150 :38;
  qccdi7150 :40; QcUSBAudio7150 :38; extensions qcacsp7150
  :61-62, qcaudminiport_Extension7150 :23-25,
  qcauddev_ext7150 :37. Log: `phase-audio-inf.log`.
- DT: sm7150.dtsi:500-504 (slim stub), :2596/:2634 (ADSP/APR),
  :2643/:2659/:2706 (VA/TX/RX macros); a71.dts:739 (tlmm91
  hall), :1928-1930 (tas2562@4c), :2075/:2092 (WCD937x SWR),
  :2103 (bolero), :2140 (a71_snd); sdmmagpie.dtsi:1145-1155
  (slim_aud + disabled); overlay r07:3831ff (wcd9xxx-irq),
  :3967ff (tavil disabled), :4621-4622 (tas gpios), :5326ff
  (tlmm51 cam_mipi_sel). Logs: `phase-audio-dt{,2,3}.log`.
- Prior lanes: DEVICE-GAP-AUDIT.md audio rows (DEFERRED
  containers, ARPD/BAM5/CDI UNKNOWN), AUDS-AUDIT.md,
  ADSPCDSP-AUDIT.md (`extra-adspcdsp` deliberately excludes
  nested ADSP children), SMMU-AUDIT.md:272 (ADSP.ADCM IORT
  trim), merged5 audio block :2290-2410.
