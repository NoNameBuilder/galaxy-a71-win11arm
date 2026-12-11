# IORT SMMU stream-ID adjudication — Galaxy A71 (SM-A715F, SM7150)

Lane DV. Host-only, no device. `acpi/moorea-fixed/IORT.aml/.asl`
read-only (not edited, not regenerated). Deliverables:
`acpi/IORT-AUDIT.md` (this file), `patches/iort-sid-fix.patch`
(NEGATIVE, see §Patch), `scripts/test-iort-sid.py`,
`logs/phase-iort-*.log`. Scratch `tmp/phase-iort/` removed at end.

Verdict labels (per task): **TRUST-IORT** (DT absent/silent, sister
same) / **DT-CONFIRMS** (DT first-cell == IORT output) / **CONFLICT**
(DT cell != IORT SID; both tabled, no silent pick; patch spec only
if DT+sister agree against IORT) / **UNRESOLVABLE** (no DT/sister
evidence either way for a value). Sub-verdicts are given where a
named group mixes cases; the primary verdict is the one counted.

## Sources and method

| Source | Detail |
|---|---|
| Current IORT | `acpi/moorea-fixed/IORT.aml` 1921 B, sha256 `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc`; structural binary decode (this lane + harness): 7 nodes, 32 mapping entries. Record cross-check: `IORT.asl` Device-Name→Input/Output triples match all kept AML maps (harness-asserted). |
| Pristine/sister IORT | Silicium-ACPI clone `tmp/phase-iort/Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d` (cleaned at end; harness re-decodes from Mu-tree copy `/home/signalss/a71/uefi/Silicium-ACPI/…` byte-identical sha256s). Moorea `IORT.aml` sha256 `57d9f7e4…` 3627 B, 18 nodes/85 maps; Rennell sha256 `769d61da…` 3616 B, 18/84. **No pristine `IORT.asl` upstream** (only `.aml` + `Decompiled/IORT.dsl` iasl comment dump). |
| Sister bindings | surya `Platforms/Xiaomi/surya/AcpiTables.inf:17` `ASL\|Moorea/IORT.aml`; a52q `Platforms/Samsung/a52q/AcpiTables.inf:17` `ASL\|Rennell/IORT.aml`. Decoded Moorea vs Rennell: **all named-component maps identical** (input/count/output/SMMU); only diff is Moorea RC node vs Rennell `\_SB.QSPI0`. Cedros (SM7350) differs (e.g. UFS0 0x80, SDC2 0x4a0) — allocation is SoC-specific, not invented. (Cedros blob itself has byte9=0/invalid checksum upstream; structural decode only.) |
| DT mainline | `/home/signalss/a71-mainline/linux-mainline/…/qcom/sm7150.dtsi` + `sm7150-samsung-a71.dts`: 48 `iommus` tuples (46+2). SID = first cell; mask cells recorded, never expanded. |
| DT stock | downstream `/home/signalss/a71-mainline/linux-android/…/qcom/sdmmagpie.dtsi` + `sdmmagpie-{gpu,npu,qupv3,camera,sde}.dtsi`: 73 tuples. Retail corroboration: decompiled `stock-a71.dts` (phandles `0x30`=apps, `0x1c5`=kgsl/adreno), lines cited per group. r07 overlay: 0 `iommus`. |
| Prior lanes | `acpi/SMMU-AUDIT.md` (8 unresolved, see discrepancy note), `acpi/UFS-SDC-SMMU-AUDIT.md`, `MOOREA-AUDIT.md` (binary-patch record), `FD8-REPORT.md:92` (shipped IORT = moorea-fixed 1921 B sha above). |

**Sparse-checkout incident (mid-lane, external):** a parallel lane
applied a git sparse-checkout (skip-worktree `S`) that removed
`acpi/moorea-fixed/` and most of `acpi/` from the working tree
(git status stays clean). No lane file was edited by this lane and
nothing was regenerated: `git show HEAD:acpi/moorea-fixed/IORT.aml`
blob is byte-identical to the lane-start working copy (1921 B,
sha256 `23de5c3c…` above; `.asl` blob sha256 `345ffd65…`), and the
harness falls back to that HEAD blob when the working-tree copy is
absent. All line citations below were verified against the
pre-incident working tree / HEAD blobs.

