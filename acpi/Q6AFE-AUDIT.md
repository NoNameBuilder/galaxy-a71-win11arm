# TAS2562 mono slot LEFT/RIGHT adjudication — Q6AFE

Lane Q6AFE (host-only static audit, no device ops, no driver
build). Scratch `tmp/phase-q6afe/` only, cleaned at lane end
(post-cleanup harness static mode covers reruns). Deliverables:
`patches/tas256x-mono-fix.patch` (POSITIVE, format fix only,
stacked after `patches/tas256x-adapt-draft.patch`),
`scripts/test-q6afe.py`, this audit, `logs/phase-q6afe-*.log`.

**Verdicts**

- **Slot: LEFT. Draft `TAS256X_A71_SINGLE_RX_CFG = MONO_LEFT (1)`
  is correct as-is. No flip to MONO_RIGHT.**
- **Format: rate 48 kHz matches, slot width 16 matches, word
  length mismatches. Stock A71 Q6AFE SECONDARY MI2S RX is
  S16_LE @ 48 kHz, 2 channels; the fork hardcodes a 24-bit
  word (`tas256x_set_bitwidth_slotwidth(pDevice, 24, 16)`).
  Fix stacked in `tas256x-mono-fix.patch`: word 24 → 16,
  giving 16/16 @ 48000. Draft disposition: slot keep,
  format fix applied on top.**

## Q1. DT dai-link: CPU dai + codec dai

Stock overlay r07 (`sm7150-sec-a71-eur-overlay-r07.dts`, local
`/home/signalss/a71-mainline/linux-android/.../samsung/`):

```
4614: tas2562@4c {
4615:   #sound-dai-cells = <0x0>;
4616:   compatible = "ti,tas2562";
4617:   reg = <0x4c>;
4618:   ti,left-channel = <0x4c>;
4619:   ti,channels = <0x1>;
4620:   ti,asi-format = <0x0>;
4623:   ti,port_id = <0x1002>;
4624:   ti,iv-width = <0xc>;
```

No `ti,right-channel` anywhere in the node. `sdmmagpie.dtsi`
(local android tree) searched for tas2562/SECONDARY_MI2S/port_id:
0 hits — the tas node and its port id live only in the board
overlay.

Mainline board DTS (`sm7150-samsung-a71.dts`, local
linux-mainline tree) wires the same hardware as ASoC dai-links:

```
1987: tas2562: tas2562@4c {
1988:   compatible = "ti,tas2562";
1989:   reg = <0x4c>;
2007:   #sound-dai-cells = <0>;
2011:   /* SECONDARY MI2S RX/TX (stock AFE ports 0x1002/0x1003) to tas2562:
2013:    * stock r06 fragment@83 rx-lines=<2> tx-lines=<1> */
2017:     reg = <SECONDARY_MI2S_RX>;        (dai@18, q6afedai)
2018:     qcom,sd-lines = <1>;
2291:   /* Speaker: stock ti,port_id <0x1002> is AFE_PORT_ID_SECONDARY_MI2S_RX */
2294: speaker-dai-link {
2295:   link-name = "Speaker Playback";
2297:   sound-dai = <&q6afedai SECONDARY_MI2S_RX>;   (cpu)
2305:   sound-dai = <&tas2562>;                      (codec)
2309: speaker-capture-dai-link {
2310:   link-name = "Secondary MI2S Capture";
2312:   sound-dai = <&q6afedai SECONDARY_MI2S_TX>;   (cpu, 0x1003)
2320:   sound-dai = <&tas2562>;                      (codec)
```

So: CPU dai = Q6AFE `SECONDARY_MI2S_RX` (AFE port `0x1002`,
dai@18), codec dai = `tas2562` (`#sound-dai-cells = <0>`, no
slot argument). The wire stream is stereo (stock `rx-lines=<2>`
bitmask; mainline `qcom,sd-lines = <1>` = SD1 data line carrying
both TDM/I2S slots). Slot/channel selection is codec-side, via
the TAS2562 RX slot config — which is what `MONO_LEFT` picks.

## Q2. Speaker channel: LEFT (slot 0)

Evidence hierarchy, strongest first:

1. **Stock DT slot index.** `ti,left-channel = <0x4c>` present
   (overlay:4618), `ti,channels = <0x1>` (4619), no
   `ti,right-channel`. Stock codec parser
   (`tas2562-regmap.c:898-926`): reads `ti,channels`, reads
   `ti,left-channel` unconditionally, reads `ti,right-channel`
   only `if (p_tas2562->mn_channels != 1)` (:916). A71 parses as
   a single left-channel device by construction.
