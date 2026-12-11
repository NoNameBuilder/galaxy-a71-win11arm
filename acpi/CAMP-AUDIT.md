# CAMP-AUDIT — IRQ-491 adjudication (validator v8, merged7)

## Verdict

**Checker mapping/input bug. ACPI is correct; no DSL change.** Fragment
`acpi/extra-campfix.dsl` is therefore NEGATIVE (zero-scope, comment-only).

ACPI 491 = SPI 459 is the CPAS interrupt of the stock
`qcom,cam-cpas@ac40000` node. Mainline `sm7150.dtsi` has no CPAS node at
all, and the checker's stock auto-default never parses
`sdmmagpie-camera.dtsi` (its `#include` inside `sdmmagpie.dtsi` is not
followed), so check 5e builds `expected={492,493}` from mainline CCI
nodes only and reports 491 as "extra". Merely adding the camera file is
*not* a sufficient checker fix: 5e's any-reg-base matching then drags
in `cam_vfe0`/`cam_vfe1` (SPI 465/467) via their shared secondary
`0xAC42000` reg entry and the FAIL flips to "missing 497, 499"
(proved in `logs/phase-camp-validator-stockcamera.log`). The full
checker fix spec is at the end; no checker edit is made by this lane.

This is the "DT drift (checker reads wrong dtsi)" case of the brief,
with one extra twist (secondary-reg matching) documented below.

## GSI mapping (checker source)

`scripts/check-acpi.py`:

- Docstring :5 — "DSL Interrupt() numbers vs DTS GIC_SPI/GIC_PPI
  (ACPI = SPI+32)".
- `direct_gic()` :1085 — `acpi = e["num"] + 32` for `gic-spi` entries.
- 5c table build :949 — same `e["num"] + 32` for `GIC_SPI`.
- FAIL emission :1160-1163 — `extra … ACPI={extra} SPI={[x-32 …]}`.

So **491 = SPI 459**, 492 = SPI 460, 493 = SPI 461. No PDC involvement
(491 is not in `pdc_acpi`; 5b is clean). Stock numeric form
`<0 459 0>` parses in the checker as kind `gic-spi` num 459
(`parse_dt_nodes` :293-295, first cell 0 = SPI); flags 0 =
`IRQ_TYPE_NONE`, which 5e ignores (kind/num only) and 5c leaves
unverified (WARN, not FAIL).

## ACPI side (merged7, identical set in merged6)

`acpi/merged7/a71-merged7.dsl`:

| Line | Item |
|---|---|
| 3082 `Device (CAMP)` | `\_SB.CAMP`, `_HID "QCOM1435"` :3085 |
| 3097-3100 | `Memory32Fixed 0x0AC40000 / 0x1000` (CPAS) |
| 3101-3104 | `Memory32Fixed 0x0AC42000 / 0x5000` (CAMNOC) |
| 3105-3108 | `Memory32Fixed 0x0AC4A000 / 0x1000` (CCI0) |
| 3109-3112 | `Memory32Fixed 0x0AC4B000 / 0x1000` (CCI1) |
| 3113-3116 | `Interrupt (…, Edge, ActiveHigh, …) { 0x000001EC }` = **492** |
| 3117-3120 | `Interrupt (…, Edge, ActiveHigh, …) { 0x000001ED }` = **493** |
| 3121-3124 | `Interrupt (…, Edge, ActiveHigh, …) { 0x000001EB }` = **491** |

All three descriptors are `Edge / ActiveHigh` (order in `_CRS` is
492, 493, 491 — set semantics, order irrelevant).

Merged6 (`acpi/merged6/a71-merged6.dsl`) is identical: `Device (CAMP)`
:2938, windows :2954/:2958, `0x1EC` :2971, `0x1ED` :2975,
`0x1EB` :2979. The FAIL is pre-existing on both, as MERGE7-REPORT.md
records (identical line, validator exit 1, `logs/phase-camp-validator-default.log`:
`FAIL irq-complete extra-_SB.CAMP ACPI=[491] SPI=[459] expected-n=2
actual-gic-n=3 source-set=mainline:sm7150.dtsi nodes=[cam_cci0 …
(sm7150.dtsi:511); cam_cci1 … (sm7150.dtsi:548)]`).

The in-DSL provenance comment (merged7 :3052-3066) already states this
mapping: CPAS "IRQ SPI459 (:1047) -> ACPI 0x1EB", CCI0 SPI460,
CCI1 SPI461, sourced from the surya sister table.

## DT side

### Stock (linux-android) — the complete set

