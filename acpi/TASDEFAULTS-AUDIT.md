# TAS256x register defaults with PPC3 gated off — TASDEFAULTS

Lane TASDEFAULTS (host-only static, no WDK build claimed, no device
ops). Scratch `tmp/phase-tasdefaults/` only, deleted at lane end
(post-cleanup harness static mode covers reruns). Deliverables:
`patches/tas256x-defaults-fix.patch` (NEGATIVE, comment-only,
stacked pristine `woa-miatoll/tas256X_win@f195c26` → draft → mono →
ppc3 → defaults, all rc0), `scripts/test-tasdefaults.py`, this
audit, `logs/phase-tasdefaults-*.log`.

**Verdict: gate-off is sufficient for a first-boot audio test; no
defaults patch needed. The amp is NOT left muted/silent by the
PPC3 gate: unmute (`OPERATIONALMODE10_ACTIVE`) runs outside the
gated path at every D0 entry, amp level `0x20` is still written,
and the only gated playback write is DVC volume — which falls
back to the chip reset coefficient (~unity per mainline
`reg_defaults`), i.e. ~50 dB hotter than the gated miatoll
write. Test at LOW OS volume. Patch is NEGATIVE comment-only.**

Line numbers below: Windows driver patched tree draft+mono+ppc3
(the defaults patch adds a comment-only block at Device.c:28,
shifting later lines +16; no code lines change).

## 1. Post-gate device-start sequence (single TAS2562, A71)

Entry: `OnD0Entry` (Device.c:1092) → `tas256x_load_config`
(:874-914), also CsAudio reload (:1196). Writes that still
execute, in order (write-site → register/value, source quoted):

