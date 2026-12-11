# BTNS buttons audit — PERFECT-AUDIT UNRESOLVED #5 (PROPOSED patch, not applied)

Patch: `patches/a71-dsl-btns-complete.patch` vs `acpi/a71-perfect.dsl`
(BTNS only; `a71-perfect.dsl` and all fragments untouched).
Proof: `scripts/test-btns-acpi.py` → `logs/phase-btns-harness.log`
(**PASS**, exit 0: iasl base/patched 0 errors, 0 warnings, 57 remarks;
7/7 checks) and `logs/phase-btns-seed.log` (**FAIL**, exit 1: sole BTNS
GpioInt pin mutated 2→3 in temp copy).

## Physical key → DT source map (A71)

| Physical key | DT source | Controller / pin | Flags | Evidence (file:line) |
|---|---|---|---|---|
| Volume-up | gpio-keys `key-vol-up` | PM6150L GPIO **2** | `GPIO_ACTIVE_LOW`, `wakeup-source`, debounce 15 | mainline `sm7150-samsung-a71.dts:716-723` (`gpios = <&pm6150l_gpios 2 GPIO_ACTIVE_LOW>` :718, `KEY_VOLUMEUP` :719, wakeup :722); pinctrl state `vol_up_n` pins=gpio2, **bias-pull-up** :757-764 |
| Volume-up (stock) | gpio_keys overlay `vol_up` | PM6150L GPIO **2** | flags `0x1`=ACTIVE_LOW, `gpio-key,wakeup` | r07:3077-3085 (`gpios = <0xffffffff 0x2 0x1>` :3079, code `0x73` :3081); duplicate fragment@90 :4859-4865 (no wakeup prop); fixup `pm6150l_gpios` resolves both `…/gpio_keys/vol_up:gpios:0` r07:8199; state `key_vol_up_default` pins=gpio2, bias-pull-up r07:4835-4841 |
| Volume-down | PM6150 PON `resin` | **PON peripheral pin RESIN_N — not a GPIO** | SPMI irq `<0 0x8 1 IRQ_TYPE_EDGE_BOTH>`, bias-pull-up, `wakeup-source` (A71 override) | `pm6150.dtsi:57-63` (resin node, no `gpios`); A71 override `&pm6150_resin` status ok + `KEY_VOLUMEDOWN` `sm7150-samsung-a71.dts:1331-1336`; stock `pon_2` pon-type 1, `linux,code <0x72>` stock-a71.dts:3903-3907; r07 PON fragment@107 interrupts `kpdpwr,resin,…` r07:5929-5931 |
| Power | PM6150 PON `pwrkey` | **PON peripheral pin KPDPWR_N — not a GPIO** | SPMI irq `<0 0x8 0 IRQ_TYPE_EDGE_BOTH>`, bias-pull-up, `KEY_POWER` | `pm6150.dtsi:49-55` (pon@800 :43-47 `qcom,pm8998-pon`, no `gpios`); stock `pon_1` pon-type 0, code `0x74` stock-a71.dts:3897-3901 |

PON decode (binding + driver, so "no gpios" is exhaustive, not absence
of evidence):

- `Documentation/devicetree/bindings/power/reset/qcom,pon.yaml`:
  PON node has `pwrkey`/`resin` children ref-ing
  `input/qcom,pm8941-pwrkey.yaml`.
- `qcom,pm8941-pwrkey.yaml` properties are only `compatible`,
  `interrupts`, `debounce`, `bias-pull-up`, `wakeup-source`,
  `linux,code` — **no `gpios` property exists in the binding**.
  `bias-pull-up` is described as configuring "the KPDPWR_N pin".
- Mainline `drivers/input/misc/pm8941-pwrkey.c` and Android
  `drivers/input/misc/qpnp-power-on.c` drive the keys from PON
  peripheral registers/interrupts (`PON_KPDPWR_N_SET`,
  `PON_RESIN_N_SET`, pon-type KPDPWR/RESIN) — never GPIO-API.
  Hence power/vol-down are **not ACPI-GpioInt reachable**: there is
  no GPIO controller+pin to name. Faking one (any pin number) would
  invent hardware.

PM6150/PM6150L GPIO2/3 assignment sweep (task item a): the only A71
button use of any PMIC GPIO is PM6150L gpio2 = vol-up above. No
`gpios = <&pm6150_gpios 2|3 …>` or `<&pm6150l_gpios 3 …>` exists in
mainline A71 dts, r07, or stock-a71.dts. Stock PM6150 `pinctrl@c000`
children are only `gpio1_afc_switch` (gpio1) and `wcd934x_mclk`
(gpio8) stock-a71.dts:4265-4280; stock PM6150L `pinctrl@c000`
children are rid_adc_irq/disp_pins (gpio9), gpio11_dig_out (gpio11),
nvm_therm (gpio10) stock-a71.dts:4491-4530 — base DTB carries no
gpio2 state (the ABL/r07 overlay adds it; mainline A71 note
`sm7150-samsung-a71.dts:707-711` says the ABL node provides vol-up
and the in-tree copy is disabled for that reason).
Controllers: PM6150L `gpio@c000` ranges 0–11 `pm6150l.dtsi:95-103`;
PM6150 `gpio@c000` ranges 0–9 `pm6150.dtsi:153-161`.

## Sister BTNS dump comparison (Silicium-ACPI @d95abf48088db3ee186d9c218d924fdfecd0673d)

