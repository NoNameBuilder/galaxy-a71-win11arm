# TAS2562 Windows/WoA driver ecosystem search — POSITIVE fragment (phase-taswin)

Lane DZ (host-only, no device). Scratch `tmp/phase-taswin/` only,
clones removed at lane end (harness embedded fallback covers
reruns). Deliverables: `acpi/extra-taswin.dsl` (POSITIVE, 1 device
`\_SB.SPK1`), `scripts/test-taswin.py`, this audit,
`logs/phase-taswin-{search,clones,sister,driver,linux,harness,seed,iasl}.log`.
No existing DSL edited. This lane supersedes the SPKAMP lane
zero-scope NEGATIVE: SPKAMP searched WoA BSPs only and correctly
found 0 TAS INFs there; the driver was outside the BSPs, in the
miatoll WoA community repos this lane searched.

**Verdict: POSITIVE. A Windows KMDF driver binding `ACPI\TAS256X`
exists (source) in `woa-miatoll/tas256X_win@f195c26`, and the A71
DT resource trace is exact. `\_SB.SPK1` is emitted below.** The
driver is not in any Qualcomm BSP and ships no prebuilt binary:
installing it on A71 still requires the build/adaptation steps in
§Port spec. ACPI alone makes no sound.

## Search table

Web/GitHub-API queries (full log: `logs/phase-taswin-search.log`):

| # | Query | Outcome |
|---|---|---|
| Q1 | `tas2562 windows driver WoA` | **HIT** `woa-miatoll/tas256X_win` — TAS2562/TAS2564 KMDF driver for Xiaomi miatoll/vayu class devices |
| Q2 | `"TAS256X" Windows driver INF` | same repo; INF binds `ACPI\TAS256X` |
| Q3/Q6 | WSA8835 WoA driver (2 phrasings) | No driver repo exists; WSA8835 is a SoundWire Aqstic amp (Qualcomm Audio Guide: SWR-interfaced), firmware-side on WoA compute platforms |
| Q4 | WSA8815 WoA speaker amp | No WoA INF; WSA881x is SoundWire-interfaced, ADSP-side like the codec |
| Q5 | CS35L41 WoA INF github | `map220v/cs35l41_win` (binds `ACPI\10133541`); LG SM8150 binary `cs35l41.sys` (web hit only) — per-chip KMDF pattern |
| Q7 | Renegade WOA-Drivers tas | `edk2-porting/WOA-Drivers` is SDM845/MSM8998 only; audio INFs grep TAS/WSA/CS35 = 0 |
| Q8 | TAS256X miatoll DSDT SPK1 | Silicium-ACPI miatoll/vayu/surya SPK1 blocks cloned |
| Q9 | Aloha/WOA-Project other-SoC BSPs | waipio (docs only), kailua, kona checked — see table below |
| Q10 | `"QCOM14" speaker amp HID INF` | **No hit anywhere.** No QCOM14xx speaker-amp HID exists in any searched repo; none invented |
| Q11 | woa-kailua windows_qcom_platforms WSA8835 | Reference BSP exists; WSA8835 handled SWR-side, no discrete INF class |

## Per-repo verdicts

