# SEC Y771 touch emit adjudication — NEGATIVE zero-scope (phase-sectouch, DR lane)

Deliverables: `acpi/extra-sectouch.dsl` (**ZERO-SCOPE NEGATIVE: no SEC
device emitted**), `scripts/test-sectouch.py`,
`logs/phase-sectouch-harness.log`, `logs/phase-sectouch-seed.log`.
Clones lived in `tmp/phase-sectouch/` (kernel-a71@1ba7a90,
exynos9810-woa@6e2cacf1, cleaned at end); harness LIVE mode recomputes
from them, RECORDED/local-checkout fallback stated.

**Headline: pin-9 double-claim RESOLVED — it is a real double-claim in
one ACPI config, and the CY lane's NO-EMIT verdict stands.** SEC Y771
driver is re-verified FOUND (`S6SY761Touch.inf` → `ACPI\SCSY0761`), but
emitting TSC2 next to TSC1 would put two `GpioInt … Exclusive` pin-9
claimants in the single DSDT shipped to every unit. The brief's
exclusivity hypothesis fails on DT evidence: r07 fragments are
cumulative parts of ONE dtbo (not per-population dtbos), `touch=` is a
probe-time kernel gate (not overlay selection), and no `_STA`
population signal exists in merged7. Emit verdict: **NO-EMIT**.

## 1. Pin-9 claims table (every TLMM9 mention, touch context)

r07 = `sm7150-sec-a71-eur-overlay-r07.dts` @LineageOS
`android_kernel_samsung_a71` 1ba7a90fd1 (lane clone sha256
`d1a3b53f…`, byte-identical to local checkout). Mainline =
`sm7150-samsung-a71.dts` local checkout. All phandles `<0xffffffff>` in
r07 are decompiled placeholders; TLMM identity per TOUCH-AUDIT.md
symbols (se7 target `:8251`, pm6150_gpios `:8261`).

| # | Claimant | IRQ pin 9 evidence | Reset | Final r07/mainline state |
|---|---|---|---|---|
| 1 | ST FTS `st,fts` @0x49 | r07 frag35 `interrupts=<0x9 0x2008>` :2880, `st,irq-gpio=<tlmm 9 0x2008>` :2887; mainline `st,stmfts` `interrupts=<9 IRQ_TYPE_LEVEL_LOW>` :1785 | TLMM8: r07 `st,reset-gpio 0x8 0x0` :2888; mainline `<&tlmm 8 GPIO_ACTIVE_HIGH>` :1786 | enabled (no `status` in frag35 node = DT default okay) |
| 2 | Synaptics DSX `synaptics,dsx-i2c` @0x20 | r07 frag35 `interrupts=<0x9 0x2008>` :2899, `synaptics,irq-gpio 9 0x2008` :2910 | TLMM8 :2911 | enabled (default okay) |
| 3 | Imagis `imagis,ist40xx-ts` @0x50 | r07 frag88 `imagis,irq-gpio=<tlmm 9 0x0>` :4749 | none | **disabled** frag147 :7912-7914 |
| 4 | Melfas `melfas,mms_ts` @0x48 | r07 frag88 `melfas,irq-gpio=<tlmm 9 0x0>` :4772 | none | **disabled** frag147 :7916-7918 |
| 5 | **SEC Y771 `sec,sec_ts` @0x48** | r07 frag88 `interrupts=<0x9 0x0>` :4798, `sec,irq_gpio=<tlmm 9 0x2008>` :4803, `sec,irq_type=<0x2008>` :4805; mainline `samsung,s6sy761` `interrupts=<9 IRQ_TYPE_LEVEL_LOW>` :1805; pinctrl `pins="gpio9"` :1388 (`ts_sec_default`, comment :1386 "sec_ts irq on gpio9") | **none** (no reset-gpio/reset-gpios prop in r07 :4793-4824 or mainline :1801-1809) | `status="ok"` frag88 :4794 **and** frag147 :7920-7922 |
| 6 | ACPI ST TSC1 `STFT556A` (merged7) | `GpioInt (Level, ActiveLow, Exclusive, PullUp …) { 0x0009 }` merged7:799-804 (from `extra-touchwin.dsl`:91-96) | `GpioIo` pin 8 :809-814 | present in merged7 (DQ lane transplant :780-781) |
| 7 | ACPI SEC TSC2 (hypothetical) | Would be `GpioInt (Level, ActiveLow, Exclusive …) { 0x0009 }` on `\\_SB.GIO0`, `I2cSerialBusV2 0x0048` on `\\_SB.I2C8`, no reset GpioIo | none (DT-exact) | **NOT emitted** — second Exclusive pin-9 claimant vs #6 |