2. **Stock codec mono path.** Every `mn_channels == 1` branch
   addresses only `channel_left` (enum `tas2562.h:597-600`:
   `channel_left = 0x01`, `channel_right = 0x02`). IV-slot
   config: `:533-580` all `channel_left`. Mute default channel
   `:479-487` falls back to `channel_left`. Bitwidth setup
   `:683-690` programs `RXSCFG54_MONO_LEFT` on the left channel.
3. **Mainline codec.** `tas2562_set_dai_tdm_slot`
   (`tas2562.c:158-163`): `slots == 1` → `tx_mask` must be 1,
   `left_slot = 0`, `right_slot = 0`. Single-slot mono = slot 0
   = left.
4. **Machine driver route.** Stock machine driver is
   `sm6150.c` (`techpack/audio/config/sm7150_a71.conf:24`
   `CONFIG_SND_SOC_SM6150=y`, `:55` `CONFIG_SND_SOC_TAS2562=y`).
   Its tas link (`sm6150.c:8004-8014`): `.name =
   LPASS_BE_SEC_MI2S_RX`, `.cpu_dai_name = "msm-dai-q6-mi2s.1"`,
   `.codec_name = "tas2562.24-004c"`, `.codec_dai_name =
   "tas2562 ASI1"`, afe port `AFE_PORT_ID_SECONDARY_MI2S_RX`
   (:5662-5663). No right-channel routing, no slot swap.
5. **Moorea BSP.** Bounded find in the local Moorea clone
   (`tmp/phase-drivers2/moorea-pristine`): only
   `Drivers/Audio/AudMiniport/AudioResourceConstraints_7150.xml`
   matched; it names `TopologySpeaker` / PinId 1 for
   `AUDD\QCOM142C` and contains 0 `MI2S` tokens (grep over
   `Drivers/Audio` = 0 files). ACDB blobs exist
   (`Extensions/Audio/ACDB/Speaker_cal.acdb`, binary, not
   parsed). No Moorea evidence contradicts LEFT; none needed.

Windows fork cross-check (pristine `woa-miatoll/tas256X_win@
f195c26`, `tas256X_win/Device.c:784` signature
`tas256x_set_bitwidth_slotwidth(pDevice, bitwidth, slotwidth)`,
`:830-834` dual branch calls rx-cfg 1/2, single branch was 3):

- Draft define: `TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT`
  (adapt-draft patch line 61), callsite line 86.
- MONO_LEFT (1) = take left (slot 0) of the stereo SECONDARY
  MI2S RX stream. Matches all five evidence rows above.

**Verdict token: `MONO_LEFT`. Draft correct as-is; the
TODO-confirm in `acpi/TASADAPT-AUDIT.md` item (b) is resolved
in favour of the draft value.**

## Q3. Format: 48 kHz ✓, slot 16 ✓, word 16 not 24 ✗

Stock A71 machine defaults (`sm6150.c:449-450`):

```
449: [PRIM_MI2S] = {SAMPLING_RATE_48KHZ, SNDRV_PCM_FORMAT_S16_LE, 2},
450: [SEC_MI2S]  = {SAMPLING_RATE_48KHZ, SNDRV_PCM_FORMAT_S16_LE, 2},
```

BE fixup pins the negotiated params to that table
(`sm6150.c:4649-4655`): format, rate min=max, channels min=max
from `mi2s_rx_cfg[SEC_MI2S]`. (Mixer enums `SEC_MI2S_RX
Format/Channels` exist at :3848/:3868, but the shipped default
exercised configuration is S16 @ 48 kHz stereo.)

Stock codec mapping (`tas2562-codec.c:652-666`): `S16_LE` →
16-bit word, slot width 16; `S24_LE` → 24-bit word, slot width
**32**. The fork's `(24, 16)` pairing matches neither stock
pairing; its word length is the proven mismatch.

| Field | Fork hardcode (Device.c:842-844) | A71 stock Q6AFE | Match |
|---|---|---|---|
| Word length | 24 bit | S16_LE (16 bit) | **no** |
| Slot width | 16 bit | 16 bit (S16 pair) | yes |
| Sample rate | 48000 | 48 kHz | yes |
| Channels on wire | (rx-cfg mono) | 2 (stereo, amp takes left) | n/a |

