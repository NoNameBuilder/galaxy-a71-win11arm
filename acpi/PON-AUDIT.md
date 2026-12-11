# PON audit — Power / Vol- Windows binding via PM01 (NEGATIVE)

Deliverable: `acpi/extra-pon.dsl` — **zero-scope NEGATIVE fragment**
(comments only, no Scope/Device/Method/Name; precedent
`extra-power.dsl`, `extra-tmp.dsl`). Proof:
`scripts/test-pon-acpi.py` → `logs/phase-pon-harness.log`
(**PASS**, exit 0: 12/12, iasl merged 0 errors/0 warnings/57 remarks
identical to perfect base, PM01 duplicates 0) and
`logs/phase-pon-seed.log` (**FAIL**, exit 1: invented HID `QCOM0PON`
in temp fragment copy fails the INF-bind assert).
`a71-perfect.dsl`, fragments and patches untouched.

Sources: Moorea BSP `windows_silicon_qcom_moorea@3a2f39b` (shallow
clone in `tmp/phase-pon/moorea`, removed after this lane),
Silicium-ACPI `@d95abf48088db3ee186d9c218d924fdfecd0673d` surya/a52q
DSDTs (same scratch), mainline `pm6150.dtsi` + A71 dts + PON binding/
driver under `/home/signalss/a71-mainline/`. Context re-verified:
`acpi/BTNS-AUDIT.md`, PM01 in `acpi/a71-perfect.dsl:144-171`,
PM01 equivalent in `acpi/extra-pep0.dsl:227-253`.

## Q1 — Moorea BSP INF inventory (PM01 / PEP0 bind candidates)

Perfect DSDT HIDs (quoted):

```asl
// acpi/a71-perfect.dsl:23-26  Device (PEP0) { Name (_HID, "QCOM1419") ...
// acpi/a71-perfect.dsl:144-146
Device (PM01)
{
    Name (_HID, "QCOM1430")
    Name (_UID, One)
    Alias (\_SB.PSUB, _SUB)
    Name (_DEP, Package (One) { \_SB.PMIC })
    Method (_STA, 0, NotSerialized) { Return (0x0B) }
    Method (_CRS, 0, NotSerialized)  // IRQ 0x201 (:151-161)
    Method (_DSM, 4, NotSerialized)  // GPIO UUID, Arg2 0/1 (:162-170)
```

Method: every `*.inf`/`*.INF` (109 files) decoded UTF-16 (BOM, else
NUL-heuristic UTF-16LE) else UTF-8; `ACPI\QCOM<code>` and
`ACPI\VEN_QCOM&DEV_<code>` extracted per INF (harness
`inf_inventory`). Every INF whose HID could bind a PM01/PEP0-class
device in the A71 DSDT:

| INF (Moorea relative path) | HID(s) in INF | Binds PM01 (`QCOM1430`)? | Binds PEP0 (`QCOM1419`)? |
|---|---|---|---|
| `Drivers/SOC/PMIC/GPIO/qcpmicgpio7150.inf` | `ACPI\QCOM1430` (`PMIO_Inst`) | **YES — only PM01 binder** | no |
| `Drivers/SOC/PowerManagement/qcpep.wp7150.inf` | `ACPI\QCOM1419` + `143B…1468,149D,149E` (TSENS/ADC/BCL rails) | no | **YES** |
| `Drivers/SOC/PowerManagement/qcpep.wd7150.inf` | same HID set as `.wp` | no | **YES** |
| `Extensions/PowerManagement/qcpepextension7150.inf` | `ACPI\VEN_QCOM&DEV_1419` | no | **YES** (extension) |
| `Drivers/SOC/PMIC/Core/qcpmic7150.inf` | `ACPI\QCOM142E`, `ACPI\QCOM14B4` | no — binds PMIC parent (`\_SB.PMIC`, PM01 `_DEP`) | no |
| `Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf` | `ACPI\QCOM142F`, `VEN_QCOM&DEV_142F` | no — binds PMAP | no |
| `Drivers/SOC/GPIO/qcgpio7150.inf` | `ACPI\QCOM140D` | no — binds GIO0/TLMM (context only) | no |
| *(no INF)* | `ACPI\ACPI0011` (BTNS, perfect:1002) | no | no — **no Moorea buttons INF** |