Mainline co-enablement: `touchscreen@49` :1781-1792 and
`touchscreen@48` :1801-1809 both sit enabled under one `&i2c7`, with
comment :1798-1799 "per-unit alternate … absent IC NACKs probe".
Non-touch TLMM9-context noise excluded: r07 `qcom,platform-reset-gpio
0x9` panel lines (different phandle family, not touch IRQ) and mainline
`pins="gpio8","gpio9"` :1380 (ST pinctrl state, same #1 net).

## 2. Overlay exclusivity proof — NOT exclusive (hypothesis refuted)

1. **One dtbo, cumulative fragments.** `__symbols__` r07:8251:
   `qupv3_se7_i2c = "/fragment@35:target:0", "/fragment@88:target:0",
   "/fragment@147:target:0"` — all three fragments overlay the SAME SE7
   node in a single dtbo application. Frag147 disabling Imagis/Melfas
   only makes sense cumulatively within that one application.
   (frag88 hit at r07:8884 is `__local_fixups__` pinctrl fixup, not a
   second overlay.)
2. **Final merged state enables 3 populations.** frag35 adds ST+Syn
   (no per-node status ⇒ okay), frag88 adds Imagis+Melfas+SEC (all
   `status="ok"`), frag147 disables Imagis/Melfas and re-asserts SEC
   `ok`. Final: ST ✅, Synaptics ✅, SEC ✅, Imagis/Melfas ❌.
3. **`touch=` is a driver probe gate, not dtbo selection.** Kernel
   clone: `include/linux/input.h:546-614` — `active_tp_setup` +
   `__setup("touch",…)` :569 register the cmdline string;
   `check_assigned_tp` :571 matches node `compatible` against it, else
   falls back to parent `qcom,i2c-touch-active` (r07:2873 `"st,fts"`).
   ST gates at `fts.c:138` setup / `:4448` probe call; Synaptics at
   `synaptics_dsx_i2c.c:57` / `:483`. **SEC has zero
   `check_assigned` hits** in `sec_ts/` — `sec_ts_probe`
   (`y771/sec_ts.c:2617`) powers the chip, reads device ID (:2775),
   and simply fails I2C reads on non-SEC units (PHASE3B.md:111-127).
4. **Why Linux survives co-enablement but ACPI would not.** DT drivers
   probe sequentially and release the IRQ on failure; gated drivers
   never request it on the wrong unit. Windows ACPI PnP allocates
   `Exclusive` GPIO resources per device at start — before any
   chip-ID probe can fail clean. With TSC1+TSC2 both Exclusive pin 9,
   the loser gets a resource conflict regardless of which IC is
   populated; enumeration order (merge recipe puts TSC1 first) would
   silently pick ST on every unit, including SEC units — i.e. emit
   would not even deliver SEC touch. No traced arbiter exists:
   Silicium-ACPI 27 DSDTs carry 11 single-TSC1 devices, `_CID` count 0,
   all Exclusive (CY census); merged7's own `GpioInt`s are all
   Exclusive/ExclusiveAndWake (Shared appears only for GIC
   `Interrupt` resources :175/:286/:568-576, never GpioInt).
5. **No `_STA` escape hatch.** merged7 defines no `\\_SB.SOID` /
   `\\PLST` assignment (dead surrogate branches noted :1498-1499,
   :2935-2937; SOID stays 0xFFFFFFFF). `touch=` has no traced ACPI
   field mapping board-ID → touch population. Gating via invented
   SOID values is forbidden by project rules.
6. **`_CID` probe-all impossible:** one `_CRS` I2C address reaches one
   IC (SEC 0x48 ≠ ST 0x49); a single-device dual-HID form needs two
   serial-bus descriptors claiming the same pin anyway.

## 3. SEC driver re-verification (CY quotes checked in clone)

- `ntdevlabs/exynos9810-woa` @6e2cacf15f6b (matches CY citation):
  `drivers/S6SY761Touch/S6SY761Touch.inf` — `Class=HIDClass`,
  `%DeviceDesc%=…, ACPI\SCSY0761`, `AddService=S6SY761Touch…`,
  `KmdfService=S6SY761Touch` (KMDF 1.15), `UpperFilters=mshidkmdf`,
  SPB transport. Driver consumes interrupt/connection resources from
  the translated list (`Device.c` CmResourceTypeInterrupt/Connection).
- README: "**Not deployed or hardware-qualified**" — retained v24
  baseline, unsigned catalog. Unblock artifact (2) from CY stands.
- Only traced Windows construct: Star2Lte `Dsdt.asl:222` TSP0 —
  `_HID "SCSY0761"`, `I2cSerialBusV2 0x0048` on `\\_SB.I2C0`,
  `Interrupt (…, Level, ActiveLow, Exclusive) { 76 }`, MMIO window.
  Exynos9810 GIC form; A71 adaptation to `GpioInt`/`\\_SB.I2C8` would
  itself be synthesis (acceptable only atop a traced sharing model).
- No-reset form confirmed both sides: DT has no SEC reset prop
  (table row 5); hypothetical TSC2 `_CRS` would carry **no** reset
  `GpioIo` (unlike ST TSC1 pin 8). Harness asserts this DT truth even
  though the device is not emitted.

## 4. Emit verdict + exact unblock artifacts

**NO-EMIT (zero-scope).** CY blocker condition (1) — traced pin-9
sharing/probe-all precedent — remains unmet, and this lane adds the
positive proof that the DT config it must live in is co-enabled, not
exclusive. Exact unblock, either:
(a) traced shipped WoA DSDT (or MS doc + on-device proof) with two
Shared-`GpioInt` same-pin serial-bus devices whose drivers probe-fail
clean — noting BOTH TSC1 and TSC2 would need Shared (an Exclusive +
Shared pair still conflicts), which retires the CY sister-verbatim
TSC1 form and needs its own justification; or (b) a traced ACPI
population signal (SOID/board-ID assignment source for A71 touch
variants) to `_STA`-gate exactly one TSC device per unit.
Plus CY condition (2): hardware-qualified signed S6SY761Touch
deployment proven on an SEC-population A71.

## 5. merged7/8 integration

DQ merge7 lane landed mid-run: `acpi/merged7/a71-merged7.dsl`
(3564 lines, sha256 `315e300a…` at audit time; base merged6
`428b5937…` per its header :2) already transplants CY TSC1
(:780-830, ST @0x49 only). **This fragment is a merge7 no-op: merged7
recheck = correct as-is re SEC; nothing to transplant.** `acpi/merged6/`
was absent at audit time (parallel-lane restructure) — harness
snapshot rule: merged7 preferred, merged6 fallback (then temp-merge
transplants touchwin before IC10). A future positive SEC device would
be a **merge8** item only after §4 unblocks land, as a rewritten
positive fragment (TSC2 SCSY0761 0x48/I2C8/pin9/no-reset) + TSC1
sharing change if route (a).

## 6. Consequence

SEC-population units keep **no Windows touch** under merged7 (TSC1
probe NACKs @0x49, fails clean). Population distribution is
**unknown**: no scoped source gives shipment shares — hakios exercised
SEC on their unit (INVENTORY.md:38-41), r07 DT fallback default is
`"st,fts"` (bootloader-less fallback, not a census), mainline models
ST primary + SEC alternate. Do not claim SEC = majority (or minority)
from this evidence. HIGH usability severity as CY recorded
(keys/USB-HID only on SEC units); not a boot risk.

## 7. Harness

`python3 scripts/test-sectouch.py` (stdlib): LIVE r07 parse
(sec/st/syn addr-irq-reset, frag147 states, single-dtbo symbols,
all touch pin9 claims) + mainline parse; kernel-clone `touch=` gate
recompute (input.h/ST/Syn calls, SEC 0 hits); SEC INF + TSP0 + README
recompute from exynos clone; fragment zero-device assert; touchwin
TSC1 unchanged tuple; base pin-9 claimants == [TSC1]; SOID/PLST
absence; audit tokens; temp merge (snapshot base + sectouch, +
touchwin if base lacks TSC1) iasl 0 errors, TSC1×1/TSC2×0/SCSY0761×0,
Exclusive-pin9 claimants == [TSC1]. RECORDED fallbacks stated when
clones/local DT absent post-cleanup. `--seed` injects TSC2 SCSY0761
@0x49 (FTS addr collision, Exclusive pin 9) into a temp copy →
`frag-negative`/`frag-sec-addr`/`pin9-double-claim` FAIL, exit 1
(`logs/phase-sectouch-seed.log`).
