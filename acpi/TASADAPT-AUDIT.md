# TAS2562 WoA driver adaptation draft — TASADAPT

Lane TASADAPT (host-only, no device ops, no WDK build). Scratch
`tmp/phase-tasadapt/` only, deleted at lane end (post-cleanup harness
mode 2 covers reruns). Deliverables:
`patches/tas256x-adapt-draft.patch` (DRAFT, NOT BUILD-VERIFIED),
`acpi/TASADAPT-AUDIT.md` (this file), `scripts/test-tasadapt.py`,
`logs/phase-tasadapt-*.log`.

**Verdict: draft patch applies rc0 to the pristine clone. Items
(a) CsAudio restore and (c) IV 12-bit are done-draft; (b) mono rx is
done-draft with an on-device TODO-confirm; (d) format / PPC3 / IV-slot
values are TODO-values only (marked, deliberately not changed — the
patch removes exactly 2 old lines).** Nothing here is build-verified:
no WDK was run, no `.sys` exists, INF `DriverVer` is still empty.
ACPI side unchanged from TASWIN (`acpi/extra-taswin.dsl`:
`\_SB.SPK1` HID `TAS256X`, I2C 0x4C `\_SB.I2C1`, GpioInt TLMM89,
GpioIo Shared TLMM8).

## Per-item verdicts

| Item | Verdict | Patch site |
|---|---|---|
| (a) Restore CsAudio callback | **done-draft** (origin reachable two ways, see below) | New definitions inserted before `OnSelfManagedIoInit` in `tas256X_win/Device.c` |
| (b) Mono rx mode, single speaker | **done-draft, TODO-confirm on device** | `TAS256X_A71_SINGLE_RX_CFG` define + single-branch callsite |
| (c) IV width 12-bit | **done-draft** | `tas256x_iv_bitwidth_config` constant site |
| (d) Format / PPC3 / IV-slot values | **TODO-values** (comments only, values unchanged) | `A71-TODO` markers at load_config format block, `tas256x_load_ctrl_values`, `tas256x.h` PPC3 defines, IV slot config |
| Build + sign + deploy | **spec only** (next section) | No INF edit in draft; `DriverVer` set at build time |

## Source audit (woa-miatoll/tas256X_win@f195c267f47cefc3c554bc14de00ee6f35b3f064)

Clone shallow-checked out at exactly
`f195c267f47cefc3c554bc14de00ee6f35b3f064` (`logs/phase-tasadapt-clone.log`).
Inventory: 2 INFs, 2 projects in `tas256X_win.sln`; driver compiles
`tas256X_win/Device.c` + `Driver.c` + `spb.c` only
(`tas256X_win.vcxproj:13-17`); headers `Device.h` `Driver.h` `spb.h`
`tas256x.h` `tas2562.h` `tas2564.h` + generated `*.tmh`; AudFilter
companion (`AudFilter/Device.c` `Driver.c`, no-op callback stub at
`AudFilter/Device.c:147-156`, notify helper `CSAudioNotifyEndpoint`
:158-168); `Readme.md` at repo root. No `.bin` firmware, no prebuilt
`.sys`/`.cat` (pure I2C register programming).

### INF

- `tas256X_win/tas256X_win.inf`: Class `Media`
  (`{4d36e96c-e325-11ce-bfc1-08002be10318}`, :3-4); binds
  `ACPI\TAS256X` (:27) as demand-start kernel service
  `tas256X_win` → `%13%\tas256X_win.sys` (:37,:45);
  `CatalogFile = tas256X_win.cat` (:6); `DriverVer` empty (:7);
  `KmdfLibraryVersion = $KMDFVERSION$` placeholder (:51).
- `AudFilter/AudFilter.inf`: Class `System`, binds `ACPI\AFLT0001`
  (:27), `AudFilter.cat` (:6), empty `DriverVer` (:7). Not needed
  for A71 until the AFT1/AUDD follow-on exists (TASWIN rationale).

### _CRS expectations in code (verified, not assumed)

