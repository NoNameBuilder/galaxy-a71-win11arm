# SMMU / IORT stream-ID audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope: `scripts/test-smmu-iort.py`, this file, `logs/phase-smmu-*.log`.
No DSL/ASL/patch owned by other lanes was edited. Host-only; no device used.

## Snapshots and sources

- Start snapshot of `acpi/moorea-fixed/`: **empty** at
  `2026-12-11T18:19:04+02:00` (directory existed, zero files; listing and
  hash record in the lane log). The Moorea-fix lane populated it during
  this lane, so a second, late snapshot was taken read-only at
  `2026-12-11T18:27:52+02:00` and compared below. It was still unchanged
  at `18:29:18+02:00` (`diff -r` clean against the snapshot copy).
- Pristine Moorea IORT: Silicium-ACPI cloned to `tmp/phase-smmu/` and
  checked out at `d95abf48088db3ee186d9c218d924fdfecd0673d`.
  `Silicon/Qualcomm/Moorea/IORT.aml` sha256
  `57d9f7e48626843e59deed00e1d68b5e175cb4c13d3e46306345f6b49befc1fe`
  (3627 bytes). There is **no** pristine `IORT.asl` in that repo —
  only `IORT.aml` plus `Decompiled/IORT.dsl`, which is an iasl comment
  dump, not compilable ASL (measured: iasl errors 6126/6313; harness
  `--iort-asl` on it exits 2, `logs/phase-smmu-decompiled-asl.log`).
- Late Moorea-fixed IORT (read-only compare):
  `acpi/moorea-fixed/IORT.aml` sha256
  `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc`
  (1921 bytes, mtime 18:27:14); `IORT.asl` sha256
  `345ffd651a6cff64aaaebd4dd4e00bd0290de9bb724bd2ba7a4b5bf82362d6c2`.
  Its own header warns the `.asl` is a readable record and that
  regenerating the AML from it truncates Device Name fields.
- DT sources (harness defaults): mainline
  `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`;
  board `sm7150-samsung-a71.dts` in the same directory (the local name
  for the task's `sm7150-samsung-a715f.dts`; its model is
  "Samsung Galaxy A71 (SM-A715F)"); Lineage overlay
  `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts`.
  The board file and the r07 overlay contain **zero** `iommus`
  properties (harness parses 32 tuples, all from the dtsi), so they
  neither override nor add stream IDs.
- Extra corroboration, **not** a harness default:
  `/home/signalss/a71-mainline/stock-a71.dts`, the decompiled stock
  DTB (numeric phandles: `0x30` = apps SMMU, `0x1c5` = adreno SMMU).
  Cited as `stock:` below where it settles a mainline-vs-IORT question.
- ACPI presence: device names in `acpi/a71-perfect.dsl` (present:
  GPU0, SDC2, URS0, URS0.USB0, UFS0, plus MMU1 from `extra-gpu.dsl`;
  absent: JPGE, ARPC, IPA, USBA, NPU0, QDSS, ADSP.ADCM, QUP,
  GPU0.AVS0, AMSS.QWLN). Presence in the harness is by device *name*
  only, not full path — the path cases are called out by hand below.

## SMMU nodes (both sources agree on wiring)

| SMMU | DT node | DT reg / cells | DT interrupts (GIC_SPI) | IORT node |
|---|---|---|---|---|
| apps | `apps_smmu: iommu@15000000` (dtsi:2061-2064), compat `qcom,sm7150-smmu-500` | `0x15000000+0x100000`, `#iommu-cells=<2>` | SPI 65 (global), 96-118, 181-192, 315-343, 398-413 (dtsi:2068-2144), LEVEL_HIGH | type 3 @0x30, base `0x15000000`, span `0x100000`, model 3; global ACPI 97 (=SPI65), ctx 128-150/213-222/347-375/430-445 (=SPI96-118/181-190/315-343/398-413), PMU 100-105,126,127 |
| adreno | `adreno_smmu: iommu@5040000` (dtsi:1545-1549), compat `qcom,sm7150-smmu-v2` | `0x05040000+0x10000`, `#iommu-cells=<1>` | SPI 229,231 (global), 364-371 (ctx), LEVEL_HIGH (dtsi:1551-1560) | type 3 @0x33c, base `0x05040000`, span `0x10000`, model 1; global ACPI 263/261 (=SPI231/229), ctx 396-403 (=SPI364-371), PMU 225 |

