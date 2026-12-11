# UFS0/SDC2 SMMU stream-ID deep-dive — Galaxy A71 (SM-A715F, SM7150)

Lane scope: `scripts/test-ufs-sdc-smmu.py`, `patches/moorea-iort-ufs-sdc.patch`,
this file, `logs/phase-ufs-sdc-smmu-*.log`. Host-only, no device.
`acpi/moorea-fixed/` and all DSL/fragment/FD files were **not** edited
(read-only compare only). Scratch clones lived in `tmp/phase-ufssdc/`
and were removed at lane end (recreate commands below).

Hierarchy (stated, per `acpi/SMMU-AUDIT.md` adreno precedent): a
Qualcomm EDK2 reference IORT value corroborated by stock DT wins over
a mainline DT that merely collapses/omits context banks. That
precedent needs stock to actually carry the SID (adreno 0/2/4/5 in
stock DTB). For UFS0/SDC2 neither stock nor mainline DT carries any
`iommus` at all, so the precedent only weakly applies: the EDK2 IORT
allocation is the *only* SID evidence, and it is kept as-is
(**packaged-unresolved / TRUST-IORT-as-is**, SMMU-AUDIT UNRESOLVED-3/4).
No SID was invented.

## Snapshots

- Mainline: `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`
  + `sm7150-samsung-a71.dts` (local board name; model SM-A715F).
- Stock downstream clone: `LineageOS/android_kernel_samsung_a71@1ba7a90fd164cd9e1137d72e63949178e73afc51`
  (shallow, `tmp/phase-ufssdc/android_kernel_samsung_a71`). The two
  files cited below are byte-identical (`diff -q` silent) to the
  pre-existing local tree `/home/signalss/a71-mainline/linux-android`
  (`c8f7691c7`); line numbers are therefore the same in both.
- Pristine Moorea IORT: `Project-Silicium/Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d`,
  `Silicon/Qualcomm/Moorea/IORT.aml` sha256
  `57d9f7e48626843e59deed00e1d68b5e175cb4c13d3e46306345f6b49befc1fe`
  (3627 bytes). **No pristine `IORT.asl` exists upstream** — only
  `IORT.aml` plus `Decompiled/IORT.dsl` (iasl comment dump, not
  compilable ASL; SMMU-AUDIT measured iasl errors 6126/6313).

## (a) Mainline DT — no `iommus` for either device

| Device | Node | Evidence |
|---|---|---|
| UFS0 | `ufs_mem_hc: ufshc@1d84000` `sm7150.dtsi:1124-1168` | reg `0x01d84000` :1127, SPI 265 :1128; **no `iommus` in span** (harness span scan ABSENT) |
| UFS0 board | `&ufs_mem_hc` `sm7150-samsung-a71.dts:1190-1197` | supplies/status only; no `iommus` |
| SDC2 | `sdhc2: mmc@8804000` `sm7150.dtsi:1984-2033` | reg `0x08804000` :1986, SPI 204/222 :1987-1988; **no `iommus` in span** |
| SDC2 board | `&sdhc2` `sm7150-samsung-a71.dts:1512-1521` | pinctrl/supplies, `cd-gpios = <&tlmm 88 …>` :1519 (INVENTORY: cd TLMM88); no `iommus` |

## (b) Stock downstream DT — also no `iommus` for either device

Stock-vs-mainline divergence is therefore **none at DT level**: both
silences. A bounded grep of the stock UFS/SDHCI drivers
(`drivers/scsi/ufs/ufshcd-qcom.c`, `drivers/mmc/host/sdhci-msm.c` in the
clone) found no `iommu`/`stream-id`/`smmu` handling either.

| Device | Node | Evidence |
|---|---|---|
| SDC2 | `sdhc_2: sdhci@8804000` `sdmmagpie.dtsi:2206-2269` | reg `0x8804000` :2208, IRQ 204/222 :2211-2212; **no `iommus`** |
| UFS0 | `ufshc_mem: ufshc@1d84000` `sdmmagpie.dtsi:2349-2435` | reg `0x1d84000` :2351, IRQ 265 :2353; **no `iommus`** |
| UFS0 overlay | `fragment@30` `sm7150-sec-a71-eur-overlay-r07.dts:2781-2797` (symbol `ufshc_mem` :8221) | supplies/status only; no `iommus` |
| SDC2 overlay | `fragment@33` :2843-2859 (symbol `sdhc_2` :8241), `fragment@104` :5802-5808 | `cd-gpios` only; no `iommus` |