qcpmicgpio7150.inf self-describes as "INF file for installing the
Pmic GPIO Class Extension Driver", service `qcpmicgpio7150.sys`,
`PMIO_Inst, ACPI\QCOM1430` — a GPIO class-extension bind, matching
perfect's GPIO-UUID `_DSM`. Exhaustive term search over all 109
decoded INFs: `resin` **0**, `kpdpwr` **0**, `ACPI0011` **0**,
`power button` **0**, word-boundary `PON` **0** (substring `pon`
hits are COMPONENT etc.). Only `button` hits (2 files) are the audio
"Multi Button Headset Controller" (`qcauddev7150.inf`,
`qcauddev_ext7150.inf`), HID `QCOM1425`/`DEV_1425` — headset MBHC,
not system power buttons.

**No PON/power-button/resin INF exists in the Moorea BSP.** Caveat
stated plainly: an INF scan proves no bind *name/contract* is
declared; it does not prove a closed-source `.sys` never touches PON
registers internally. But no ACPI-visible path (HID + `_CRS`/`_DSM`)
for PON is declared in any shipped INF or ASL, and Q2/Q3 show the
ASL/DT contract that would have to expose it does not exist either.

## Q2 — Sister PM01 `_DSM` subfunctions (surya / a52q)

Both sisters carry the identical _DSM — GPIO-controller UUID only,
Arg2 0 and 1 only, nothing else (decompiled DSL, trimmed):

```asl
// surya DSDT:342-371 (PM01 :316-390, _HID "QCOM1430" :318)
// a52q  DSDT:416-445 (PM01 :390-464, _HID "QCOM0830" :392, 08xx set)
Method (_DSM, 4, NotSerialized)
{
    ...
    If ((_T_0 == ToUUID ("4f248f40-d5e2-499f-834c-27758ea1cd3f") /* GPIO Controller */))
    {
        _T_1 = ToInteger (Arg2)
        If ((_T_1 == Zero))
        {
            Return (Buffer (One) { 0x03 })
        }
        ElseIf ((_T_1 == One))
        {
            Return (Package (0x02) { Zero, One })
        }
        Else { }
        Break
    }
    Else { Return (Buffer (One) { 0x00 }) }
    Break
}
```

That is the whole subfunction surface: Arg2 0 = query (buffer
`0x03`, functions 1+2), Arg2 1 = package `{Zero, One}`, any other
Arg0 = buffer `0x00`. No Arg2 ≥ 2 branch, no second UUID, no string/
package naming PON, key, interrupt or wake routing. Whole-DSDT
search: `PON`/`resin`/`kpdpwr` = **0 hits in both** sisters (their
power/vol± keys are PMIC *GPIOs* under BTNS `ACPI0011` via PM01 —
BTNS-AUDIT.md — a wiring A71 DT contradicts, Q3). Perfect's PM01
_DSM (`a71-perfect.dsl:162-170`) is already semantically identical,
so there is no missing sister subfunction to add; inventing Arg2 2
(or a PON UUID) would have no driver on the other end — the only
binder (qcpmicgpio7150) implements the GPIO contract above.

`acpi/extra-pep0.dsl:238-252` PM01 scope repeats the same
_CRS/`_DSM` pair — also no PON entry to transfer.

## Q3 — DT PON binding proof (SPMI domain only, no GPIOs)

Re-verified locally (mainline tree, `a71-mainline/linux-mainline/`):

| Key | DT node | Interrupt | `gpios`? | Code / wake |
|---|---|---|---|---|
| Power | `pm6150_pwrkey: pwrkey` `pm6150.dtsi:49-55` under `pon@800` (`pm6150_pon`, reg `<0x800>`, `:43-47`) | `<0x0 0x8 0 IRQ_TYPE_EDGE_BOTH>` `:51` (SPMI peripheral 0x8, pin 0 = KPDPWR_N) | **absent** | `KEY_POWER`, `bias-pull-up`, debounce 15625 |
| Vol- | `pm6150_resin: resin` `pm6150.dtsi:57-63` (dtsi status disabled) | `<0x0 0x8 1 IRQ_TYPE_EDGE_BOTH>` `:59` (pin 1 = RESIN_N) | **absent** | A71 override `&pm6150_resin` status okay + `wakeup-source` + `KEY_VOLUMEDOWN`, `sm7150-samsung-a71.dts:1332-1336` |

Exhaustiveness (not just absence in the dtsi):

