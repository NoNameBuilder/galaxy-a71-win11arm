# GPU0 `_CRS` / `_DOD` completion audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope (proposed patch only, no base files edited):
`patches/a71-dsl-gpu0-crs.patch` (unified diff vs `acpi/a71-perfect.dsl`)
+ `scripts/test-gpu0-crs.py` + this audit. Host-only, no device.
`acpi/a71-perfect.dsl`, `acpi/extra-gpu.dsl`, and FD files untouched.

## Verdict

Patch adds exactly two objects inside `\_SB.GPU0`, after `MON0`:

1. `_CRS` with one traced MDSS window + one traced IRQ:
   `Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)` and
   `Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }`.
2. `_DOD` stub: `Name (_DOD, Package (0x01) { Zero })`, marked `TODO`.

No `_DEP`, no `GpioIo`/`GpioInt`, no other sister window/IRQ, no
`AVS0`. GPU acceleration is not claimed; this completes the resource
shape only. The other 14 DT mdss regs, the other 9 sister windows,
mdss-local IRQs, and panel GPIOs are deferred (tables below).

Proof: `python3 scripts/test-gpu0-crs.py` → `logs/phase-gpu0crs-harness.log`
(**PASS**, exit 0). External seed (`--patch tmp/phase-gpu0crs/seed.patch`,
MMIO base `0x0AE00000 + 0x1000`) → `logs/phase-gpu0crs-seed.log` (**FAIL**,
exit 1). Sister/DT extracts: `logs/phase-gpu0crs-probe.log`.

Sources (line numbers as read for this audit):

- **surya / a52q** = Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d,
  cloned to `tmp/phase-gpu0crs/Silicium-ACPI/` this lane (scratch,
  removed after; the harness re-clones automatically if absent)
- **dtsi** = `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`
  (mdss subtree lines 1569–1846)
- **a71dts** = same dir, `sm7150-samsung-a71.dts`; r07 panel cells per
  `acpi/DISPLAY-AUDIT.md:134-136`
- **perfect** = `acpi/a71-perfect.dsl` (GPU0 at :709–720, MMU1 already
  present at :378); **extra-gpu** = `acpi/extra-gpu.dsl` (read-only)

## Sister GPU0 evidence (both sisters, identical shapes)

surya GPU0 header + `_DEP` + `_CRS` open (surya:30018–30061; a52q
mirror at 41603–41646, HID `QCOM083A` SM7125 value):

```asl
Device (GPU0)
{
    Name (_HID, "QCOM143A")              // a52q: "QCOM083A"
    Alias (\_SB.PSUB, _SUB)
    Name (_UID, Zero)
    Name (_CLS, 0x0003000000000000)      // decompiler integer form
    Name (_HRV, 0x7C)
    Device (MON0) { Method (_ADR, 0, NotSerialized) { Return (Zero) } }

    Name (_DEP, Package (0x0A)           // surya:30033-30045
    {
        \_SB.MMU0, \_SB.MMU1, \_SB.IMM0, \_SB.IMM1, \_SB.PEP0,
        \_SB.PMIC, \_SB.PILC, \_SB.RPEN, \_SB.TREE, \_SB.SCM0
    })
    Method (_CRS, 0, NotSerialized) {    // surya:30046-30110 (ABUF)
        Name (ABUF, ResourceTemplate ()
        {
            Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)   // :30050-53
            Memory32Fixed (ReadWrite, 0x088E0000, 0x000F4000)   // :30054-57
            Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
            { 0x00000073 }                                       // :30058-61
            Memory32Fixed (ReadWrite, 0x05000000, 0x0003F010)   // GPU
            Memory32Fixed (ReadWrite, 0x05060000, 0x0003F000)   // GMU
            Interrupt (...) { 0x0000014C }                       // :30070-73
            Memory32Fixed (ReadWrite, 0x0B290000, 0x0000FFFF)   // GMU PDC
            Memory32Fixed (ReadWrite, 0x0B490000, 0x00010000)
            Memory32Fixed (ReadWrite, 0x05090000, 0x00009000)   // GPUCC
            Memory32Fixed (ReadWrite, 0x0508D000, 0x00001C00)
            Memory32Fixed (ReadWrite, 0x0C200000, 0x0000FFFF)
            Memory32Fixed (ReadWrite, 0x0AA00000, 0x00200000)
            Interrupt (...) { 0x000000CE }                       // :30098-101
            GpioIo (Shared, PullUp, 0x0000, 0x0000, IoRestrictionNone,
                "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
                { 0x0021 }                                       // :30102-07
        })
        Return (ABUF)
    }
    // ... RESI method ("MDP_REGS","DISPLAY" etc.), ROE*, etc. ...
}
```