Whole r07 overlay: **0** `iommus` properties (harness: total tuples 0,
no ufs/sdhc node headers — fragments target by symbol). Corroboration:
decompiled stock DTB `/home/signalss/a71-mainline/stock-a71.dts`
`sdhci@8804000` :3639 and `ufshc@1d84000` :3733 likewise have no
`iommus` (SMMU-AUDIT:84-87). The downstream SMMU description
`msm-arm-smmu-sdmmagpie.dtsi` contains no UFS/SDC CB/stream entries
(`0xa0`/`0x80`/`0x60` appear only as mask cells of other devices).

## (c) Moorea/pristine IORT — the only SID evidence

Structural decode via existing harness `scripts/test-smmu-iort.py`
(read-only, `logs/phase-ufs-sdc-smmu-existing-harness.log`): 18 nodes,
apps SMMU @0x30 (`0x15000000`). Both mappings are IORT-ONLY vs DT
(present ACPI names UFS0/SDC2 in `acpi/a71-perfect.dsl`).

Quoted ASL (`Decompiled/IORT.dsl`, shipped line numbers; a fresh
`iasl -d` of the AML gives identical field values):

```
[B86h 2950 00Ah]                 Device Name : "\_SB.SDC2"      (:912)
[BA6h 2982 004h]                  Input base : 86030000         (:916)
[BAEh 2990 004h]                 Output Base : 00000080         (:918)
[BB2h 2994 004h]            Output Reference : 00000030          (:919, apps SMMU)
[BBAh 3002 004h]                  Input base : 86030001         (:923)
[BC2h 3010 004h]                 Output Base : 00000060         (:925)
[C3Ch 3132 00Ah]                 Device Name : "\_SB.UFS0"      (:981)
[C5Ch 3164 004h]                  Input base : 81030000         (:985)
[C64h 3172 004h]                 Output Base : 000000A0         (:987)
[C68h 3176 004h]            Output Reference : 00000030          (:988, apps SMMU)
```

Provenance (SMMU-AUDIT §Provenance, re-verified here): header OEM
`QCOM  ` / Table ID `QCOMEDK2` / OEM Rev `0x7150` — Qualcomm EDK2
SM7150-family reference allocation, recompiled by Silicium. Decoded
with the same harness in the pinned clone: **Rennell (SM7125) IORT
carries identical SDC2 (0x80/0x60) and UFS0 (0xa0) mappings; Cedros
(SM7350) differs (SDC2 0x4a0, UFS0 0x80)** — the values are a
SoC-family allocation, not a per-device measurement, and not
invented by Silicium for surya.

## (d) Qualcomm EDK2 SM7150 reference (`/home/signalss/a71/uefi`, read-only)

**No numeric UFS/SDC SMMU stream configuration present.** Bounded
grep (`UfsSmmu|StreamId|smmu.*sid` over MooreaPkg/QcomPkg/a71Pkg):

- `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/PlatformSec.c:36,39`
  — `MdpStreams[] = {0x800, 0x801, 0x840, 0x841, 0xC00, 0xC01, 0xC40, 0xC41}`,
  the only `ArmSmmuDetach` skip-list for Moorea. No UFS/SDC SIDs.
- `Silicon/Qualcomm/QcomPkg/Drivers/IortDtDxe/IortDtDxe.c:17,26-29` —
  finds XBL-DT node `/soc/iort/NAMEDNODE_UFS_95MEM` and sets only
  `CacheCoherency=1`. No SID written/read.
- `Platforms/Samsung/a71Pkg/Library/ConfigurationMapLib/ConfigurationMapLib.c:33-34`
  — `EnableUfsIOC=0`, `UfsSmmuConfigForOtherBootDev=0` (comment: Samsung
  TZ owns UFS SMMU contexts; reprogramming faults/resets — the
  INVENTORY phoenix `TZBSP_ERR_FATAL_SMMU_FAULT` note). No SID value.

So EDK2 confirms *handling* (TZ-owned UFS contexts, coherency on) but
supplies no independent UFS/SDC SID number. The IORT table itself
(QCOMEDK2 header) remains the sole numeric source.

## Verdicts per SID

| Device | Input | SID | Mainline DT | Stock DT | IORT | Verdict |
|---|---|---|---|---|---|---|
| UFS0 | `0x81030000` | `0xa0` | absent | absent | `0xa0` @apps | **packaged-unresolved (TRUST-IORT-as-is)** |
| SDC2 | `0x86030000` | `0x80` | absent | absent | `0x80` @apps | **packaged-unresolved (TRUST-IORT-as-is)** |
| SDC2 | `0x86030001` | `0x60` | absent | absent | `0x60` @apps | **packaged-unresolved (TRUST-IORT-as-is)** |

