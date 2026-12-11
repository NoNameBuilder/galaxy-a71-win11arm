# A71 charger / fuel-gauge ACPI audit (phase-charger, CH lane)

Scope: charger + fuel-gauge population conflict (PERFECT-AUDIT.md
UNRESOLVED #2) in `acpi/perfect3/a71-perfect3.dsl` (no charger/gauge
device exists there today — verified by exact parse: only mentions are
the header comment lines 5–8). `acpi/merged3/a71-merged3.dsl` charger
section likewise empty (header line 18 + extra-power comment line 1492
only). GPIO-AUDIT.md:106–110 charger pins: TLMM104 FG IRQ, TLMM101/102
FG bus, TLMM32 USB-PD IRQ, TLMM68 MFD IRQ (r07), PCA9468 IRQ 57 / en 55.

## Verdict: NEGATIVE (no device added)

`patches/charger-complete.patch` is **comment-only** — it records the
deferral inside `\_SB` (after UCS0) and adds no device, HID, I2C
address, IRQ or battery-class method. Four independent blockers, each
sufficient alone:

1. **Board-rev population split (stock overlay).** r00–r05 overlays
   contain only the s2mu107 population; r06/r07 contain both, and
   fragment order (116 creates, 146 overrides/disables) makes the
   merged result s2mu106. Which population a given target unit has is
   decided by board rev at bootloader overlay selection — not known
   for the eventual test unit. Picking either silently is forbidden
   (PERFECT-AUDIT.md rule). No sister uses `_CID` dual-variant FG
   devices (a52q BAT has no `_CID`), so the both-variants escape
   hatch has no proven pattern.
2. **Bitbang buses, no ACPI controller.** Both FGs sit on `i2c-gpio`
   buses (TLMM42/43 or TLMM101/102), not GENI SEs. perfect3's GENI
   I2C devices (I2C1/I2C3/I2C8/IC10) are different pins/buses;
   attaching the FG under one would describe the wrong wires. No
   sister or Moorea BSP evidence defines an ACPI bitbang-I2C
   controller device/HID. a52q's pattern (BAT under GENI I2C5) is
   therefore not transferable.
3. **No driver HID.** Whole-BSP Moorea INF scan: zero hits for
   PMFG/SM5714/S2MU/PNP0C0A. Sister FG HIDs (PMFG, SM5714F) also have
   no Moorea INF — their drivers live outside BSP evidence. Inventing
   an s2mu HID, or borrowing SM5714F/PMFG for a different chip, is
   unproven.
4. **No battery-class shape.** Both sisters: `_BIF`/`_BIX`/`_BST`/
   `PNP0C0A` counts all zero (sisters log). Inbox ACPI battery driver
   therefore has no sister-traced same-shape device to copy.

## Population table (per source)

TLMM pin = GPIO offset. Overlay GPIO cells use `0xffffffff` phandle
placeholders; `__fixups__` resolves them to `tlmm` (r07:8198).

| Node / compatible | Stock r07 overlay | Stock r05 overlay | Mainline a715f dts | Live FDT (stock-a71.dts) |
|---|---|---|---|---|
| FG `samsung,s2mu106-fuelgauge` @3B | frag@146 L7883–7885, bus 12c@14 (TLMM101/102, frag@133 gpios 0x65/0x66), `fuel_int` TLMM104 (0x68) L7888 | absent | L826–830, addr 0x3B, IRQ TLMM104 EDGE_BOTH, bus TLMM101/102 L819–820 | absent (overlay-applied) |
| FG `samsung,s2mu107-fuelgauge` @3B | frag@116 L6296–6298, bus 12c@13 (TLMM42/43, frag@39 gpios 0x2A/0x2B), `fuel_int` TLMM104 L6302; disabled by frag@146 L7846–7848 | frag@109 L6226–6232 (only FG population in r00–r05) | absent | absent |
| MFD `samsung,s2mu106mfd` @3D | frag@39 L3043–3050, bus 12c@13, `irq-gpio` TLMM68 (0x44) | absent | absent | absent |
| USB-PD `s2mu106-usbpd` @3C | frag@133 L7208–7214, bus 12c@14, `usbpd_int` TLMM32 (0x20) | absent | absent | absent |
| Direct charger `nxp,pca9468` @57 | frag@146 L7850–7862, bus 12c@13, IRQ TLMM57 (0x39, flags 1), `chg_gpio_en` TLMM55 (0x37) | absent | absent (comment L873–874 "deferred") | absent |
| Switching charger `samsung,s2mu106-charger` | frag@146 L7834–7837, **no reg**, `status="disable"` (invalid value; virtual config node) | absent | L865–867 `charger@66`, reg 0x66, bus TLMM42/43 | absent |
| Switching charger `samsung,s2mu107-switching-charger` | frag@116 L6266–6268, **no reg**, `status="disable"` | frag@109 (present) | absent | absent |
| `samsung,sec-battery` hub | frag@116: `fuelgauge_name="s2mu107-fuelgauge"` L6112; frag@146 overrides to `"s2mu106-fuelgauge"` L7826 | s2mu107 names | L878–881 s2mu106 names | absent |
| `qcom,smb1390` charge pump @10 / slave @18 | frag@39 L2989/L3027, bus 12c@13, both `status="disabled"` | same | absent | pinctrl only |
| PM6150 `qcom,qpnp-smb5` charger + `qcom,qpnp-qg` | (base DTB) live.dts L4109/L4189, no `status=disabled` | same base | **absent** — mainline pm6150.dtsi has no charger/qg compatible; sm7150.dtsi L548–556 empty range stubs only | see live.dts |