IORT interrupt lists match the DT lists exactly (apps ctx ranges are
the four DT ranges; adreno global/ctx likewise). No IRQ conflict in
this lane. The second DT cell for apps SMMU tuples is a mask/flags
cell (recorded by the harness, not expanded); matching below is exact
first-cell equality.

## DT truth — every `iommus` tuple in the three source files

32 tuples on 25 nodes, all in `sm7150.dtsi`. SID = first cell.

| Device node (label) | SMMU | DT SID(s) (mask) | Source |
|---|---|---|---|
| `venus: video-codec@aa00000` | apps | 0x1080 (0x60) | dtsi:926 |
| `cryptobam: dma-controller@1dc4000` | apps | 0x504, 0x514 (0x11) | dtsi:1215-1216 |
| `crypto: crypto@1de0000` | apps | 0x504, 0x514 (0x11) | dtsi:1224-1225 |
| `usb0: usb@a600000` | apps | 0x540 (0) | dtsi:1285 |
| `gpu: gpu@5000000` | adreno | 0 | dtsi:1389 |
| `gmu: gmu@506a000` | adreno | 5 | dtsi:1515 |
| `mdss_mdp: display-subsystem@ae00000` | apps | 0x800 (0x440) | dtsi:1579 |
| `gpi_dma0: dma-controller@800000` | apps | 0x216 (0) | dtsi:1865 |
| `gpi_dma1: dma-controller@a00000` | apps | 0x4d6 (0) | dtsi:1882 |
| `qupv3_0: geniqup@8c0000` | apps | 0x203 (0) | dtsi:1900 |
| `qupv3_1: geniqup@ac0000` | apps | 0x4c3 (0) | dtsi:1939 |
| `wifi: wifi@18800000` | apps | 0x240 (0x1) | dtsi:2308 |
| `q6asmdai: dais` (ADSP apr/q6asm) | apps | 0x1001 (0) | dtsi:2418 |
| ADSP fastrpc `compute-cb@10..15` | apps | 0x1b23..0x1b28 (0) | dtsi:2446,2452,2458,2464,2470,2476 |
| CDSP fastrpc `compute-cb@1..5` | apps | 0x1421/0x1441, 0x1422/0x1442, 0x1423/0x1443, 0x1424/0x1444, 0x1425/0x1445 (0) | dtsi:2536,2543,2550,2557,2564 |
| CDSP fastrpc `compute-cb@6` | apps | 0x1406 (0x60) | dtsi:2571 |

No `iommus` property exists in mainline DT for UFS (`ufshc@1d84000`,
dtsi:1124) or microSD (`sdhci_2`), and none in stock DT either
(stock `ufshc@1d84000` :3733 and `sdhci@8804000` :3639 have no
`iommus`). That absence is itself evidence, used below.

## IORT truth — pristine Moorea decode (18 nodes, 85 mappings)

Struct decode (Python `struct`, no external libs): table header
(node count 18 @36, node offset 48), per-node type/length/revision,
mapping count/offset at +8, then node-specific data, then 20-byte
mappings `{input base, id count, output base, output ref, flags}`.
Output ref is a byte offset from table start to the SMMU node;
output SID = output base + (input − input base) over the count.

SMMU nodes: @0x30 apps `0x15000000` (above), @0x33c adreno
`0x05040000` (above). All mapping output refs resolve to one of these
two (harness PASS). RC node @0x3d0 (type 2, 2 mappings). 15 named
components (type 1). Encoded inputs below are verbatim.