`…/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi`,
pulled in by `sdmmagpie.dtsi:3181` and again `:3318`
(`#include "sdmmagpie-camera.dtsi"`):

| Node | Reg (first entry underlined) | Interrupts | → ACPI |
|---|---|---|---|
| `qcom,cam-cpas@ac40000` :1036 | `<0xac40000 0x1000>`, `<0xac42000 0x6000>` :1043-1044 (`cam_cpas_top`, `cam_camnoc`) | `<0 459 0>` :1047, names `"cpas_camnoc"` :1046 | **491** |
| `cam_cci0: qcom,cci@ac4a000` :146 | `<0xac4a000 0x1000>` :151 | `<0 460 0>` :155 | **492** |
| `cam_cci1: qcom,cci@ac4b000` :241 | `<0xac4b000 0x1000>` :246 | `<0 461 0>` :250 | **493** |
| `cam_vfe0: qcom,vfe0@acaf000` :592 | `<0xacaf000 0x5200>`, `<0xac42000 0x6000>` :596-597 (`ife`, `cam_camnoc`) | `<0 465 0>` :600 | 497 — **not CAMP** |
| `cam_vfe1: qcom,vfe1@acb6000` :665 | `<0xacb6000 0x5200>`, `<0xac42000 0x6000>` :669-670 | `<0 467 0>` :673 | 499 — **not CAMP** |

Stock set for CAMP's windows (primary nodes) = `{459,460,461}` →
ACPI `{491,492,493}` — **exactly the ACPI set**. Flags cell is 0 on all
stock camera entries, so trigger/polarity is not decidable from stock;
ACPI `Edge/ActiveHigh` matches mainline CCI `EDGE_RISING` for
492/493 (5c PASS) and the surya sister form for 491.

### Mainline — incomplete modelling (the drift)

`/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`:

| Node | Line | Interrupts |
|---|---|---|
| `cam_cci0: cci@ac4a000` | :511, reg :516 | `<GIC_SPI 460 IRQ_TYPE_EDGE_RISING>` :517 → 492 |
| `cam_cci1: cci@ac4b000` | :548, reg :553 | `<GIC_SPI 461 IRQ_TYPE_EDGE_RISING>` :554 → 493 |
| CPAS at `0xac40000` | **absent** | no node, no `GIC_SPI 459` anywhere in the file |
| `camss: camss@acb3000` | :600 | SPIs 464/466/438/477/478/479/607/465/467/434 :625-634 — different bases, not CAMP's windows |

A71 board file `sm7150-samsung-a71.dts:23` includes `sm7150.dtsi` and
overrides nothing camera-interrupt-related (only thermal refs :527+).
So for the A71 mainline chain, **sm7150.dtsi wins and it simply does
not model CPAS**. The stock A71 overlay
(`sm7150-sec-a71-eur-overlay-r07.dts`) likewise adds no CPAS/CCI
interrupt override (only sensor `cci-device/master` refs). Inclusion
chain conclusion: stock `sdmmagpie-camera.dtsi` is authoritative for
the hardware; mainline is a subset missing the CPAS node.

## Why the checker FAILs (mechanism, with file:line)

`scripts/check-acpi.py` check 5e:

1. **Stock input never sees the camera nodes.**
   `default_stock_dts()` :683-685 lists only `sdmmagpie.dtsi` +
   `sdmmagpie-usb.dtsi`. `parse_dt_nodes()` parses file text only and
   does not follow `#include`, so the `:3181/:3318` include of
   `sdmmagpie-camera.dtsi` contributes no nodes. Probe
   (`logs/phase-camp-probe.log`): stock-default nodes at
   `0xac40000/0xac42000/0xac4a000/0xac4b000` = **none**, so
   `stock_expected` is empty and :1118-1124 falls back to mainline.
2. **Mainline expected set = {492, 493}.** CAMP bases
   `{0xAC40000,0xAC42000,0xAC4A000,0xAC4B000}` match only the two CCI
   nodes (probe log). Actual (minus PDC) = `{491,492,493}` →
   `extra=[491]` FAIL :1160-1163. This is precisely the merged6/7
   baseline FAIL — external DT/checker-input drift (the CCI nodes
   gained `interrupts` in mainline after the MERGE6-era run, turning
   a SKIP/WARN into an exact-set FAIL), not a merged7 DSL defect.
