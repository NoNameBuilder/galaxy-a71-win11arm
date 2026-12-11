# USB wake IRQs + SDC2 — traced fix audit (validator HIGH defects #1/#2)

Defects from `ACPI-CHECK.md` ranked list #1 (SDC2 `_DIS` without `_SRS`,
iasl 3141) and #2 (USB0 wake IRQs 518/520/521 unmatched). Route: **patch
primary, Scope fragment secondary** — `patches/a71-dsl-usb-sdc-fix.patch`
(drop SDC2 `_DIS` + USB0 trace comment) applied to a temp copy, then
`acpi/extra-usb-sdc-fix.dsl` (`Scope(\_SB.SDC2)` `_PRS`/`_SRS` stub)
inserted inside `\_SB`. `acpi/a71.dsl` itself untouched. Proof:
`scripts/test-usb-sdc.py` → `logs/phase-usb-sdc-harness.log`
(15 PASS / 0 FAIL, exit 0; merged AML 2851 bytes, 0 errors / 0 warnings /
19 pre-existing remarks).

## Traced values

ACPI `Interrupt()` = GIC_SPI + 32 (phase-2 convention, `acpi/AUDIT.md:26-27`).

### USB0 (`\_SB.URS0.USB0`, a71.dsl:258-274) — numbers unchanged, already correct

| ACPI | SPI | Signal | Routing in DTS | Source |
|---|---|---|---|---|
| 0xA5 = 165 | 133 | `dwc_usb3` | direct GIC, Level | sm7150.dtsi:1266 (`<intc GIC_SPI 133 …>`), name :1272 |
| 0xA2 = 162 | 130 | `pwr_event` | direct GIC, Level | sm7150.dtsi:1267, name :1272 |
| 0x206 = 518 | 486 | `ss_phy_irq` | PDC hw6, Level — a71.dsl Level ✓ | sm7150.dtsi:1271 (`<&pdc 6 IRQ_TYPE_LEVEL_HIGH>`) |
| 0x208 = 520 | 488 | `dm_hs_phy_irq` | PDC hw8, Edge — a71.dsl Edge ✓ | sm7150.dtsi:1270 (`<&pdc 8 IRQ_TYPE_EDGE_BOTH>`) |
| 0x209 = 521 | 489 | `dp_hs_phy_irq` | PDC hw9, Edge — a71.dsl Edge ✓ | sm7150.dtsi:1269 (`<&pdc 9 IRQ_TYPE_EDGE_BOTH>`) |

PDC translation: `qcom,pdc-ranges = <0 480 94>, <94 609 31>, <125 63 1>`
(sm7150.dtsi:2247), i.e. hw0→SPI480, so hw6/8/9 → SPI486/488/489.
Mainline comment states the same (sm7150.dtsi:1260-1265: stock glue IRQs
SPI489/488/486 with `qcom,use-pdc-interrupts`, routed via PDC so wakeup
works with CX off).

Stock corroboration (downstream, local android tree
`arch/arm64/boot/dts/qcom/sdmmagpie-usb.dtsi`): glue node
`interrupts = <0 489 0>, <0 130 0>, <0 486 0>, <0 488 0>` (:28) named
dp_hs/pwr/ss/dm (:29-30) with `qcom,use-pdc-interrupts` (:33); dwc3 core
child `interrupts = <0 133 0>` (:90). Same five SPIs, no others.

Sisters (Silicium-ACPI@d95abf4, shallow clone since removed; recreate:
`git clone https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-usb-sdc/Silicium-ACPI && git -C tmp/phase-usb-sdc/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d`):
surya `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:42257-42282` and a52q
`Platforms/Samsung/a52q/Decompiled/DSDT.dsl:53177-53202` carry the
identical five Interrupts (0xA5/0xA2 Shared; 0x206 Level, 0x208/0x209 Edge,
all SharedAndWake) — a71.dsl:264-273 is verbatim. Verdict: numbers are
the correct final-GIC translations of the PDC inputs; the validator
defect is a **checker false positive** — `scripts/check-acpi.py:104-108`
collects only literal `GIC_SPI`/`GIC_PPI` tokens and never parses
`<&pdc N>` refs or `qcom,pdc-ranges`, so PDC-translated SPIs read as
unmatched. `test-usb-sdc.py` parses both and passes. Wake-on-CX-off on
real A71 hardware remains unproven (host-only lane); nothing numeric
changed, so no new risk introduced vs sisters.