IORT decode: header node-count @36, node-offset @48; per node
type/length, mapping count/offset @+8; SMMU type-3 base @+16;
named type-1 device name @+29; mappings are 20 B
`{input base, id count, output base, output ref, flags}`.
Output SID(s) = output base … +count. Output-base **file offset**
= node_off + map_off + idx*20 + 8 (the byte a binary patch would
touch; none is applied — see §Patch).

### Discrepancy: where the 8 groups actually live

The task brief attributes the 8-group list to
`acpi/PERFECT-AUDIT.md`. That file has **no IORT/SID unresolved
list** (grep `IORT|SID` = 0 hits; its UNRESOLVED #1–15, lines
87–140, are TLMM/charger/`_LPI`/PEP0/BTNS/GENI/clocks/regulators).
The verbatim 8-group list is `acpi/SMMU-AUDIT.md` §Verdicts,
UNRESOLVED-1…8 (`:213,215,217,218,220,222,223,224`):

| # | Verbatim key phrase (SMMU-AUDIT.md) | Lane group |
|---|---|---|
| 1 | "Adreno output 1 (spill from input 0x03030000 count=1)" `:213` | G1 adreno SID1 |
| 2 | "GPU0 apps output 0x802 and other GPU0 apps outputs (0xc1c,0xc1d, 0x424–0x43f, 0xc20…0xc44)" `:215` | G2 GPU0-apps extras |
| 3 | "UFS0 output 0xa0 (input 0x81030000)" `:217` | G3 UFS 0xa0 |
| 4 | "SDC2 outputs 0x80, 0x60" `:218` | G4 SDC2 |
| 5 | "QUP-node outputs 0x56, 0x43 (inputs 0x13030000/01)" `:220` (with 0x4d6/0x4c3 MATCH `:219`) | G5 QUP |
| 6 | "Crypto BAM pipe node: stock qcedev 0x506/0x516 vs mainline cryptobam 0x504/0x514" `:222` | G6 crypto-BAM |
| 7 | "CDSP second SIDs 0x1443, 0x1444 (DT + stock) absent from IORT" `:223` | G7 CDSP gap |
| 8 | "ARPC / NPU0 / ADSP.ADCM / USBA grouping vs DT ADSP/CDSP/NPU CBs" `:224` | G8 ARPC/NPU/ADSP grouping |

### Binary-patch precedent (moorea-fixed, read-only quote)

`MOOREA-AUDIT.md:55-57`: "All Output References in kept nodes
point at the two SMMU nodes (offsets `0x30`/`0x33C`)… Node Count
18→7, Table Length and checksum regenerated." `:85-89`:
"**IORT.asl must not be used to regenerate IORT.aml.** iasl
template recompilation truncates named-component Device Names
(verified: `\_SB.GPU0` → `\_S`)… Shipped `IORT.aml` is a byte
patch of pristine; `IORT.asl` is the readable record."
Same warning heads `acpi/moorea-fixed/IORT.asl:1-8`. Any future
SID patch must follow this form (byte patch + checksum), never
ASL regeneration. No such patch is spec'd here (§Patch).

## Current IORT — parsed table (all entries)

SMMU nodes: @0x30 type3 base `0x15000000` span `0x100000` model 3
(apps); @0x33c type3 base `0x05040000` span `0x10000` model 1
(adreno). Both match DT (`sm7150.dtsi:2315` apps_smmu,
`:1783` adreno_smmu). 5 named nodes, 32 maps, 38 expanded outputs.

