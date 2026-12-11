# TAS256X PPC3 calibration disposition for A71 — PPC3

Lane PPC3 (host-only static, no WDK build claimed, no device ops).
Scratch `tmp/phase-ppc3/` only, deleted at lane end (post-cleanup
harness static mode covers reruns). Deliverables:
`patches/tas256x-ppc3-fix.patch` (POSITIVE, gate-off only, stacked
draft → mono-fix → ppc3-fix), `scripts/test-ppc3.py`, this audit,
`logs/phase-ppc3-*.log`.

**Verdict: Option A. `TAS256X_A71_DISABLE_PPC3 1` gates the miatoll
PPC3 path off for A71 (early return in `tas256x_load_ctrl_values`,
`tas256x_icn_data`, `tas256x_icn_config`). No Linux reg-default table
inserted, no invented values. Stacking order: pristine
`woa-miatoll/tas256X_win@f195c26` → `tas256x-adapt-draft.patch` →
`tas256x-mono-fix.patch` (S16 fixed, slot LEFT) → `tas256x-ppc3-fix.patch`.**

## 1. PPC3 code inventory (patched tree: draft+mono applied)

Source: shallow clone `https://github.com/woa-miatoll/tas256X_win.git`
@ `f195c267f47cefc3c554bc14de00ee6f35b3f064`, adapt-draft rc0,
mono-fix rc0 (`logs/phase-ppc3-apply.log`). Line numbers below are
draft+mono tree unless marked ppc3-patched.

### Files / functions

| Site | Role |
|---|---|
| `tas256X_win/tas256x.h:425-458` | 31 PPC3 value defines (see below) |
| `tas256X_win/Device.c:13-61` | cookbook tables (embedded constants, see below) |
| `tas256x_load_ctrl_values` Device.c:768 (ppc3:791) | PPC3 register-default/programming path: ~20 subcalls (17 on single-speaker A71, B-calls skipped) |
| `tas256x_update_playback_volume` :653 | bulk-writes `dvc_pcm[tas256x_dvc_pcm]` (index 30) to `TAS256X_DVC_PCM` |
| `tas256x_update_bop_thr` :410 / `tas256x_update_bosd_thr` :755 | bulk-writes `bop_thd[4]` / `bsd_thd[2]` thresholds |
| `tas256x_update_boost_voltage` :519 / `tas256x_update_current_limit` :535 | `tas2562_bst_vltg=0xA`, `tas2562_bst_ilm=0x36` (2564 variants unused on A71) |
| limiter helpers :551-579 | attack/release rate+step, `vbat_lpf` (note `tas256x_lim_switch=0`: limiter enable written 0, rate/threshold registers still written) |
| BOP helpers :415-443 | enable=1, mute=0, bosd_enable=0, attack rate/step, hold=6 |
| `tas256x_icn_data` :640 / `tas256x_icn_config` :746 | ICN threshold/hysteresis bulk writes; book0/page253 reg13=0x0d, reg25=0x80 |
| `tas256x_HPF_FB_Bypass` :811 | bulk-writes `HPF_reverse_path[12]` (via `load_init`, NOT gated — see §4 residuals) |

### Defines + tables (counts)

- **31 defines** `tas256x.h:425-458`: `tas256x_*` ×14
  (`dvc_pcm 30, lim_max_attn 7, lim_thr_max 13, lim_thr_min 3,
  lim_infl_pt 13, lim_trk_slp 0, bop_thd 4, bosd_thd 2, lim_switch 0,
  lim_att_rate 1, lim_att_stp_size 1, lim_rel_rate 6,
  lim_rel_stp_size 1, vbat_lpf 2`), `tas2562_*` ×8 (`bst_vltg 0xA,
  bst_ilm 0x36, bop_enable 1, bop_mute 0, bosd_enable 0,
  bop_att_rate 1, bop_att_stp_size 1, bop_hld_time 6`), `tas2564_*` ×9
  (dead on A71 single-TAS2562). Several `tas256x_lim_*` defines
  (max_attn/thr/infl/trk_slp) have no helper callsite — defined but
  unwritten (`logs/phase-ppc3-helpers.log`).
- **Tables** (Device.c top, all `UINT8` embedded constants):
  `dvc_pcm[57][4]` = 228 B (:32), `bsd_thd[16][4]` = 64 B (:23),
  `bop_thd[16][4]` = 64 B (:54, byte-identical to `bsd_thd`),
  `HPF_reverse_path` = 12 B (:18), `p_icn_threshold` = 4 B (:13),
  `p_icn_hysteresis` = 4 B (:14), `p_2562_dvc`/`p_2564_dvc` = 4 B each
  (:15-16, defined only — no caller; value equals `dvc_pcm[56]`).

### ROM mode vs PPC3 mode selection

**No selection exists in tree.** 0 hits for `PPC3`/`cookbook` in
pristine tree (only draft TODO comments), 0 hits for a ROM-mode
register/branch (`logs/phase-ppc3-mode.log`). The driver always
programs registers directly over SPB/I2C: software reset → init →
rx/format → `tas256x_load_ctrl_values` → power-active. PPC3 here =
TI PPC3-generated register values baked in as defines/tables, not a
runtime mode switch and not a firmware download.