| IORT node (offset) | Encoded input → output SID (count+1 values) @ SMMU |
|---|---|
| RC @0x3d0 | 0x87030080→0x1e00 (128), 0x87030100→0x1d80 (128) @apps |
| `\_SB.GPU0` @0x41c (27) | 0x030a0000→2, 0x03030000→0 (2: 0,1), 0x03030002→4, 0x03030003→5 @adreno; 0x00030000→0x800, 0x00030001→0x802, 0x000a0000→0x801, 0x06030000→0xc1c, 0x060a0000→0xc1d, 0x0c030000→0x434 (2), 0x0c030002→0x424 (2), 0x0c030004→0x43f, 0x0c030005→0x432, 0x0c030006→0x436 (2), 0x0c030008→0x438 (2), 0x0c03000a→0x426 (2), 0x0c090000→0x43c, 0x0c090001→0x43d, 0x0c090002→0x43e, 0x0c090003→0x433, 0x04030000→0xc20, 0x04030001→0xc40, 0x04090000→0xc21, 0x04090001→0xc25, 0x040a0000→0xc23, 0x040b0000→0xc24, 0x040b0001→0xc44 @apps |
| `\_SB.JPGE` @0x675 | 0x02030000→0xd80, 0x02030001→0xda0 @apps |
| `\_SB.ARPC` @0x6da (19) | 0x17030010→0x1003 (3), 0x17030000→0x1421, 0x17030002→0x1422, 0x17030004→0x1423, 0x17030006→0x1424, 0x17030008→0x1425, 0x1703000a→0x1426, 0x1703000c→0x1427, 0x1703000e→0x1428, 0x17030001→0x1401, 0x17030003→0x1402, 0x17030005→0x1403, 0x17030007→0x1404, 0x17030009→0x1405, 0x1703000b→0x1406, 0x1703000d→0x1407, 0x1703000f→0x1408, 0x170a0000→0x1429, 0x170a0001→0x1409 @apps |
| `\_SB.IPA` @0x893 | 0x0b030000→0x440 (4) @apps |
| `\_SB.USBA` @0x8e4 | 0x07030005→0x100f @apps |
| `\_SB.NPU0` @0x935 | 0x18030000→0x1441 (2), 0x18030002→0x1461 (2), 0x18030004→0x1481 (2), 0x180a0000→0x1445, 0x180a0001→0x1465, 0x180a0002→0x1485 @apps |
| `\_SB.QDSS` @0x9ea | 0x89030000→0x4a0, 0x89030001→0x480 @apps |
| `\_SB.ADSP.ADCM` @0xa4f | 0x07030000→0x1001, 0x07030001→0x102f, 0x07030002→0x1030 (2), 0x07030004→0x1026 @apps |
| `\_SB.QUP` @0xadc | 0x13030000→0x56, 0x13030001→0x43, 0x10030000→0x4d6, 0x10030001→0x4c3 @apps |
| `\_SB.SDC2` @0xb69 | 0x86030000→0x80, 0x86030001→0x60 @apps |
| `\_SB.URS0` @0xbce | 0x80030000→0x540 @apps |
| `\_SB.UFS0` @0xc1f | 0x81030000→0xa0 @apps |
| `\_SB.USB0` @0xc70 | 0x80030000→0x540 @apps (duplicate of URS0) |
| `\_SB.GPU0.AVS0` @0xcc1 (11) | 0x01030000→0xca0, …0001→0xd20, …0002→0xd60, …0003→0xce2, …0004→0x820, …0005→0x860, …0006→0x840, …0007→0xc80, …0008→0xd00, …0009→0xcc0, …000a→0xd40 @apps (all inputs 0x010300xx) |
| `\_SB.AMSS.QWLN` @0xdda | 0x11030000→0xc0 (2) @apps |