| Node @off | # | Input base | Cnt | Output SID (expanded) | SMMU (ref) | Out-base fileoff |
|---|---|---|---|---|---|---|
| `\_SB.GPU0` @0x3d0 | 0 | 0x030a0000 | 0 | 0x2 | adreno (0x33c) | 0x415 |
| | 1 | 0x03030000 | 1 | 0x0, 0x1 | adreno | 0x429 |
| | 2 | 0x03030002 | 0 | 0x4 | adreno | 0x43d |
| | 3 | 0x03030003 | 0 | 0x5 | adreno | 0x451 |
| | 4 | 0x00030000 | 0 | 0x800 | apps (0x30) | 0x465 |
| | 5 | 0x00030001 | 0 | 0x802 | apps | 0x479 |
| | 6 | 0x000a0000 | 0 | 0x801 | apps | 0x48d |
| | 7 | 0x06030000 | 0 | 0xc1c | apps | 0x4a1 |
| | 8 | 0x060a0000 | 0 | 0xc1d | apps | 0x4b5 |
| | 9 | 0x0c030000 | 1 | 0x434, 0x435 | apps | 0x4c9 |
| | 10 | 0x0c030002 | 1 | 0x424, 0x425 | apps | 0x4dd |
| | 11 | 0x0c030004 | 0 | 0x43f | apps | 0x4f1 |
| | 12 | 0x0c030005 | 0 | 0x432 | apps | 0x505 |
| | 13 | 0x0c030006 | 1 | 0x436, 0x437 | apps | 0x519 |
| | 14 | 0x0c030008 | 1 | 0x438, 0x439 | apps | 0x52d |
| | 15 | 0x0c03000a | 1 | 0x426, 0x427 | apps | 0x541 |
| | 16 | 0x0c090000 | 0 | 0x43c | apps | 0x555 |
| | 17 | 0x0c090001 | 0 | 0x43d | apps | 0x569 |
| | 18 | 0x0c090002 | 0 | 0x43e | apps | 0x57d |
| | 19 | 0x0c090003 | 0 | 0x433 | apps | 0x591 |
| | 20 | 0x04030000 | 0 | 0xc20 | apps | 0x5a5 |
| | 21 | 0x04030001 | 0 | 0xc40 | apps | 0x5b9 |
| | 22 | 0x04090000 | 0 | 0xc21 | apps | 0x5cd |
| | 23 | 0x04090001 | 0 | 0xc25 | apps | 0x5e1 |
| | 24 | 0x040a0000 | 0 | 0xc23 | apps | 0x5f5 |
| | 25 | 0x040b0000 | 0 | 0xc24 | apps | 0x609 |
| | 26 | 0x040b0001 | 0 | 0xc44 | apps | 0x61d |
| `\_SB.SDC2` @0x629 | 0 | 0x86030000 | 0 | 0x80 | apps | 0x66e |
| | 1 | 0x86030001 | 0 | 0x60 | apps | 0x682 |
| `\_SB.URS0` @0x68e | 0 | 0x80030000 | 0 | 0x540 | apps | 0x6d3 |
| `\_SB.UFS0` @0x6df | 0 | 0x81030000 | 0 | 0xa0 | apps | 0x724 |
| `\_SB.URS0.USB0` @0x730 | 0 | 0x80030000 | 0 | 0x540 | apps | 0x775 |

Dropped vs pristine (18→7, deliberate trim): RC, JPGE, ARPC, IPA,
USBA, NPU0, QDSS, ADSP.ADCM, QUP, GPU0.AVS0 (camera banks
0x820…0xd40), AMSS.QWLN, standalone USB0 (retargeted above).
Groups G5–G8 below therefore adjudicate pristine/sister values
against DT; "current" for them = node absent, which is a trim
decision, not a SID-value disagreement.

## Per-group verdicts

### G1 — adreno SID1 · UNRESOLVABLE

| Current IORT | DT mainline | DT stock | Sister |
|---|---|---|---|
| GPU0 adreno expanded {0,1,2,4,5}; SID1 only via map#1 cnt=1 (in 0x03030000→0) | gpu `sm7150.dtsi:1627` SID0; gmu `:1753` SID5. No SID1. | Complete CB enum: `sdmmagpie-gpu.dtsi:619` gfx3d_user 0, `:625` gfx3d_secure 2, `:682` gmu_user 4, `:687` gmu_kernel 5 (retail `stock-a71.dts:17533,17540,17581,17587`). No SID1. | Moorea==Rennell incl. the cnt=1 spill. |

DT-CONFIRMS for 0/2/4/5 (stock complete; mainline collapsed
subset). SID1: DT proposes no alternative SID for input
0x03030001, and the stock enumeration is complete without it —
evidence *against a real CB1*, not for a different value.
Sister is the same EDK2 allocation, not an independent
measurement. **UNRESOLVABLE; keep range verbatim** (inert extra
context bank unless a driver presents input …0001). No patch:
DT+sister do not agree on any different SID.

### G2 — GPU0-apps extras · UNRESOLVABLE

GPU0-apps expanded = 28 SIDs (23 maps). DT first-cell ∩ extras
(main+stock) = exactly {0x800, 0x801, 0xc20} (harness-asserted):

