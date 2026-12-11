# SDC1 microSD slot — ACPI completeness audit (host-only)

Lane DJ. Deliverables: `acpi/extra-sdslot.dsl` (comment-only NEGATIVE,
zero-scope), `scripts/test-sdslot-acpi.py`, this file,
`logs/phase-sdslot-*.log`. No DSL edited. Scratch clones in
`tmp/phase-sdslot/` removed at lane end (recreate below).

## Verdict: NEGATIVE — no SDC1 device for A71 (proven)

The brief hypothesized `SDC1 = 0x8804000 slot, SDC2 = 0x8800000 eMMC`.
All three DT sources + both sister DSDTs disprove it: the addresses
and names are inverted. **The microSD slot controller is SDC2**
(`QCOM2466` @ `0x8804000`), already present and complete in
merged5/merged6. **SDC1 is the SDCC1 eMMC host** (`QCOM24BF`
@ `0x7C4000`), disabled/absent on A71, which ships no eMMC
(UFS0 is the boot device). No fragment device is emitted;
`extra-sdslot.dsl` documents the negative in-source.

## Exact device map (SM7150 / A71)

| ACPI | DT node | MMIO | IRQs (SPI → ACPI) | Populated media | A71 state |
|---|---|---|---|---|---|
| `\_SB.SDC1` `QCOM24BF` UID0 | `sdhc_1: sdhci@7c4000` (SDCC1) | `0x7C4000/0x1000` (+cmdq `0x7C5000`, ice `0x7C8000/0x8000` stock) | SPI641/644 → 673/676 | eMMC (8-bit, HS400, nonremovable) | **ABSENT**: stock r07 final `status=disabled`; no eMMC chip |
| `\_SB.SDC2` `QCOM2466` UID1 | `sdhc2/sdhc_2: mmc/sdhci@8804000` (SDCC2) | `0x8804000/0x1000` | SPI204/222 → 236/254 | microSD slot (4-bit, SDR12–SDR104) | **PRESENT** in merged5/6, complete (below) |
| `\_SB.UFS0` `QCOM24A5` | `ufshc@1d84000` | `0x1D84000/0x14000` | SPI265 → 297 | UFS 2.1 boot storage ×1 lane | PRESENT (separate lane) |

No DT node exists at `0x8800000` in mainline dtsi, board dts, stock
base DTB, or r07 overlay (harness `dt-no-8800000`: 0 hits). ACPI IRQ
= GIC_SPI + 32 (project convention, `acpi/AUDIT.md`).

## DT trace

**SDCC1 (`sdhc_1`, eMMC host — absent on A71):**
- Mainline `sm7150.dtsi:480-482`: stub-only placeholder (`reg
  <0 0x7c4000 0 0x400>`, no `compatible`, no `interrupts`, no
  clocks/status) inside the stock-symbol stub block — exists so
  r07 overlay symbols resolve (`DEVICE-GAP-AUDIT.md` SDC1 row).
- Stock base DTB (`stock-a71.dts:3608-3637`): full eMMC node,
  `compatible "qcom,sdhci-msm-v5"`, hc/cmdq/ice windows, IRQs
  `0x281/0x284` = SPI641/644, `qcom,bus-width <8>`, HS400 modes,
  `qcom,nonremovable`, `status = "disabled"`.
- Stock r07 overlay: `fragment@32` (:2824) sets supplies +
  `status = "ok"` on `sdhc_1` (symbol :8232), but the later
  `fragment@103` (:5794) sets `status = "disabled"` — final
  merged state disabled. Harness asserts both fragments + symbol
  mapping (`dt-r07-sdhc1-final-disabled`).

**SDCC2 (`sdhc2`/`sdhc_2`, the slot):**
- Mainline `sm7150.dtsi:2007-2033`: `mmc@8804000`, reg
  `0x08804000/0x1000`, SPI204 `hc_irq` / SPI222 `pwr_irq` (Level),
  GCC_SDCC2 clocks, `status = "disabled"` in dtsi.
- Board `sm7150-samsung-a71.dts:1734-1743` (`&sdhc2`): `status =
  "okay"`, `cd-gpios = <&tlmm 88 GPIO_ACTIVE_HIGH>`, `vmmc-supply =
  pm6150l_l9`, `vqmmc-supply = pm6150l_l6`, pinctrl
  `sdc2_default/sleep`. Regulators are RPMH (PM6150L) — no ACPI
  regulator device needed (cf. `acpi/POWER-AUDIT.md` gate 3).
- Stock base (`stock-a71.dts:3639-3664`): `sdhci@8804000`, reg
  `0x8804000/0x1000`, IRQs `0xCC/0xDE` = SPI204/222, bus-width 4,
  SDR12/SDR25/SDR50/DDR50/SDR104, disabled in base.
- Stock r07: `fragment@33` (:2843, symbol :8241) enables with
  `cd-gpios TLMM69 ACTIVE_HIGH(1)`, then `fragment@104` (:5802)
  overrides `cd-gpios TLMM88 flags 0` — final cd = TLMM88
  active-high (mainline comment `sm7150.dtsi:445-450` states the
  same @33→@104 sequence).

## Merged snapshot (merged5 + merged6 identical for SDC*)

- `Device (SDC1)`: **absent** in both (grep count 0; harness
  `merged5/6-sdc1-absent`). No `\STOR` name exists in either
  (sister SDC1 `_STA` guard would be unsatisfiable even if copied).