Encoded-input pattern (inferred, consistent across Moorea/Rennell/
Cedros in the same repo): top byte = Qualcomm master/group ID
(GPU0-adreno 0x03, display 0x00, camera AVS0 0x01, USB/audio 0x07,
QUP 0x10/0x13, ARPC 0x17, NPU 0x18…), second byte = context type
(0x03 normal; 0x0a matches the *secure* CBs in stock DT — display
0x801 and gfx3d_secure 2 — 0x09/0x0b other Qualcomm context types,
not decoded here), low 16 bits = sequential stream index. The input
is what the master is programmed to present; the output base is the
actual SMMU stream ID. That is why DT SIDs 0/5 "conflict" with
encoded inputs only at input level — as outputs they match (below).

## Diff — DT vs pristine IORT (SID-set per SMMU, harness-measured)

Harness log: `logs/phase-smmu-harness.log` (exit 1 by design, see
semantics). Counts:

- DT tuples: **32** (apps 30, adreno 2). Unique DT SIDs: 30
  (16 + 14; crypto duplicates 0x504/0x514 across two nodes).
- **MATCH: 16 tuples** — apps 0x540, 0x800, 0x4d6, 0x4c3, 0x1001,
  0x1421–0x1425, 0x1441, 0x1442, 0x1445, 0x1406 (14), adreno 0, 5 (2).
- **MISMATCH / DT-ONLY: 16 tuples, 14 unique SIDs** — apps 0x1080
  (venus), 0x504/0x514 (cryptobam + crypto, ×2 nodes each), 0x216
  (gpi_dma0), 0x203 (qupv3_0), 0x240 (wifi), 0x1b23–0x1b28 (ADSP CBs),
  0x1443, 0x1444 (CDSP CB3/CB4 second tuples). Adreno DT-ONLY: none.
- **IORT-ONLY: 338 expanded SIDs** — apps 335 (93 named-component
  outputs + 256 RC outputs 0x1d80–0x1dff/0x1e00–0x1e7f), adreno 3
  (1, 2, 4). Named-only IORT-ONLY = 82. Most are extra context banks
  under reference named components, not A71 DT devices.

Per-device reading (the SID-set above is the measured part; device
grouping under GPU0/ARPC/NPU0 is reference-DSDT grouping, §verdicts):

| DT device | DT SID → IORT output | Class |
|---|---|---|
| gpu (adreno) | 0 → 0 (input 0x03030000, also covers 1) | MATCH |
| gmu (adreno) | 5 → 5 (input 0x03030003) | MATCH |
| mdss (apps) | 0x800 → 0x800 (GPU0, input 0x00030000) | MATCH |
| usb0 (apps) | 0x540 → 0x540 (URS0 and USB0 nodes) | MATCH |
| qupv3_1 / gpi_dma1 | 0x4c3 / 0x4d6 → same (QUP node) | MATCH |
| q6asmdai | 0x1001 → 0x1001 (ADSP.ADCM) | MATCH (SID-set) |
| CDSP CB1–6 | 0x1421–25, 0x1441, 0x1442, 0x1445, 0x1406 → present under ARPC/NPU0; 0x1443, 0x1444 absent | MATCH ×9 tuples, MISMATCH ×2 |
| venus, crypto/bam, gpi_dma0, qupv3_0, wifi, ADSP CBs | SIDs above, no IORT output anywhere | MISMATCH (DT-ONLY) ×14 tuples incl. crypto dup |
| UFS0, SDC2 (ACPI-present) | no DT `iommus`; IORT outputs 0xa0 / 0x80,0x60 | IORT-ONLY |
| JPGE, ARPC, IPA, USBA, NPU0, QDSS, ADSP.ADCM, QUP, AVS0, AMSS.QWLN, RC | named/RC nodes with no A71 ACPI device (perfect) | IORT-ONLY (trim) |

