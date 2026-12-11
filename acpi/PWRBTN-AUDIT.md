# PWRBTN audit — power / sleep / volume button ACPI (Windows input essentials)

Patch: `patches/pwrbtn-complete.patch` vs `acpi/merged5/a71-merged5.dsl`
(**NEGATIVE, comment-only**: merged5 already complete via merged4+
BTNSPON; no device added, DSLs untouched).
Proof: `scripts/test-pwrbtn.py` → `logs/phase-pwrbtn-harness.log`
(**PASS**, iasl base/patched 0 errors) and `logs/phase-pwrbtn-seed.log`
(**FAIL** exit 1: power pin 0→1 in temp patched copy).

## 1. Per-key path table (merged5 ground truth)

| Key | DT source (A71) | ACPI path in merged5 | Windows consumer | Verdict |
|---|---|---|---|---|
| Power | PM6150 PON `pwrkey`, SPMI irq `<0 0x8 0 EDGE_BOTH>`, `KEY_POWER`, **no `gpios`** (`pm6150.dtsi`); bias-pull-up, debounce 15625 | `\_SB.BTNS` `_CRS[0]` PM01 GpioInt pin **0** `Edge, ActiveBoth, ExclusiveAndWake, PullDown`; `_DSD {1,0,1,1,0x81}` System Power Down; PM01 `_DSM1={0,1}` | `qcpmicgpio7150` (QCOM1430) emulated KPDPWR → in-box `HidInterrupt.sys` (`ACPI\ACPI0011`) | **traced, complete** |
| Vol+ | PM6150L GPIO **2**, `GPIO_ACTIVE_LOW`, `KEY_VOLUMEUP`, `wakeup-source`; `vol_up_n` gpio2 **bias-pull-up** (mainline a71) + r07 `vol_up gpios=<ph 0x2 0x1>` code `0x73` wakeup, `key_vol_up_default` gpio2 bias-pull-up | `BTNS _CRS[1]` PM01 pin **2** `Edge, ActiveLow, ExclusiveAndWake, PullUp`; `_DSD {1,1,1,0x0C,0xE9}` Consumer Volume Increment | same BTNS/`HidInterrupt.sys`; real PMIC GPIO (not emulated) | **traced, complete** |
| Vol− | PM6150 PON `resin`, SPMI irq `<0 0x8 1 EDGE_BOTH>`, no `gpios`; A71 override `&pm6150_resin` `KEY_VOLUMEDOWN` + wakeup | `BTNS _CRS[2]` PM01 GpioInt pin **1** `Edge, ActiveBoth, Exclusive, PullDown`; `_DSD {1,2,1,0x0C,0xEA}` Consumer Volume Decrement; PM01 `_DSM1={0,1}` | emulated RESIN → `HidInterrupt.sys` | **traced, complete** |
| Sleep | no DT sleep key (no key node, no TLMM/PMIC sleep pin in mainline/r07/stock) | **no device**; FADT `SLP_BUTTON` control-method flag 0 | n/a — short-press power already yields System Power Down (`0x81`); a `PNP0C0E` sleep button would duplicate it | **absent, not needed** |
| Lid | no lid hardware (phone). A71 hall TLMM91 `SW_LID` / TLMM93 `SW_MACHINE_COVER` are cover sensors, not a lid | **no device**; no `_LID`/`_PSR` in merged5 | n/a | **absent, not needed** |

BTNS device (merged5): `_HID "ACPI0011"`, `_UID 0`, `Alias(_SUB)`,
pins **[0,2,1]**, `_DSD` Package 0x04 (collection 0x0D + controls
0/1/2). No `_AEI`/`_Lxx` (sisters none; `HidInterrupt.sys` consumes
the GpioInts). PEP0 (`QCOM1419`) has **no `_DSM`** and no power-event
method in merged5 — PEP0 is not on the button path (PEP0-INTR-AUDIT);
the two `_PRW {0,0}` in merged5 belong to WLAN/BT devices, not buttons.

## 2. Power path: FADT fixed vs GPIO/JEDEC emulated PON

Windows on SM7150 WoA does **not** use the FADT fixed power button.
Evidence chain (`acpi/PON-WIN-AUDIT.md`, `acpi/BTNSPON-AUDIT.md`):

1. `patches/btns-pon-complete.patch` (exact): BTNS `_CRS` index 0 =
   PM01 pin `0x0000`, `Edge/ActiveBoth/ExclusiveAndWake/PullDown`;
   index 2 = pin `0x0001`, `Edge/ActiveBoth/Exclusive/PullDown`;
   `_DSD` `{1,0,1,1,0x81}` (power) / `{1,2,1,0x0C,0xEA}` (vol−).
   Header: "driver-emulated PON per surya and the 15/15 sister
   corpus (PM01 `_DSM1 {0, 1}`); no Qualcomm text names pin0=KPDPWR
   on 7150 — corpus inference, worst case inert."
2. merged5 PM01 (`QCOM1430`, `qcpmicgpio7150.inf`): `_DSM` fn1
   returns `{Zero, One}` — Microsoft GPIO `_DSM` fn1 lists ActiveBoth
   pins asserted high = the emulated PON pair {power, vol−}.
3. surya/a52q (Silicium-ACPI @d95abf4, live-parsed by harness):
   BTNS pins `[0, 0x0209/0x020F, 1]`, identical `_DSD`;
   surya DT wiring is key-for-key A71 (PON power/vol−, PM6150L
   GPIO2 vol+). No sister has `PNP0C0C` power-button device.