Sister `_DOD` (surya:38609–38615, a52q:49648–49654; directly under
`GPU0`, immediately before its `AVS0` child):

```asl
Name (_DOD, Package (0x01) { 0x00024321 })
Device (AVS0)
{
    Name (_ADR, 0x00024321)
    Method (_CRS, ...) { Name (RBUF, Buffer (0x02) { 0x79, 0x00 }) ... }
    Name (_DEP, Package (0x03) { \_SB.MMU0, \_SB.IMM0, \_SB.VFE0 })
}
Method (CHDV, ...) { ... "QCOM_AVStream_7150" ...
    "Qualcomm Camera AVStream Mini Driver" ... }  // surya:38633-56
```

Facts traced by the harness (both sisters): first `_CRS` window
`0x0AE00000+0x151000`; IRQs `[0x73, 0x14C, 0xCE]` all
`Level, ActiveHigh`; exactly one `GpioIo`, pin `0x21` (33) on
`\_SB.GIO0`; first `_DEP` body contains `IMM0`, no `GIO0`; `_DOD`
package `{0x00024321}` matching `AVS0._ADR`; `AVStream`/Camera strings
present; `_DOS` count in GPU0 span = 0 (file-wide `_DOS` = 0 on both).

## A71 DT mdss table — 15 regs disposition

DT source: `sm7150.dtsi` mdss subtree (`display-subsystem@ae00000`
:1569, itself an interrupt controller :1585). "Mapped" = the one
sister window in the patch. Regs 2–15 are **deferred as individual
`Memory32Fixed` entries** (no separate entries added); they fall
inside the sister span `0x0AE00000..0x0AF51000`, which the harness
asserts reg-by-reg. The span also covers gaps and a tail beyond the
last DT reg end (`0xAE96BE0`); the size is the sister value verbatim,
not recomputed from DT ends.

| # | Node (dtsi) | Reg base+size | Local IRQ | Disposition in patch |
|---|---|---|---|---|
| 1 | mdss `display-subsystem@ae00000` (:1571) | `0x0AE00000 + 0x1000` | — (see IRQ row) | **Mapped**: window base; sister window `+0x151000` |
| 2 | mdp `display-controller@ae01000` (:1594) | `0x0AE01000 + 0x8F000` | mdss `<0>` (:1613) | Deferred-individual (inside span) |
| 3 | mdp vbif (:1595) | `0x0AEB0000 + 0x2008` | — | Deferred-individual (inside span) |
| 4 | dp `displayport-controller@ae90000` (:1671) | `0x0AE90000 + 0x200` | mdss `<12>` (:1678) | Deferred-individual (inside span); node disabled, no DP on A71 |
| 5 | dp (:1672) | `0x0AE90200 + 0x200` | — | Deferred-individual (inside span) |
| 6 | dp (:1673) | `0x0AE90400 + 0x600` | — | Deferred-individual (inside span) |
| 7 | dp (:1674) | `0x0AE90A00 + 0x600` | — | Deferred-individual (inside span) |
| 8 | dp (:1675) | `0x0AE91000 + 0x600` | — | Deferred-individual (inside span) |
| 9 | dsi0 `dsi@ae94000` (:1757) | `0x0AE94000 + 0x400` | mdss `<4>` (:1760) | Deferred-individual (inside span) |
| 10 | dsi0 phy `phy@ae94400` (:1821) | `0x0AE94400 + 0x200` | — | Deferred-individual (inside span) |
| 11 | dsi0 phy lane (:1822) | `0x0AE94600 + 0x280` | — | Deferred-individual (inside span) |
| 12 | dsi0 phy pll (:1823) | `0x0AE94A00 + 0x1E0` | — | Deferred-individual (inside span) |
| 13 | dsi1 phy `phy@ae96400` (:1835) | `0x0AE96400 + 0x200` | — | Deferred-individual (inside span) |
| 14 | dsi1 phy lane (:1836) | `0x0AE96600 + 0x280` | — | Deferred-individual (inside span) |
| 15 | dsi1 phy pll (:1837) | `0x0AE96A00 + 0x1E0` | — | Deferred-individual (inside span) |

