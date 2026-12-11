# A71 DSDT GPIO audit — traced TLMM/PMIC pins per device

Patch: `patches/a71-dsl-gpio-completion.patch` (proposed, NOT applied to
`acpi/a71.dsl`). Proof: `scripts/test-gpio-acpi.py` →
`logs/phase-gpio-harness.log` (**PASS**: base iasl 0 errors / 1 warning /
19 remarks → patched 0 / 1 / 19; seeded untraced pin 121 → FAIL, exit 1).

Rules applied: GPIO numbers are DT TLMM/PMIC offsets only (never downstream
enum IDs); pinctrl `pins=`/`function=` mux states are **not** GPIO
descriptors; sister-DSDT pins are never copied unless the same pin+function
is traced in A71 DTS. Downstream overlay r07 uses placeholder phandle
`0xffffffff` in GPIO cells — pin numbers there are cited only where the
`__fixups__` section resolves that cell to `tlmm`/`pm6150l_gpios`.

Sources (line numbers as read for this audit):
- **a71dts** = `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts`
- **dtsi** = same dir `sm7150.dtsi`; **pm6150dtsi/pm6150ldtsi** = same dir `pm6150*.dtsi`
- **r07** = `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`
- **stock** = `/home/signalss/a71-mainline/stock-a71.dts` (decompiled stock DTB)
- **pinctrl-c** = `…/linux-mainline/drivers/pinctrl/qcom/pinctrl-sm7150.c`
- **surya/a52q** = Silicium-ACPI@d95abf4 `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`,
  `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (scratch clone `tmp/phase-gpio/Silicium-ACPI`)

TLMM controller: `tlmm: pinctrl@3500000`, `gpio-ranges = <&tlmm 0 0 120>`
(dtsi:973-982) — TLMM offsets 0–119 valid.

## Per-device table

| DSDT device (HID) | GPIO (controller:pin) | Function in DT | DTS source | In DSDT before? | Patched? |
|---|---|---|---|---|---|
| PEP0 (QCOM1419) | — | no GPIO property | stub, AUDIT.md:31 | n/a | no (none traced) |
| SPMI (QCOM140C) | — | SPMI bus itself | pm6150dtsi (SPMI children) | n/a | no |
| SCM0 (QCOM140B) | — | SMC calls | — | n/a | no |
| PMIC (QCOM142E) | — (PON resin vol-down is not a GPIO pin) | KEY_VOLUMEDOWN resin, `wakeup-source` | a71dts:1332 `&pm6150_resin` | no | no — no resin ACPI device; BTNS covers vol-up only |
| PM01 (QCOM1430) | (is the PM6150L GPIO controller) | `qcom,pm6150l-gpio` @c000, ranges 0–11 | pm6150ldtsi:95-99 | controller stub only | no (its pin 2 already used by BTNS) |
| PMAP (QCOM142F) | — | regulator aggregator | — | n/a | no |
| GIO0 (QCOM140D) | (is the TLMM controller) | see above | dtsi:973-982 | _CRS MMIO+IRQ only | no — surya `_AEI` GpioInt pin 0x75 (surya:39143-39151) is a surya event pin, no A71 trace |
| MMU0 (QCOM1409) | — | SMMU, no gpios property | dtsi `apps_smmu` node | no | no |
| **UFS0 (QCOM24A5)** | **TLMM 119** | **UFS device reset, `reset-gpios` ACTIVE_LOW** | **a71dts:1195** `reset-gpios = <&tlmm 119 GPIO_ACTIVE_LOW>` under `&ufs_mem_hc`; stock: `pinctrl-names = "dev-reset-assert","dev-reset-deassert"` (stock:3753), states `pins = "ufs_reset"`, `bias-pull-down`, `output-low/high` (stock:10436-10451); `ufs_reset` = 119 (pinctrl-c:373 `ufs_reset_pins[] = { 119 }`) | **no** | **yes — GpioIo (see Patch)** |
| UFS0 power | — (regulators, not GPIO) | `vcc-supply = <&pm6150_l19>`, `vccq2-supply = <&pm6150_l12>` | a71dts:1191-1192 | n/a | no |
| SDC2 (QCOM2466) | TLMM 88 | card-detect input, ACTIVE_HIGH | a71dts:1519 `cd-gpios = <&tlmm 88 GPIO_ACTIVE_HIGH>`; pins state a71dts:1131 `cd-pins` | **yes** (a71.dsl:225-227 GpioInt) | no (already present; no other SD GPIO — vmmc/vqmmc are PM6150L LDOs a71dts:1516-1517) |
| UCS0 (QCOM14A9) | — on A71 | PM6150 Type-C is SPMI: `typec@1500` with SPMI `interrupts` list, vbus regulator `usb-vbus-regulator@1100` | pm6150dtsi:66-110 | no (stub, no _CRS) | no — sister UCS0 GpioIo pin 0x68=104 (surya:42669-42674, a52q:53589-53594) NOT copied: A71 TLMM104 is fuel-gauge IRQ (a71dts:1078-1085 `fg_irq_default`, interrupts `<104>` a71dts:808) |
| URS0 (QCOM1497) + USB0 | — on A71 | `usb-role-switch` graph endpoint to PM6150 Type-C; DWC3 node has no gpios property | a71dts:1221-1223 (`&usb_1`), dtsi:1242-1285 | no | no — Samsung s2mu106 USB-PD IRQ TLMM32 (`usbpd,usbpd_int = <0xffffffff 0x20 0x0>` r07:7214) belongs to the absent s2mu106 MFD, not to URS0/UCS0 (see Deferred) |
| UARD (QCOM1418) | — (mux only) | SE8 UART pins gpio44/45, `function = "qup12"` (sleep state muxes to gpio) | a71dts:1013-1018 `qup_uart0_default`; `&uart0` pinctrl only a71dts:1558-1562; stock SE8 UART node has no wake GPIO (stock:8080-8093) | no | no — sister wake GpioInt pin 0x2D=45 (surya:27183-27188) is surya wiring, already rejected in AUDIT.md:44 |
| IC00 (QCOM1411) | — (mux only) | SE0 I2C pins gpio49/50, `function = "qup00"` | a71dts:1089-1094 `qup_se0_default` | no | no — child tas2562@4c GPIOs belong to the (absent) amp child, see Deferred |
| IC07 (QCOM1411) | — (mux only) | SE7 I2C pins gpio6/7, `function = "qup11"` | a71dts:1041-1046 `qup_i2c7_default` | no | no — touch child deliberately absent (see Deferred); controller takes no GPIO descriptor |
| IC09 (QCOM1411) | — (mux only) | SE9 I2C pins gpio46/47, `function = "qup13"` | a71dts:1056-1061 `qup_i2c9_default` | no | no — fsa4480 child `ana_en` TLMM42 is child-owned + stock-disabled (a71dts:1103-1110 state, child a71dts:1574-1585 `status = "disabled"` at :1582), see Deferred |
| GPU0 (QCOM143A) + MON0 | TLMM 11 reset, TLMM 10 TE (traced, deferred) | panel reset `reset-gpios` ACTIVE_HIGH; TE pin `function = "mdp_vsync"` (mux, not gpio) + reset pin `function = "gpio"` | a71dts:1710 panel@0; a71dts:1173-1187 `panel_default`; r07 fragment@138: `qcom,platform-reset-gpio = <0xffffffff 0xb 0x0>` r07:7418, `qcom,platform-te-gpio = <0xffffffff 0xa 0x0>` r07:7419 (tlmm fixup r07:8198) | no | **no — deferred, see below** |
| BTNS (ACPI0011) | PM01 (PM6150L) pin 2 | volume-up key, ACTIVE_LOW, wakeup | a71dts:718 `gpios = <&pm6150l_gpios 2 GPIO_ACTIVE_LOW>`; r07:3079 `vol_up gpios = <0xffffffff 0x2 0x1>` (pm6150l_gpios fixup r07:8199) | **yes** (a71.dsl:431-433 GpioInt ExclusiveAndWake) | no (already present) |
| CPU0–7 (ACPI0007) | — | no GPIO | — | n/a | no |

Sister pins explicitly **not** copied (A71 traces differ): surya SDC2
GpioInt 0x80=128 + GpioIo 0x45=69 (surya:229-243) — A71 pin 69 is panel
OCTA vddi regulator GPIO (a71dts:779), pin 128 is outside TLMM 0–119;
a52q SDC2 same pins (a52q:265-271). r07 itself carries both cd fragments
(0x45=69 r07:2856 and 0x58=88 r07:5806) — mainline/AUDIT settled on final
88 (a71dts:1519). Sister UFS0 has no GPIO at all (surya:110-148) — the
UFS0 descriptor below is A71-traced, not sister-copied. Sister BTNS PM01
pins 0x0000/0x0209/0x0001 (surya:43594-43611) are SM7125/shared wiring,
not A71 (only pin 2 traced).

## Patch (1 descriptor)

`patches/a71-dsl-gpio-completion.patch` vs `acpi/a71.dsl`:

- **UFS0._CRS += `GpioIo (Exclusive, PullDown, 0x0000, 0x0000,
  IoRestrictionNone, "\\_SB.GIO0", 0x00, ResourceConsumer, ,) { 119 }`**
  (reset is an output → GpioIo, not GpioInt). Fields traced: pin 119 +
  ACTIVE_LOW ← a71dts:1195; PullDown + initial-low (assert) ← stock
  dev-reset states `bias-pull-down`/`output-low` (stock:10436-10440,10447-10451);
  Exclusive/IoRestrictionNone shape ← sister GpioIo form (surya UCS0
  surya:42669, GPU0 surya:30102). No `Name()` pin constants — sisters use
  literals in pin lists.
- **UFS0._DEP += `\_SB.GIO0`** (Package(One) → Package(0x02)) — mirrors
  in-file SDC2 pattern (a71.dsl:211) so the GPIO controller is a stated
  dependency of the new descriptor. Only non-descriptor line in the patch;
  drop that hunk if a stricter descriptors-only rule is wanted.

Result: **1 GPIO patched, 1 device (UFS0)**. SDC2 TLMM88 and BTNS PM01:2
were already complete in the base DSDT.

## Deferred (traced in DTS, deliberately not patched)

1. **Panel reset TLMM11 + TE TLMM10** (+ OCTA rails TLMM69 vddi a71dts:779,
   TLMM64 vddr a71dts:787; `samsung,ub-con-det` TLMM66 r07:7420): traced
   above, but **no MDP/DSI display-controller ACPI device exists in the
   DSDT to attach them to**. GPU0 is a header-only Adreno placeholder with
   no `_CRS` (a71.dsl:401-416; AUDIT.md:48 "bind is unproven", display path
   = UEFI GOP/simplefb); MON0 carries only `_ADR`. Sister GPU0._CRS GpioIo
   pin 0x21=33 (surya:30102-30107, a52q:41687-41692) is surya/a52q wiring,
   not A71 panel pins. TE is additionally a `mdp_vsync` mux function in
   mainline (a71dts:1176), not a GPIO-API descriptor. Unblock: display
   lane adds an MDP/DSI ACPI device (or a real GPU0 `_CRS` contract), then
   reset=11 as GpioIo, TE=10 as GpioInt on that device.
2. **Touch IRQ TLMM9 / reset TLMM8** (a71dts:1544-1545; r07 st:2887-2888,
   sec:4803): touch child deliberately absent — controller population
   conflict (INVENTORY.md:36-48, AUDIT.md:54-55). Patch must not and does
   not add a touch child or its GPIOs to IC07.
3. **IC00 child tas2562**: downstream `ti,reset-gpio` TLMM8 / `ti,irq-gpio`
   TLMM89=0x59 (r07:4621-4622; mainline notes pin 8 shared with touch
   reset and gives tas2562 no shutdown GPIO, a71dts:1612-1616). No audio-amp
   ACPI device in DSDT.
4. **IC09 child fsa4480**: `ana_en` TLMM42 output-low state (a71dts:1103-1110)
   owned by the fsa4480 child, which stock disables (a71dts:1574-1582).
   Not a UCS0/URS0/IC09-controller descriptor.
5. **Charger/fuel-gauge s2mu106 (+pca9468)**: IRQ TLMM104 (a71dts:807-812;
   r07 `s2mu106,irq-gpio` 0x44=68 at r07:3049 — downstream/base conflict
   preserved), i2c-gpio bus TLMM101/102 (a71dts:795-798), USB-PD IRQ TLMM32
   (r07:7214), pca9468 IRQ 0x39=57 / chg_en 0x37=55 (r07:7855,7862). No
   ACPI devices emitted (AUDIT.md:56-57, population conflict s2mu106/107).
6. **Hall sensors TLMM91/93** (a71dts:737,747; r07:6440,6451): gpio-keys
   SW_LID/SW_MACHINE_COVER nodes, no ACPI device (BTNS is the PMIC
   volume-button device, not a hall-sensor device).
7. **Audio LPI reset TLMM24** (`<&lpass_tlmm 24>` a71dts:1783), NFC/camera/
   fingerprint/sensor-hub GPIOs throughout r07 (e.g. pn547 37/12/36/31
   r07:6648-6653): no corresponding ACPI devices in DSDT (phase-2 scope,
   AUDIT.md:58-61).

## Harness

`python3 scripts/test-gpio-acpi.py` (stdlib; auto-locates dtsi + a71 dts +
overlay r07, `--dts` to override): applies patch with `patch -p1` (git-apply
fallback) to a temp copy under `tmp/phase-gpio/harness-*` (auto-removed),
compiles base and patched with `iasl`, asserts patched errors = 0 and
warnings patched ≤ base, checks every added GpioInt/GpioIo pin against the
parsed DTS GPIO/pinctrl set, and checks duplicate full paths.

Measured: base `0 errors, 1 warning, 19 remarks` → patched `0, 1, 19`
(`logs/phase-gpio-harness.log`, RESULT PASS, exit 0). Negative control:
same patch with pin 119→121 → `FAIL gpio-traced GPIO 121 NOT in parsed DTS
gpio/pinctrl set`, RESULT FAIL, exit 1.