| Repo @ commit | INFs checked | TAS256X / amp HID | Verdict |
|---|---|---|---|
| woa-miatoll/tas256X_win@f195c26 | 2 | `ACPI\TAS256X` (tas256X_win.inf:27), `ACPI\AFLT0001` (AudFilter.inf:27) | **DRIVER FOUND** — KMDF SPB client + AudFilter, source only, 0 releases (GitHub API) |
| sunflower2333/tas2557_win@13ce304 | 2 | `ACPI\TTAS2557`, `ACPI\AFLT0001` | Origin of the AudFilter/callback design; different part (TAS2557), not bindable to A71 |
| map220v/cs35l41_win@53d3675 | 1 | `ACPI\10133541` | Cirrus pattern proof: same SPB+IRQ KMDF shape, per-chip HID |
| edk2-porting/WOA-Drivers@5243463 | 8 (SDM845 audio, sparse) | 0 hits TAS256/WSA88/WSA883/CS35L/AFLT0001 | NEGATIVE — Renegade pack has no discrete amp driver |
| WOA-Project windows_silicon_qcom_kona@22221a0 | 8 audio (136 total, sparse) | 0 hits all patterns | NEGATIVE — SM8250 WSA8815 amps are SWR/ADSP-side, no INF |
| WOA-Project windows_silicon_qcom_waipio@9d5fec1 | 0 (7 files) | — | Docs-only repo, nothing to bind |
| WOA-Project windows_silicon_qcom_kailua@0101c7e | 21 (tree-only) | no audio path in tree | NEGATIVE (tree-level; WSA8835 SC8280XP amps are SWR-side per Q3) |
| Moorea@3a2f39b / Lahaina@ef400d1 / Atoll@eb16012e (SPKAMP fallback) | 109 / 160 / 55 | 0 TAS hits all | NEGATIVE — Qualcomm BSPs ship no discrete-amp INF for any SoC |
| Project-Silicium/Silicium-ACPI@d95abf4 | DSDTs | surya/miatoll/vayu SPK1 HID TAS256X present | HID present and **now bindable** by tas256X_win INF |

Pattern answer to the lane questions:

- **WSA8815/WSA8835 (Qualcomm Aqstic): no WoA driver INF exists or
  is needed** — SoundWire slaves behind ADSP firmware, like the
  WCD codec. Kona BSP (WSA8815-class phones) confirms 0 amp INFs.
  Inapplicable to A71 anyway (its amp is a discrete TI I2C part).
- **Discrete I2C amps get per-chip community KMDF drivers, never
  BSP INFs**: TI TAS2562/2564 (tas256X_win, HID TAS256X), TI
  TAS2557 (tas2557_win, HID TTAS2557), Cirrus CS35L41
  (cs35l41_win HID 10133541; LG SM8150 binary pack; alioth DSDT
  HID CS35L41 string form). All parse I2C-connection + interrupt
  resources from _CRS via SPB ResourceHub IDs — the speaker-amp
  class INF pattern is one HID per chip family, no QCOM14xx HID.
- **QCOM14xx speaker HID: none found** in BSPs, Renegade packs,
  or community repos. The only speaker-adjacent QCOM14xx items
  remain the AUDD miniport endpoints (`AUDD\QCOM142C` etc.).

## Driver anatomy (tas256X_win@f195c26, `logs/phase-taswin-driver.log`)

- `tas256X_win.inf`: Media class KMDF, `ACPI\TAS256X`, demand-start
  kernel service; `AudFilter.inf`: System class filter,
  `ACPI\AFLT0001`. Project files: Device.c (1160 lines) + Driver.c
  + spb.c; register maps tas256x.h/tas2562.h/tas2564.h; no `.bin`
  firmware (pure I2C register programming, book/page bulk writes).
- `OnPrepareHardware` (Device.c:852-987): iterates translated
  resources, takes 1st/2nd `CmResourceTypeConnection` serial-I2C as
  SpbContextA/B and 1st/2nd `CmResourceTypeInterrupt` likewise;
  fails if no I2C or no IRQ. `TwoSpeakers = A && B` (:972) — a
  single-descriptor A71 _CRS selects single mode automatically.
  Chip-ID gate (:440-448): A must read TAS2562, B (if present) must
  read TAS2564 — A71 single TAS2562 passes, dual would not.
- `OnD0Entry` → `tas256x_load_config` (:814-850): software reset,
  IV-slot config, `tas256x_load_init` (misc/TX/clock/ICN/HPF, 6
  subcalls :799-811), ctrl values (~20 reg calls), format defaults
  hardcoded 24-bit/16-slot @48 kHz, then `POWER_ACTIVE`. No GPIO
  handling anywhere: other resource types hit `default:` (:940)
  and are ignored; reset is the TAS256X_SOFTWARERESET register.
- Single-speaker path calls `tas256x_update_rx_cfg(A, 3)` =
  STEREO_DOWNMIX (:834, :470-472). A71 is mono (see port spec).