### Speaker_calibration data source

**Embedded constants only.** 0 `.bin` files in tree, 0 file-IO calls
(`ZwCreateFile` etc. — only `WdfWaitLock*` false hits), no
device-properties read, no ACDB parse. `Speaker_cal` /
`tas25xx-calib` appear only in draft+mono TODO comments
(Device.c:765, tas256x.h:423). A71 stock calibration
(`Speaker_cal.acdb`, TASWIN item 5) is never read by this fork.

### Call-site reachability at device start

`OnD0Entry` (Device.c:1057 draft+mono) → `tas256x_load_config`
(:849) unconditionally calls `tas256x_load_ctrl_values` (:876) on
every D0 entry and every CsAudio reload (:1171). `tas2562_specific`
(:872) → `tas256x_boost_volt_update` (PLAYBACKCFG 0x20) also runs
before it. `tas256x_set_power_state(POWER_ACTIVE)` (:884, inside
load_config) runs `tas256x_icn_data`. So pre-patch, miatoll PPC3
values are live at every start; there is no A71 opt-out.

## 2. Provenance + wrong-calibration risk

Repo `Readme.md` (pristine, quoted verbatim):

> "This driver is mainly applicable to Xiaomi devices that use
> TAS2562 or TAS2564, specifically Redmi Note 9 Series and POCO X3 series"
> "Since all settings are hardcoded inside driver, **make sure you
> changed them according to your device settings**"
> Credits: "Xiaomi for their downstream tas256x-codec driver"

Commit messages are generic (`Update` ×many); the only tuning note
in history is `9455b31` "…Lower volume a bit / Try to make both
amplifiers to be of the same loudness" (`logs/phase-ppc3-provenance.log`).
Device.c comments repeatedly say "we're deviating from downstream
driver here" (:246,:651,:698,:817,:832) — values are fork-edited,
not stock-miatoll-verbatim, but still tuned for miatoll-class Xiaomi
hardware (Redmi Note 9 / POCO X3 speakers), not the Samsung A71 unit.

**Risk assessment (wrong unit):** boost voltage/current-limit,
limiter thresholds, BOP/BOSD trip points and DVC curve are
speaker-specific (impedance, excursion, thermal). On a different
Samsung speaker the miatoll set can over-drive (over-excursion,
clipping, heat, eventual voice-coil damage at sustained full
volume) if the A71 unit is weaker/softer, or sound flat/limp if
miatoll values are conservative for it. Magnitude is **unquantifiable
from tree evidence** — no A71 speaker power/impedance params in
tree. Direction of risk is asymmetric: over-excursion damages
hardware, flat audio merely disappoints. That asymmetry decides §3.

## 3. Options ranked

| # | Option | Verdict |
|---|---|---|
| A | **Disable PPC3 for A71** (gate-off, chip reset defaults; flat Linux-like init) | **CHOSEN.** Removes known-wrong-device boost/limiter/BOP/DVC writes. Cost: reset-default boost/limiter state is undocumented in tree — first on-device test must use low OS volume and check loudness/heat. No invented values needed. |
| B | Keep miatoll PPC3 as-is | **REJECTED.** Proven wrong-device tuning (Readme above). Full-volume over-excursion risk on A71 hardware (§2). `lim_switch=0` does not save it: boost voltage/current and BOP paths still written. |
| C | Runtime calibration file later (loader + A71 `Speaker_cal` extraction) | **DEFERRED, correct end-state.** Requires new file-loader code (none in tree) + translating stock `tas25xx-calib`/`Speaker_cal.acdb` (binary, unparsed in prior lanes). Out of static scope; gate define is the hook (`=0` re-enables path once A71 values exist). |

