# Moorea common ACPI audit — Galaxy A71 (SM7150)

Scope: Moorea **common** tables from Project-Silicium/Silicium-ACPI
`d95abf48088db3ee186d9c218d924fdfecd0673d`, `Silicon/Qualcomm/Moorea/`, audited
against mainline SM7150 DTS + A71 board DTS + Lineage r07 overlay + the A71 DSDT
(`acpi/a71.dsl`, not edited by this lane). Host-only; nothing flashed.

Deliverables (only files this lane created):

| Path | What |
|---|---|
| `acpi/moorea-fixed/*.aml` | 7 fixed tables (APIC, DBG2, FACP, FACS, GTDT, IORT, PPTT) |
| `acpi/moorea-fixed/*.asl` | readable sources (fresh `iasl -vt` dumps, edited where noted) |
| `acpi/moorea-fixed/Decompiled/*.dsl` | `iasl -d` dumps of shipped AMLs (validator input) |
| `patches/moorea-common-acpi.patch` | git binary patch: pristine Moorea dir → fixed set (applies in a Silicium-ACPI clone) |
| `scripts/test-moorea-fixed.py` | stdlib Python harness (compile + checksum + IORT refs + SMMU⊆DTS) |
| `logs/phase-moorea-iasl.log` | iasl compile log + IORT round-trip parse |
| `logs/phase-moorea-pyharness.log` | harness run (PASS, exit 0; seeded-defect run FAILs as expected) |
| `logs/phase-moorea-check.log` | `scripts/check-acpi.py` before/after |
| `logs/phase-moorea-patch.log` | patch apply + harness + validator in a fresh clone |

DTS shorthand: `dtsi` =
`a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`,
`a71.dts` = `.../qcom/sm7150-samsung-a71.dts`,
`ovl` = `a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`,
`pm6150.dtsi` = `.../qcom/pm6150.dtsi`, `a71.dsl` = `acpi/a71.dsl`.

## Per-table verdicts

| Table | Verdict | Evidence (file:line) | Change |
|---|---|---|---|
| APIC | **KEEP** | GICD `0x17A00000`, redistributors `0x17A60000..` inside intc reg `0x17A00000+0x10000`, `0x17A60000+0x100000` (dtsi:830-833) | none; recompiled byte-identical |
| GTDT | **KEEP** | timer frames `0x17C20000/21000/22000` (dtsi:2159, reg dtsi:2164, frames dtsi:2171-2172) | none; recompiled byte-identical |
| FACS | **KEEP** | all-zero v2 stub; FACS has no checksum field (byte 9 ⊂ reserved/Hardware Signature) | none; recompiled byte-identical |
| PPTT | **KEEP** | hierarchy only, no addresses to corroborate | none; recompiled byte-identical |
| DBG2 | **KEEP + checksum** | `\_SB.UARD` @`0xA88000` (a71.dsl:319,330), `\_SB.URS0` @`0xA600000` (a71.dsl:246,256) | checksum byte 9 `00`→valid (sum 0); content bytes otherwise untouched |
| FACP | **KEEP, reset neutralized + checksum** | Reset Register GAS was SpaceID 03 (EmbeddedControl), addr `0x9020B4`, width 0 — in no DTS `reg`, no DSDT node; nearest PMIC PON is SPMI `pon@800` reg `<0x800>` (pm6150.dtsi:43-44), not MMIO `0x9020B4`. Flags bit20 ResetSupported=0 already, ARM Flags PSCI=1 kept | GAS bytes 116–127 + reset value byte 128 zeroed; checksum fixed. PSCI reboot path unaffected. Origin of `0x9020B4` **UNRESOLVED** (likely sister/QRD EC encoding) — not invented, not reused |
| IORT | **KEEP trimmed (18→7 nodes)** | see node table below | binary patch (below); checksum was already valid, re-fixed after patch |
| CSRT | **DROP table** | both MMIO pairs garbage: `0x100000002` (pristine CSRT.dsl:35-36), Low `0x10004`/High `DEADF00D` (CSRT.dsl:64-65); bad checksum (should be `5F`); 27 KB QRD reference blob; no DTS corroboration | table not shipped |
| MCFG | **DROP table** | 4 ECAM segments `0x60000000/68000000/70000000/40000000`; `pci`/`pcie` = **0 hits** in dtsi + a71.dts + ovl | table not shipped (with IORT PCI node) |
| DSDT_Minimal | **EXCLUDE** | not a common table; A71 DSDT lane owns the DSDT | not copied to `moorea-fixed/` (pristine file left alone by the patch; installers must not list it) |

Checksums (byte-sum mod 256 == 0 required; FACS exempt, no checksum field):