Omitted SPI131 (`hs_phy_irq`, ACPI 163): present only in mainline
sm7150.dtsi:1268 glue list; absent from stock glue (:28 above) and from
surya/a52q USB0 `_CRS`. Not added — adding it would be invention against
Windows sister evidence.

### SDC2 (`\_SB.SDC2`, a71.dsl:209-232) — IRQs already correct, `_DIS` dropped

| ACPI | SPI | Signal | Source |
|---|---|---|---|
| 236 (0xEC) | 204 | `hc_irq` | sm7150.dtsi:1987 (`sdhc2: mmc@8804000` interrupts) |
| 254 (0xFE) | 222 | `pwr_irq` | sm7150.dtsi:1988 |

GpioInt TLMM88 card-detect: unchanged (a71.dsl:225-227; AUDIT.md:40).
Note sisters carry only 0xEC in SDC2 `_CRS` (surya:206-249, a52q:242-288);
254 is A71-dtsi-traced, kept.

## Experiments (iasl 20251212, temp copies, all in scratch)

| Variant | Result |
|---|---|
| Baseline a71.dsl | 0 errors, **1 warning 3141** (`Device has a _DIS, missing a _SRS`), 19 remarks |
| Scope(\_SB.SDC2) + `_SRS` stub (V1) | `_SRS` in namespace (disasm ✓) but **3141 persists** — pairing check scans Device() body only |
| Scope inside \_SB + `_PRS`/`_SRS` (V7) | 3141 persists, same reason |
| Inline `_SRS` only (V3) | warning flips: `_SRS, missing a _PRS` |
| Inline `_PRS { Return(Zero) }` (V2) | **Error 6105** (`_PRS`: Buffer required) |
| Inline `_PRS { Return(_CRS()) }` + `_SRS` stub (V4) | 0/0 — viable but patch-only |
| Drop `_DIS` only (V5) | 0/0 — 1-line fix (converges with a71-perfect.dsl:454-455 choice) |
| Scope USB0 `Name(_CRS,…)` (V6a) / `Method(_CRS,…)` (V6b) | **Error 6074 both** (`Name already exists in scope (\_SB.URS0.USB0._CRS)`) |
| **Patch (drop _DIS) + fragment Scope `_PRS`/`_SRS`** | **0 errors, 0 warnings** — shipped route |

No sister ships `_SRS`/`_PRS` anywhere (grep over surya+a52q DSDT @d95abf4:
zero hits; both carry the same empty `_DIS` — surya:248, a52q:281). So
there is no traced `_SRS` body; the fragment stub is marked TODO and
`_PRS` truthfully offers only the current `_CRS` (fixed resources ⇒
rebalance can only re-apply current settings ⇒ stub ignore is a correct
no-op). No register programming fabricated.

## Route chosen + why

- **USB0 → patch only.** Scope override is impossible (6074, measured);
  sisters are monolithic decompiled DSDTs with no Scope-override pattern.
  Numbers needed no change — patch adds the trace comment above `_CRS`
  so the PDC mapping is in-source.
- **SDC2 → patch + fragment.** Pure Scope cannot clear 3141 (measured
  twice); pure patch (drop `_DIS`, no `_PRS`/`_SRS`) also compiles clean
  and matches a71-perfect.dsl. Shipped combo keeps a namespace-complete
  `_PRS`/`_SRS` pair (device remains rebalance-queryable) at zero
  warnings. Fragment **requires the patched base**; standalone on
  unpatched a71.dsl it compiles but 3141 remains — documented in the
  fragment header.

## Apply + verify

```sh
patch -p1 < patches/a71-dsl-usb-sdc-fix.patch      # or: git apply
# insert acpi/extra-usb-sdc-fix.dsl inside \_SB of the patched copy
python3 scripts/test-usb-sdc.py                    # builds temp merged copy, iasl, asserts
```

Harness asserts: patch applies context-verified; baseline control still
shows 3141; merged 0 errors/0 warnings; SDC2/USB0 IRQ sets exactly
{236,254} / {162,165,518,520,521} with every ACPI−32 in DTS GIC_SPI ∪
PDC-translated refs (file:line printed per IRQ); no `_DIS`, `_PRS`/`_SRS`
present; 0 duplicate namespace paths. Mutant check: invented ACPI-999
correctly rejected (SPI967 ∉ valid set).