`OnPrepareHardware` (Device.c:852-987) iterates translated resources:

- `CmResourceTypeConnection` + serial + `CM_RESOURCE_CONNECTION_TYPE_SERIAL_I2C`
  (:880-908): 1st descriptor → `SpbContextA.I2cResHubId` (Low/HighPart),
  2nd → `SpbContextB`. `spb.c:17-20` builds the ResourceHub path from
  that ID (`RESOURCE_HUB_CREATE_PATH_FROM_ID`), `WdfIoTargetCreate`
  (:25), open-by-name (:53-64). **I2C address/speed come from ACPI;
  code never hardcodes 0x4C** — A71 `\_SB.I2C1` 0x4C/100 kHz passes as-is.
- `CmResourceTypeInterrupt` (:909-939): 1st → `InterruptA`, 2nd →
  `InterruptB`; class/type unchecked, so any GPIO interrupt descriptor
  counts. `WdfInterruptCreate` (:962-965), ISR
  `Tas2562EvtInterruptIsr` (:1143-1161), `PassiveHandling = TRUE`.
- Fails `STATUS_INSUFFICIENT_RESOURCES` if no I2C or no IRQ (:945-950).
- `TwoSpeakers = fSpbA && fSpbB` (:972) — A71 single descriptor selects
  single mode automatically. Chip-ID gate (:440-454): A must read a
  TAS2562 ID, B (if present) must read TAS2564 — A71 single TAS2562 passes.
- `default:` (:940-941) drops every other resource type. **GPIO verify:
  0 hits for `Gpio`/`GPIO`/`GpioClx` in the whole tas256x tree**
  (`logs/phase-tasadapt-gpio.log`). Reset is the
  `TAS256X_SOFTWARERESET` register write (`tas256x_software_reset`
  :481-490; calls :823,:974). The TLMM8 `GpioIo` in `extra-taswin.dsl`
  is therefore inert for this driver, exactly as TASWIN assumed; a
  second `GpioInt` would be eaten as InterruptB, which is why the DSL
  uses `GpioIo` Shared for reset.

### CsAudio: where the fork dropped it (git history present)

Clone history is present (depth-100 shallow includes the relevant
commits). Evidence (`logs/phase-tasadapt-csaudio*.log`):

- `f537660` "Add AudFilter driver and Fixes" added the callback
  design (mirroring tas2557 origin).
- **`f195c26` "update" (the base commit itself) deleted the
  definitions** — `git show f195c26` shows `-int CsAudioArg2 = 1;`,
  `-CSAudioRegisterEndpoint(...)`, `-CsAudioCallbackFunction(...)`
  removed from Device.c (869 lines changed, 603 deletions), while the
  references survived: registration at Device.c:1080
  (`CsAudioCallbackFunction` passed to `ExRegisterCallback`) and
  :1088 (`CSAudioRegisterEndpoint(pDevice)`), plus cleanup at
  :999-1007. As shipped, the tree **cannot link**.
- Origin shape: `sunflower2333/tas2557_win@13ce3044512837cded656c3b67a15d1b34ec63bb`
  `TAS2557_amp/Device.c:131-180` — global sentinel `CsAudioArg2`,
  `CSAudioRegisterEndpoint` (Speaker/Register notify), callback with
  self-notify guard (`Argument2 == &CsAudioArg2`), DSP+Register →
  re-register, non-Speaker → ignore, Stop → shutdown, Start+unmuted →
  startup.
- Pre-drop fork adaptation: `f195c26^:tas256X_win/Device.c:1309-1386`
  wired Stop → `tas256x_set_power_state(TAS256X_POWER_MUTE)`,
  Start+muted → `TAS256X_POWER_ACTIVE`, Start+shutdown →
  `tas256x_load_config` reload, using `tas256x_power_check`.

### Rx mode, IV width, format, PPC3 sites