Typical WoA amp practice in-tree: the fork itself lowered volume
rather than disabling protection (`9455b31` above) — but that was
same-device tuning. No in-tree issue/comment endorses cross-device
PPC3 reuse; Readme explicitly warns against it ("changed them
according to your device settings").

### Linux-derived table decision (Option A sub-question)

**Not inserted — gate-off only.** Evidence:

- Task-specified source path absent:
  `/home/signalss/a71-mainline/linux-android/sound/soc/codecs/tas2562*`
  → glob `[]` (`ls: No such file or directory`,
  `logs/phase-ppc3-kernel.log`).
- The file that does exist,
  `/home/signalss/a71-mainline/linux-mainline/sound/soc/codecs/tas2562.c:649-660`,
  is a **regcache default table**, not a hardware init sequence:
  ```c
  static const struct reg_default tas2562_reg_defaults[] = {
      { TAS2562_PAGE_CTRL, 0x00 }, { TAS2562_SW_RESET, 0x00 },
      { TAS2562_PWR_CTRL, 0x0e }, { TAS2562_PB_CFG1, 0x20 },
      { TAS2562_TDM_CFG0, 0x09 }, { TAS2562_TDM_CFG1, 0x02 },
      { TAS2562_DVC_CFG1, 0x40 }, { TAS2562_DVC_CFG2, 0x40 },
      { TAS2562_DVC_CFG3, 0x00 }, { TAS2562_DVC_CFG4, 0x00 },
  };
  ```
  wired via `.reg_defaults`/`REGCACHE_RBTREE` (:662-672) with
  **0 `regmap_sync` calls** in the file — defaults seed the cache,
  they are not written at probe. Transcribing them as fork hardware
  writes (e.g. `PWR_CTRL 0x0e` before clock/format config) would
  invent a sequence the source never executes. Mainline also writes
  no limiter/boost/BOP/ICN registers at all (`logs/phase-ppc3-mode.log`),
  consistent with gate-off = mainline-like flat behaviour.
- Inserting values anyway would also collide with fork paths that
  stay live (rx/format/power sequencing from mono-fix).

## 4. Patch: `patches/tas256x-ppc3-fix.patch` (POSITIVE, gate-off)

Stacked after draft+mono. One file, `tas256X_win/Device.c`, 4 hunks:

1. `#define TAS256X_A71_DISABLE_PPC3 1` at top (after includes,
   ppc3:26) with disposition comment quoting Readme provenance.
2. `tas256x_load_ctrl_values` (ppc3:791): early
   `return STATUS_SUCCESS` under `#if TAS256X_A71_DISABLE_PPC3`.
3. `tas256x_icn_data` (ppc3:659): same early return.
4. `tas256x_icn_config` (ppc3:767): same early return.

Values/tables/defines are **not deleted** — gated, re-enableable by
flipping the one define when A71 calibration exists (Option C hook).

**Residuals deliberately not gated** (documented, not PPC3-ctrl):

- `tas2562_specific` → `tas256x_boost_volt_update`: PLAYBACKCFG
  amp-level `0x20` for TAS2562 (:592). Hardcoded, no define/table;
  equals mainline `PB_CFG1` default `0x20` (above). Basic amp level,
  not speaker calibration.
- `tas256x_load_init`: misc `0xcf`, clock, `HPF_FF_Bypass`,
  `HPF_FB_Bypass` (`HPF_reverse_path` 12 B zero-coefficients).
  Generic bypass/init, kept. If on-device A71 HPF behaviour is
  wrong, gate `HPF_FB_Bypass` in its own lane — not PPC3 ctrl.
- Reset / rx mono-left / format 16/16 @48 kHz (mono-fix) /
  sample-rate / power-active sequencing: unchanged.

Apply-tested: pristine `f195c26` → draft rc0 → mono-fix rc0 →
ppc3-fix rc0, no fuzz, result tree-identical to hand-edited tree
(`logs/phase-ppc3-applytest.log`).

**On-device caution (plain):** with PPC3 gated off the amp runs on
chip reset defaults whose exact boost/limiter state is not in this
tree. Test at low volume first; do not judge loudness at full
volume until A71 stock calibration (Option C) is translated.
Wrong in the other direction (miatoll values on) risks speaker
damage at sustained volume — that is why gate-off wins statically.

## 5. Harness

`scripts/test-ppc3.py` (stdlib only):

- Clone mode (scratch clone present): gate define `=1`, gate-before-
  first-write in all three functions, tables/defines still present
  (gated not deleted, ≥31 defines), mono-fix `16,16` + `MONO_LEFT`
  retained; replays pristine → draft → mono → ppc3 apply rc0.
- Static mode (post-cleanup): same gate tokens asserted on ppc3-fix
  added lines + audit tokens; asserts no invented Linux table
  (`TAS2562_PWR_CTRL, 0x0e` / `reg_defaults[]` absent from added lines).
- Seed: `--seed` flips `TAS256X_A71_DISABLE_PPC3 1` → `0` in a tmp
  copy (patched Device.c, else patch text) → gate check must FAIL
  → exit 1 (`logs/phase-ppc3-seed.log`).

## Evidence index

- Clone + draft/mono apply: `logs/phase-ppc3-clone.log`,
  `logs/phase-ppc3-apply.log` (rc0/rc0, HEAD f195c26…).
- Inventory: `logs/phase-ppc3-inventory.log` (tables, 31 defines),
  `logs/phase-ppc3-detail.log` (load_ctrl/load_config),
  `logs/phase-ppc3-helpers.log` (helper→define map, lim_switch=0).
- Provenance: `logs/phase-ppc3-provenance.log` (Readme quotes, git log).
- Mode/source: `logs/phase-ppc3-mode.log` (0 ROM/PPC3/.bin/file-IO;
  mainline writes no limiter/boost/BOP/ICN).
- Kernel: `logs/phase-ppc3-kernel.log`,
  `logs/phase-ppc3-mainline.log` (linux-android glob absent;
  linux-mainline reg_defaults :649-660, regcache, 0 regmap_sync).
- Patch: `logs/phase-ppc3-applytest.log` (draft→mono→ppc3 rc0,
  tree-identical).
- Harness: `logs/phase-ppc3-{harness,seed,harness-postcleanup}.log`.
- Prior lanes: `acpi/TASADAPT-AUDIT.md` (31 defines, TODO-d),
  `acpi/Q6AFE-AUDIT.md` (S16 fix, slot LEFT residuals: PPC3 TODO).
