# ACPI verification harness — Galaxy A71 DSDT

Measured, not asserted. Harness: `scripts/check-acpi.py` (stdlib only).
Full run output: `logs/phase-acpi-check.log`. This lane edited no DSDT.

## Usage

```sh
python3 scripts/check-acpi.py                 # defaults: acpi/a71.dsl, auto-located DTS, Moorea if present
python3 scripts/check-acpi.py acpi/a71.dsl --strict   # exit 1 on WARN too (the 'perfect' gate)
python3 scripts/check-acpi.py <other.dsl> --dts <file-or-dir>... --patch <patch> --moorea <dir>
```

Defaults auto-located (all must exist, else pass `--dts`):

- DTS: `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`,
  `sm7150-samsung-a71.dts` (+ `sm7150-samsung-a715f.dts` if present),
  `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`
- Patch: `patches/moorea-a71-subsys.patch`
- Moorea: `tmp/phase-acpi-check/Silicium-ACPI/Silicon/Qualcomm/Moorea` (scratch clone, removed
  after this lane; recreate with
  `git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-acpi-check/Silicium-ACPI && git -C tmp/phase-acpi-check/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d`,
  shallow-cloned at exactly that commit for this report)

Checks (machine-readable `PASS`/`FAIL`/`WARN` lines; exit 1 on any `FAIL`, or any `WARN` with `--strict`):

1. `iasl` compile — errors **and warnings are hard gates** (fail if `iasl` absent); remarks = WARN.
2. Duplicate full paths (`Device`/`Name`/`Method`/`Alias`, scope-aware) in DSL.
3. `Memory32Fixed` overlaps vs each other + reserved map (INVENTORY.md stock XBL map:
   DRAM `0x80000000+`, FD `0x9FC00000+0x300000`, display reserve `0x9C000000+0x1800000`).
4. Every DSL base address in a DTS `reg` base (else `WARN addr-unmatched`; inside-range but not a base = separate WARN).
5. `Interrupt()` numbers vs DTS `GIC_SPI`/`GIC_PPI` (ACPI = SPI+32; PPIs via +16), global pool (else WARN).
6. `Name(PSUB,...)` vs `SUBSYS_<PSUB>` presence/count in the Moorea INF patch.
7. Moorea common tables: hardcoded `Address` fields + CSRT MMIO Low/High pairs, reserved-map
   collisions (FAIL), `\_SB.*` Namepath/Device-Name refs absent from DSDT (FAIL),
   bad checksums (WARN), DTS-reg-but-no-DSDT-node (WARN; APIC/GTDT exempt as GIC/timer infra).

Parser limits (honest): DTS `reg` entries containing macros are skipped, never guessed;
IRQ matching is global, not per-node; Moorea addresses come from decompiled `Address:` fields.

## Results — current `acpi/a71.dsl`

`SUMMARY pass=27 fail=12 warn=16 / RESULT FAIL`. DSDT-only portion: **1 FAIL** (iasl warning gate).
Remaining 11 FAILs are Moorea IORT refs (below), not DSDT defects.