| # | Site | Register / value (quoted source) |
|---|---|---|
| 0 | `OnD0Entry:1092` `result = tas256x_load_config(pDevice);` | entry (called every D0 / CsAudio reload) |
| 1 | `:883` → `tas256x_software_reset:531` `"tas256x_reg_write(SpbContext, TAS256X_SOFTWARERESET, TAS256X_SOFTWARERESET_SOFTWARERESET_RESET)"` | SW_RESET (0,0,0x01) = 0x1, +20 ms (`:533`) |
| 2 | `:887` → `tas256x_iv_slot_config:306-307` `"TAS256X_TDMCONFIGURATIONREG5, 0xff, 0x46"` / `"REG6, 0xff, 0x44"` | TDM REG5 (0,0,0x0B)=0x46, REG6 (0,0,0x0C)=0x44 (VSNS6/ISNS4, unchanged — §4) |
| 3a | `:888→863,621` `tas256x_set_misc_config` `"TAS256X_MISCCONFIGURATIONREG0, 0xcf"` | MISC_CFG0 (0,0,0x04)=0xcf (OTE/OCE retry bits = DONOTRETRY, tas256x.h:53-58) |
| 3b | `:864→759` `tas256x_set_tx_config` `"&pDevice->SpbContextA, TAS256X_TDMConfigurationReg4, 0x11"` | TDM REG4 (0,0,0x0A)=0x11 (A only) |
| 3c | `:865→628,630` `tas256x_set_clock_config` `"TAS256X_CLOCKCONFIGURATION, 0x0c"` + `TAS256X_CLOCK_HALT_838MS` | CLOCK_CFG=0x0c (0,0,0x38); INT_CFG (0,0,0x30) halt timer |
| 3d | `:866→769-771` `tas256x_icn_config` `#if TAS256X_A71_DISABLE_PPC3 return STATUS_SUCCESS;` | **GATED OFF** — would write page253 reg13=0x0d, reg25=0x80 (`:772-773`) |
| 3e | `:867→833` `tas256x_HPF_FF_Bypass` `TAS256X_PLAYBACKCONFIGURATIONREG0_DCBLOCKER_DISABLED` | PB_CFG0 bit6 update (later overwritten by #5 full-byte write, net = 0x20 state; equals mainline PB_CFG1 default anyway) |
| 3f | `:868→838` `tas256x_HPF_FB_Bypass` bulk `HPF_reverse_path[12]` | TAS256X_HPF (0,2,0x70) 12 B |
| 4 | `:894` `tas256x_update_rx_cfg(..., TAS256X_A71_SINGLE_RX_CFG)` → `:511,524` `RXSCFG54_MONO_LEFT` | TDM REG2 (0,0,0x08) rx-cfg = MONO_LEFT (draft/mono-fix) |
| 5 | `:897→751-753,611` `tas2562_specific` → `"tas256x_reg_write(SpbContext, TAS256X_PLAYBACKCONFIGURATIONREG0, 0x20)"` | **PB_CFG0/1 (0,0,0x03) = 0x20** amp level (field 16); exact mainline default (§2) |
| 6 | `:901→794-796` `tas256x_load_ctrl_values` gate `#if TAS256X_A71_DISABLE_PPC3 return STATUS_SUCCESS;` | **GATED OFF** — skipped writes (`:797-826`): DVC_PCM (0,2,0x0C) bulk `dvc_pcm[30]={0x00,0x33,0xCF,0x8E}` (`:680`,=-50.0 dB, §3); BOP_TH (0,2,0x28) `bop_thd[4]`; BOSD_TH (0,2,0x2C) `bsd_thd[2]`; BOOSTCFG2 (0,0,0x34) `tas2562_bst_vltg=0xA`; BOOSTCFG4 (0,0,0x40) `tas2562_bst_ilm=0x36`; LIMITER_CFG0/1 `tas256x_lim_switch=0`+rates (`:572-597`); BOP_CFG0/1 enable=1/mute=0/bosd=0/attack/hold=6 (`:436-461`) |
| 7 | `:906→377,380` `tas256x_rx_set_fmt(pDevice, FALSE, 1)` `RXEDGE_FALLING` + `rx_start_slot << SHIFT` | TDM REG1 (0,0,0x07): falling edge, rx offset 1 |
| 8a | `:907→413` `tas256x_rx_set_bitwidth(16)` `RXWLEN32_16BITS` | TDM REG2 word len 16 (mono-fix) |
| 8b | `:907→391` `tas256x_rx_set_slot(16)` `RXSLEN10_16BITS` | TDM REG2 slot width 16 |
| 8c | `:907→850,306-307` `tas256x_iv_slot_config` again | REG5=0x46 / REG6=0x44 (repeat of #2) |
| 8d | `:907→320` `tas256x_iv_bitwidth_config` `IVLENCFG76_12BITS` | TDM REG2 IV len 12-bit (draft) |
| 9 | `:908→331-332,359-360` `tas256x_set_samplerate(pDevice, 48000)` | TDM REG0 (0,0,0x06) 48 kHz fields |
| 10a | `:909→694` `set_power_state(POWER_ACTIVE)` → `tas256x_rx_set_fmt(pDevice, FALSE, 1)` | TDM REG1 repeat of #7 |
| 10b | `:695→286` `tas256x_iv_sense_enable_set(pDevice, TRUE)` `ISNSPOWER_ACTIVE \| VSNSPOWER_ACTIVE` (both `(0x0 << n)`) | POWER_CTRL (0,0,0x02) bits 3,2 cleared = IV sense powered |
| 10c | `:696→640` `tas256x_interrupt_clear` `LTCHINTCLEAR` | INT_CFG (0,0,0x30) latch clear |
| 10d | `:697→648-649` `tas256x_interrupt_enable(pDevice, TRUE)` `0xf8` / `0xb1` | INTMASK0 (0,0,0x1A)=0xf8, INTMASK1 (0,0,0x1B)=0xb1 |
| 10e | **`:698→226` `tas256x_set_power_up` `"TAS256X_POWERCONTROL_OPERATIONALMODE10_MASK, TAS256X_POWERCONTROL_OPERATIONALMODE10_ACTIVE"`** + `:232` `CMP_HYST` enable | **POWER_CTRL (0,0,0x02) mode bits1:0 = 0x0 ACTIVE = UNMUTE/power-up, outside PPC3 gate**; MISC_CLASSD (0,1,0x21) comparator hysteresis |
| 10f | `:699→662-664` `tas256x_icn_data` gate `#if TAS256X_A71_DISABLE_PPC3 return STATUS_SUCCESS;` | **GATED OFF** — would bulk-write ICN_THRESHOLD (0,2,0x64) / ICN_HYSTERESIS (0,2,0x6C) (`:665-666`) |

CsAudio path (only if AudFilter/AFT1 ever fires; without it the
amp is always-on at D0 per #10e): Stop → `POWER_MUTE` (:1176),
Start+muted → `POWER_ACTIVE` (:1201, same `set_power_up` write),
Start+shutdown → `tas256x_load_config` reload (:1196).

### Plays or stays silent? — plays (loud-caution)

- **Not muted:** operational-mode ACTIVE is written at #10e on
  every `load_config`, unconditionally, outside all three PPC3
  gates. `POWER_MUTE`/`SHUTDOWN` writes exist only on the
  CsAudio-Stop / D0Exit paths.
- **Amp level live:** PB_CFG `0x20` written at #5 (not gated).
- **Volume:** the *only* DVC/playback-volume write in the tree
  is `tas256x_update_playback_volume:680` (`TAS256X_DVC_PCM`),
  called solely from gated `load_ctrl_values` (:797) —
  0 other callers (`logs/phase-tasdefaults-volume.log`). There
  is no unmute/volume write outside the PPC3 path *for DVC*.
  But after software reset (#1) DVC sits at its reset
  coefficient: mainline `reg_defaults` (§2) =
  `{0x40,0x40,0x00,0x00}` = `0x40400000`; per mainline's own
  formula `"round(10^(volume in dB/20)*2^30)"` (tas2562.c:28-29)
  that is 1.0039 ≈ **+0.03 dB (unity)**. The gated miatoll
  write `dvc_pcm[tas256x_dvc_pcm]`, `tas256x_dvc_pcm 30`
  (tas256x.h) = `0x0033CF8E` = 0.00316 = **-50.0 dB**. So
  gate-off plays ~50 dB hotter in DVC than miatoll-default —
  first-boot test at low OS volume (Q6AFE endpoint volume is
  the attenuator; this driver has no volume IOCTL).
- Boost/limiter/BOP/ICN stay at reset defaults under gate-off;
  mainline likewise writes none of them (§2), so reset-state
  operation is the proven mainline baseline. PPC3-AUDIT
  low-volume caution still applies (reset boost/limiter state
  not documented in-tree).

## 2. Mainline tas2562 defaults (REAL path found)

Bounded find (`find /home/signalss/a71-mainline -maxdepth 6 -name
'tas2562*'`, `logs/phase-tasdefaults-mainline-find.log`):

```
/home/signalss/a71-mainline/linux-mainline/sound/soc/codecs/tas2562.c   <- REAL mainline driver
/home/signalss/a71-mainline/linux-mainline/sound/soc/codecs/tas2562.h
/home/signalss/a71-mainline/linux-android/techpack/audio/asoc/codecs/tas2562/  (stock downstream dir, NOT mainline)
```

The PPC3 lane's specified path `linux-android/sound/soc/codecs/tas2562*`
is absent (as it recorded); the real mainline file is
`linux-mainline/sound/soc/codecs/tas2562.c`. Its regcache default
table (`:649-660`, **10 entries**, wired `.reg_defaults` +
`REGCACHE_RBTREE` `:662-669`, **0 `regmap_sync` in file** —
defaults seed the cache/reset state, not a probe write sequence;
`regcache_sync` only in resume `:418`):

```c
static const struct reg_default tas2562_reg_defaults[] = {
	{ TAS2562_PAGE_CTRL, 0x00 }, { TAS2562_SW_RESET, 0x00 },
	{ TAS2562_PWR_CTRL, 0x0e }, { TAS2562_PB_CFG1, 0x20 },
	{ TAS2562_TDM_CFG0, 0x09 }, { TAS2562_TDM_CFG1, 0x02 },
	{ TAS2562_DVC_CFG1, 0x40 }, { TAS2562_DVC_CFG2, 0x40 },
	{ TAS2562_DVC_CFG3, 0x00 }, { TAS2562_DVC_CFG4, 0x00 },
};
```

Relevant entries decoded: `PWR_CTRL 0x0e` = mode bits1:0=2
SHUTDOWN + sense bits3:2=1 powered-down (post-reset idle);
`PB_CFG1 0x20` = amp-level field 16 (`SOC_SINGLE_TLV("Amp Gain
Volume", TAS2562_PB_CFG1, 1, 0x1c, 0, ...)` :527);
`TDM_CFG0 0x09` = 44.1/48 kHz rate field; `TDM_CFG1 0x02` = rx
offset 1; `DVC_CFG1-4` (book0/page2 regs 0x0C-0x0F, tas2562.h:42-45)
= `0x40400000` ≈ unity (§1). Runtime writes in mainline: mode
via `tas2562_update_pwr_ctrl` ACTIVE/MUTE/SHUTDOWN (`:361-368`),
DVC **only** via ALSA control put MSB-first, CFG4 last
(`:491-504`), bitwidth/rate/fmt in hw_params/set_fmt, IV-sense
enable via DAPM switches (`:572-573`). **No boost, limiter, BOP,
BOSD, overtemp or ICN register is defined or written anywhere**
(header is 90 lines, 0 hits for BOOST/BOP/LIMITER/VBAT/OTE/BOSD
in tas2562.c — `logs/phase-tasdefaults-mainline-detail.log`).

### Compare vs Windows post-gate writes

| Item | Overlap / missing |
|---|---|
| PB_CFG amp level | **Exact overlap:** Windows #5 writes `0x20`; mainline default `0x20`. |
| PWR_CTRL mode | Same semantics: mainline runtime ACTIVE/MUTE/SHUTDOWN (`tas2562.h:50-52` = 0/1/2) = Windows `OPERATIONALMODE10_*` (tas256x.h:35-37). Windows writes ACTIVE at D0 (#10e); mainline at DAPM PMU. |
| DVC volume | Windows gated write (-50 dB) has **no counterpart write** in either post-gate Windows or mainline stream-start; both rely on reset `0x40400000` (~unity). Mainline writes DVC only on mixer-control put — Windows has no such path at all (pre-existing, not a gate regression). |
| TDM fmt/rate/offset | Windows writes explicitly (#7-#9); mainline defaults (`0x09`/`0x02`) already encode the same 48 kHz/offset-1 state and hw_params rewrites rate/width. Overlap, no conflict. |
| Boost/limiter/BOP/BOSD/ICN/overtemp thresholds | **Missing in both** post-gate Windows and mainline — reset defaults rule. Windows additionally still writes MISC_CFG0 `0xcf` (#3a, retry-disable bits). |

No mainline default lacks a Windows post-gate equivalent where
it matters for playback, and Windows writes a superset
(misc/clock/HPF/TX/IV) that mainline leaves at reset.

## 3. Verdict + patch disposition

**`patches/tas256x-defaults-fix.patch` is NEGATIVE (comment-only,
zero code change).** Gate-off is sufficient for a first-boot
audio test: the specific-missing-write test fails — unmute
exists outside PPC3 (#10e quoted), amp level exists (#5), and
DVC reset coefficient is non-zero/unity (§2 quoted), so no
critical write is missing. Inventing a DVC write (e.g. forcing
mainline's unity bytes) would add loudness risk, not safety;
forcing miatoll's -50 dB would re-import wrong-device PPC3
values the PPC3 lane rejected. Apply-tested rc0:
pristine → draft → mono → ppc3 → defaults, result identical to
hand-edited tree (`logs/phase-tasdefaults-applytest.log`).

First-boot conditions (unchanged from PPC3-AUDIT): low OS
volume first (reset DVC ~0 dB vs gated -50 dB), listen for
loudness/heat/clipping, do not judge at full volume until A71
stock calibration (PPC3 Option C) exists.

## 4. IV slots disposition

IV slots VSNS6/ISNS4 unchanged (REG5 0x46 / REG6 0x44 written at #2/#8c); confirm vs Q6AFE TX 0x1003 at runtime-cal time.
Needs PPC3/runtime calibration lane; no patch here, TASADAPT TODO stands.

## 5. Harness

`scripts/test-tasdefaults.py` (stdlib only):

- Clone mode (scratch `patched/` tree present): gate define
  `TAS256X_A71_DISABLE_PPC3 1`, post-gate write tokens
  (`OPERATIONALMODE10_ACTIVE` in `tas256x_set_power_up`,
  `POWER_ACTIVE` call in `load_config`, `0x20` in
  `tas256x_boost_volt_update`, `dvc_pcm[tas256x_dvc_pcm]` still
  present but gated), NEGATIVE comment present, no register
  write in defaults-patch added lines; replays apply stack rc0.
- Static mode (post-cleanup): same gate/write tokens asserted
  on the stacked patch headers (ppc3-fix + defaults-fix added
  lines) + audit verdict tokens.
- Seed (neg verdict → gate token): `--seed` flips
  `TAS256X_A71_DISABLE_PPC3 1` → `0` in a tmp copy of patched
  Device.c (clone mode) else patch text → gate check must FAIL
  → exit 1 (`logs/phase-tasdefaults-seed.log`).

## Evidence index

- Clone/apply: `logs/phase-tasdefaults-{clone,apply,applytest}.log`
  (f195c26…, draft/mono/ppc3 rc0 each, defaults rc0 stacked).
- Trace: `logs/phase-tasdefaults-{trace,detail,helpers,d0}.log`
  (load_config chain, helpers, OnD0Entry).
- Volume/mute: `logs/phase-tasdefaults-volume.log` (sole DVC
  write at :680, sole caller gated :797; unmute :226).
- DVC math: `logs/phase-tasdefaults-dvc.log` (index30 -50 dB
  vs mainline-layout unity; row55 = 0x40000000 exists unused).
- Mainline: `logs/phase-tasdefaults-{mainline-find,mainline,mainline-detail,resetdvc}.log`
  (real path, 10-entry table :649-660, 0 regmap_sync, 0
  boost/BOP/limiter hits, DVC only via control put).
- Patch: `logs/phase-tasdefaults-patchgen.log`.
- Harness/cleanup: `logs/phase-tasdefaults-{harness,seed,seed-static,harness-postcleanup,cleanup}.log`
  (post-cleanup static PASS rc0; seed rc1 expected; scratch deleted, verified absent).
- Prior lanes: `acpi/PPC3-AUDIT.md` (gate), `acpi/TASADAPT-AUDIT.md`
  (draft, IV TODO), `acpi/Q6AFE-AUDIT.md` (mono/format fix).