- Rx-mode switch `tas256x_update_rx_cfg` (Device.c:456-479):
  0=`RXSCFG54_MONO_I2C`, 1=`MONO_LEFT`, 2=`MONO_RIGHT`,
  3=`STEREO_DOWNMIX` (defines `tas256x.h:104-108`). Dual branch calls
  1/2 (:831-832); **single branch hardcodes 3** (:834) — added by
  commit `2c51e50` "Set Stereo downmix mode when only one speaker is
  used" (`logs/phase-tasadapt-csaudio2.log`).
- IV bitwidth `tas256x_iv_bitwidth_config` (Device.c:290-293) used
  `..._IVLENCFG76_16BITS`. The 12-bit define already exists unused:
  `TAS256X_TDMCONFIGURATIONREG2_IVLENCFG76_12BITS (0x1 << 6)`
  (`tas256x.h:98`). Stock DT reason: overlay r07 `ti,iv-width = <0xc>`
  (:4624), i.e. 12-bit (see below).
- IV slot bytes `tas256x_iv_slot_config` (Device.c:275-288): A writes
  REG5 `0x46` / REG6 `0x44` (:279-280). Decoded against
  `tas256x.h:133-144` (enable = bit6, slot = bits5:0): VSNS slot 6,
  ISNS slot 4. Stock overlay has **no** imon/vmon props; mainline
  `ti,imon-slot-no=<0>` / `ti,vmon-slot-no=<2>`
  (`sm7150-samsung-a71.dts:1985-1986`) are explicitly mainline
  defaults ("no stock equivalent props", :1984). Slot values are a
  TODO, not a silent swap.
- Format hardcodes in `tas256x_load_config` (:842-844):
  `tas256x_rx_set_fmt(pDevice, FALSE, 1)` (falling edge, rx offset 1),
  `tas256x_set_bitwidth_slotwidth(pDevice, 24, 16)`,
  `tas256x_set_samplerate(pDevice, 48000)`. Same `rx_set_fmt` call is
  duplicated in `tas256x_set_power_state` POWER_ACTIVE (:646).
  Repo Readme:12 warns "Default Mode … is 24Bit Bitwidth and 16Bit
  Slot Length" and Readme:11 "all settings are hardcoded inside
  driver". A71 truth must come from the Q6AFE SECONDARY MI2S config
  (AUDD endpoints / ACDB), not from this draft.
- PPC3 calibration surface: `tas256x_load_ctrl_values` (:733-769,
  ~20 subcalls: playback volume, BOP/BOSD thresholds, boost
  voltage/current limit, limiter attack/release/vbat-LPF, BOP
  enable/mute/attack/hold). Value defines in `tas256x.h:420-453`:
  **31 defines** (`tas256x_*` ×14, `tas2562_*` ×8, `tas2564_*` ×9;
  full list `logs/phase-tasadapt-counts.log`). Bulk tables in
  Device.c: `dvc_pcm[57][4]` (:32, 228 B), `bsd_thd[16][4]` (:23),
  `bop_thd[16][4]` (:54), `HPF_reverse_path` 12 B (:18),
  ICN threshold/hysteresis 4 B each (:13-14). All miatoll-profile;
  A71 stock calibration is `tas25xx-calib` / ACDB
  `Speaker_cal.acdb` (TASWIN port spec item 5).

### A71 DT facts used (overlay r07 + mainline)

Stock overlay r07 (`sm7150-sec-a71-eur-overlay-r07.dts:4614-4630`):
`reg=<0x4c>`, `ti,left-channel=<0x4c>`, `ti,channels=<0x1>`,
`ti,asi-format=<0x0>`, reset TLMM8 (:4621), IRQ TLMM89=0x59 (:4622),
`ti,port_id=<0x1002>` (:4623, also `adaptation,amp-rx-port-id=<0x1002>`),
`ti,iv-width=<0xc>` (:4624). Mainline a71 DTS: SECONDARY MI2S
RX/TX ports 0x1002/0x1003 (comment :2005), tas2562@4c :1981-2002.
Linux mainline `tas2562.c` ≈25 register writes total (10-entry
`reg_defaults` :649 + ~15 runtime) bounds a from-scratch fallback
(TASWIN); not needed if this fork builds.