| Check | Result | Detail |
|---|---|---|
| iasl | **FAIL** | 0 errors, **1 warning** (3141: SDC2 `_DIS` without `_SRS`, `acpi/a71.dsl:231`), 19 remarks (2120×9, 2173×9, 2106×1) |
| duplicate paths | PASS | 0 among 171 objects |
| overlap / reserved | PASS | 0 among 9 `Memory32Fixed` |
| DSL addr in DTS | PASS | 9/9 exact reg bases: GIO0 `0x3500000` (dtsi:975), MMU0 `0x15000000`, UFS0 `0x1D84000`, SDC2 `0x8804000` (dtsi reg + SPI204/222 at 1987-1988), URS0 `0xA600000`, UARD `0xA88000`, IC00 `0x880000`, IC07 `0xA84000`, IC09 `0xA8C000` |
| DSL IRQ in DTS | WARN | 91/94 matched; USB0 ACPI 518/520/521 unmatched (defect #2) |
| PSUB vs patch | PASS | `SEC07150`; `SUBSYS_SEC07150` ×5 in `patches/moorea-a71-subsys.patch` |

## Moorea common-table compatibility (Silicium-ACPI@d95abf4, `Silicon/Qualcomm/Moorea/Decompiled/`)

| Table | Hardcoded addresses / refs | vs A71 DTS+DSDT | Verdict |
|---|---|---|---|
| APIC | GICD `0x17A00000` (APIC.dsl:215); redistributors `0x17A60000`…`0x17B40000` step `0x20000` (APIC.dsl:43…) | intc reg `0x17A00000+0x10000`, `0x17A60000+0x100000` (sm7150.dtsi:830-833) — all inside | **PASS** (infra, no DSDT node expected) |
| GTDT | `0x17C20000/21000/22000` (GTDT.dsl:57,63,64); counter blocks `FF…FF` (sysreg, expected) | `timer@17c20000` (dtsi:2159), regs at dtsi:2171-2172 | **PASS** (infra) |
| DBG2 | `0xA88000`→`\_SB.UARD` (DBG2.dsl:44,48); `0xA600000`→`\_SB.URS0` (DBG2.dsl:68,81) | both nodes+addrs in A71 DSDT (a71.dsl:330,256) | PASS, **except bad checksum** (DBG2.dsl:9, should be D5) |
| FACP | Reset Register GAS `0x9020B4` EmbeddedControl (FACP.dsl:90-95); all other GAS/DSDT/FACS addrs 0 | `0x9020B4` in no DTS reg, no DSDT node | **WARN** + bad checksum (FACP.dsl:9, should be E8) |
| FACS | none (all-zero v2) | n/a | PASS |
| PPTT | none (hierarchy nodes only) | n/a | PASS |
| IORT | SMMU `0x15000000` (IORT.dsl:34); SMMU `0x05040000` (IORT.dsl:148); 15 named-component refs | `0x15000000` = MMU0 (a71.dsl:95) PASS; `0x05040000` = adreno_smmu (dtsi:1545-1548) but **no DSDT node**; present refs: GPU0, SDC2, UFS0, URS0; **11 absent** (below) | **FAIL as-is** — trim/rewrite before use |
| CSRT | only 2 MMIO pairs, both garbage: Low2/High1 = `0x100000002` (CSRT.dsl:35-36), Low`0x10004`/High`DEADF00D` (CSRT.dsl:64-65) | not physical MMIO; bad checksum (CSRT.dsl:9, should be 5F); 27 KB QRD reference table | **WARN/unfit as-is** — do not ship untrimmed |
| MCFG | ECAM `0x40000000/60000000/68000000/70000000` (4 segments) | no `pcie` node in local sm7150.dtsi (0 grep hits); none in reserved map | WARN unmatched |

**Moorea verdict: CONDITIONAL NO-GO as-is.** APIC/GTDT/DBG2/FACS/PPTT usable (DBG2 after
checksum regen). IORT needs 11 named-component nodes removed/retargeted (incl. `\_SB.USB0`
→ A71's `\_SB.URS0.USB0`) and its `0x05040000` mapping reconciled with a DSDT/GPU decision.
CSRT/FACP need checksum + garbage-field cleanup; MCFG ECAM segments need a PCIe decision.

## Ranked defect list (evidence exact)

Severity = blocker for "perfect" first, then boot-risk. Source shorthand: a71.dsl = `acpi/a71.dsl`;
dtsi = mainline `sm7150.dtsi`; IORT.dsl etc. = Moorea Decompiled above.

1. **HIGH (iasl gate) — SDC2 `_DIS` without `_SRS`.** iasl Warning 3141. a71.dsl:231
   `Method (_DIS,...)` with no `_SRS` anywhere in SDC2 (a71.dsl:209-232). Admitted in
   `acpi/AUDIT.md:3-5`. Fix in DSDT lane: add `_SRS` or drop `_DIS`.
2. **HIGH (IRQ) — USB0 wake IRQs direct-GIC, DTS is PDC-routed.** DSL ACPI 518/520/521
   (SPI 486/488/489) at a71.dsl:268-273 (surya-verbatim per `acpi/AUDIT.md:43`).
   dtsi:1260-1261: "Stock glue IRQs are SPI489/488/486 with qcom,use-pdc-interrupts";
   dtsi:1266-1271 routes only SPI 133/130 to GIC, the rest via `<&pdc 9/8/6>`.
   Harness: 3× `WARN irq-unmatched`. Wake-on-CX-off behaviour unproven/likely broken.
3. **HIGH (Moorea/name) — IORT references 11 devices absent from A71 DSDT.**
   `\_SB.JPGE` (IORT.dsl:447), `\_SB.ARPC` (:485), `\_SB.IPA` (:642), `\_SB.USBA` (:673),
   `\_SB.NPU0` (:704), `\_SB.QDSS` (:770), `\_SB.ADSP.ADCM` (:808), `\_SB.QUP` (:860),
   `\_SB.USB0` (:1012 — A71 path is `\_SB.URS0.USB0`, a71.dsl:258),
   `\_SB.GPU0.AVS0` (:1043), `\_SB.AMSS.QWLN` (:1144). Harness: 11× FAIL moorea-namepath.
4. **MED (Moorea/address) — IORT second SMMU `0x05040000` without DSDT node.**
   IORT.dsl:148; silicon exists (adreno_smmu, dtsi:1545-1548) but A71 DSDT has only MMU0
   (`acpi/AUDIT.md:38` deliberately single SMMU). GPU SMMU mapping hangs off nothing in DSDT.
5. **MED (iasl remark 2106) — GPU0 `_CLS` package length 4, only 3 required.**
   a71.dsl:410 `Package (0x04) { 0x01, 0x03, 0x00, 0x00 }`.
6. **MED (Moorea/CSRT) — garbage MMIO sentinels + bad checksum.** CSRT.dsl:35-36, 64-65 (above);
   checksum CSRT.dsl:9 (`00`, should be `5F`).
7. **MED (Moorea/FACP) — Reset Register `0x9020B4` unmatched + bad checksum.**
   FACP.dsl:90-95; checksum FACP.dsl:9 (`B0`, should be `E8`). No DTS reg contains it.
8. **LOW (Moorea) — DBG2 bad checksum** (DBG2.dsl:9 `00`, should be `D5`) despite matching content.
9. **LOW (Moorea) — MCFG ECAM ×4 unmatched** (`0x40000000/60000000/68000000/70000000`);
   no PCIe node in local dtsi to corroborate any segment.
10. **LOW (iasl remarks 2120/2173 ×18) — 9 `_CRS` methods `NotSerialized` creating named `RBUF`.**
    GIO0/MMU0/UFS0/SDC2/UARD/IC00/IC07/IC09/BTNS (e.g. a71.dsl:71-80, 326-336).
    Style/perf only; blocks a 0-remark gate.
11. **INFO (by-design absences, harness-clean but boot-relevant, from `acpi/AUDIT.md`):**
    PM01 carries no `_CRS` IRQ (AUDIT:35); no touch child on IC07 (AUDIT:54-55);
    no charger/fuel-gauge nodes (AUDIT:56-57); no WLAN/BT ACPI nodes despite the 5-line
    SUBSYS patch (AUDIT:60-61); PEP0/PMCF/CPU `_LPI` method bodies omitted (AUDIT:65-67);
    GPU0 is a placeholder with undefended bind (AUDIT:48-49). None of these is a harness
    FAIL; all block any "boots Windows" claim.

Clean areas (measured): 9/9 DSL addresses exact DTS reg bases; 0 memory overlaps incl.
reserved map; 0 duplicate paths (171 objects); PSUB↔patch consistent (SEC07150 ×5);
91/94 IRQs matched incl. all 81 SMMU-context and SDC2 SPI204/222.

## Self-test (seeded defect must FAIL — it does)

Copy of `a71.dsl` in scratch with (a) whole `GIO0` device duplicated, (b) IC00 base
`0x00880000`→`0x0BADF000`. Harness: `SUMMARY pass=25 fail=20 warn=17 / RESULT FAIL`, exit 1 —
catches 6 duplicate paths (`_SB.GIO0` lines 66+82 …), the resulting GIO0✕GIO0 overlap,
`WARN addr-unmatched IC00 0x0badf000`, and 2 iasl errors. Broken copy deleted after run;
full output in `logs/phase-acpi-check.log`.

## Acceptance criteria for 'perfect' (other lanes)

All must hold simultaneously; paste the harness+iasl output in the PR/log:

1. `python3 scripts/check-acpi.py acpi/a71.dsl --strict` → `RESULT PASS`, exit 0
   (implies: 0 iasl errors, **0 warnings, 0 remarks**, 0 duplicate paths, 0 overlaps,
   0 unmatched DSL addresses, 0 unmatched IRQs, PSUB consistent).
2. Round-trip clean: `iasl -p <tmp>/DSDT acpi/a71.dsl` (0/0/0) → `iasl -d <tmp>/DSDT.aml`
   → recompile the decompiled DSL → still 0 errors / 0 warnings / 0 remarks.
3. Moorea set actually installed alongside passes section 7 with 0 FAIL and (for `--strict`)
   0 WARN: checksums regenerated, IORT absent refs trimmed/retargeted, CSRT/FACP garbage
   fields resolved or tables dropped with a recorded decision, MCFG segments corroborated.
4. No new `UNMATCHED` addresses/IRQs introduced vs the ranked list above without a
   DTS-cited reason recorded in `acpi/AUDIT.md`.

## Validator v2: PDC parsing

Fixes ranked defect #2's validator false positive (`acpi/USB-SDC-AUDIT.md` proved numbers
518/520/521 correct). No magic numbers: checker now parses `qcom,pdc-ranges` + `<&pdc N>`
refs from the same DTS inputs, derives expected ACPI numbers, and emits `pdc-irq`
PASS/FAIL lines (new section 5b). Section 5 pool extended with PDC-translated SPIs only;
v1 tags/format/CLI/exit semantics unchanged. Logs: `logs/phase-check2-{pre,post,diff,selftest}.log`.

### Formula (derived, file:line)

`qcom,pdc-ranges` triple = `<pin_base parent_base cnt>` — read order
`drivers/irqchip/qcom-pdc.c:328-340` (local mainline tree); translation
`pin_to_hwirq(r,p) = parent_base + (p - pin_base)` (`qcom-pdc.c:47`), used for parent
fwspec at `qcom-pdc.c:299`. So for hw in `[pin_base, pin_base+cnt)`:
`SPI = parent_base + (hw - pin_base)`, `ACPI = SPI + 32` (v1 direct encoding).

Sources (`sm7150.dtsi` = `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`):

- PDC node `pdc: interrupt-controller@b220000` :2244-2251; ranges :2247
  `qcom,pdc-ranges = <0 480 94>, <94 609 31>, <125 63 1>`.
- USB node `usb0: usb_1: usb@a600000` :1242; comment :1260-1265 (hw0→SPI480).
  Direct GIC: :1266 `GIC_SPI 133`, :1267 `GIC_SPI 130`, :1268 `GIC_SPI 131`.
  PDC: :1269 `<&pdc 9>`, :1270 `<&pdc 8>`, :1271 `<&pdc 6>`.
  Names :1272-1274 (`dwc_usb3, pwr_event, hs_phy_irq, dp_hs_phy_irq, dm_hs_phy_irq, ss_phy_irq`).

| hw | Range hit | SPI = 480+(hw-0) | ACPI = SPI+32 | DSL (`acpi/a71.dsl`) | Verdict |
|---|---|---|---|---|---|
| 6 | `<0 480 94>` | 486 | 518 (0x206) `ss_phy_irq` | :268-269 Level ✓ | reproduced exact |
| 8 | `<0 480 94>` | 488 | 520 (0x208) `dm_hs_phy_irq` | :270-271 Edge ✓ | reproduced exact |
| 9 | `<0 480 94>` | 489 | 521 (0x209) `dp_hs_phy_irq` | :272-273 Edge ✓ | reproduced exact |
| direct 133 | — | 133 | 165 (0xA5) `dwc_usb3` | :264-265 ✓ | v1 pool |
| direct 130 | — | 130 | 162 (0xA2) `pwr_event` | :266-267 ✓ | v1 pool |
| direct 131 | — | 131 | 163 (0xA3) `hs_phy_irq` | absent (sisters omit too) | not required |

No discrepancy: derivation reproduces 518/520/521 exactly. `acpi/a71-perfect.dsl` same
five numbers at :488-497.

### Before/after verdict delta (pre/post, same env; Moorea dir absent — v1 scratch removed, so counts ≠ historical 27/12/16)

| DSL | Pre | Post | Delta (only IRQ section; full diff `logs/phase-check2-diff.log`) |
|---|---|---|---|
| `acpi/a71.dsl` | pass=12 fail=1 warn=6, exit 1 | pass=16 fail=1 warn=2, exit 1 | −3× WARN `irq-unmatched` USB0 518/520/521 (false positives); WARN `irq-dts` 91/94 → PASS 94/94; +3× PASS `pdc-irq`. Exit 1 remains: iasl 3141 FAIL. |
| `acpi/a71-perfect.dsl` | pass=16 fail=0 warn=11, exit 0 | pass=19 fail=0 warn=8, exit 0 | −3× WARN `irq-unmatched` (same); WARN `irq-dts` 110/116 → 113/116 (SPI602/603/353 still unmatched); +3× PASS `pdc-irq`. |

No other v1 verdict line changed on either DSL (verdict-list diff verified).

### Self-test (`scripts/test-check-acpi.py`, 12/12 PASS, exit 0)

(a) `acpi/a71.dsl`: PASS `pdc-irq` 518/520/521, no FAIL `pdc-irq`, exit 1 (pre-existing iasl FAIL).
(b) Seeded mutant `0x206`→`0x207` (518→519): FAIL `pdc-irq` "expected ACPI-518 … absent", exit 1.
(c) Seeded duplicate `Device(GIO0)`: FAIL `duplicate _SB.GIO0`, exit 1 (v1 regression). Log: `logs/phase-check2-selftest.log`.

### Remaining validator limits (listed, not done unless trivial)

- `pdc-irq` is global-pool, not per-node: expected ACPI present anywhere in DSL passes;
  it does not prove the number sits in the right device, nor compare trigger types
  (DT Level/Edge vs DSL) — USB0 trigger match above is audit-traced, not checker-enforced.
- Extra unreferenced in-range IRQ beside a correct set (e.g. added 519 alongside 518)
  is not `pdc-irq` FAIL; still WARN `irq-unmatched` in section 5. (Replacement 518→519 is caught.)
- Direct-IRQ completeness not enforced for PDC nodes (SPI131/ACPI163 absent DSL passes).
- PDC label discovery = node header label preceding `qcom,pdc-ranges` (fallback `pdc`);
  macro-containing range entries skipped, never guessed (same rule as v1 `reg`).
- GPU0 `_CLS` package-length (iasl remark 2106, defect #5): no dedicated check — listed-not-done;
  already visible in WARN `iasl` codes list. Not trivially in scope for this lane.
- Wake-on-CX-off behaviour remains hardware-unproven (host-only lane); checker proves numbering only.

## Validator v3: per-device IRQ trigger/polarity + `_CLS`

New sections 5c (`irq-trigger`) and 5d (`cls-format`), after 5b; v1/v2 tags,
format, CLI and exit semantics unchanged. Same DTS input files as v1/v2
(no new inputs). Logs: `logs/phase-check3-{pre-a71,pre-perfect,post-a71,post-perfect,diff,selftest}.log`.

### Method (5c, per-device IRQ)

- DT nodes parsed per file by header regex + brace matching; a node's direct
  body = its span with direct-child spans blanked, so nested-child props never
  leak upward. Direct `interrupts`/`interrupts-extended` + `reg` bases kept.
- DSL devices parsed as a tree (brace-stack, full paths, parent links).
  `Interrupt(...)` descriptors attributed to the innermost containing `Device`
  (`GpioInt` excluded — GPIO pin descriptors are not compared).
- DSL device → DT node(s) by MMIO base: device's own direct `Memory32Fixed`,
  else nearest ancestor's (e.g. `_SB.URS0.USB0` has no MMIO; ancestor `URS0`
  `0xA600000` → DT `usb@a600000`). DT unit-address/`reg` bases are the keys;
  multiple DT nodes at the same base (dtsi + board/overlay redefinitions) are
  merged, first entry per ACPI number wins. No MMIO on device/ancestors, or
  MMIO matching no DT base → one `WARN irq-trigger SKIP ...` line per device.
- Comparison is DSL→DT per descriptor: GIC SPI → ACPI = SPI+32, PPI → PPI+16
  (v1 convention); PDC entries `<&pdc hw flags>` translated via the v2
  `qcom,pdc-ranges` pool (same formula as section 5b). So a node with mixed
  groups (USB: direct GIC + PDC entries in one `interrupts-extended`) is
  checked as one merged ACPI table; UFS0 is the plain single-GIC case.
  DT entries absent from the DSL are noted in the summary text
  (`dt-not-in-dsl=...`), never FAILed (see limits).
- Output: one PASS/FAIL summary line per mapped device, plus one FAIL line
  per mismatching descriptor; SKIP is emitted as WARN (exit-affecting only
  under `--strict`).

Trigger encoding source: local mainline tree
`include/dt-bindings/interrupt-controller/irq.h:13-18`:

| DT flags macro | Value | Expected DSL |
|---|---|---|
| `IRQ_TYPE_NONE` | 0 | undecodable → unverified (SKIP count) |
| `IRQ_TYPE_EDGE_RISING` | 1 | `Edge, ActiveHigh` |
| `IRQ_TYPE_EDGE_FALLING` | 2 | `Edge, ActiveLow` |
| `IRQ_TYPE_EDGE_BOTH` | 3 (1\|2) | `Edge`, polarity not checked |
| `IRQ_TYPE_LEVEL_HIGH` | 4 | `Level, ActiveHigh` |
| `IRQ_TYPE_LEVEL_LOW` | 8 | `Level, ActiveLow` |

Numeric flag cells decode by the same values; other bit patterns are
unverified. DSL polarity for `EDGE_BOTH` is ignored (USB PDC hw9/hw8 are
`EDGE_BOTH` in DT vs `Edge, ActiveHigh` in DSL and PASS).

### Method (5d, `_CLS`)

Every `Name(_CLS,...)` in the DSL (attributed to innermost containing device):
PASS only for `Package` of exactly 3 integer elements with declared length
3 (or implicit). Integer form FAILs (sister integer form is iasl Error 6105
"Package required", `acpi/GPU-AUDIT.md:23,47-48`); non-Package forms and
non-integer elements FAIL. No `_CLS` anywhere → one WARN SKIP line.

### Results — trigger mismatches: none on either DSL

All compared descriptors agree on trigger+polarity. Compared totals:
`acpi/a71.dsl` 94/94 across 9 mapped devices; `acpi/a71-perfect.dsl` 103
compared PASS + 13 SKIP descriptors = 116 total (116 = v2 section-5 count).

`_CLS` verdicts: **FAIL on both** — GPU0 `Package (0x04) {0x01,0x03,0x00,0x00}`
(`a71.dsl:410`, `a71-perfect.dsl:714`), i.e. pre-existing defect #5 (iasl
remark 2106). The v3 brief assumed perfect's GPU0 might have no `_CLS`; the
measured file has the len-4 form, so 5d correctly FAILs it. Fix belongs to
the DSDT lane (`Package (0x03) {0x01,0x03,0x00}`, per `acpi/GPU-AUDIT.md:42-48`);
this lane edited no DSL.