Board enables: `&mdss`/`&mdp`/`&dsi0`/`&mdss_dsi0_phy` `status =
"okay"` (a71dts:1693–1733); panel `samsung,s6e3fa9-amb667um06`
`reg = <0>` (DSI channel, not MMIO, a71dts:1706–1708).

Other sister windows deferred with the same one-window rule
(surya bases/sizes above): `0x088E0000`, `0x05000000` (GPU),
`0x05060000` (GMU; A71 DT GMU reg is `0x506A000`, GPU-AUDIT.md),
`0x0B290000`/`0x0B490000` (PDC), `0x05090000` (GPUCC), `0x0508D000`,
`0x0C200000`, `0x0AA00000`; sister IRQs `0x14C`/`0xCE` deferred with
them. Adding any needs its own DT trace; none is in this patch.

## IRQ verdict — SPI 83 → ACPI 115, Level/ActiveHigh

- DT: `interrupts = <GIC_SPI 83 IRQ_TYPE_LEVEL_HIGH>;` (dtsi:1584),
  on the mdss node itself.
- Encoding: `GIC_SPI = 0` (`include/dt-bindings/interrupt-controller/arm-gic.h:13`);
  `IRQ_TYPE_LEVEL_HIGH = 4` (`.../irq.h`, `#define IRQ_TYPE_LEVEL_HIGH 4`).
  Both asserted by the harness from the headers when present.
- ACPI conversion (project convention, SPI+32): `83 + 32 = 115 =
  0x73` — exactly the first sister `GPU0._CRS` IRQ, declared
  `Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )`.
  Level follows the DT flags cell (4 = level-high → Level +
  ActiveHigh); the sister descriptor agrees.
- mdss-local IRQs `{0 (mdp), 4 (dsi0), 12 (dp)}`
  (`interrupt-parent = <&mdss>`, `#interrupt-cells = <1>`, dtsi:1586,
  :1612–1613, :1677–1678, :1759–1760) are **not** included: sisters
  expose no mdss-local IRQ as an ACPI `Interrupt` (their only
  display IRQ is `0x73`). Deferred.

## `_DOD` verdict — stub, not copied