| SID(s) | DT evidence | Sub-verdict |
|---|---|---|
| 0x800 | main `sm7150.dtsi:1817`; stock `sdmmagpie-sde.dtsi:47` (retail `:8760` is 0x801) | DT-CONFIRMS |
| 0x801 | stock `sdmmagpie-sde.dtsi:246` smmu_sde_sec; retail `stock-a71.dts:8760` | DT-CONFIRMS |
| 0xc20 | main camss tuple `sm7150.dtsi:711`; stock camera IFE CB `sdmmagpie-camera.dtsi:338` (first cells incl. 0x820/0xc20…) | DT-CONFIRMS (value); GPU0 grouping unresolved |
| 25 others: 0x802, 0xc1c, 0xc1d, 0x424/25, 0x426/27, 0x432–0x43f series (16 expanded), 0xc21, 0xc23, 0xc24, 0xc25, 0xc40, 0xc44 | absent from every DT first-cell set (main 48 + stock 73 tuples, harness-enumerated) | UNRESOLVABLE |

No DT alternative SID exists for the encoded inputs
(0x00/0x04/0x06/0x0c master groups); sister == IORT verbatim.
**Primary UNRESOLVABLE.** Keep as-is (trimming is a
device-ownership call for the DSDT lane, not a SID fix); do not
attribute these banks to GPU0 display/GPU in docs. No patch.

### G3 — UFS0 0xa0 · TRUST-IORT

| Current IORT | DT mainline | DT stock | Sister |
|---|---|---|---|
| `\_SB.UFS0` 0x81030000→0xa0 @apps | `ufs_mem_hc: ufshc@1d84000` `sm7150.dtsi:1362-1410`: **no `iommus`** (harness span scan); board `&ufs_mem_hc` none; ICE child `ice: crypto@1d90000 :1429` none | `ufshc_mem: ufshc@1d84000` `sdmmagpie.dtsi:2349`: **no `iommus`** (reg incl. ICE 0x1d90000); retail `stock-a71.dts:3733` none; r07 overlay none | Rennell identical 0xa0; Cedros 0x80 (SoC-specific) |

DT truly silent (node exists, property absent in both trees),
sister same → **TRUST-IORT** (also FD8/UFS-SDC lane: trusted
as-is; FD8 ships this exact IORT). No DT value to patch toward.

### G4 — SDC2 0x80/0x60 · TRUST-IORT

Same shape: current `\_SB.SDC2` 0x86030000→0x80, 0x86030001→0x60
@apps; mainline `sdhc2: mmc@8804000` `sm7150.dtsi:2238` no
`iommus`; stock `sdhc_2: sdhci@8804000` `sdmmagpie.dtsi:2206`
no `iommus`; retail `stock-a71.dts:3639` none; sister Rennell
identical (Cedros 0x4a0 single). **TRUST-IORT.** No patch.

### G5 — QUP · CONFLICT (mixed sub-verdicts)

Current IORT: no `\_SB.QUP` node (dropped; no QUP ACPI device).
Pristine/sister QUP maps: 0x13030000→0x56, 0x13030001→0x43,
0x10030000→0x4d6, 0x10030001→0x4c3 @apps.

| SID | DT mainline | DT stock | vs pristine/sister IORT |
|---|---|---|---|
| 0x4d6 | gpi_dma1 `sm7150.dtsi:2120` | `sdmmagpie.dtsi:1121` (retail `stock-a71.dts:849`) | DT-CONFIRMS |
| 0x4c3 | qupv3_1 `:2182` | `sdmmagpie-qupv3.dtsi:272` (retail `:8075`) | DT-CONFIRMS |
| 0x56, 0x43 | absent (SE children i2c/spi/uart under wrappers `:2138/:2182` carry no `iommus`) | absent (wrapper CB nodes only) | identity UNRESOLVABLE |
| 0x203 | qupv3_0 `:2138` | `sdmmagpie-qupv3.dtsi:26` (retail `:7858`) | **CONFLICT**: DT-only, no IORT map anywhere |
| 0x216 | gpi_dma0 `:2103` | `sdmmagpie.dtsi:1105` (retail `:833`) | **CONFLICT**: DT-only, no IORT map anywhere |