## Adaptation draft (per hunk, evidence-quoted)

Patch: `patches/tas256x-adapt-draft.patch`, +140/−2 lines over
`tas256X_win/Device.c` and `tas256X_win/tas256x.h`. Applied to a
pristine copy with `patch -p1`: **rc0**, result tree-identical to the
hand-edited patched tree (`logs/phase-tasadapt-patchapply.log`).

### (a) CsAudio restore — done-draft

Restored verbatim from the pre-drop fork revision
(`f195c26^:tas256X_win/Device.c:1309-1386`), which is itself the
tas2557-origin shape (`13ce3044512837cded656c3b67a15d1b34ec63bb`,
`TAS2557_amp/Device.c:131-180`) adapted to tas256x APIs — both
reachable, no stub needed. Inserted before `OnSelfManagedIoInit`
so the registration at (patched) :1213/:1221 resolves:

```c
int CsAudioArg2 = 1;

VOID
CSAudioRegisterEndpoint(
    PDEVICE_CONTEXT pDevice
) {
    CsAudioArg arg;
    RtlZeroMemory(&arg, sizeof(CsAudioArg));
    arg.argSz = sizeof(CsAudioArg);
    arg.endpointType = CSAudioEndpointTypeSpeaker;
    arg.endpointRequest = CSAudioEndpointRegister;
    ExNotifyCallback(pDevice->CSAudioAPICallback, &arg, &CsAudioArg2);
}
```

Callback wiring restored: Stop → `tas256x_set_power_state(pDevice,
TAS256X_POWER_MUTE)`; Start scans `tas256x_power_check` on A (and B
if dual) — muted → `TAS256X_POWER_ACTIVE`, shut down → `TAS RELOAD`
via `tas256x_load_config(pDevice)`. Equivalence note (in patch
comment): `tas256x_power_check` returns masked OPERATIONALMODE10
bits (ACTIVE `0x0` / MUTE `0x1` / SHUTDOWN `0x2`, `tas256x.h:35-37`),
numerically equal to `TAS256X_POWER_ACTIVE/MUTE/SHUTDOWN`
(`tas256x.h:389-391`), so the pre-drop comparisons are sound.

Residuals carried over from the origin shape (build lane review):
no `arg == NULL` guard before `RtlCopyMemory(..., arg, ...)`
(origin checked only `pDevice`); no `StartLock` held around
`set_power_state` paths (`tas256x_load_config` locks itself at
:821 — wrapping it would re-enter). Without AudFilter/AFT1 the
callback never fires and the amp stays always-on at D0.

### (b) Mono rx mode — done-draft, TODO-confirm

New defines above `tas256x_update_rx_cfg`, single branch rewired
(the only callsite change in the patch):

```c
#define TAS256X_RX_CFG_MONO_I2C 0
#define TAS256X_RX_CFG_MONO_LEFT 1
#define TAS256X_RX_CFG_MONO_RIGHT 2
#define TAS256X_RX_CFG_STEREO_DOWNMIX 3
#define TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT
```
```diff
-        result |= tas256x_update_rx_cfg(&pDevice->SpbContextA, 3);
+        result |= tas256x_update_rx_cfg(&pDevice->SpbContextA, TAS256X_A71_SINGLE_RX_CFG); // A71 mono (SECONDARY MI2S port 0x1002), see define above
```

Choice rationale: stock `ti,channels=<1>` + `ti,left-channel`
present; mainline `tas2562_set_dai_tdm_slot` maps slots==1 to
left_slot 0 (`tas2562.c:158-163`); the fork's own dual scheme puts
the first/0x4C-class chip on MONO_LEFT(1). **TODO-confirm:** if the
Q6AFE SECONDARY MI2S RX table drives the right slot, flip the single
define to `TAS256X_RX_CFG_MONO_RIGHT` — one line, marked in-patch.

### (c) IV width 12-bit — done-draft