Sister `_DOD` returns `Package (0x01) { 0x00024321 }`. That constant
is not panel-generic: it is the `_ADR` of the `AVS0` camera AVStream
child (CHDV names "QCOM_AVStream_7150" / "Qualcomm Camera AVStream
Mini Driver", surya:38633–38656; a52q same value, `QCOM_AVStream_7180`).
Perfect has no `AVS0` (and no VFE0/IMM0 for its `_DEP`), so copying
`0x24321` would name a nonexistent child. Verdict per lane rule:
patch adds the sister-shape stub `Package (0x01) { Zero }` with a
`TODO` comment; replace `Zero` only when a real display child
(`_ADR`) is traced. Sisters define no `_DOS`; none added.

## Panel GPIO verdict — deferred, none added

Sister `_CRS` carries one `GpioIo (Shared, PullUp, ..., "\\_SB.GIO0",
...) { 0x0021 }` (pin 33). That pin is sister wiring, not an A71
panel pin, and no traced equivalence `33 ↔ TLMM11/10` exists.
A71 panel pins (none in patch):

| Pin | Function | Source |
|---|---|---|
| TLMM 11 | panel reset, `GPIO_ACTIVE_HIGH` | a71dts:1710 (+ pinctrl :1181–1186); r07 reset cell `0xB` (DISPLAY-AUDIT.md:134) |
| TLMM 10 | TE, `mdp_vsync` mux + pull-down (not plain gpio-API) | a71dts:1173–1179; r07 TE cell `0xA` |
| TLMM 69 | OCTA vddi fixed regulator enable | a71dts:776–782 |
| TLMM 64 | OCTA vddr fixed regulator enable | a71dts:784–790 |
| TLMM 66 | `ub-con-det` (r07 only) | DISPLAY-AUDIT.md:134 |

Deferred with nothing traced to attach them to (sister pattern cites
no A71 pin; rails resolve to off-SoC fixed regulators with no ACPI
regulator device on A71). Revisit only with a sister `_CRS` that
maps the A71 panel pins themselves.

## `_DEP` verdict — none added

Sister `GPU0._DEP` = `{MMU0, MMU1, IMM0, IMM1, PEP0, PMIC, PILC,
RPEN, TREE, SCM0}` (surya:30033–30045). It does **not** contain
`\_SB.GIO0`, so no GIO0 dependency is traced. Perfect has
`MMU0/MMU1/PEP0/PMIC/SCM0/GIO0` but lacks `IMM0/IMM1/PILC/RPEN/TREE`,
so the sister chain is unsatisfiable verbatim (GPU-AUDIT.md).
No subset `_DEP` invented.

## Integration / merge-order recipe

Apply in this order (lines are disjoint; order is the documented one):

1. Apply the proposed patch: `patch -p1 < patches/a71-dsl-gpu0-crs.patch`
   against `acpi/a71-perfect.dsl`. It touches only the GPU0 device
   (after `MON0`); the `_CLS Package (0x04)` line is untouched.
2. Apply `acpi/extra-gpu.dsl` in replacement form only:
   delete the GPU0 `Name (_CLS, Package (0x04) {...})` line and insert
   the fragment's `Scope (\_SB.GPU0) { Name (_CLS, Package (0x03)
   { 0x01, 0x03, 0x00 }) }` block (extra-gpu.dsl:21–24) at `\_SB`
   level before the `DefinitionBlock` close. Do **not** append the
   whole fragment: perfect already contains `MMU1` (a71-perfect.dsl:378,
   the absorbed extra-gpu device), and an appended `_CLS` redefinition
   also fails. Measured naive append: iasl Error 6074 ×2
   (`\_SB.GPU0._CLS`, `\_SB.MMU1`), 2 errors — known merge note.
3. Compile: `iasl` must report 0 errors, 0 warnings. Measured
   (harness): base-alone `0/0/57`; patched `0/0/59` (+2 remarks
   2120/2173 for the named `ABUF` object, sister shape); patch +
   replacement-form extra-gpu `0/0/58` (remark 2106 gone), GPU0 /
   MMU1 / `_CLS` each exactly once.

## Harness

`python3 scripts/test-gpu0-crs.py` (stdlib; `--dtsi/--a71dts/--base/
--patch/--extra-gpu/--surya/--a52q` overrides): parses DT mdss
subtree (15 four-cell regs asserted against the table above, SPI 83
`IRQ_TYPE_LEVEL_HIGH`, locals {0,4,12}, panel TLMM 11/10/69/64,
irq.h/arm-gic.h constants), asserts the sister facts above on both
sisters, applies the patch to a temp copy under
`tmp/phase-gpu0crs/harness/` (sources never modified), asserts
patched GPU0 = exactly one window `(0xAE00000, 0x151000)` with base
in the DT reg set and equal to the mdss base, span covering all 15
DT regs, IRQs exactly `[115]` Level/ActiveHigh in the DT ACPI IRQ
set, no GpioIo/`_DEP`/`_DOS`/`0x24321` under GPU0, `_DOD` Zero stub
with TODO, GPU0 once; compiles base/patched/merged-repl with iasl
(warnings vs base reported, must not increase); naive-append
conflict logged as MERGE-NOTE (not a FAIL) while the
replacement-form merge must compile (load-bearing); internal seed
(base `+0x1000`) must be rejected — note `0x0AE01000` is itself a DT
reg base (mdp), so DT-set membership alone would pass it; the
exact-window / mdss-base / coverage assertions reject it.

Measured: internal seed rejected (`window-exact-mismatch`,
`mmio-base-not-mdss-base`, `dt-reg-outside-window 0x0AE00000`);
external seeded run exits 1 (`logs/phase-gpu0crs-seed.log`).

Logs: `logs/phase-gpu0crs-harness.log`,
`logs/phase-gpu0crs-seed.log`, `logs/phase-gpu0crs-probe.log`.
Scratch `tmp/phase-gpu0crs/` (clone + harness copies) removed at end
of lane.