| Table | before | after |
|---|---|---|
| APIC / GTDT / PPTT / IORT / MCFG | valid | valid (IORT re-fixed post-patch) |
| DBG2 | sum `0x2B`, byte9 `00` (should be `D5`) | valid |
| FACP | sum `0xC8`, byte9 `B0` (should be `E8`) | valid |
| CSRT | sum `0xA1`, byte9 `00` (should be `5F`) | dropped |
| FACS | sum `0x5F` (no checksum field — N/A) | unchanged |

## IORT node decisions (18 → 7)

All Output References in kept nodes point at the two SMMU nodes (offsets
`0x30`/`0x33C`), which precede every removed node, so removal keeps every
reference valid. Node Count 18→7, Table Length and checksum regenerated.

| Node (pristine) | Verdict | Evidence |
|---|---|---|
| SMMU v3 `0x15000000` span `0x100000` | **KEEP** | apps_smmu reg exact (dtsi:2061-2064); DSDT MMU0 `0x15000000` (a71.dsl:84,95) |
| SMMU v2 `0x05040000` span `0x10000` model 1 | **KEEP** | adreno_smmu exact (dtsi:1545-1548). No A71 DSDT MMIO node for it (validator WARN remains) — needed by GPU0 mappings; adding a DSDT node is the DSDT lane's call. **UNRESOLVED** DSDT-side |
| PCI RC (type 2, seg 0) | **DROP** | no PCIe node anywhere (`pci` 0 hits in dtsi/a71.dts/ovl). **UNRESOLVED**: SM7150 silicon PCIe may exist; restore only with DTS evidence |
| `\_SB.GPU0` (27 maps → both SMMUs) | **KEEP** | DSDT a71.dsl:405; gpu iommus SID 0 to adreno_smmu (dtsi:1380,1389) matches map `in=0x3030000→out 0`. Remaining maps are Moorea-trusted, not DTS-corroborated (**UNRESOLVED** individually) |
| `\_SB.JPGE` | DROP | `jpeg` 0 hits in dtsi/a71.dts/ovl; no DSDT node |
| `\_SB.ARPC` | DROP | 0 hits everywhere; no DSDT node. (Its output SIDs `0x1421…` match CDSP compute-cb SIDs dtsi:2536-2564 — partial DTS corroboration, still no DSDT path to attach) |
| `\_SB.IPA` | DROP | only IPA memory reservations (dtsi:319,324); no `iommus`, no DSDT node |
| `\_SB.USBA` | DROP | 0 hits everywhere; no DSDT node |
| `\_SB.NPU0` | DROP | only `npu_mem` reservation (dtsi:314) + thermal zone (a71.dts:579); no device node, no DSDT node |
| `\_SB.QDSS` | DROP | 0 hits everywhere |
| `\_SB.ADSP.ADCM` | DROP | remoteproc_adsp exists (dtsi:2341, enabled a71.dts:1677) but no DSDT ADSP node. (One SID `0x1001` matches q6asmdai dtsi:2418 — still no path) |
| `\_SB.QUP` | DROP | QUP wrappers exist with SIDs (dtsi:1891/1900 `0x203`, dtsi:1930/1939 `0x4c3`; gpi_dma1 `0x4d6` dtsi:1882) but A71 DSDT has no `\_SB.QUP` (SEs are IC00/IC07/IC09/UARD); retargeting would invent per-SE SIDs |
| `\_SB.SDC2` | **KEEP** | DSDT a71.dsl:209,220; sdhc2 reg (dtsi:1984-1986). DTS node has **no `iommus`** → SIDs `0x80/0x60` Moorea-trusted (**UNRESOLVED**) |
| `\_SB.URS0` | **KEEP** | DSDT a71.dsl:246,256; usb reg (dtsi:1242-1244); SID `0x540` exact DTS match (dtsi:1285) |
| `\_SB.UFS0` | **KEEP** | DSDT a71.dsl:184,195; ufshc reg (dtsi:1124). DTS node has **no `iommus`** → SID `0xa0` Moorea-trusted (**UNRESOLVED**) |
| `\_SB.USB0` | **RETARGET → `\_SB.URS0.USB0`** | A71 path is the USB0 child of URS0 (a71.dsl:258). Same mapping as URS0 (`0x80030000→0x540`, DTS dtsi:1285) — duplicate SID in pristine QRD set, kept for both names |
| `\_SB.GPU0.AVS0` | DROP | no AVS0 in DSDT (GPU0 child is MON0, a71.dsl:412) or DTS (`avs` 0 hits; GMU SID 5 is dtsi:1493,1515 with no DSDT path) |
| `\_SB.AMSS.QWLN` | DROP | remoteproc_mpss (dtsi:2577, a71.dts:1685) but no DSDT AMSS node; SID `0xc0` has no DTS `iommus` match |

## Source-format caveats (measured, do not "fix" blindly)

- Pristine `Decompiled/*.dsl` are verbose dumps (iasl 20230628); they do **not**
  recompile under iasl 20251212 (field-label errors). `*.asl` here are fresh
  `iasl -d -vt` dumps of pristine/fixed AMLs.