### Before/after delta (pre/post, same env; Moorea dir absent as at v2)

Full verdict-list diff: `logs/phase-check3-diff.log` — **only-in-pre = (none)
on both DSLs**: no v1/v2 verdict line changed or vanished; every delta is a
new 5c/5d line. This is the sole, explained change to headline counts/exit:

| DSL | Pre (v2) | Post (v3) | Delta (new sections only) |
|---|---|---|---|
| `acpi/a71.dsl` | pass=16 fail=1 warn=2, exit 1 | pass=25 fail=2 warn=2, exit 1 | +9 PASS `irq-trigger` (GIO0, MMU0 81/81, UFS0, SDC2, URS0.USB0 5/5, UARD, IC00, IC07, IC09); +1 FAIL `cls-format` GPU0:410. Exit already 1 (iasl 3141). |
| `acpi/a71-perfect.dsl` | pass=19 fail=0 warn=8, exit 0 | pass=28 fail=1 warn=14, exit 1 | +9 PASS `irq-trigger` (MMU0 81/81, MMU1 10/10, UFS0, SDC2, URS0.USB0 5/5, UARD, I2C1, I2C8, IC10); +6 WARN SKIP `irq-trigger` (PEP0 no-MMIO 8 IRQs, PM01 no-MMIO ACPI-513, GIO0 MMIO `0x3400000` unmatched in checked DTS, SPI2/I2C3/SP07 DT nodes carry no `interrupts`); +1 FAIL `cls-format` GPU0:714. **Exit flips 0→1 solely from the new `_CLS` FAIL** surfacing defect #5 (at v2 it was only iasl remark 2106 → WARN). |

### Self-test (`scripts/test-check-acpi-v3.py`, 23/23 PASS, exit 0)