- **Fork defect:** `CsAudioCallbackFunction` / `CSAudioRegisterEndpoint`
  are referenced (Device.c:1080,:1088) but not defined in this
  repo's project (only Device.c/Driver.c/spb.c compile) — the
  callback impl exists in the origin `tas2557_win/TAS2557_amp/Device.c:133-180`
  and must be restored to link. AudFilter's own callback is a no-op
  stub; the design is: AudFilter (filter on the AFLT0001 stack)
  snoops endpoint IOCTLs and fires `\CallBack\CsAudioCallbackAPI`
  Start/Stop; the tas callback powers the amp per stream. Without
  it the tas driver still powers ACTIVE at D0 (always-on amp).
- No releases on GitHub (API: 0): build ARM64 KMDF + sign required.
  INF `DriverVer` empty and `$KMDFVERSION$` placeholder = raw WDK
  project output.

## Sister → A71 retarget (the fragment)

Sisters (`logs/phase-taswin-sister.log`, Silicium@d95abf4):
surya `\_SB.SPK1` TAS256X dual 0x4C/0x4D IC10 pins 0x5B+0x08
_Dep {GIO0,IC10}; miatoll `AUDD.SPK1` single 0x4C IC10 pin 0x21
_Dep {GIO0,IC10,AFT1} + sibling `\_SB.AFT1` AFLT0001; vayu dual
0x4C/0x4D I2C8 pins 0x5B/0x5A + AFT1 HID AFLTJ20S (variant build).

A71 fragment is the surya top-level placement retargeted to DT:

| Resource | A71 DT truth | Fragment |
|---|---|---|
| HID | tas256X_win.inf binds `ACPI\TAS256X` | `TAS256X`, UID Zero, _SUB PSUB (surya/miatoll form) |
| I2C addr | `reg = <0x4c>` single, mono (`ti,channels=<1>`, overlay:4617-4619) | `0x004C` only (no 0x4D) |
| Controller | SE0 i2c@880000 → merged7 `\_SB.I2C1` (0x00880000/0x4000) | `"\\_SB.I2C1"` @ 0x000186A0 (100 kHz stock `qcom,clk-freq-out`, overlay:4611; sisters' 400 kHz is their buses' value) |
| IRQ | `ti,irq-gpio = <&tlmm 0x59 0>` (TLMM89, overlay:4622) | GpioInt Level ActiveLow pin `0x0059` (sisters all ActiveLow; stock techpack tas2562-regmap.c:1091 uses IRQF_TRIGGER_FALLING, so DT flags=0 is inert) |
| Reset | `ti,reset-gpio = <&tlmm 8 0>` (TLMM8, shared w/ touch, overlay:4621) | GpioIo **Shared** pin `0x0008` — not surya's GpioInt (driver would eat it as InterruptB) and not Exclusive (merged7 TSC1 holds the sole Exclusive pin-8 claim, merged7:809-814). Driver ignores GpioIo; resource-class pre-cleanup descriptor, removable in one line if Resource Hub rejects mixed claims |
| Placement/_DEP | merged7 has **no** ADSP.ADCM.AUDD container (AUDIO lane DEFERRED-BY-DESIGN), I2C1/GIO0 exist | `\_SB.SPK1`, _DEP {GIO0, I2C1} (surya form minus IC10). miatoll's AFT1 dep impossible — AFT1 omitted (see below) |

AFT1/AudFilter omission rationale: miatoll AFT1 `_DEP`s the AUDD
container that A71 merged7 deliberately lacks; creating it is the
audio-container decision, out of this lane's scope. The tas driver
does not need AudFilter to power the amp (D0Entry path above) —
AudFilter adds stream-synced power cycling only. Follow-on, if
wanted: emit `\_SB.AFT1` AFLT0001 after the AUDD container exists
and add it to SPK1 _DEP (miatoll form).

## Linux tas2562 init-sequence size

Mainline `sound/soc/codecs/tas2562.c` (a71-mainline snapshot,
800 lines; `logs/phase-taswin-linux.log`): `request_firmware` ×0,
no `.bin`, no IRQ handling. Register programming surface:

- `tas2562_reg_defaults[]` — **10-entry** table (tas2562.c:649),
  applied via regmap at probe (`num_reg_defaults` :669).
- Runtime call sites: 5× `snd_soc_component_write` + 15×
  `snd_soc_component_update_bits`, driven by hw_params (TDM
  slot/bitwidth/sample-rate) and dac_event power path
  (`tas2562_update_pwr_ctrl`, TAS2562_PWR_CTRL).
- **Estimate: ~10 probe writes + ~15 stream-start writes ≈ 25
  register writes total** to bring the part up. Stock techpack
  driver adds calibration sysfs (`tas25xx-calib.c` → ADSP smartamp
  algo) on top of the same register core.

The Windows driver is a superset of this sequence (15 reg_write +
45 update_bits + 10 bulk-write call sites in Device.c; PPC3-style
tables: dvc_pcm 57×4 B, bsd/bop threshold 16×4 B, HPF 12 B).
Conclusion: the I2C sequence source exists twice (Linux + the
Windows fork); A71 needs adaptation of the Windows tree, not a
from-scratch port. Linux estimate also bounds a fallback: if the
fork proves unusable, a minimal KMDF SPB client is ~25 writes +
the ctrl-values the fork already encodes.

## Port spec (build/adapt tas256X_win for A71 — no ACPI unknowns)

Files from tas256X_win@f195c26: `tas256X_win/{Driver,Device,spb}.{c,h}`,
`tas256x.h`, `tas2562.h`, `tas2564.h`, `tas256X_win.inf` (+ optional
`AudFilter/*`). Changes, in order:

1. Restore `CsAudioCallbackFunction` + `CSAudioRegisterEndpoint`
   from tas2557_win origin (above), wired to
   `tas256x_set_power_state` ACTIVE/MUTE/SHUTDOWN — or delete the
   callback registration and accept always-on-at-D0 semantics.
2. Single-speaker rx mode: fork hardcodes mode 3 STEREO_DOWNMIX
   for one chip (:834). Verify against A71 SECONDARY MI2S
   (`ti,port_id=0x1002`, overlay:4623; mainline imon-slot 0 /
   vmon-slot 2) — likely MONO_LEFT(1) or MONO_RIGHT(2); pick by
   which RX slot the Q6AFE table drives, confirm on device.
3. IV sense: driver hardcodes REG5/REG6 slot bytes (0x46/0x44 A)
   and IVLEN 16-bit (:279-292) vs DT `ti,iv-width=<0xc>`. Adjust
   to A71 slot map or disable IV sense if Q6 side doesn't consume it.
4. Format defaults 24-bit/16-slot @48 kHz (:842-844, Readme warns
   "settings are hardcoded… change them per device") must match
   the A71 Q6AFE SECONDARY MI2S config.
5. PPC3 ctrl constants (boost voltage/current limit, limiter,
   BOP/BOSD thresholds, DVC tables in `tas256x_load_ctrl_values`)
   are miatoll-profile values — cross-check vs A71 stock
   calibration (`tas25xx-calib`, ACDB `Speaker_cal.acdb` in Moorea
   BSP) before enabling full volume; conservative values first.
6. Set INF DriverVer, build ARM64 KMDF, sign for WoA test mode /
   Renegade signer; install alongside BSP audio stack. `.cat`
   generation is part of the WDK build (CatalogFile in INF).
7. Optional: AudFilter + future AFT1 ACPI device for stream-synced
   power (needs AUDD container decision; not required for sound).

_CRS values for the driver are fully determined by DT (fragment
table above) — the driver reads them generically, so no driver
resource changes are needed beyond items 2–5.

## Consequence

- With `extra-taswin.dsl` in merged8 **and** the adapted, signed
  tas256X_win driver installed: Windows enumerates `ACPI\TAS256X`,
  driver pulses software reset, programs registers over SE0 I2C1
  @0x4C, powers the amp at D0 (or per-stream with AudFilter), IRQ
  TLMM89 handled by the driver's ISR. Speaker path becomes
  complete end-to-end (AUDD endpoint → Q6AFE SECONDARY MI2S →
  TAS2562), subject to port-spec items 2–5 verification on device.