Stock DTB settles the headline GPU question: stock adreno CBs are
`gfx3d_user` SID 0, `gfx3d_secure` SID 2, `gmu_user` SID 4,
`gmu_kernel` SID 5 (stock:17533,17540,17581,17587) — exactly the
IORT GPU0 adreno outputs {0,1(range),2,4,5}. Mainline DT lists only
gpu 0 / gmu 5 because it collapses user/secure CBs; it does not
contradict IORT. Stock also has display CB 0x801 (`smmu_sde_sec_cb`,
stock:8760), matching IORT output 0x801.

## Provenance — where Moorea IORT stream IDs come from

Verdict: **Qualcomm EDK2 SM7150-family reference table, reused by
Silicium for surya; not measured from any retail phone, not
phoenix-specific, not a52q.**

Evidence, all in the pinned clone:

- Header: OEM ID `QCOM  `, OEM Table ID `QCOMEDK2`, OEM Revision
  `0x7150`, compiler INTL 20230628 (Silicium recompiled the EDK2
  table; the OEM/revision fields are the original EDK2 ones).
- `Silicon/Qualcomm/Moorea/DSDT_Minimal.asl` DefinitionBlock OEM
  Table ID is likewise SM7150 — Moorea is the SM7150 Silicon entry.
- `Platforms/Xiaomi/surya/AcpiTables.inf` binds `Moorea/IORT.aml`
  (with the whole Moorea table set) to surya. There is **no**
  surya-specific IORT file anywhere in the repo.
- `Platforms/Samsung/a52q/AcpiTables.inf` binds **Rennell** IORT
  (OEM Revision 0x7125), not Moorea. Decoded Rennell vs Moorea:
  named-component mappings are **identical** (every input/output/
  SMMU pair); the only differences are Moorea's RC node vs
  Rennell's `\_SB.QSPI0` node. So the SID allocation is shared
  SM7125/SM7150 EDK2 reference allocation, not a surya measurement.
- No `phoenix` platform exists in the repo (glob empty). Cedros
  (SM7350, OEM Rev 0x7350) IORT in the same repo has *different*
  outputs (e.g. display 0x900 not 0x800, UFS 0x80 not 0xa0), proving
  outputs are SoC-allocation-specific — which is why the
  DT-vs-Moorea comparison above is a real test, and why the many
  exact output matches matter.

## Verdicts per mapping group

Labels: TRUST-DT (use DT/stock SID), TRUST-IORT (use IORT output,
reason named), UNRESOLVED (neither source settles it; needs evidence
in the last section). 8 UNRESOLVED groups.