3. **Naive fix regresses differently (secondary-reg drag).**
   5e matches nodes by *any* reg base (:1105-1112 over `by_addr`,
   built at :252-272 from unit address **and every reg entry**).
   With `sdmmagpie-camera.dtsi` supplied as `--stock-dts`, CAMP's
   `0xAC42000` window also matches `cam_vfe0`/`cam_vfe1`, whose
   *second* reg entry is the shared `cam_camnoc` window
   (`:596-597/:669-670`). Expected becomes
   `{491,492,493,497,499}` →
   `FAIL … missing-_SB.CAMP ACPI=[497, 499] … source-set=stock:sdmmagpie-camera.dtsi`
   (`logs/phase-camp-validator-stockcamera.log`, also
   `-stock3.log`). The v8 split refinement (`split_gic` :1051-1078)
   does not rescue this: it partitions one node's IRQs across its
   own named windows, but VFE0/1 are *separate* nodes whose primary
   window is not in CAMP at all.

## ACPI vs DT table (summary)

| ACPI _CRS window | ACPI IRQ | Stock DT node @ window (primary) | Stock SPI → ACPI | Mainline node | Mainline SPI → ACPI |
|---|---|---|---|---|---|
| 0xAC40000 | — (see CPAS row) | `qcom,cam-cpas@ac40000` | 459 → **491** | *(none)* | — |
| 0xAC42000 | — | CPAS reg2 `cam_camnoc` (also VFE0/1 reg2, shared) | (CPAS's 459) | *(none)* | — |
| 0xAC4A000 | — | `cam_cci0` | 460 → **492** | `cam_cci0` | 460 → 492 |
| 0xAC4B000 | — | `cam_cci1` | 461 → **493** | `cam_cci1` | 461 → 493 |
| (interrupts) | **491, 492, 493** all `Edge/ActiveHigh` | set {459,460,461} | **exact match** | set {460,461} | 491 missing from model |

## Checker fix spec (deliverable only — no checker edit in this lane)

1. **Stock inputs:** add `sdmmagpie-camera.dtsi` to the
   `default_stock_dts()` candidate list (`check-acpi.py:683-685`), or
   generally follow quoted `#include "*.dtsi"` one level when parsing
   stock files. Alone this flips the CAMP FAIL from
   `extra 491` to `missing 497,499` (step 3 below) — must land with (2).
2. **5e primary-window matching:** when building the matched-node pool
   for a DSL device (:1105-1112), a DT node should count only if at
   least one DSL base equals the node's **first reg entry address**
   (equivalently its unit-address name when present). Nodes matched
   solely through a later/shared reg entry (VFE0/1 through
   `0xAC42000 = reg[1]`) are excluded from the expected union.
   Fallback: if this empties the pool for a device that previously
   matched, keep the current any-reg behaviour for that device (no
   new SKIP/FAIL regressions elsewhere). Expected result for CAMP:
   stock pool = {CPAS (first 0xAC40000), CCI0, CCI1} → expected
   `{491,492,493}` → `PASS irq-complete _SB.CAMP exact gic-n=3
   source-set=stock:sdmmagpie-camera.dtsi`.
3. Optional consistency: apply the same primary-window rule in 5c
   (:934-942) so its per-device narrative matches 5e (5c is WARN-only
   here and uses mainline nodes; not required to clear the FAIL).
4. Alternative/complementary: when mainline eventually gains a CPAS
   node at `0xAC40000` with SPI 459, the mainline fallback would pass
   without (1); (2) is still needed for the stock path.

Acceptance for the checker lane: default-mode run on
`acpi/merged7/a71-merged7.dsl` (and merged6) exits 0 with
`PASS irq-complete _SB.CAMP exact gic-n=3`, and no other device's
5e verdict changes (compare FAIL/WARN sets before/after).

## Deliverables of this lane

- `acpi/extra-campfix.dsl` — NEGATIVE zero-scope comment-only fragment
  (no CAMP change; correct set stays {491,492,493}).
- `scripts/test-camp.py` — stdlib harness: parses merged7 CAMP IRQs +
  windows, parses mainline/stock DT camera interrupts by regex,
  asserts the verdict condition (ACPI == stock-primary set; mainline
  lacks 459; any-reg stock union includes 497/499), compiles the
  fragment (wrapped in a scratch `DefinitionBlock`, since a
  comment-only file cannot iasl standalone) when `iasl` is present,
  and self-checks the seed (flipped IRQ in a scratch DSL copy must
  fail the verdict assert). Scratch `tmp/phase-camp/` only, removed
  on exit.
- Logs: `logs/phase-camp-*.log` (probe of checker parsers, default
  validator FAIL, stock-camera validator runs, harness run).

No merged8 build, no device ops, no git ops, no checker edit.