- The fragment alone (no driver installed) changes nothing
  audible: device enumerates unbound/Code-28, amp stays in
  shutdown with unprogrammed registers. **Speaker remains silent
  until the driver is built and installed** — but the blocker is
  now a known build task, not a missing ecosystem.
- BT/USB/headset audio unaffected (unchanged from SPKAMP/AUDIO
  audits): they do not gate on TAS2562.

## merged8 integration

1. Insert `acpi/extra-taswin.dsl` Scope block inside `\_SB` before
   `Device (IC10)` (after TSC1; I2C1/GIO0 already defined earlier
   in merged7). Harness snapshot (fragment inserted inside the
   DefinitionBlock before its final close) compiles iasl
   0 errors/0 warnings, no 6074/6084 (`logs/phase-taswin-iasl.log`).
   Use `iasl -vw 6035`: TAS256X is a 7-char HID whose suffix `X` is
   non-hex, so iasl raises 6035 (malformed EISA ID); stock Xiaomi
   DSDTs carry this exact string HID and the INF binds
   `ACPI\TAS256X` verbatim, so the check is suppressed, not the HID
   changed. (8-char HIDs like STFT556A skip the EISA parse.)
2. Rerun `scripts/test-taswin.py` (PASS expected) and `--seed`
   (invented HID must FAIL).
3. Install the adapted tas256X_win driver package (port spec
   above) — without it SPK1 enumerates unbound and the speaker
   stays silent. Do not add AFT1, a 0x4D descriptor, or sister
   IRQ pins at merge time.

## Residuals / risks

- GpioIo Shared pin8 vs TSC1 Exclusive pin8: driver never opens
  the GPIO, descriptor is inert; if Resource Hub arbitration
  rejects the mixed pairing on device, delete the GpioIo block
  (one descriptor, zero functional loss — software reset path).
- IRQ polarity Level/ActiveLow rests on 3 sisters + stock
  techpack IRQF_TRIGGER_FALLING; DT flags field is 0. If IRQ
  storms/misses appear on device, flip to ActiveHigh (one word).
- Rx-mode/IV/format hardcodes (port spec items 2–4) are the
  real on-device unknowns; wrong slot choice = no/wrong-channel
  audio, not enumeration failure. Verify with Q6AFE config.
- Amp always-on at D0 without AudFilter callback: possible pops
  on stream start/stop and idle draw; restore callback (item 1)
  or add AudFilter+AFT1 follow-on for proper power cycling.
- Driver is community code ("mostly complete but bugs may and do
  exist", Readme); treat as untrusted until reviewed/tested on
  device. No Microsoft/Qualcomm signing — test-signing required.

## Evidence index

- Search: `logs/phase-taswin-search.log` (Q1–Q11 web queries,
  GitHub API org/release checks, clone list).
- Corpus: `logs/phase-taswin-clones.log` (repo commits, INF
  counts, bind lines, zero-pattern counts; BSP fallback from
  SPKAMP logs).
- Sisters: `logs/phase-taswin-sister.log` (miatoll:52671ff AFT1+
  SPK1, vayu:81383ff, surya:41382ff blocks).
- Driver: `logs/phase-taswin-driver.log` (tas256X_win Device.c
  parse/chipid/mode/D0 lines, missing-callback symbol grep,
  call-site counts, 0 releases).
- Linux/DT: `logs/phase-taswin-linux.log` (mainline tas2562.c
  10-entry reg_defaults + write sites, overlay r07:4611-4623,
  techpack IRQF_TRIGGER_FALLING, sm7150.dtsi SE0).
- Harness: `logs/phase-taswin-{harness,seed,iasl}.log`
  (`scripts/test-taswin.py`; seed = invented HID must FAIL).
- Prior lanes: acpi/SPKAMP-AUDIT.md (BSP NEGATIVE superseded
  only on driver existence; DT facts reused), acpi/AUDIO-AUDIT.md
  (AUDD chain, SPK1 row), INVENTORY.md speaker row, merged7
  I2C1:739/TSC1:781 devices.