| Group | Verdict | Reason / values |
|---|---|---|
| Adreno outputs 0, 2, 4, 5 (GPU0 inputs 0x03030000/0x030a0000/0x03030002/0x03030003) | TRUST-IORT (= stock DT) | Stock CBs 0/2/4/5 exactly; mainline DT 0/5 is a collapsed subset, not a conflict. Keep all four mappings + encoded inputs verbatim. |
| Adreno output 1 (spill from input 0x03030000 count=1) | **UNRESOLVED-1** | No stock CB at SID 1, no DT node. Keep the range as-is (harmless extra context) until GPU driver input usage is known. |
| Display outputs 0x800, 0x801 (GPU0 inputs 0x00030000/0x000a0000) | TRUST-IORT (= stock DT) | Stock mdp 0x800 (mask 0x440) + `smmu_sde_sec_cb` 0x801. |
| GPU0 apps output 0x802 and other GPU0 apps outputs (0xc1c,0xc1d, 0x424–0x43f, 0xc20,0xc21,0xc23,0xc24,0xc25,0xc40,0xc44) | **UNRESOLVED-2** | No stock CB 0x802 (grep empty); the rest are reference camera/display-adjacent banks grouped under GPU0 with no A71 DT/mainline or perfect-ACPI device. Defer/trim per recipe below; do not attribute them to GPU0 in A71 docs. |
| USB 0x540 (URS0 + USB0 nodes, input 0x80030000) | TRUST-DT = IORT (MATCH) | DT dtsi:1285 and stock (0x540) agree with both IORT nodes. |
| UFS0 output 0xa0 (input 0x81030000) | **UNRESOLVED-3** | No DT/stock `iommus` for UFS at all. Only evidence is the EDK2 allocation (Moorea=Rennell=0xa0; Cedros differs, so it is SoC-specific). Keep IORT value — there is no DT value to prefer. |
| SDC2 outputs 0x80, 0x60 (inputs 0x86030000/01) | **UNRESOLVED-4** | Same situation as UFS0: no DT/stock `iommus` for sdhci_2. Keep IORT values. |
| QUP-node outputs 0x4d6, 0x4c3 | TRUST-DT = IORT (MATCH) | DT gpi_dma1/qupv3_1 agree. (No QUP ACPI device in perfect yet — mapping is for a future device.) |
| QUP-node outputs 0x56, 0x43 (inputs 0x13030000/01) | **UNRESOLVED-5** | No DT counterpart (qupv3_0 wrapper is 0x203, gpi_dma0 is 0x216). Identity (which SE masters) unknown from available sources. |
| DT-ONLY: venus 0x1080, gpi_dma0 0x216, qupv3_0 0x203, wifi 0x240, crypto 0x504/0x514, ADSP CBs 0x1b23–0x1b28 | TRUST-DT | Mainline and stock agree on every one (stock: venus 0x1080 :8391, gpi 0x216 :833, qupv3_0 CB 0x203 :7858, wifi 0x240 :4981, qcrypto 0x504/0x514 :3847, ADSP CBs :3164–3199). If/when ACPI devices are added for these, IORT outputs must be these SIDs (plus stock-only venus secure CB 0x1084 :8399 if venus-secure is ever modelled). Input encoding for new mappings must come from the EDK2 reference for that master — do **not** invent it from the DT SID. |
| Crypto BAM pipe node: stock `qcedev` 0x506/0x516 (:3815) vs mainline `cryptobam` 0x504/0x514 (dtsi:1215) | **UNRESOLVED-6** | Mainline comment claims "streams 0x504/0x514 from stock" for both nodes, but stock splits them (qcrypto node 0x504/0x514 at :3847, qcedev node 0x506/0x516 at :3815, both covering crypto+BAM regs). Suspected mainline copy error for the BAM node. No crypto ACPI device exists yet, so nothing to fix in IORT today. |
| CDSP second SIDs 0x1443, 0x1444 (DT + stock) absent from IORT | **UNRESOLVED-7** | DT/stock agree, IORT NPU0 ranges jump 0x1442 → 0x1461. Why the reference omits them (secure-CB modelling?) is unknown. No CDSP ACPI device in perfect. |
| ARPC / NPU0 / ADSP.ADCM / USBA grouping vs DT ADSP/CDSP/NPU CBs (SID-set overlaps: 0x1001, 0x1401–0x1409, 0x1421–0x1429, 0x1441,0x1442,0x1445, 0x1461…) | **UNRESOLVED-8** | Outputs overlap DT CB SIDs (and stock `msm_npu` SID 0x1461 :17598), but which reference named device owns which DT CB is not deducible from DT+IORT alone. All four named devices are absent from perfect, so they are trim items regardless. |
| JPGE, IPA, QDSS, GPU0.AVS0, AMSS.QWLN, RC (PCIe) | IORT-ONLY trim (no SID verdict needed) | No A71 ACPI device in perfect, no PCIe DT node (cf. ACPI-CHECK MCFG note). Their outputs (JPGE 0xd80/0xda0, IPA 0x440–443, QDSS 0x480/0x4a0, AVS0 camera banks, AMSS.QWLN 0xc0/c1, RC 0x1d80/0x1e00 ranges) must not ship pointing at absent devices. |

## Late Moorea-fixed compare (read-only, not edited by this lane)