(a) `a71-perfect.dsl`: no FAIL `irq-trigger`; PASS lines for MMU0/UFS0/
URS0.USB0/SDC2; SKIP for PEP0; FAIL `cls-format` GPU0 elements=4 detected;
exit 1. (b) UFS0 `Level`→`Edge` mutant: FAIL `irq-trigger _SB.UFS0 ACPI-297
DSL=Edge/ActiveHigh DT=GIC_SPI 265 ...` + summary FAIL, exit 1.
(c) `_CLS` Package(4 ints, altered values) mutant: FAIL `cls-format`, exit 1.
(d) `{0x206}`→`{0x207}` (518→519): FAIL `pdc-irq` expected ACPI-518, exit 1
(v2 regression). (e) `_CLS` integer-form mutant: FAIL `cls-format` integer
form, exit 1. Log: `logs/phase-check3-selftest.log`. Mutants lived in
`tmp/phase-check3/work`, removed on exit; scratch dir cleaned.

### Remaining validator limits (still open after v3)

- **Per-device completeness is NOT enforced (DSL→DT only).** DT IRQs absent
  from the DSL do not FAIL: USB SPI131/ACPI163 is still absent from both
  DSLs (surfaced only as `dt-not-in-dsl=1 first=[131]` in the PASS line).
  A mapped device silently dropping a DT IRQ still passes 5c.
- No-MMIO devices are unverified: perfect PEP0 (8 IRQs) and PM01 (ACPI-513)
  SKIP; `GpioInt` descriptors (SDC2 pin88, ADC1/ADC2, BTNS) are excluded
  entirely — GPIO trigger/polarity unchecked.
- Mapped DT nodes with no `interrupts` prop (GENI stubs `spi@884000`,
  `i2c@888000`, `spi@a80000` in `sm7150.dtsi`) leave SPI2/I2C3/SP07
  (ACPI 634/635/385) SKIP per-node; global section-5 WARNs already cover
  their numbers at v2.
- Perfect GIO0 MMIO `0x3400000` (stock base) matches no node in the checked
  DTS inputs (mainline `tlmm` is `0x3500000`) → SKIP; no stock-FDT input
  is added by this lane.
- Same-base DT node merging is first-wins per ACPI number: a conflicting
  flags cell in a later same-base redefinition would not be detected.
- Other-controller entries (`<`&spmi`…>` etc.) are ignored, and
  `pm6150*.dtsi` are not in the default DTS file list (unchanged from
  v1/v2), so SPMI-peripheral IRQs are out of scope. No mapped device
  exercised the PPI path (PPI+16 is carried over from v1, untested by 5c data).
- `_CLS` attribution is by innermost containing `Device`; a `_CLS` defined
  via `Scope(\_SB.GPU0)` outside the `Device` block (merged-file style)
  would be misattributed. Conditional/non-literal `_CLS` values FAIL as
  non-Package rather than being evaluated.
- `EDGE_BOTH` polarity is not checked (see table); rising→ActiveHigh /
  falling→ActiveLow is the documented mapping assumption.
- Wake-on-CX-off behaviour remains hardware-unproven (host-only lane);
  5c proves per-device number+trigger+polarity agreement only.

## Validator v4 reserved-map

Recipe applied from `acpi/QWLN-AUDIT.md` ("Validator recipe", lane S):
the checker reserved section now (1) removes the `DRAM
0x80000000..0x100000000` open tuple, (2) does **not** add the kernel
reserve `0x80000000+0x22B00000`, (3) keeps FD `0x9FC00000+0x300000` and
DISPLAY_RESERVE `0x9C000000+0x1800000` as the only hardcoded
hard-reserved ranges, (4) parses the DT reserved set from the same
`--dts` inputs the checker already auto-locates (`reserved-memory`
children, plus overlay `__overlay__` children of fragment(s) named by
the `reserved_memory` `__symbols__` entry — r07 fragment@50/@97) and
classifies each DSL `Memory32Fixed` window: hard FD/DISPLAY hit =
`FAIL overlap-reserved` (hard-reserved), exact/contained in a DT
reserved node = `PASS reserved-ok` (DT-owned), partial DT overlap =
`FAIL overlap-reserved`, elsewhere free (PASS via the `overlap`
summary). CLI unchanged (no new flags; DT comes from existing
`--dts`/defaults). Moorea addr checks use the hard map only.
Logs: `logs/phase-check4-{pre,post}-{a71,perfect,merged,perfect2}.log`,
`logs/phase-check4-diff.log`, `logs/phase-check4-selftest.log`.
Checker sha256: pre `15ad3d34…ba81`, post `34671ce9…0442` (snapshot at
run time; parallel perfect2 lane may run the same checker).

### Kernel-reserve rationale (QWLN-AUDIT.md Q2)

`0x80000000+0x22B00000` ("Kernel") is a stock XBL coarse container,
subsumed by its PIL/DXE-heap/display/FD sub-descriptors; the hakios/
Mu `MemoryMapLib.c:3-9` used for the Windows FD build states the
coarse "Kernel" reservation is dropped so UEFI can use DRAM below
HYP. It is therefore explicitly **not** a validator fail input (see
the `RESERVED` comment in `scripts/check-acpi.py`). QWLN MSA
`0x9A700000+0x180000` is an exact DT node (`wlan_msa_mem`,
`sm7150.dtsi:309-312`; r07 fragment@58) — DT-owned, not a conflict;
the separate firmware action (split DXE Heap in `MemoryMapLib.c`)
stands per QWLN-AUDIT Q2 and is not a validator verdict.

### Before/after (v3 → v4, same env; Moorea dir absent)

Full verdict-line diff: `logs/phase-check4-diff.log`. The only
verdict lines that changed are in the reserved-map section, on every
file (the `PASS overlap` summary text gained the v4 suffix; counts
below are otherwise identical except merged).

| DSL | Pre (v3) | Post (v4) | Reserved delta |
|---|---|---|---|
| `acpi/a71.dsl` | pass=25 fail=2 warn=2, exit 1; `PASS overlap` (9 windows) | pass=25 fail=2 warn=2, exit 1 | none (no window in DRAM/DT-reserved) |
| `acpi/a71-perfect.dsl` | pass=28 fail=1 warn=14, exit 1; `PASS overlap` (14) | pass=28 fail=1 warn=14, exit 1 | none (exit 1 is the v3 `_CLS` FAIL, unchanged) |
| `acpi/merged/a71-merged.dsl` | pass=32 fail=1 warn=19, exit 1; `FAIL overlap-reserved QWLN line1169 [0x9a700000+0x180000) hits DRAM` | pass=34 fail=0 warn=19, exit 0; `PASS reserved-ok QWLN … exact DT reserved node wlan-msa … (wlan_msa_mem: … sm7150.dtsi:309)` + `PASS overlap` (18) | **QWLN FAIL → PASS** (the sole merged FAIL); +2 PASS = reserved-ok line + overlap summary now emitted |
| `acpi/perfect2/a71-perfect2.dsl` (present at lane start) | pass=31 fail=0 warn=14, exit 0; `PASS overlap` (15) | pass=31 fail=0 warn=14, exit 0 | none — perfect2 exit stays 0 |

### Self-test (`scripts/test-check-acpi-v4.py`, 26/26 PASS, exit 0)

(a) merged: `PASS reserved-ok` exact `wlan_msa_mem`, no QWLN
`FAIL overlap-reserved`, exit 0. (b) perfect2 exit 0 and perfect: no
`FAIL overlap-reserved`, `PASS overlap`. (c) Seeded perfect2 mutants
(first `Memory32Fixed` re-based): `0x9C001000+0x1000` → `FAIL
overlap-reserved … hits DISPLAY_RESERVE … hard-reserved`, exit 1;
exact `0x9A700000+0x180000` → `PASS reserved-ok`, exit 0;
`0x81000000+0x1000` → free PASS, exit 0 — the harness independently
parses the DT reserved set and verifies `0x81000000` is inside the
kernel reserve `0x80000000..0xA2B00000` but in no DT reserved node
(recipe proof: kernel reserve is not a fail input). (d) v3/v2
regression `{0x206}`→`{0x207}` (518→519) still `FAIL pdc-irq`. The
v3 self-test (`scripts/test-check-acpi-v3.py`) also still passes
23/23 (`logs/phase-check4-v3regression.log`). Mutants lived in
`tmp/phase-check4/work`, removed on exit.

### Limits