Stock-vs-mainline conflicts preserved (not picked): charger@66 exists
only in mainline (stock switching-charger nodes carry no I2C reg;
the charger ASIC function presumably lives behind the s2mu106 MFD
@3D — driver-created subdevice, not a DT bus node); PM6150 SMB5/QG
exists in stock+Android DT, dropped in mainline dtsi; MFD/USBPD/
PCA9468 exist only in stock r06/r07.

## Sister evidence (Silicium-ACPI @d95abf4)

Clone `Project-Silicium/Silicium-ACPI` → `tmp/phase-charger/` (removed
at lane end; `logs/phase-charger-sisters.log`).

| Device | surya (SM7125) | a52q (SM7325) |
|---|---|---|
| FG | `BAT1` HID `PMFG` UID0, no `_CRS`/`_DEP`, `BATT` package {0x58B0, 0x0D48, 0x1130} (surya:485–499) | `BAT` HID `SM5714F` UID1, `_DEP{I2C5}`, `_CRS`: `I2cSerialBusV2 0x71` under `\_SB.I2C5` + `GpioInt` TLMM54 (0x36) Edge/ActiveLow; `BATT` {0x4D58, 0x4B1C, 1, 0x1194} (a52q:53047–53083); companion `PM3P` HID `SM5714P` (53085+) |
| BCL | `BCL1` HID `QCOM147F`, `_DEP{PMIC}`, `_STA 0x0F`, 4× `GpioInt` PM01 pins 0x1E8–0x1EB=488–491, `BCLQ` PM3 strings (surya:501–557) | `BCL1` HID `QCOM087F`, `_STA Zero` (disabled), same pins/method (a52q:582–638) |
| `_BIF/_BIX/_BST`, `PNP0C0A` | 0 hits | 0 hits |
| Charger device | none | none separate (PM3P is the SM57xx companion) |

No `_CID` dual-variant pattern anywhere (`git grep` whole tree @d95abf4
for QCOM142D/QCOM1431/PNP0C0A DSDT devices: none).

## Moorea BSP INFs (@3a2f39b, `logs/phase-charger-inf.log`)

| INF | Class | Models | SUBSYS lines |
|---|---|---|---|
| `Drivers/Battery/BatteryCurrentLimiter/qcfgbcl7150.inf` | System | `ACPI\QCOM147F`, `ACPI\VEN_QCOM&DEV_147F` | none |
| `Drivers/Battery/BatteryMiniclass/qcbattminiclass7150.inf` | **Battery** | `ACPI\QCOM142D` | none |
| `Drivers/Battery/BatteryManager/qcbattmngr7150.inf` | System | `ACPI\QCOM1431` | none |
| any charger/FG INF | — | no `*charg*`/`*fuel*` INF exists; PMFG/SM5714/S2MU/PNP0C0A = 0 hits in all INFs | — |

QCOM142D (Battery-class miniclass) + QCOM1431 (manager) are the PM6150
QG/SMB5 Windows path — but **no sister DSDT instantiates either**, and
A71's `sec-battery` names the Samsung FG (`battery,fuelgauge_name`),
never the PM6150 QG. BCL1/QCOM147F exists in sisters but its PM01 pins
488–491 are untraced on A71 (DEVICE-GAP-AUDIT.md BCL1 row:
DEFERRED-BY-DESIGN) and a52q ships it `_STA Zero` anyway.

## Windows battery consequence

No `PNP0C0A`/`_BIF` device and no QCOM142D device → **no Windows
battery class device enumerates**: no battery icon/percentage from
ACPI evidence on A71 today. Sisters claim Battery ✅ in Mu-Silicium
status via their PMFG/SM5714F devices, whose drivers are outside
Moorea BSP evidence — that path needs (a) the actual FG driver HID/INF
located, (b) an ACPI I2C controller for the TLMM101/102 (or 42/43)
bitbang bus with a traced HID, and (c) the target unit's board rev
(r05-class s2mu107 vs r07-class s2mu106). Charging control likewise
unproven: stock PM6150 SMB5 (live.dts) still provides the
`smb5-vbus` regulator used by the PD PHY, but Samsung charge control
runs through s2mu106/PCA9468, for which no Windows device exists here.

## Proof

- `scripts/test-charger-acpi.py` (stdlib): parses DT ground truth per
  compatible (mainline + r07 + r05), scans Moorea INFs live (clone in
  `tmp/phase-charger/moorea` pre-cleanup; fallback constants
  {QCOM147F, QCOM142D, QCOM1431} stated in harness post-cleanup),
  temp-applies the patch, iasl base/patched **0 errors / 0 warnings /
  58 remarks both**, duplicate `\_SB` paths 0, patch comment-only,
  no charger device/HID/`_BIF/_BIX/_BST` in patched DSL →
  `logs/phase-charger-harness.log` RESULT PASS (17/0), exit 0.
- Seed: `--seed` injects synthetic `BAT1` with `I2cSerialBusV2`
  addr = GT(0x3B)+2 = 0x3D (compiles clean) → asserts FAIL →
  `logs/phase-charger-seed.log` RESULT FAIL, exit 1.
- Extraction logs: `logs/phase-charger-dt.log`,
  `logs/phase-charger-inf.log`, `logs/phase-charger-sisters.log`.

## merged5 integration note

Do **not** integrate any charger/gauge device into merged5. The
comment-only patch may be applied harmlessly (AML-identical), but the
correct merged5 state is absence, same as merged3/merged4. Revisit
only when all three unblocks land: traced Samsung FG Windows driver
(HID+INF), traced ACPI controller for the bitbang bus, and target
unit board rev identified (which dtbo the unit boots). A future real
patch would then take the a52q shape (`BAT` under its I2C controller,
`_CRS` I2cSerialBusV2 0x3B + GpioInt TLMM104) with HID/_CID proven
against that driver — not before.