`acpi/moorea-fixed/IORT.aml` (sha256 above): 7 nodes — both SMMUs,
`\_SB.GPU0` (all 27 pristine mappings verbatim), `\_SB.SDC2`,
`\_SB.URS0`, `\_SB.UFS0`, `\_SB.URS0.USB0` (retargeted from
`\_SB.USB0`). Dropped: RC, JPGE, ARPC, IPA, USBA, NPU0, QDSS,
ADSP.ADCM, QUP, GPU0.AVS0, AMSS.QWLN. That matches the trim verdicts
above. Harness on it (`logs/phase-smmu-moorea-fixed-late.log`):
decode PASS, DT MATCH tuples drop 16→4 and DT-ONLY rises 16→28 —
**not a regression**: the dropped nodes were the only IORT homes of
QUP/ADSP/CDSP SIDs for devices that have no ACPI device in perfect.
For ACPI-present devices specifically (gpu/gmu/mdss/usb DT SIDs,
SDC2/UFS0 IORT-only), pristine and late-fixed are equivalent: zero
blocking DT-ONLY mismatches in both. Remaining IORT-ONLY in
late-fixed: 33 expanded SIDs, all under GPU0 extras + SDC2 + UFS0.

## Recommended IORT edits (prose recipe for Moorea-fix / integration)

No patch file is provided by this lane. Apply to the Moorea IORT
binary-patch workflow already used in `acpi/moorea-fixed/` (its
`.asl` is a record only — do not regenerate the AML from it):

1. Keep both SMMU nodes @0x30 (`0x15000000`) and @0x33c
   (`0x05040000`) with pristine IRQ/PMU data. Verified vs DT.
2. Keep `\_SB.GPU0` adreno mappings exactly: input `0x030a0000`→2,
   `0x03030000`→0 count 1, `0x03030002`→4, `0x03030003`→5, all
   output-ref @0x33c. Keep display mappings `0x00030000`→0x800 and
   `0x000a0000`→0x801 @0x30. (UNRESOLVED-1/2 items ride along; they
   are inert until a driver presents those inputs.)
3. Decide GPU0 apps extras (UNRESOLVED-2: 0x802, 0xc1c/0xc1d,
   0x424–0x43f series, 0xc20–0xc44 series @0x30): recommended =
   drop them from the A71 IORT (no such ACPI sub-devices in
   perfect; attributing camera banks to GPU0 misleads Windows
   device matching). If Moorea-fix keeps them for GRPID fidelity,
   record that decision — SID correctness is not the issue,
   device ownership is.
4. Keep `\_SB.UFS0` input `0x81030000`→0xa0 and `\_SB.SDC2` inputs
   `0x86030000`→0x80, `0x86030001`→0x60 @0x30 (UNRESOLVED-3/4: only
   evidence available; removal would leave present ACPI devices
   with no SMMU mapping at all, which is strictly worse).
5. USB: keep the retargeted `\_SB.URS0.USB0` mapping
   `0x80030000`→0x540. The duplicate standalone `\_SB.URS0` mapping
   (same input/output) is harmless; keep only if the URS0 glue
   driver binds the parent, otherwise drop one to avoid duplicate
   input ranges. Either way output must stay 0x540.
6. Do not re-add QUP/ARPC/NPU0/ADSP.ADCM/USBA/JPGE/IPA/QDSS/AVS0/
   AMSS.QWLN/RC nodes until a corresponding ACPI device exists in
   the DSDT. When a QUP-container device is added, re-add `\_SB.QUP`
   inputs `0x10030000`→0x4d6, `0x10030001`→0x4c3 first (MATCH);
   0x56/0x43 stay out until UNRESOLVED-5 is settled.
7. Future devices (venus, wifi, crypto, ADSP/CDSP CBs): add mappings
   with outputs = TRUST-DT SIDs in the verdict table, **only** with
   an encoded input taken from the EDK2 reference IORT for that
   master. DT SID alone is not an input encoding.