- Binding `Documentation/devicetree/bindings/power/reset/qcom,pon.yaml`:
  PON children `pwrkey`/`resin` `$ref` `input/qcom,pm8941-pwrkey.yaml`.
- `qcom,pm8941-pwrkey.yaml` properties are only `compatible`,
  `interrupts`, `debounce`, `bias-pull-up`, `wakeup-source`,
  `linux,code` (`:13-48`); **no `gpios` property exists** and
  `unevaluatedProperties: false` (`:64`) forbids one. `bias-pull-up`
  is described as configuring "the KPDPWR_N pin" (`:32-33`) — a PON
  peripheral pin, not a GPIO-controller line.
- Driver `drivers/input/misc/pm8941-pwrkey.c` drives PON peripheral
  registers (`PON_KPDPWR_N_SET` `:34`, `PON_RESIN_N_SET` `:35`,
  pull-up bits `:48-49`, status bits `:424-425`/`:435-436`) from the
  SPMI interrupts; the string `gpio` does not occur in the driver.
  The only `gpios` in `pm6150.dtsi` is the PM6150 GPIO controller
  node itself (`gpio@c000` `:153`) — unrelated to PON children.

Hence power/vol- have no GPIO controller+pin for any ACPI `GpioInt`
to name, on any PM01 subfunction, in any shipped Windows driver.

## Verdict per key

| Key | Windows path via PM01? | Exact missing piece |
|---|---|---|
| Power (kpdpwr, PON irq 0x8:0) | **NEGATIVE-PON-only** | No Moorea INF binds a PON/power-button HID (0/109 INFs); no sister PM01 `_DSM` subfunction exposes PON IRQs; DT/binding/driver prove SPMI-PON-only. Missing: a Windows PON-client INF+driver (new HID under PMIC `QCOM142E` or an `ACPI0011` buttons INF) consuming SPMI PON 0x8:0 — none ships in `windows_silicon_qcom_moorea@3a2f39b` |
| Vol- (resin, PON irq 0x8:1) | **NEGATIVE-PON-only** | Same missing INF/driver, consuming SPMI PON 0x8:1. No PM01 GPIO pin exists to fake (would invent hardware) |

## Integration note for merge

- `extra-pon.dsl` is comments-only: merging it (at DefinitionBlock
  level, per harness merge) adds zero namespace objects, zero
  duplicates, and cannot conflict with the pending BTNS patch.
- BTNS patch (`patches/a71-dsl-btns-complete.patch`) is the separate
  vol+ lane: PM6150L GPIO2 via PM01, bias corrected to `PullUp`.
  It must **not** grow GpioInts for power/vol- — that is this lane's
  negative finding, already documented in the BTNS patch comments.
- PON is a separate device path: it needs a new Windows driver/INF
  (BSP-owner work, HID to be assigned by that driver), after which
  an ACPI PON device (likely under `\_SB.PMIC`, not PM01-GPIO) can
  carry `_CRS` SPMI interrupts 0x8:0/0x8:1 equivalents. Until then
  Windows power-button wake on A71 is unevidenced regardless of
  BTNS/PEP0 (cf. BTNS-AUDIT.md PEP0 INTR note) — NOT semantics for
  power/vol- are unchanged (no node, no fake pin).

## Harness

`python3 scripts/test-pon-acpi.py` (stdlib): parses PM01/PEP0 HIDs
and PM01 `_DSM` from `a71-perfect.dsl`; live-decodes all INFs in the
Moorea clone (default `tmp/phase-pon/moorea`; recorded-count
fallback with WARN after scratch cleanup) asserting PM01 bind list
exactly `[qcpmicgpio7150.inf]`, PEP0 bind list, and PON terms = 0
over the scanned count; parses sister PM01 `_DSM` UUIDs/branches;
parses DT PON (irq cells, `gpios` absent in both nodes, A71 resin
override, binding without `gpios`, driver PON registers); builds
temp merged DSL (perfect snapshot + fragment before final `}` under
`tmp/phase-pon/harness-*`, auto-removed), iasl-compiles (0 errors),
asserts PM01 `_DSM`/`_CRS`/`_HID` duplicates = 0 and fragment
code-definitions = 0. `--seed` injects invented HID `QCOM0PON`
→ `frag-hid-bind` FAIL, exit 1 (`logs/phase-pon-seed.log`).