Both sisters, full `Device(BTNS)` — **all keys via PM01 (PMIC GPIO
controller QCOM1430), none via GIO0/TLMM**; wake = first entry
`ExclusiveAndWake`; no `_AEI`, `_Exx`, `_Lxx`, or `_DSM` on BTNS:

- surya `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:43585-43658`:
  HID `ACPI0011` :43587; `_CRS` GpioInts (all `Edge, ActiveBoth`,
  controller `\_SB.PM01`): `{0x0000}` ExclusiveAndWake/PullDown
  :43594-43599, `{0x0209}` Exclusive/PullUp :43600-43605,
  `{0x0001}` Exclusive/PullDown :43606-43611; `_DSD`
  (`fa6bd625-…` buttons UUID) 4 entries :43616-43657:
  `{0,1,0,1,0x0D}`, `{1,0,1,1,0x81}`, `{1,1,1,0x0C,0xE9}`,
  `{1,2,1,0x0C,0xEA}`.
- a52q `Platforms/Samsung/a52q/Decompiled/DSDT.dsl:54480-54553`:
  identical except middle pin `0x020F` :54499.

So on sister boards power/vol+/vol− are wired to PMIC GPIOs; on A71
they are not (PON). The sister 3-GpioInt map and 4-entry `_DSD` do
not trace to any A71 DT node and are **not copied** (PERFECT-AUDIT
#5 conclusion confirmed, now with the PON binding/driver reason).
Sister GIO0 `_AEI` (surya:39143-39155, TLMM pin 0x75 →
`Notify(\_SB.GPU0,0xC1)`) is a GPU wake pin, not buttons — no BTNS
pattern to trace `_AEI`/`_Lxx` from. Pin encoding `0x0209`/`0x020F`
vs plain `0`/`1` on sisters is unexplained (bank/lsid encoding?);
preserved as unresolved, unused here.

Windows side (Moorea BSP @3a2f39bc612f648c1e12c6dfa38821229b0e95c7):
UTF-16-aware scan of every `*.inf` — **no INF binds `ACPI\ACPI0011`**
(no Moorea buttons driver, name+HID evidence absent beyond the DSDT
HID itself). Nearest INFs are the GPIO controllers BTNS depends on:
`qcgpio7150.inf` → `ACPI\QCOM140D` (GIO0),
`qcpmicgpio7150.inf` → `ACPI\QCOM1430` (PM01). No Windows behaviour
invented from this.

## Verdict per key

| Key | Verdict | Patch action |
|---|---|---|
| Power | **NEGATIVE-PON-only** (kpdpwr) | no GpioInt (would fake a GPIO); documented in BTNS comment hunk |
| Volume-down | **NEGATIVE-PON-only** (resin) | no GpioInt; documented in BTNS comment hunk |
| Volume-up | **already-complete, bias corrected** | pin 2 / Edge / ActiveLow / ExclusiveAndWake / `\_SB.PM01` preserved; `PullDown`→**`PullUp`** traced to DT `bias-pull-up` (mainline `vol_up_n` :763; r07 `key_vol_up_default` :4839) — an active-low key idles pulled-up; PullDown would idle it "pressed" |

Patch shape: 1 comment hunk (NEGATIVE documented in ASL, citing the
PON nodes) + 1 bias word. No `_AEI`/`_Lxx` added (no sister BTNS
pattern; justified above). `_DSD` untouched — A71 entry
`{0,0,1,0x0C,0xE9}` vs sister vol-up `{1,1,1,0x0C,0xE9}` field
semantics remain UNRESOLVED #5; harness asserts `_DSD` byte-equal
after whitespace-normalisation.

## PEP0 INTR interaction (flag for PEP0 lane, not fixed here)

`acpi/extra-pep0.dsl:65` — `Method (INTR, 0, NotSerialized)
{ Return (Zero) }` is a stub (real body needs sister SSDT DPP0/MPP0
values, absent). BTNS vol-up wake (`ExclusiveAndWake` on PM01:2,
PM01 `_CRS` IRQ 0x201 in a71-perfect) ultimately depends on the
PEP/GIC wake path; with INTR returning 0 there is no evidenced
wake-as-interrupt routing for it. Likewise PON power/vol-down have
no ACPI representation at all in a71-perfect (PMIC QCOM142E carries
no PON IRQ resource), so Windows power-button wake is unevidenced
regardless of BTNS. Both belong to the PEP0/PMIC lanes.

## Harness

`python3 scripts/test-btns-acpi.py` (stdlib): parses DT ground truth
(mainline gpio-keys vol_up + `vol_up_n` bias, r07 placeholder-phandle
vol_up resolved via `__fixups__`, pm6150.dtsi PON pwrkey/resin
asserting **no** `gpios` property, stock pon_1/pon_2 codes), applies
patch to temp copy under `tmp/phase-btns/harness-*` (auto-removed),
iasl-compiles base+patched, asserts patched BTNS GpioInts ⊆ DT
ground truth (controller+pin+trigger/polarity), bias == DT bias,
duplicates=0, PM01:2 vol-up preserved, no `_AEI`/`_Lxx`, `_DSD`
unchanged. `--seed` bumps the sole GpioInt pin 2→3 (vol-down/power
have no GPIO to mutate) → FAIL exit 1, `logs/phase-btns-seed.log`.