Primary **CONFLICT**: the wrap0 DT SIDs (0x203/0x216, both DTs
agree) have no IORT counterpart, while IORT's wrap0-group inputs
(0x13…) map to unexplained 0x56/0x43. No patch: sister ==
pristine IORT (does not agree with DT), the current absence is
the deliberate drop (re-adding `\_SB.QUP` needs a DSDT device),
and the EDK2 input for wrap0 masters cannot be invented from
DT SIDs. When a QUP device exists, restore 0x4d6/0x4c3 first.

### G6 — crypto-BAM · CONFLICT

Current+sister IORT: **no crypto mapping at all** (no SID
0x504/0x506/0x514/0x516 in any node, harness-asserted).

| Node | Mainline DT | Stock DT |
|---|---|---|
| BAM `dma-controller@1dc4000` | `sm7150.dtsi:1453` 0x504/0x514 ("streams 0x504/0x514 from stock" `:1440-1442`) | — (BAM folded into both stock nodes below) |
| CE `crypto@1de0000` | `:1462` 0x504/0x514 | qcrypto `sdmmagpie.dtsi:2543` 0x504/0x514, pipe-pair 2 (retail `stock-a71.dts:3847`) |
| CE+BAM combined | — | qcedev `:2509` **0x506/0x516**, pipe-pair 3 (retail `:3815`) |

Mainline collapses both stock nodes onto qcrypto's pair;
suspected copy error for the BAM node (both stock nodes cover
regs 0x1de0000+0x1dc4000). **CONFLICT** (DT-internal, and DT vs
absent IORT); no silent pick. No patch: sister silent (≠ agree),
no crypto ACPI device exists to attach a mapping to, and the
EDK2 input encoding is unknown. UFS ICE (`:1429`, stock
ufshc_mem ICE reg) likewise carries no `iommus` anywhere.

### G7 — CDSP gap 0x1443/0x1444 · CONFLICT

| | Evidence |
|---|---|
| DT mainline | CDSP `compute-cb@3 :2805` {0x1423, **0x1443**}, `compute-cb@4 :2812` {0x1424, **0x1444**} (cb1/2/5 same pattern; cb6 0x1406 `:2826`) |
| DT stock | `sdmmagpie.dtsi:1647` cb3 {0x1423,0x1443}, `:1655` cb4 {0x1424,0x1444}; retail `stock-a71.dts:3128,3135` |
| Pristine/sister IORT | ARPC has 0x1421–0x1425 (+0x1401–0x1409, 0x1426–29); NPU0 ranges 0x18030000 cnt1→0x1441,0x1442 then 0x18030002 cnt1→0x1461,0x1462 — **0x1443/0x1444 absent** (harness-asserted) |
| Current IORT | ARPC/NPU0 nodes dropped entirely |

**CONFLICT**, tabled both ways. No patch: sister == IORT
(does not agree with DT), no CDSP ACPI device in current DSDT,
and no EDK2 input is known for the missing pair (a DT SID is
not an input encoding).

### G8 — ARPC/NPU0/ADSP.ADCM/USBA grouping (UNRESOLVED-8) · UNRESOLVABLE

Current IORT: all four nodes dropped. Pristine/sister outputs:
ARPC {0x1003–05, 0x1401–09, 0x1421–29}, NPU0 {0x1441/42,
0x1461/62, 0x1481/82, 0x1445, 0x1465, 0x1485}, ADSP.ADCM
{0x1001, 0x1026, 0x102f, 0x1030/31}, USBA {0x100f}.

| Overlap (DT first-cell ∈ sister output) | DT locus |
|---|---|
| 0x1001 | main q6asmdai `sm7150.dtsi:2673` (stock silent) |
| 0x1406, 0x1421–25, 0x1441/42, 0x1445 | CDSP cb1–6 `:2791-2826` / stock `:1631-1671` — split across ARPC (first SIDs) and NPU0 (second SIDs) |
| 0x1409 | stock cb9 secure `sdmmagpie.dtsi:1679` (mainline omits cb9) |
| 0x1461 | stock msm_npu `sdmmagpie-npu.dtsi:25` (retail `stock-a71.dts:17598`); no mainline NPU node |

| No DT counterpart | No IORT counterpart |
|---|---|
| sister-only: 0x1003–05, 0x1401–05/07/08, 0x1426–29, 0x1462/65, 0x1481/82/85, 0x1026/2f/30/31, 0x100f | DT-only: ADSP fastrpc cb10–15 **0x1b23–0x1b28** (main `:2701-2731`, stock `:1686-1721`) — sub-CONFLICT as in G7 |