Why not the other labels: MATCH needs both DTs to carry the SID;
DT-COLLAPSED needs IORT+stock agreement with mainline a subset
(adreno precedent — stock is *silent* here, not agreeing);
STOCK-ONLY/MAINLINE-ONLY need a single DT source to carry it.
None holds. Why keep IORT anyway (SMMU-AUDIT UNRESOLVED-3/4): it is
the only evidence; the values are a coherent SoC-family EDK2
allocation (Rennell-identical, Cedros-different); and deleting the
mappings would leave ACPI-present `\_SB.UFS0`/`\_SB.SDC2` with no
SMMU mapping at all — strictly worse. Settling evidence would be
on-device SID register reads under UEFI or a TZ/hyp SMMU dump
(SMMU-AUDIT §"What would settle…"); stock ACPI does not exist on
Android A71, so no dump can close this.

## Patch (`patches/moorea-iort-ufs-sdc.patch`)

**No-change.** Verdicts are TRUST-IORT-as-is for all three SIDs and
no competing DT value exists to correct toward, so the patch file
contains only a header comment explaining this (task-sanctioned
deliverable form). It also records that pristine Silicium-ACPI ships
no `IORT.asl` to hunk against — the table is binary-patched in the
moorea-fixed workflow, and this patch says "do not alter UFS0/SDC2
there".

Verification (`logs/phase-ufs-sdc-smmu-patch-verify.log`, temp clone
copy in `tmp/phase-ufssdc/`, since removed): pristine Moorea dir has
no `IORT.asl`; patch has 0 hunks; `iasl -d` parses pristine
`IORT.aml` PASS (existing-harness compile semantics for AML;
`iasl` on the `.dsl` correctly rejected exit 2 — comment dump with
no `DefinitionBlock`, pre-existing upstream state, not introduced
here); structural decode shows the three mappings above at apps
SMMU ref 0x30.

## Integration note for Moorea-fix agent (conflict reconciliation)

**No conflict, no hunks to reconcile.** The values this lane would
have changed (none) already match `acpi/moorea-fixed/IORT.asl`
(read-only compare): SDC2 at :419-435 (`86030000→0x80`, `86030001→0x60`,
ref `0x30`) and UFS0 at :490-499 (`81030000→0xA0`, ref `0x30`) — exact
pristine inputs/outputs. Only surrounding node set/offsets differ
(their trim to 7 nodes). If Moorea-fix regenerates anything, keep
these three input→output pairs verbatim; do not "correct" them from
DT (there is no DT value) and do not drop them (devices are
ACPI-present).

## Harness

`scripts/test-ufs-sdc-smmu.py` (stdlib only). Reuses
`scripts/test-smmu-iort.py:parse_dts` by import (read-only) for DT
tuples; adds a brace-count node-span scan to prove `iommus` absence
inside each ufs/sdhci node. IORT side is **regex on ASL/DSL source**
(`Device Name : "\_SB.UFS0|SDC2"` → following `Input base`/`Output Base`
pairs) — stated method, not a structural decode. Prints per-SID
verdict table and asserts IORT (patched temp) == winner set
`UFS0 {0x81030000:0xa0}`, `SDC2 {0x86030000:0x80, 0x86030001:0x60}`.
Exit 0 PASS / 1 mismatch / 2 parse failure.

```sh
python3 scripts/test-ufs-sdc-smmu.py                     # defaults (local trees + patched/moorea-fixed IORT)
python3 scripts/test-ufs-sdc-smmu.py --mainline-dts <f> --stock-dts <f> --iort-asl <f>  # clone trees
```

Results: clone-tree run `logs/phase-ufs-sdc-smmu-harness.log` exit 0
(all ABSENT spans, 3× packaged-unresolved, winner asserts PASS);
defaults run `logs/phase-ufs-sdc-smmu-harness-defaults.log` exit 0.
Seed test `logs/phase-ufs-sdc-smmu-seed.log`: one SID corrupted in a
tmp copy (UFS0 `0xA0→0xA1`) → harness `FAIL UFS0 … exit 1`. Existing
harness on pristine AML: `logs/phase-ufs-sdc-smmu-existing-harness.log`
exit 1 by its design (16 unrelated DT-ONLY tuples; SDC2/UFS0 shown
IORT-ONLY, decode PASS).

Recreate scratch (lane-end cleanup removed it):

```sh
git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-ufssdc/Silicium-ACPI
git -C tmp/phase-ufssdc/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d
git clone --depth 1 https://github.com/LineageOS/android_kernel_samsung_a71 tmp/phase-ufssdc/android_kernel_samsung_a71
```