```diff
+/* A71: stock ti,iv-width=<0xc> is 12-bit IV sense. Fork hardcoded 16-bit. */
 NTSTATUS tas256x_iv_bitwidth_config(PDEVICE_CONTEXT pDevice)
 {
-    return tas256x_reg_update_bits_shared(pDevice, TAS256X_TDMCONFIGURATIONREG2, TAS256X_TDMCONFIGURATIONREG2_IVLEN76_MASK, TAS256X_TDMCONFIGURATIONREG2_IVLENCFG76_16BITS);
+    return tas256x_reg_update_bits_shared(pDevice, TAS256X_TDMCONFIGURATIONREG2, TAS256X_TDMCONFIGURATIONREG2_IVLEN76_MASK, TAS256X_TDMCONFIGURATIONREG2_IVLENCFG76_12BITS);
```

`IVLENCFG76_12BITS` is `tas256x.h:98` above; `ti,iv-width=<0xc>` is
overlay r07:4624. IV **slot bytes unchanged** (TODO, next item).

### (d) TODO-values markers — values NOT changed

Five `A71-TODO` comment blocks, zero value changes (harness asserts
exactly 2 removed lines patch-wide):

1. IV slot config (`tas256x_iv_slot_config`): REG5 0x46/REG6 0x44 =
   VSNS slot 6 / ISNS slot 4; confirm vs Q6AFE TX port 0x1003;
   mainline imon0/vmon2 are defaults, not stock.
2. Mono define block: LEFT-vs-RIGHT confirm (item b).
3. PPC3 in Device.c (`tas256x_load_ctrl_values`): boost/limiter/
   BOP/BOSD/DVC are miatoll-profile; cross-check `tas25xx-calib` /
   ACDB `Speaker_cal.acdb`, conservative first.
4. PPC3 in `tas256x.h` above `#define tas256x_dvc_pcm 30`: same
   instruction at the 31-define block.
5. Format in `tas256x_load_config`: 24-bit/16-slot/48 kHz + rx
   offset 1/falling must match Q6AFE SECONDARY MI2S; unknown here.

## Build + deploy spec (for the WDK/WINIMG lanes)

From repo files only (`logs/phase-tasadapt-buildspec.log`):

- **Solution/toolchain:** `tas256X_win.sln` header
  `VisualStudioVersion = 17.9.34622.214` → **Visual Studio 2022
  17.9**; projects `ToolsVersion="12.0"` legacy format,
  `MinimumVisualStudioVersion 12.0`. **WDK 10.0**
  (`PlatformToolset WindowsKernelModeDriver10.0`,
  `TargetVersion Windows10`) matching VS2022. No exact WDK build
  number is pinned in-repo; `$KMDFVERSION$` (INF:51) is filled by
  the WDK build. ARM64 only (Debug/Release; x64 support was removed
  in `0489701`), `DriverType KMDF`, `DriverTargetPlatform Universal`.
- **Pre-build edits (build lane, not in draft):** set INF
  `DriverVer` (both INFs ship it empty, :7); pick KMDF co-internals
  version via WDK project settings. `Inf2CatUseLocalTime=true`,
  `DriverSign` sha256 digest in both vcxproj — WDK emits
  `tas256X_win.cat` / `AudFilter.cat` from `CatalogFile`.
- **Signing:** no cert in repo; 0 GitHub releases. Test path:
  WDK test-sign + `bcdedit /set testsigning on` on the WoA image
  (or the Renegade signer, per TASWIN). Production path would need
  an EV code-signing cert + attestation/WHQL for Win11 ARM64 —
  out of scope for this community driver; do not ship unsigned
  `.sys` expecting Secure Boot acceptance.
- **WINIMG driver-store injection list (mandatory trio):**
  `tas256X_win.inf`, `tas256X_win.sys` (INF `SourceDisksFiles`
  :17, service binary :45), `tas256X_win.cat` (:6). Optional
  follow-on trio (only with `\SB.AFT1`/AUDD container):
  `AudFilter.inf`, `AudFilter.sys`, `AudFilter.cat`. Injection is
  a DriverStore drop-in; enrollment still needs the INF staged via
  the WINIMG lane's normal pnputil/DISM path at first boot.