`ti,asi-format = <0x0>` (overlay:4620) is not read by the stock
regmap parser (0 hits for `asi-format` in `tas2562-regmap.c`);
dai fmt comes from the machine link, which sets no `.dai_fmt`
for the tas BE link — edge/offset registers keep driver
defaults. The fork's `tas256x_rx_set_fmt(pDevice, FALSE, 1)`
(falling edge, rx offset 1) is therefore **not** adjudicated
here; unchanged.

## Q4. Patch disposition

`patches/tas256x-mono-fix.patch` (POSITIVE, format only),
stacked after `tas256x-adapt-draft.patch`. One hunk in
`tas256X_win/Device.c` (`tas256x_load_config`):

```diff
-    result |= tas256x_set_bitwidth_slotwidth(pDevice, 24, 16);
+    result |= tas256x_set_bitwidth_slotwidth(pDevice, 16, 16); // A71 Q6AFE: stock sm6150 SEC_MI2S_RX S16_LE @48kHz (see mono-fix header)
```

No slot change: `TAS256X_A71_SINGLE_RX_CFG` stays `MONO_LEFT`.
Apply-tested on a pristine `f195c26` copy in scratch:
draft rc0, then mono-fix rc0, no fuzz
(`logs/phase-q6afe-applytest.log`); resulting tree contains
`MONO_LEFT` define + `16, 16` call + draft `IVLENCFG76_12BITS`,
and zero `(24, 16)` calls.

Residuals carried over (not patched, out of lane scope):
PPC3 miatoll tables and IV slot bytes remain TASADAPT TODOs.
Static evidence now on record for the IV follow-on: stock
codec for `channels==1, slot_width==16, iv_width==12,
vbat_mon==1` (all true on A71) writes IVLEN 12BITS, REG5
`0x41`, REG6 `0x40`, REG7 `0x43`
(`tas2562-codec.c:571-577`), vs fork REG5 `0x46` / REG6 `0x44`.
Confirm against WoA Q6AFE TX (port 0x1003) consumption before
applying; do not fold into this patch blind.

## Harness

`scripts/test-q6afe.py` (stdlib only):

- Live mode (A71 DT sources + clone present): asserts stock
  overlay tokens (`ti,port_id = <0x1002>`, `ti,left-channel`,
  `ti,channels = <0x1>`, no `ti,right-channel` in tas node),
  mainline dai-link tokens (`SECONDARY_MI2S_RX`, `Speaker
  Playback`, `&tas2562`), verdict token `MONO_LEFT` in audit +
  draft patch, format tokens (sm6150 `SEC_MI2S` S16_LE 48KHZ)
  and mono-fix added line `(16, 16)`. If the scratch clone
  exists, also replays the stacked apply (pristine → draft →
  mono-fix) in a scratch copy and asserts rc0 + tokens.
- Static mode (post-cleanup): same token asserts on the
  deliverable files only (audit, both patches) plus embedded
  fallback constants stated in output.
- Seed: `--seed` flips `ti,left-channel` → `ti,right-channel`
  in a tmp DT copy and re-runs the checker; the slot check
  must fail → exit 1 (`logs/phase-q6afe-seed.log`).

## Evidence index

- Stock DT: `logs/phase-q6afe-stock-overlay.log` (overlay r07
  :4614-4624 node, :4647-4648 adaptation props).
- Mainline DT: `logs/phase-q6afe-mainline-a71.log` (a71.dts
  :1987-2007, :2011-2025, :2291-2322).
- Drivers: `logs/phase-q6afe-drivers{2,3,4}.log` (mainline
  tas2562.c slots :158-163; stock codec left/MONO_LEFT
  :683-690, regmap parse :898-926; sm6150.c SEC_MI2S defaults
  :450, fixup :4649-4655, tas link :8004-8014; A71 config
  sm7150_a71.conf:24/:55).
- Format: `logs/phase-q6afe-format.log`,
  `logs/phase-q6afe-win-fmt.log` (fork signature Device.c:784,
  call :843 pristine).
- Moorea: `logs/phase-q6afe-moorea.log` (single XML, 0 MI2S
  tokens, Speaker_cal.acdb binary present).
- Apply test: `logs/phase-q6afe-applytest.log` (draft rc0 →
  mono rc0, token counts).
- Harness: `logs/phase-q6afe-{harness,seed,harness-postcleanup}.log`.
- Prior lanes: `acpi/TASADAPT-AUDIT.md` (draft, TODO-confirm),
  `acpi/TASWIN-AUDIT.md` :166-170 (port spec item 2),
  `acpi/AUDIO-AUDIT.md` :48-49 (SECONDARY MI2S chain).