- `Device (\_SB.SDC2)` (`merged6:461-487`): `_DEP {PEP0, GIO0}`,
  `_HID "QCOM2466"`, `_UID One`, `_CCA Zero`, `_SUB` alias,
  `_CRS`: `Memory32Fixed 0x08804000/0x1000`, `Interrupt 236`,
  `Interrupt 254` (both Level/ActiveHigh/Exclusive),
  `GpioInt(Edge, ActiveHigh, Exclusive, PullDefault, \_SB.GIO0)
  {88}`. No `_DIS` (dropped per USB-SDC lane).
- Augments already merged: `Scope(\_SB.SDC2)` `_PRS/_SRS` stub
  (`extra-usb-sdc-fix`, merged6:1490) and `_CID "PNP0D40"`
  (`extra-storage`, merged6:1532). Harness asserts all
  (`merged6-sdc2-shape/irqs/cid`, `_CRS ⊆ DT`).

Card-detect handling is therefore complete: DT `cd-gpios TLMM88
ACTIVE_HIGH` ↔ ACPI `GpioInt {88}` Edge/ActiveHigh. SDCC1/eMMC is
`qcom,nonremovable` — no card-detect GPIO exists to express.

## Sister shape (Silicium-ACPI @d95abf4, live-verified pre-cleanup)

surya (`:150-204` SDC1, `:206-260` SDC2) and a52q (`:186-240`,
`:242-296`) are byte-identical except SDC2 GpioInt pin/pull
(surya pin 128 PullNone + GpioIo 69; a52q pin 192 PullUp + GpioIo
69 — sister-board pins, superseded by A71-traced TLMM88):

- SDC1: `_HID "QCOM24BF"`, `_UID Zero`, `_DEP {PEP0}`, `_CRS`
  `0x007C4000/0x1000` + `Interrupt 0x2A1` (673 = SPI641+32, exact
  stock `hc_irq`), child `Device (EMMC)` (`_ADR 8`, `_RMV Zero`),
  `_STA` returns `0x0F` only when `\STOR == 2` (sister default
  `STOR = 0xABCABCAB`) — an eMMC-SKU topology selector for boards
  that populate SDCC1. Empty `_DIS`. A71 populates neither eMMC
  nor `STOR`: copying = fabricated host + dead `_STA`.
- SDC2: `_HID "QCOM2466"`, `_UID One`, `0x08804000/0x1000` + IRQ
  `0xEC` only (A71 keeps DT-traced `+254`). Confirms slot = SDC2.

## INF bind (Moorea BSP @3a2f39b, decoded this lane, LIVE)

109 INFs (UTF-16/UTF-8 decode), 0 hits for `QCOM24BF`, `24BF`,
`QCOM2466`, `2466`, `PNP0D40`, `SDHC`, `sdhci-msm` (and
`QCOM24A5`). **There is no shared SDHC INF binding SDC1 vs SDC2 by
`_UID`/`_SUB`** — neither HID has any vendor INF in the BSP.
SDC2's proven Windows path is the inbox SDA driver via
`_CID PNP0D40` (Microsoft Learn contract + Windows-driver-samples
`sdhc.inx` model `ACPI\PNP0D40`), already in merged via
`extra-storage.dsl` (`STORAGE-AUDIT.md`). SDC1: no INF + no
hardware → nothing to align a fragment to.

Fallback (stated): after clone cleanup the harness uses recorded
counts (`RECORDED_INF`: 109 INFs, 0 hits — `STORAGE-AUDIT.md` row 1,
re-verified LIVE this lane) and embedded sister constants; mode is
printed (`LIVE` vs `RECORDED-FALLBACK`). Post-cleanup rerun:
`logs/phase-sdslot-harness-postcleanup.log`.

## Consequence

No SDC1 in Windows on A71 is **correct**, not a gap: there is no
eMMC to enumerate (UFS0 boots Windows). Removable microSD storage
rides SDC2, whose ACPI is complete (MMIO/IRQ/cd-GpioInt/`_CID`/
`_PRS/_SRS` all DT-traced and merged). Remaining SDC2 risk is
driver-level only — whether inbox `sdhc.sys` tolerates MSM SDCC
(v5 core/HC register split, RPMH clocks) needs a device test; no
ACPI change can fix or worsen that (`STORAGE-AUDIT.md`).

## merged7 integration

None. Do **not** add `Device (SDC1)` in merged7. `extra-sdslot.dsl`
is comment-only; inserting it is a no-op (harness temp-compiles
merged6 + fragment: iasl 0 errors / 0 warnings / 0 dups). Keep it
in-tree as the negative proof so the SLOT question does not
reopen. `DEVICE-GAP-AUDIT.md` SDC1 `A71-HARDWARE-ABSENT` row stands.

## Harness + recreate

```sh
python3 scripts/test-sdslot-acpi.py            # PASS, exit 0 (34 asserts)
python3 scripts/test-sdslot-acpi.py --seed     # IRQ 236->237 temp copy -> FAIL, exit 1
git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-sdslot/Silicium-ACPI
git -C tmp/phase-sdslot/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d
git clone --depth 1 https://github.com/Project-Aloha/windows_silicon_qcom_moorea tmp/phase-sdslot/moorea
git -C tmp/phase-sdslot/moorea checkout 3a2f39bc612f648c1e12c6dfa38821229b0e95c7
```

Logs: `logs/phase-sdslot-harness.log` (LIVE PASS),
`logs/phase-sdslot-seed.log` (seed FAIL),
`logs/phase-sdslot-harness-postcleanup.log` (fallback PASS).