- **Order:** apply draft patch onto `f195c26…` tree → set
  `DriverVer` → build Release|ARM64 in VS2022+WDK10 → test-sign →
  inject trio → boot with `extra-taswin.dsl` SPK1 merged. Without
  AFT1, expect always-on-at-D0 amp behavior until AudFilter lands.

## Harness

`scripts/test-tasadapt.py` (stdlib only):

- Mode 1 (live, patched tree present): mono define + callsite,
  IV12-at-site, CsAudio **definitions** (regex, not references),
  `A71-TODO` count, DRAFT header, audit needles.
- Mode 2 (post-cleanup, static): same tokens asserted on patch
  added lines per file, plus the anti-invention invariant
  (exactly 2 removed lines: old IV16 line + old rx-3 callsite).
- Seed: `--seed` flips `IVLENCFG76_12BITS` → `IVLENCFG76_16BITS`
  in the target copy (patched Device.c in mode 1, patch added
  lines in mode 2) → IV check fails → exit 1
  (`logs/phase-tasadapt-seed.log`). Default mode self-checks the
  same detector in memory. An external flip of IV width inside
  `tmp/phase-tasadapt/patched/` also FAILs mode 1 directly.
- Logs: `logs/phase-tasadapt-{clone,audit,audit2,dt,dt2,linux,csaudio,csaudio2,csaudio3,gpio,ppc3,buildspec,counts,patchgen,patchapply,harness,seed,harness-postcleanup}.log`
  (harness lines recorded at lane end).

## Residuals / risks

- Draft is **NOT BUILD-VERIFIED**: compile issues possible
  (e.g. `min()` macro availability, `tas256x_load_config` re-entry
  from callback context/APC level, WDK version drift on
  `ExCreateCallback` usage). First WDK build is the real test.
- MONO_LEFT vs MONO_RIGHT, IV slot bytes (VSNS6/ISNS4), IV-sense
  consumption by Q6 side, and 24/16@48 kHz format are all
  on-device/Q6AFE unknowns — wrong choice = silent or wrong-channel
  audio, not enumeration failure.
- PPC3 miatoll values at full volume risk over/under-drive on A71
  hardware until stock calibration (`Speaker_cal.acdb`) is applied.
- CsAudio origin residuals: missing `arg` NULL guard, unlocked
  `set_power_state` paths (see (a)). AudFilter itself only notifies
  Start/Stop from an IOCTL-sniff + queue stop/resume; whether the
  Q6 miniport stack on A71 ever triggers it is unproven — AFT1/AUDD
  container decision still open (TASWIN follow-on).
- IRQ polarity (Level/ActiveLow in DSL) is an ACPI-side assumption;
  driver code is polarity-agnostic (takes descriptor as translated).

## Evidence index

- Clones/commits: `logs/phase-tasadapt-clone.log`
  (tas256X_win@f195c267f47cefc3c554bc14de00ee6f35b3f064,
  tas2557_win@13ce3044512837cded656c3b67a15d1b34ec63bb).
- Inventory/INF/sites: `logs/phase-tasadapt-audit.log`,
  `audit2.log`; GPIO-zero + _CRS: `gpio.log`.
- CsAudio drop + origin + stereo commit:
  `csaudio.log`, `csaudio2.log`, `csaudio3.log`.
- PPC3 inventory: `ppc3.log`, `counts.log` (31 value defines).
- DT/platform facts: `dt.log`, `dt2.log`, `linux.log`
  (overlay r07:4614-4624; mainline sm7150-samsung-a71.dts:1981-2009;
  tas2562.c slot handling).
- Build spec sources: `buildspec.log` (sln 17.9.34622.214,
  WDK 10.0 toolset, CatalogFile/DriverVer lines).
- Patch generation + apply rc0: `patchgen.log`, `patchapply.log`.
- Harness: `harness.log` (mode 1 live), `seed.log` (must FAIL),
  `harness-postcleanup.log` (mode 2, after scratch deletion).