## What would settle the unresolved items

Honest limit: **stock ACPI does not exist on Android A71** — there is
no retail Samsung IORT to dump, so no UNRESOLVED item can be closed
by "dump the stock table". What could settle them:

- A70/A71 Windows bootchain evidence: an `iasl -d` dump of the IORT
  actually used by a working SM7150 Windows install (e.g. a
  Mu-Silicium/raffaello surya or phoenix build's installed table,
  diffed against pristine Moorea) — settles UFS/SDC/QUP/CDSP items
  if that build DMA-works.
- On-device register reads under UEFI (shell/`mm`): master SID
  registers for UFS HC (`0x1d84000` aperture), sdhci_2, GPU/GMU and
  MDSS — read the programmed stream IDs directly. Settles
  UNRESOLVED-3/4 and the adreno SID-1 question.
- Qualcomm EDK2/QRD source for the SM7150 IORT generator (the
  `QCOMEDK2` table's source): settles every encoded input and the
  GPU0-apps grouping (UNRESOLVED-2/5/8).
- TZ/hyp SMMU configuration dump from stock firmware (XBL/TZ
  SMMU SID programming): settles crypto-BAM (UNRESOLVED-6) and
  CDSP 0x1443/0x1444 (UNRESOLVED-7).
- Stock DTB is already exhausted as evidence (used above); it is a
  DT, not an ACPI table, and has no UFS/SDC `iommus` at all.

## Harness

`scripts/test-smmu-iort.py` (stdlib only). Defaults: the three DTS
files above; IORT AML from `acpi/moorea-fixed/IORT.aml` if present,
else the pristine clone path; scratch `tmp/phase-smmu/harness-scratch`.

```sh
python3 scripts/test-smmu-iort.py                 # pristine-or-fixed default IORT
python3 scripts/test-smmu-iort.py --iort-aml tmp/phase-smmu/Silicium-ACPI/Silicon/Qualcomm/Moorea/IORT.aml
python3 scripts/test-smmu-iort.py --strict        # also fail on any IORT-ONLY SID
python3 scripts/test-smmu-iort.py --iort-asl <genuine-asl>   # DefinitionBlock ASL
```

Exit semantics (also in the script docstring): 2 = parse/compile/
resolve failure; 1 = mismatch; 0 = pass. **Default exit 1 if any
DT-ONLY (MISMATCH) SID exists among the parsed SM7150/A71 DT tuples**
— pristine Moorea therefore exits 1 legitimately (16 DT-ONLY
tuples, mostly devices with no ACPI device yet). `--strict`
additionally fails on any IORT-ONLY SID. "IORT compiles" = genuine
ASL compiles with iasl, or AML parses under `iasl -d` (the upstream
Decompiled `.dsl` is not compilable ASL and is rejected, exit 2).
Every IORT output ref is asserted to resolve to an SMMU node.

Results: pristine `logs/phase-smmu-harness.log` (PASS compile/decode,
16 MATCH / 16 MISMATCH tuples, RESULT FAIL exit 1);
`logs/phase-smmu-strict.log` (exit 1); late-fixed
`logs/phase-smmu-moorea-fixed-late.log` (PASS decode 7 nodes,
4 MATCH / 28 MISMATCH tuples, exit 1 — see compare section);
`logs/phase-smmu-moorea-fixed-asl.log` (exit 2, record-only ASL).
Seed test: one byte-patch of a pristine copy (adreno output 5→6 at
GPU0 map3, checksum fixed) in `logs/phase-smmu-seed.log` — harness
reports `gmu sid=5` newly MISMATCH, mismatch count 16→17, exit 1.

Parser limits (honest): DT mask second cells are recorded, not
expanded — matching is exact first-cell SID equality. ACPI presence
is device-name based, not full-path (USB0 path handled in prose).
Stock DTB corroboration is manual citation, not harness-parsed
(its numeric phandles would need a phandle-resolution pass).