4. BSP INFs (Moorea 109, live-parsed): `qcpmicgpio7150.inf` binds
   `ACPI\QCOM1430` (only QCOM1430 hit); **no INF binds
   `ACPI\ACPI0011`** (in-box `HidInterrupt.sys`), none binds
   `PNP0C0*`, no keyboard/buttons INF. Volume keys therefore arrive
   as HID consumer usages (0xE9/0xEA) via BTNS, not as a keyboard
   device — no separate HID keyboard device exists or is needed.

Residual risk (unchanged from BTNSPON): no Qualcomm text names
pin 0 = KPDPWR on 7150; if the 7150 stepping's emulated-pin table
differed from surya's, pins 0/1 would be inert (dead entry, no hang).
Hardware test is the final arbiter.

## 3. FACP findings (`acpi/moorea-fixed/FACP.aml` + `.asl`, live-parsed)

| Field | Value | Reading |
|---|---|---|
| Flags @0x70 | `0x00300000` | bit20 HardwareReduced=1, bit21 LowPowerS0Idle=1; bit4 PWR_BUTTON (control-method) =0, bit5 SLP_BUTTON (control-method) =0 |
| PM1A_EVT_BLK addr @0x38 / len @88 / GAS addr | 0 / 0 / 0 | no fixed event registers exist |
| SCI Interrupt @46 | 0 | no fixed SCI |
| Reset Register GAS | zeroed (SpaceID 0, addr 0) | PSCI reboot; MOOREA-AUDIT FACP row |

**Overlap verdict with BTNSPON: no conflict — different layers, one
dead.** Bit4=0 nominally claims a fixed power button, but under
HardwareReduced ACPI there are no PM1 blocks to deliver it (all GAS
zero, lengths 0, SCI 0): the fixed-button path is vestigial bytes in
a hw-reduced table. The operative Windows path is the control-method
model: BTNS GpioInts → `qcpmicgpio7150` → `HidInterrupt.sys`.
Nothing to add to FACP; nothing in FACP blocks BTNS.

## 4. Missing-device sweep (PNP0C0C / PNP0C0D / PNP0C0E)

Harness live-parses all 27 Silicium-ACPI @d95abf4 DSDTs (clone reuse:
`tmp/phase-audio/Silicium-ACPI`, read-only; fallback order
`tmp/phase-df` → `tmp/phase-audio/...`, else RECORDED constants):

| HID | Meaning | surya | a52q | 27-corpus | merged5 | Verdict |
|---|---|---|---|---|---|---|
| PNP0C0C | Power Button | 0 | 0 | 0 | 0 | not sister-present; BTNS 0x81 covers power |
| PNP0C0D | Lid Device | 0 | 0 | 1 (nabu tablet, `LID0` + GIO0 `_AEI` Notify, hall TLMM9) | 0 | tablet-only pattern; A71 phone has no lid — copying would invent hardware |
| PNP0C0E | Sleep Button | 0 | 0 | 0 | 0 | nowhere; no DT sleep key |

Sister `PEP0` (surya/a52q) likewise has no `_DSM` power-event method;
sister buttons are BTNS-only. **Gaps list: none.** Every physical key
on A71 (power, vol+, vol−) already has a traced DT→ACPI→INF path in
merged5; sleep/lid have no physical key to trace.

## 5. Consequence / severity

If the BTNS pins were absent (pre-BP merged3 state), Windows would
have **no power button**: no graceful shutdown, no power-wake from
sleep — severity **critical** for a phone form-factor (only reset
via PSCI/watchdog). merged5+BTNSPON closes this at ACPI level
(subject to the §2 emulated-pin caveat, a hardware-test item, not an
ACPI gap). Vol− loss would degrade volume control only; vol+ was
already present pre-BP.

## 6. merged6/7 integration

- Apply `patches/pwrbtn-complete.patch` (comment-only NEGATIVE) or
  drop it — zero functional effect either way; nothing else to merge
  for buttons. **Do not** re-apply `btns-pon-complete.patch` or
  `a71-dsl-btns-complete.patch` on merged5+ (BTNSPON-AUDIT order
  verdict: both conflict; merged4+ already integrated).
- Do not add `PNP0C0C/D/E`, FADT fixed-button blocks, or BTNS
  `_AEI`/`_Lxx` — no sister/DT/BSP trace (§3–§4).
- Hardware validation item (not ACPI): short-press power → System
  Power Down, vol± → 0xE9/0xEA, power wake from LPS0.

## 7. Harness

`python3 scripts/test-pwrbtn.py` (stdlib; scratch `tmp/phase-pwrbtn/`,
auto-removed): merged5 BTNS specs/`_DSD`/PM01 `_DSM1`/PEP0/PNP0C0
counts parsed live; DT mainline gpio-keys + PON nodes and stock r07
`vol_up`/`key_vol_up_default` parsed live (fallback constants stated
if `/home/signalss/a71-mainline` absent); FACP.aml binary flags/blocks
+ FACP.asl decode lines; sister surya/a52q BTNS + 27-corpus PNP0C0
sweep (live clone or RECORDED); Moorea INF HID set (live 109 INFs or
RECORDED + manifest); patch temp-applies rc=0 to merged5 copy,
iasl 0 errors, dup-scan BTNS=1/PNP0C0*=0, comment-only scope;
`--seed` bumps power pin 0→1 → `patched-specs` FAIL exit 1
(`logs/phase-pwrbtn-seed.log`).