- DT set depends on the existing default `--dts` paths
  (`sm7150.dtsi`, `sm7150-samsung-a71.dts`, overlay r07). Dropping
  the overlay loses its reserved adds (fragment@50/@97: kaslr,
  sec_debug, modem_shared, ss_plog, camera_mem_region, …), so a
  window exact-matching only an overlay add would no longer PASS
  `reserved-ok`. Parsed set is 30 nodes (21 mainline + 9 deduped
  overlay adds incl. fragment@97 `camera_mem_region`; lane-S runtime
  set was 29 — it counted only fragment@50).
- Overlay fragment reg overrides (@52–@64, e.g. `wlan_msa_mem`
  fragment@58) are not applied; mainline already models the runtime
  values (`sm7150.dtsi:285-289`, QWLN-AUDIT Q1). A runtime DT that
  diverges from mainline modelling would be misclassified.
- Macro-containing `reg` entries are skipped, never guessed (same
  rule as v1–v3); a DT reserved node with a macro reg is invisible.
- Contained-in-node windows PASS `reserved-ok` (not only exact
  matches); a window crossing a DT reserved boundary FAILs. No real
  DSL (a71/perfect/merged/perfect2) has a partial or contained hit —
  measured, merged QWLN is the only exact hit.
- Hard DISPLAY supersedes the DT splash node inside it
  (`cont_splash_mem 0x1700000` ⊂ hard `0x1800000`): a window inside
  the splash still FAILs hard-reserved, by design (QWLN-AUDIT
  recipe step 3).

## Validator v5: per-device IRQ completeness (exact-set)

New section 5e (`irq-complete`), after 5d; v1–v4 tags, format, CLI and exit
semantics unchanged (append-only edit; checker sha256 pre
`34671ce92bcdfb304d905d3ead4399fbc6dfaacc18b4e5a87b0b402b1c11d442` (v4) →
post `925f55bd1bc274018e936f939325555250b3f7868b14f677f53ec597aecb1d73`).
Logs: `logs/phase-check5-{pre-snapshot,pre,post}-{perfect2,merged,a71}.log`,
`logs/phase-check5-diff.log`, `logs/phase-check5-selftest.log`.

### Method

- Same DSL→DT mapping as 5c: descriptor-bearing DSL device → DT node(s) by
  MMIO base (own direct `Memory32Fixed`, else nearest ancestor), matched
  same-base DT nodes merged.
- Expected set = DT `gic-spi` entries only (`GIC_SPI n` and numeric
  `<0 n …>` forms already parsed by v3), ACPI = SPI+32, unioned over the
  matched nodes from the existing default `--dts` inputs (no new inputs).
  PPI/PDC/other-controller entries are excluded from the expected set.
- Actual set = the device's DSL `Interrupt()` numbers minus the v2
  PDC-routed ACPI numbers (`pdc_acpi` from `qcom,pdc-ranges` + `<&pdc>`
  refs), i.e. the direct-GIC subset. PDC wake IRQs stay owned by 5b.
- Verdicts per mapped device: exact match → `PASS irq-complete <dev> exact`;
  shortfall → `FAIL irq-complete missing-<dev> ACPI=[…] SPI=[…]`;
  surplus → `FAIL irq-complete extra-<dev> ACPI=[…] SPI=[…]` (both lines
  when both apply). Every mapped line prints `source-set=<tag>:<file>`
  naming the DT file(s) the expected entries came from (`mainline:` =
  linux-mainline tree, `stock-overlay:` = linux-android tree; tag helper
  `dt_source_tag` in the checker).
- Unmapped devices are SKIP (`WARN irq-complete`), never FAIL: no MMIO
  base on device/ancestors, MMIO matching no DT node, or matched DT
  node(s) carrying no `GIC_SPI` entries at all (empty expected set =
  completeness undecidable, mirroring the 5c SKIP).

### Source-set per device (post-capture, 2026-12-11 ~18:56 +02:00)

Every comparable device's expected set currently comes from one file —
`mainline:sm7150.dtsi`. The stock overlay (r07) contributes no parsed
`gic-spi` entry for any descriptor-bearing device (its matched nodes
carry no interrupts, or the hex-zero numeric form `<0x0 …>` which the v3
parser classifies as other-controller; for UARD that is SPI355 at
r07:5756, the same number mainline lists, so the set is unaffected).
Completeness is therefore proven *against the declared inputs*, tagged
mainline-only — not against an independent stock hierarchy (see Limits).

| Device | Expected GIC (ACPI) | Source-set | Verdict |
|---|---|---|---|
| `_SB.GIO0` | {240} (n=1) | mainline:sm7150.dtsi (`tlmm pinctrl@3500000:973`) | PASS on a71.dsl; SKIP on perfect2/merged (MMIO `0x3400000` matches no DT node in inputs) |
| `_SB.MMU0` | n=81 | mainline:sm7150.dtsi (`apps_smmu iommu@15000000:2086`) | PASS all three |
| `_SB.MMU1` | n=10 | mainline:sm7150.dtsi (`adreno_smmu iommu@5040000:1552`) | PASS perfect2/merged |
| `_SB.UFS0` | {297} SPI265 | mainline:sm7150.dtsi (`ufshc@1d84000:1131`) | PASS all three |
| `_SB.SDC2` | {236, 254} SPI204/222 | mainline:sm7150.dtsi (`mmc@8804000:2009`) | PASS all three |
| `_SB.URS0.USB0` | {162, 163, 165} SPI130/131/133 (+PDC 518/520/521 excluded) | mainline:sm7150.dtsi (`usb@a600000:1249`) | **FAIL missing-163 all three** (below) |
| `_SB.UARD` | {387} SPI355 | mainline:sm7150.dtsi (`serial@a88000:1985`) | PASS all three |
| `_SB.IC00`/`_SB.I2C1` | {633} SPI601 | mainline:sm7150.dtsi (`i2c@880000:1910`) | PASS (a71 as IC00; perfect2/merged as I2C1) |
| `_SB.IC07`/`_SB.I2C8` | {386} SPI354 | mainline:sm7150.dtsi (`i2c@a84000:1971`) | PASS |
| `_SB.IC09`/`_SB.IC10` | {388} SPI356 | mainline:sm7150.dtsi (`i2c@a84000` sibling `i2c@a8c000:1994`) | PASS |
| `_SB.GPU0` | {115} SPI83 | mainline:sm7150.dtsi (`display-subsystem@ae00000:1576`) | PASS perfect2 |
| `_SB.SP07` | {385} SPI353 | mainline:sm7150.dtsi (`spi@a80000:1954`, interrupts added by parallel DT lane during this run) | PASS perfect2/merged at post-capture (SKIP at pre-capture) |
| `_SB.UAR4` | {636} SPI604 | mainline:sm7150.dtsi (`serial@88c000:1932`) | PASS merged at post-capture (SKIP at pre-capture) |
| `_SB.AMSS.QWLN` | n=12 {446–457} SPI414–425 | mainline:sm7150.dtsi (`wifi@18800000:2330`) | PASS merged |
| `_SB.SPI2` | — none parsed | source-set=none | SKIP all (DT stub `spi@884000:1924` reg-only in inputs; global WARN SPI602 remains) |
| `_SB.I2C3` | — none parsed | source-set=none | SKIP perfect2/merged (DT stub `i2c@888000:1928` reg-only; board `&qupv3_se2_i2c` label override at a71.dts:1883–1885 carries SPI603 but no reg/unit for by-base mapping — global pool now includes 603, per-device expected set still empty) |
| `_SB.PEP0`, `_SB.PM01`, `_SB.AMSS`, `_SB.GLNK` | — | source-set=none | SKIP (no MMIO base on device/ancestors) |

### Before/after counts (v4 → v5, per file)

Pre = v4 checker on the same DSLs, snapshot before any edit
(`logs/phase-check5-pre-*.log`, checker sha `34671ce9…`). Post =
`logs/phase-check5-post-*.log` (sha `925f55bd…`). Caveat: a parallel DT
lane edited the mainline DTS inputs during this run (sm7150.dtsi and
sm7150-samsung-a71.dts mtimes 18:55 +02:00, after the pre-capture), so
the raw verdict diff (`logs/phase-check5-diff.log`) also contains
DT-driven churn unrelated to 5e: GENI stub interrupts appearing
(`irq-unmatched` WARNs for I2C3/SP07/UAR4 removed, SP07/UAR4 `irq-trigger`
SKIP→PASS) and DT line-number shifts inside node descriptions. The 5e
lines themselves are identical in structure on every run; the sole
completeness FAIL (below) is stable.