Which reference named device owns which DT CB (why CDSP first
SIDs sit under ARPC and second SIDs under NPU0; why cb9-secure
sits at ARPC input 0x170a0001) is not deducible from DT+IORT
alone, and sister grouping is identical. **Primary
UNRESOLVABLE (grouping)**, with the 0x1b23–28 sub-conflict
tabled above. No patch: sister != DT-agree, nodes dropped, no
ADSP/CDSP/NPU ACPI devices to attach to, inputs unknown.

## Counts

| Primary verdict | Groups | Count |
|---|---|---|
| TRUST-IORT | G3 UFS 0xa0, G4 SDC2 | 2 |
| DT-CONFIRMS (primary) | — (sub-verdicts in G1/G2/G5/G8) | 0 |
| CONFLICT | G5 QUP, G6 crypto-BAM, G7 CDSP gap | 3 |
| UNRESOLVABLE | G1 adreno SID1, G2 GPU0-apps extras, G8 grouping | 3 |

## Patch decision

**`patches/iort-sid-fix.patch` is NEGATIVE (comment-only, 0
hunks).** A patch spec requires DT+sister agreeing against
current IORT on a different SID for the same master. No group
qualifies: every conflict has sister == IORT (G1/G2/G5/G7/G8)
or sister silent (G6), and the two TRUST-IORT groups have no
DT value at all. Form follows precedent exactly
(`patches/moorea-iort-ufs-sdc.patch`): header comments only,
binary-patch method recorded (byte-patch pristine `.aml` +
checksum, never regenerate from `.asl`), no offsets apply.
`acpi/moorea-fixed/IORT.aml` stays byte-identical (sha256 above).

## Residual risk (device test)

Wrong SID = SMMU abort / DMA fault on first use. Exposure:

- **G3/G4 (TRUST-IORT, boot-critical):** if EDK2 0xa0/0x80/0x60
  were wrong for retail A71, UFS/SD DMA would fault at boot —
  but they are the *only* evidence (DT silent in both trees,
  sister identical, SoC-family allocation). Risk is accepted,
  not proven away; settles only via on-device SID register
  reads (UFS HC 0x1d84000 aperture, sdhci_2) under UEFI.
- **G1/G2 (UNRESOLVABLE extras):** inert unless a driver
  presents the encoded inputs; a phantom CB (SID1, 0x802…power)
  faulting would implicate the presenting master, not GPU0.
  c20/display values are DT-confirmed.
- **G5–G8 (absent nodes):** no risk today (no ACPI device, no
  mapping ⇒ Windows cannot DMA through them). Risk activates
  only if a DSDT device is added without first settling the
  tabled sub-conflict/inputs — crypto-BAM additionally risks
  picking mainline's collapsed pair over stock's split.
- Stock ACPI does not exist on Android A71, so no dump can
  close UNRESOLVABLE items; EDK2 generator source, a working
  SM7150 Windows IORT dump, or UEFI register reads are the
  settling evidence (SMMU-AUDIT §"What would settle…").

## Harness

`scripts/test-iort-sid.py` (stdlib). Structural AML decode +
ASL-record cross-check; DT first-cell parse (mainline + stock
clone-or-local-fallback); embedded sister constants re-verified
against live sister AMLs when present (clone pre-cleanup, Mu
tree post-cleanup); asserts group counts/sets above, audit
tokens, and patch form (NEGATIVE⇒0 hunks; binary-spec⇒offsets
within AML size). Exit 0 PASS / 1 FAIL / 2 BLOCKED.

```sh
python3 scripts/test-iort-sid.py            # PASS expected
python3 scripts/test-iort-sid.py --seed     # FAIL expected: UFS0 0xa0->0xa1 in tmp copy
```

Logs: `logs/phase-iort-inventory.log` (clone decode + sister
compare + DT enumeration), `logs/phase-iort-harness.log` (PASS),
`logs/phase-iort-seed.log` (seed FAIL), `logs/phase-iort-postclean.log`
(PASS after `tmp/phase-iort/` cleanup, Mu-tree sister fallback).
Parser limits (honest): DT mask cells not expanded (first-cell
only, per task); stock retail DTB cited by line, not parsed
(numeric phandles); ACPI presence is node-trim context, not
harness-parsed.