- **IORT.asl must not be used to regenerate IORT.aml.** iasl template
  recompilation truncates named-component Device Names (verified:
  `\_SB.GPU0` → `\_S`; the Intel template's own `\_SB.PCI0.DEV0` also vanishes).
  Shipped `IORT.aml` is a byte patch of pristine; `IORT.asl` is the readable
  record (compiles 0/0/0, SMMU bases verified; names corrupt on recompile).
- FACP.asl has X_DSDT=1 as an iasl-template compile workaround (Error 6318 if
  DSDT+X_DSDT both 0). Shipped FACP.aml keeps the vendor 0/0 (firmware
  installer patches table addresses); recompile differs only there + checksum.
- DBG2.asl recompiles to a 304-byte variant (OEM-data padding copy shrunk;
  ports/namepaths verified preserved). Shipped DBG2.aml is pristine +
  checksum fix only (348 bytes) — prefer shipped.
- APIC/GTDT/PPTT/FACS `.asl` + `iasl -z` reproduce pristine AMLs byte-for-byte.

## Verification (all logged)

1. `logs/phase-moorea-iasl.log` — every `*.asl` compiles 0 errors/0 warnings/
   0 remarks; shipped IORT round-trip: 7 nodes, refs resolve to the 2 SMMUs.
2. `scripts/test-moorea-fixed.py` → `logs/phase-moorea-pyharness.log`:
   **PASS, exit 0** (compile, checksums, IORT refs ⊆ DSDT namespace parsed from
   `a71.dsl`, SMMU bases ⊆ DTS reg bases). Seeded-defect run against pristine
   IORT/DBG2 FAILs with exactly the 11 absent refs + DBG2 checksum (exit 1).
3. `logs/phase-moorea-check.log` — `scripts/check-acpi.py` same-run before/after:
   Moorea FAILs **11 → 0**; totals fail `12 → 1`, warn `12 → 4`. The 1 remaining
   FAIL is DSDT-side iasl Warning 3141 (SDC2 `_DIS` without `_SRS`, a71.dsl:231)
   — parallel DSDT lane, not this lane. Remaining Moorea WARNs: CSRT/MCFG
   missing (dropped, deliberate), IORT `0x05040000` has no DSDT node (above).
   (Baseline in `ACPI-CHECK.md` was pass=27/fail=12/warn=16 at its run time;
   DSDT/DTS state has since drifted via parallel lanes — same-run comparison
   in the log is the honest delta.)
4. `logs/phase-moorea-patch.log` — fresh Silicium-ACPI clone @d95abf4:
   `git apply --check` + apply OK, patched AMLs byte-identical to
   `acpi/moorea-fixed/`, harness PASS, validator fail=1 (DSDT lane only).

## Unresolved items (need evidence, not invention)

1. IORT SMMU2 `0x05040000`: silicon + GPU mappings kept; no A71 DSDT node.
   Decide in DSDT lane (add MMU1-style node or accept WARN).
2. Stream IDs not corroborated by provided DTS (no `iommus` on those nodes):
   SDC2 `0x80/0x60`, UFS0 `0xa0`, most GPU0 multimedia maps. Kept from Moorea
   (SM7150-native vendor table) — flag if Windows DMA to these devices misbehaves.
3. PCIe/MCFG: dropped for lack of any DTS node. If A71 PCIe is ever enabled,
   restore both from pristine against a real PCIe DTS node.
4. FACP reset `0x9020B4` origin unknown; reset remains PSCI (flag already 0).
5. DROPPED IORT devices with partial DTS silicon (ARPC/CDSP SIDs, ADSP.ADCM,
   QUP wrappers, IPA, NPU, modem): re-add only when the DSDT lane creates the
   matching `\_SB.*` nodes; SIDs above are recorded in the table for that day.

## Integration steps (documented only — FD files not edited by this lane)

1. In a Silicium-ACPI clone @d95abf4 (or the MooreaPkg table source tree):
   `git apply patches/moorea-common-acpi.patch` (from this repo), or copy
   `acpi/moorea-fixed/*.aml` over `Silicon/Qualcomm/Moorea/`.
2. Delete `CSRT.aml`/`MCFG.aml` from the install list; do **not** install
   `DSDT_Minimal.aml`. In the FD variant (`patches/a71pkg-windows-acpi.patch`
   AcpiTables.inf Moorea list), remove the `Moorea/CSRT.aml` and
   `Moorea/MCFG.aml` lines (separate lane owns that file).
3. Rebuild FD Windows variant; confirm the 7 tables are installed alongside
   the A71 DSDT.
4. Gate before claiming bootability:
   `python3 scripts/test-moorea-fixed.py` (exit 0) and
   `python3 scripts/check-acpi.py acpi/a71.dsl --moorea acpi/moorea-fixed`
   (Moorea FAILs must stay 0; overall PASS additionally requires the DSDT
   lane's 3141 fix).