| DSL | Pre (v4) | Post (v5) | 5e delta |
|---|---|---|---|
| `acpi/perfect2/a71-perfect2.dsl` | pass=31 fail=0 warn=14, exit 0 | pass=42 fail=1 warn=16, exit 1 | +10 PASS exact, +1 FAIL missing-USB163, +5 WARN SKIP (PEP0/PM01/GIO0/SPI2/I2C3); remainder of headline delta is the parallel-DT churn above. **Exit flips 0→1 solely from the new USB FAIL.** |
| `acpi/merged/a71-merged.dsl` | pass=34 fail=0 warn=19, exit 0 | pass=47 fail=1 warn=21, exit 1 | +11 PASS exact, +1 FAIL missing-USB163, +7 WARN SKIP; remainder DT churn. Exit was 0 at v4, now 1 solely from USB FAIL. |
| `acpi/a71.dsl` | pass=25 fail=2 warn=2, exit 1 | pass=33 fail=3 warn=2, exit 1 | +8 PASS exact, +1 FAIL missing-USB163, +0 SKIP. Exit already 1 (iasl 3141 + cls-format FAILs, unchanged). |

No v1–v4 verdict *class* changed by 5e: every pre-existing PASS/FAIL/WARN
line is reproduced verbatim in post except the DT-input churn itemised
in the diff log (same checks, same devices; only DT-sourced line
numbers / pool membership moved under the concurrent DT edits).

### Completeness FAILs — the only one, explained (source-set artifact)

All three files emit exactly one distinct 5e FAIL line:

```
FAIL irq-complete missing-_SB.URS0.USB0 ACPI=[163] SPI=[131] expected-n=3 actual-gic-n=2 source-set=mainline:sm7150.dtsi nodes=[usb0: usb@a600000 (sm7150.dtsi:1249)]
```

Verdict: **source-set artifact, not a proven true gap.** Evidence:

- Expected side: mainline `sm7150.dtsi` node `usb@a600000:1249` lists
  direct GIC entries SPI133/130/**131** (`hs_phy_irq`) at :1273–1275
  (131 at :1275 at capture), plus PDC hw9/8/6. That file is a declared
  default checker input, so 5e expects ACPI163. The checker does **not**
  hardcode-drop it (no special case in code; the reasoning is recorded
  in the 5e comment with these citations).
- Stock side: stock glue `sdmmagpie-usb.dtsi:28` (not a default input)
  lists only `<0 489>, <0 130>, <0 486>, <0 488>` — 489/486/488 are the
  PDC-routed set, direct-GIC stock subset is {130,133} — and the dwc3
  core child carries SPI133 (`acpi/USB-SDC-AUDIT.md:36-37`). No SPI131
  anywhere in stock. The stock overlay r07 `dwc3@a600000` fragment
  (r07:6471–6474) sets no interrupts at all, and board `&usb_1`
  (a71.dts) adds no interrupts override.
- Sisters: surya/a52q USB0 `_CRS` omit ACPI163 exactly as all three A71
  DSLs do (`acpi/USB-SDC-AUDIT.md:53-56`); adding it would be invention
  against Windows sister evidence.
- Actual side: every file's USB0 GIC subset is {162, 165} with PDC
  {518, 520, 521} correctly excluded from both subsets (5b PASSes them).

So 5e reports the number honestly against its mainline-inclusive,
tagged source set. Whether `hs_phy_irq` belongs in the Windows `_CRS`
is a DSDT-lane decision (add ACPI163, or record mainline-only and accept
this FAIL); this lane edits no DSL. No other device on any file has a
missing or extra GIC IRQ — every other comparable device is exact.

### Self-test (`scripts/test-check-acpi-v5.py`, 27/27 PASS, exit 0)

(a) perfect2: exact FAIL set = the single USB missing-163 line above
(data-driven assertion, not forced PASS); PASS exact for MMU0/UFS0/SDC2/
UARD; SKIP for PEP0; no `irq-trigger` FAIL; exit 1. (b) merged v1: same
exact FAIL set; QWLN PASS exact gic-n=12; exit 1. (c) Seeds on temp
perfect2 copies: SDC2 `{ 254 }` descriptor deleted → `FAIL irq-complete
missing-_SB.SDC2 ACPI=[254] SPI=[222]`; UFS0 ACPI298 (SPI266 = SPI265+1)
inserted → `FAIL irq-complete extra-_SB.UFS0 ACPI=[298] SPI=[266]`.
(d) v4/v2 regressions: first `Memory32Fixed` re-based to
`0x9C001000+0x1000` → `FAIL overlap-reserved … hits DISPLAY_RESERVE`;
`{0x206}`→`{0x207}` (518→519) → `FAIL pdc-irq` expected ACPI-518.
Log: `logs/phase-check5-selftest.log`. Mutants lived in
`tmp/phase-check5/work`, removed on exit.

### Limits remaining

- **Completeness is relative to the declared `--dts` inputs, tagged
  per device.** All comparable devices are currently `mainline:`-only;
  the expected sets say nothing about stock-only IRQs the inputs do not
  model (and vice versa: mainline-only SPI131 FAILs as an artifact
  above). Adding a stock DT file to `--dts` unions its entries in; it
  does not remove mainline entries.
- Scope is descriptor-bearing devices only (the 5c mapping domain). A
  mapped container presenting no descriptors of its own (e.g. `_SB.URS0`
  itself, whose child USB0 claims the IRQs via the ancestor base) is not
  completeness-checked, and a device deleting *all* its descriptors
  leaves the 5e domain entirely (the seed therefore removes one of two).
- Matched DT nodes with no `GIC_SPI` entries SKIP (SPI2/I2C3 at capture):
  no expected set, no verdict. Label-reference overrides without
  reg/unit (a71.dts `&qupv3_se2_i2c` SPI603) are in the global pool but
  unattributable by MMIO base — a v3 parser limit carried over.
- PPI and other-controller entries are outside both subsets; 5e says
  nothing about them (PPI trigger coverage remains the untested v1/v3
  convention). Duplicate DSL descriptors collapse to a set (a repeated
  number is not flagged).
- Concurrent DT edits move PASS/SKIP splits and DT line numbers between
  runs (observed live during this lane); headline counts are
  capture-time values for the recorded DT mtimes. The completeness FAIL
  set is unaffected unless the USB DT entry or the DSLs change.
- Wake-on-CX-off behaviour remains hardware-unproven (host-only lane);
  5e proves per-device number-set agreement with the tagged DT inputs.

## Validator v6 (ThermalZone apply)

Applied `patches/check-acpi-thermalzone.patch` (AT/TZCHECK lane
deliverable, `acpi/TZCHECK-AUDIT.md`) to the LIVE `scripts/check-acpi.py`
via subprocess `patch -p1` (rc=0, no drift, no hand-apply fallback;
snapshot copy kept under `tmp/phase-tzapply/` during the run, removed at
lane end). Live diff is exactly the patch's 2 hunks: `TOKEN_RE` (line
305) gains `ThermalZone|PowerResource|Processor`, and the `scan_paths`
Device branch (line 344) is reused for those kinds with `top_devices`
kept Device-only (`kind == "Device" and base == "_SB"`). No other
checker section touched.

- Checker sha256 before: `925f55bd1bc274018e936f939325555250b3f7868b14f677f53ec597aecb1d73`
  (v5 live file; verified at lane start, no ThermalZone token present —
  negative path not taken)
- Checker sha256 after: `019a518d4667224356f4b0dce299f7ef3421653b8b03e9c6cb2bc30e9aa84a88`
- Logs: `logs/phase-tzapply-{before,after}-{perfect2,merged,merged2,a71}.log`,
  `logs/phase-tzapply-summary.log`.

### Before/after counts (live v5 checker, same env)

| DSL | Before (pass/fail/warn, exit, dup FAILs) | After | Delta |
|---|---|---|---|
| `acpi/perfect2/a71-perfect2.dsl` | 42/1/16, exit 1, dup=0 | 42/1/16, exit 1, dup=0 | none |
| `acpi/merged/a71-merged.dsl` | 47/1/21, exit 1, dup=0 | 47/1/21, exit 1, dup=0 | none |
| `acpi/merged2/a71-merged2.dsl` | 49/55/21, exit 1, dup=54 | 50/1/21, exit 1, dup=0 | **54 false ThermalZone dups gone**; +1 PASS (`duplicate 0 … among 453 objects`) |
| `acpi/a71.dsl` | 33/3/2, exit 1, dup=0 | 33/3/2, exit 1, dup=0 | none |

### Remaining FAILs (not fixed here, by design)

Every DSL's sole new-ish FAIL is the v5 `irq-complete` line:
`FAIL irq-complete missing-_SB.URS0.USB0 ACPI=[163] SPI=[131] … source-set=mainline:sm7150.dtsi`.
This is the documented mainline-only source-set artifact (see v5
section above): mainline DTS lists SPI131 (`hs_phy_irq`), stock glue
does not, and all sister DSLs omit ACPI163. It is a stock-vs-mainline
source-set question deferred to a v7 lane — not a ThermalZone defect
and not patched here. (`acpi/a71.dsl` additionally retains its
pre-existing iasl-3141 and `cls-format` FAILs, unchanged.)

### Notes

- `Processor` token rides the same code path as Device/ThermalZone but
  is unexercised: 0 corpus hits in all four DSLs, no seed (TZCHECK-AUDIT
  residual risk stands). `PowerResource` is exercised (WRST seed in
  `test-tzcheck.py`).
- Harnesses after apply: `test-tzcheck.py` PASS (negative branch;
  blind-control seed gated off when the live checker is already patched
  — audit note in file, patched seed asserts unconditional),
  `test-check-acpi-v5.py` 27/27 PASS, `test-check-acpi-v4.py` 26/26 PASS
  (its four pre-v5 `exit 0` asserts, already failing on the pre-patch
  v5 checker per the before-logs' exit 1, now require rc=1 with every
  FAIL line being exactly the documented USB artifact — stricter, no
  reserved-map assert changed; audit note in file),
  `test-check-acpi-v3.py` 23/23 PASS. Logs:
  `logs/phase-tzapply-harness-*.log`.


## Validator v7: stock-aware IRQ completeness source-set

Section 5e (`irq-complete`) only (plus its CLI plumbing); v1-v4 sections,
other tags, format and exit semantics unchanged. Checker sha256 pre
`019a518d4667224356f4b0dce299f7ef3421653b8b03e9c6cb2bc30e9aa84a88` (v6,
snapshot at lane start) -> post
`ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b`.
Logs: `logs/phase-check7-{sha-pre,sha-post,pre,post}-{perfect2,merged2}.log`,
`logs/phase-check7-post-{merged,a71}.log`,
`logs/phase-check7-post-perfect2-{explicit,off}.log`,
`logs/phase-check7-stock-diff.log`, `logs/phase-check7-diff.log`,
`logs/phase-check7-selftest-v{3,4,5}.log`.

### Rule

- New `--stock-dts PATH|DIR|off` (repeatable, backward compatible). Stock
  files are parsed separately (`parse_dt_nodes`) and used by 5e only; they
  are never unioned into the mainline pools/other sections.
- Per mapped device (same MMIO-base mapping as 5c): if stock nodes at that
  base yield any direct-GIC entries, the expected set is the stock set
  alone, tagged `source-set=stock:<file>`; otherwise the mainline
  (`--dts`) set is used, tagged as before. No stock -> mainline only.
- "Direct" excludes PDC-routed numbers symmetrically on both sides:
  actual already subtracted `pdc_acpi`; expected now does too. Mainline
  encodes wake IRQs as `<&pdc hw>` (kind `pdc`, never GIC), stock encodes
  the same wake SPIs numerically in the glue node (kind `gic-spi`), so the
  subtraction only bites on the stock encoding. No numeral is
  special-cased anywhere in the rule.

### USB resolution (stock glue evidence, not an exclusion list)

Stock `sdmmagpie-usb.dtsi` (local tree
`/home/signalss/a71-mainline/linux-android/.../qcom/`, already present at
lane start -- copied to `tmp/phase-check7/stock/` as fixtures, removed at
lane end; no network clone needed): glue `usb0: ssusb@a600000:17`
`interrupts = <0 489 0>, <0 130 0>, <0 486 0>, <0 488 0>` (:28, names
dp_hs/pwr/ss/dm :29-30, `qcom,use-pdc-interrupts` :33) plus child
`dwc3@a600000:87` `interrupts = <0 133 0>` (:90), same base. Union =
SPI {130,133,486,488,489} -> ACPI {162,165,518,520,521}; minus `pdc_acpi`
{518,520,521} (SPI486/488/489, from mainline `qcom,pdc-ranges` + `<&pdc>`
refs, section 5b) -> direct {162,165} = DSL actual. SPI131 (`hs_phy_irq`)
appears in no stock node at this base; mainline `sm7150.dtsi` lists it
direct, which is why the mainline-only set expected it.

### Per-device source-set table (expected sets diffed, all mapped devices)

Method: python harness over both node sets (`logs/phase-check7-stock-diff.log`).
**Only `_SB.URS0.USB0` changes expected set** (mainline {162,163,165} ->
stock {162,165}). Tag-only changes (same set, stock file now cited):
`_SB.UFS0` {297} `mainline:sm7150.dtsi:1131` -> `stock:sdmmagpie.dtsi:2349`;
`_SB.AMSS.QWLN` {446-457} `mainline:sm7150.dtsi:2330` ->
`stock:sdmmagpie.dtsi:2712`. All other mapped devices keep identical sets
and mainline tags: those absent from the two stock files (MMU0/MMU1/UARD/
I2C1/I2C8/IC10/GPU0/SP07/UAR4/GIO0) or present but yielding no parseable
direct set (`_SB.SDC2`: stock `sdhci@8804000` uses macro-first
`<IRQ_TYPE_NONE 204 ...>` entries the v3 parser classes as other ->
empty stock set -> mainline fallback, documented in the 5e comment).

### Before/after counts (same env, auto stock-default)

Verdict-line diff (`logs/phase-check7-diff.log`): only 5e lines changed --
USB FAIL -> PASS, UFS0/QWLN PASS lines retagged. Nothing else moved.

| DSL | Pre (v6) | Post (v7) | Delta |
|---|---|---|---|
| `acpi/perfect2/a71-perfect2.dsl` | 42/1/16, exit 1 | **43/0/16, exit 0** | USB `missing-163` FAIL -> `PASS exact gic-n=2 source-set=stock:sdmmagpie-usb.dtsi` |
| `acpi/merged2/a71-merged2.dsl` | 50/1/21, exit 1 | **51/0/21, exit 0** | same USB flip (+QWLN retagged stock, same set) |
| `acpi/merged/a71-merged.dsl` | 47/1/21, exit 1 | 48/0/21, exit 0 | same USB flip |
| `acpi/a71.dsl` | 33/3/2, exit 1 | 34/2/2, exit 1 | USB flip; remaining FAILs are pre-existing iasl-3141 + `cls-format` GPU0, unchanged |

Explicit fixtures (`--stock-dts tmp/phase-check7/stock/...`) reproduce the
auto result byte-for-byte on verdict lines; `--stock-dts off` reproduces
the pre-v7 mainline FAIL verbatim (`logs/phase-check7-post-perfect2-off.log`).

### Self-tests

- `scripts/test-check-acpi-v5.py` 32/32 PASS, exit 0: stock fixtures copied
  into `tmp/phase-check5/work/stock` at runtime and passed via
  `--stock-dts`; perfect2/merged FAIL set empty, USB PASS tagged stock,
  exit 0; (a2) `--stock-dts off` -> exact pre-v7 USB FAIL line returns,
  exit 1 (no-hardcode proof); missing/extra seeds (SDC2-254/UFS0-298)
  still FAIL under stock; v4/v2 regression seeds unchanged.
- `scripts/test-check-acpi-v4.py` 26/26 PASS: its four former
  exact-FAIL-set asserts now require rc=0 with zero FAIL lines (audit
  note in file; reserved-map asserts untouched).
- `scripts/test-check-acpi-v3.py` 23/23 PASS, unchanged.

### Runtime stock-path requirement / limits

- Auto-default (when `--stock-dts` is not given): existing files among
  `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi`
  and `.../sdmmagpie-usb.dtsi`. **If those files are absent at runtime,
  there is no stock preference and the mainline missing-163 FAIL returns**
  (acceptable, stated here by design; `--stock-dts off` forces the same).
  Pass `--stock-dts <file-or-dir>...` explicitly anywhere else.
- Only those two stock files are auto-loaded. Stock nodes living in
  sibling files (`sdmmagpie-pinctrl.dtsi` tlmm@3400000,
  `sdmmagpie-gpu.dtsi`, `sdmmagpie-sde.dtsi`) are out of the auto set, so
  e.g. perfect2 GIO0 stays SKIP -- loading them via `--stock-dts` would
  prefer their sets where parseable; not done here (scope: SoC+USB only).
- Stock preference requires a non-empty parseable direct-GIC stock set;
  macro-first-entry stock nodes (SDC2 above) fall back to mainline rather
  than SKIP/FAIL, which also means a stock set the parser cannot read
  cannot override mainline.
- The PDC subtraction on the stock side depends on `pdc_acpi` derived from
  the mainline `--dts` inputs (`qcom,pdc-ranges` + `<&pdc>` refs). With no
  mainline inputs, stock glue wake SPIs (486/488/489) would stay in the
  expected set and FAIL as extra -- honest, but the intended invocation
  keeps the default/mainline `--dts` inputs.
- 5c (trigger) still compares against mainline nodes only (scope: 5e
  only); USB trigger PASS text still reports `dt-not-in-dsl=1` for SPI131.
- Wake-on-CX-off behaviour remains hardware-unproven (host-only lane);
  v7 proves the expected set now comes from the stock hierarchy, tagged.

## Validator v8 IPA/GSI adjudication

Section 5e (`irq-complete`) only (plus its docstring line); v1-v7 tags,
format and exit semantics unchanged. Checker sha256 pre
`ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b` (v7) ->
post `2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f`.
Logs: `logs/phase-ipa-check-{pre,post}-{merged4,merged3}.log`,
`logs/phase-ipa-check-dt-evidence.log`, `logs/phase-ipa-check-diff.log`,
`logs/phase-ipa-check-seed.log`,
`logs/phase-ipa-check-post-merged4-stockoff.log`,
`logs/phase-ipa-check-suite-{test-check-acpi-v5,test-check-acpi-v4,test-check-acpi-v3,test-merged4,test-ipa-acpi}.log`
(pre/post pairs for perfect3/perfect2/merged2/merged/a71 also captured).

### Dispute (v7 on merged4: exit 1, 62/2/38)

```
FAIL irq-complete missing-_SB.GSI ACPI=[343] SPI=[311] expected-n=2 actual-gic-n=1 source-set=stock:sdmmagpie.dtsi nodes=[ipa_hw: qcom,ipa@1e00000 (sdmmagpie.dtsi:2760)]
FAIL irq-complete missing-_SB.IPA ACPI=[464] SPI=[432] expected-n=2 actual-gic-n=1 source-set=mainline:sm7150-samsung-a71.dts nodes=[ipa: ipa@1e40000 (sm7150-samsung-a71.dts:896)]
```

Fragment `acpi/extra-ipa.dsl` splits the pair per sister/DT names:
GSI (`QCOM1483`) window `0x1E04000+0x2C000` IRQ 464 Level; IPA
(`QCOM1470`) windows `0x1E40000+0x7000`+`0x1E47000+0x2000` IRQ 343 Edge.
Sister (surya, quoted in `acpi/IPA-AUDIT.md` §1): IPA `0x157`=343,
GSI `0x1D0`=464, separate `_HID`/`_DEP`/`_STA` devices; BSP INFs plain
`ACPI\QCOM1470`/`ACPI\QCOM1483` (IPA-AUDIT §4). Merged3 baseline exit 0
(51/0/21) reproduced pre-fix.

### DT ground truth (re-parsed; `logs/phase-ipa-check-dt-evidence.log`)

| Source | Node | Regs (base+size, reg-names) | Interrupts (names) |
|---|---|---|---|
| mainline `sm7150-samsung-a71.dts:896` (`qcom,sm7150-ipa`) | `ipa@1e40000` (sole device node; `sm7150.dtsi` has none — only `ipa-fw@9a900000`/`ipa-gsi@9a910000` reserved mem + smp2p endpoints) | `ipa-reg 0x1E40000+0x7000`, `ipa-shared 0x1E47000+0x2000`, `gsi 0x1E04000+0x2C000` (:901-905) | `GIC_SPI 311 EDGE_RISING "ipa"`, `GIC_SPI 432 LEVEL_HIGH "gsi"` (:908-913) + 2 smp2p (other-controller) |
| stock `sdmmagpie.dtsi:2760` (`qcom,ipa`) | `ipa_hw @1e00000` | `ipa-base 0x1E00000+0x34000`, `gsi-base 0x1E04000+0x2C000` (:2762-2764) | `<0 311 0> "ipa-irq"`, `<0 432 0> "gsi-irq"` (:2765-2766) |

No separate GSI DT device node exists in either tree: stock
`qcom,msm_gsi` (`sdmmagpie.dtsi:2748`) is an empty stub (no reg, no
interrupts). GSI is a named reg window + named IRQ inside the single
IPA node in both trees.

### Root cause / verdict: H2, with H1 mechanism

**H2 decides.** One DT node owns both IRQs; the sister/Windows split
(each driver device carries only its named IRQ) is the correct ACPI
model, so the fragment stands unchanged and the checker model was
wrong. H1 describes the mechanism: v7 5e mapped each DSL device to DT
nodes by *any* base in the node's base set (`parse_dt_nodes` collects
unit + every reg base; `by_addr`/`stock_by_addr` index them all; 5e
matched-loop unions them) and demanded the node's whole direct-GIC
set on that one device — GSI base `0x1E04000` is the `gsi`/`gsi-base`
reg of the IPA node, IPA bases are its `ipa-reg`/`ipa-shared` regs.
Simulation in the evidence log proves the narrower prescribed rule
(first-window-base alone, whole-node set) still yields `{343,464}`
for both devices — insufficient; the within-node split needs the
reg-name/interrupt-name pairing below.

### Fix (5e only, no numeral special-cased)

New `split_gic` refinement over the v7-chosen source pool (stock
preference unchanged). Applied only when all hold: DSL device's FIRST
window base is a reg entry of the node; `reg-names`/`interrupt-names`
parse with interrupt count == parsed `irq_entries` count (index
pairing sound); every direct-GIC entry's name stem (first `-` token)
is a reg-name stem; device covers a proper subset of the node's
reg-name stems. Expected then = direct-GIC entries whose stem is
covered (IPA: `ipa-reg`/`ipa-shared`+`ipa` -> {343}; GSI:
`gsi`/`gsi-base`+`gsi` -> {464}). Otherwise (incl. covering all
stems, unnamed nodes) the v7 whole-node union is unchanged. Restricted
verdict lines append `v8-split=<stems>` after the source-set tag.
`ponytail:` stem pairing is first-token only; upgrade to exact
reg-name==interrupt-name pairing if a node mis-pairs. Fragment NOT
patched (no `patches/ipa-gsi-fix.patch`): DT+sister+INF evidence all
support the split.

### Before/after counts (same env, auto stock-default)

Verdict-line diff (`logs/phase-ipa-check-diff.log`): only the two
IPA/GSI lines change anywhere; perfect3/perfect2/merged2/merged/a71/
merged3 diffs empty.

| DSL | Pre (v7) | Post (v8) | Delta |
|---|---|---|---|
| `acpi/merged4/a71-merged4.dsl` | 62/2/38, exit 1 | **64/0/38, exit 0** | both FAILs -> `PASS irq-complete _SB.GSI/_SB.IPA exact gic-n=1 ... v8-split=gsi/ipa` |
| `acpi/merged3/a71-merged3.dsl` | 51/0/21, exit 0 | 51/0/21, exit 0 | none (no IPA/GSI devices) |
| `acpi/perfect3/a71-perfect3.dsl` | 43/0/16, exit 0 | 43/0/16, exit 0 | none |
| perfect2 / merged2 / merged | 43/0/16, 51/0/21, 48/0/21, exit 0 | identical | none |
| `acpi/a71.dsl` | 34/2/2, exit 1 | 34/2/2, exit 1 | none (pre-existing iasl-3141 + cls FAILs) |

Negative controls: IRQ-swap mutant on a merged4 copy still FAILs 5e
on both devices (missing+extra each, `logs/phase-ipa-check-seed.log`,
exit 1); `--stock-dts off` still PASSes GSI/IPA via the mainline
split (sole FAIL = documented mainline USB missing-163 artifact).

### Self-tests (all exit 0)

`test-check-acpi-v5.py` 32/32, `test-check-acpi-v4.py` 26/26,
`test-check-acpi-v3.py` 23/23 — unchanged, no IPA lines hardcoded
there. `test-merged4.py` now **RESULT PASS (0 failures)**, 99 PASS
(was honest 97/2 under v7): only the checker-sha INFO line updated
to v8 with an audit comment; its exit0/fail=0 asserts were already
the expectation and now pass. `test-ipa-acpi.py` PASS (fixture
mode, 0 failing checks).
