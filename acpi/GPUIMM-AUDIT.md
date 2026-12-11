# GPU0 `_DEP` → IMM0/IMM1 completeness audit — Galaxy A71 (merged5), lane DK

Host-only, no device. No DSL edited. Deliverables only:
`patches/gpu-imm-complete.patch` (PROPOSED vs `acpi/merged5/a71-merged5.dsl`),
`scripts/test-gpu-imm.py`, this file, `logs/phase-imm-*.log`.
Scratch `tmp/phase-imm/` (Silicium-ACPI clone @`d95abf4`, Moorea BSP clone
@`3a2f39b`, work copies) removed at lane end.

## Verdict summary

| Question | Answer |
|---|---|
| IMM0/IMM1 identity | Distinct ACPI IOMMU-companion devices, HID `QCOM149B` (SM7150), `_UID` 0/1, bound by Moorea `qciommu7150.inf` (`qciommu7150.sys`). Header-only in both sisters. |
| Alias of MMU0/MMU1? | **No — DISTINCT.** Own HID, own INF/service, own `_UID` pair, coexist with MMU0/MMU1 in the same sister DSDT and in the same GPU0 `_DEP` (duplication would be pointless if aliased). Rename-to-{MMU0,MMU1} patch rejected. |
| GPU0 current state (merged5) | `QCOM143A`, MDSS-only `_CRS` (GPU0CRS lane), **no `_DEP`**; IMM0/IMM1 absent. Sister 10-target `_DEP` unsatisfiable as-is ⇒ TARGET-ABSENT (DEP-AUDIT TA-1). |
| Patch | **REAL**: add IMM0/IMM1 sister-exact (header-only, no `_CRS` invented — see §4) + GPU0 `_DEP` = full sister 10-target set. All 10 targets resolve post-patch. |
| Harness | `scripts/test-gpu-imm.py` live-clone **PASS 28/28** (`logs/phase-imm-harness.log`); seed MMU9 **FAIL exit 1** (`logs/phase-imm-seed.log`); post-cleanup fallback **PASS 25/25** (`logs/phase-imm-harness-fallback.log`). |

## 1. Sister IMM0/IMM1 + GPU0 (Silicium-ACPI @d95abf4)

surya (SM7150, primary) IMM0/IMM1 at surya:30004–30016, immediately
before GPU0 (surya:30018) and after MMU1 (surya:29950):

```asl
Device (IMM0) { Name (_HID, "QCOM149B") Alias (\_SB.PSUB, _SUB) Name (_UID, Zero) }
Device (IMM1) { Name (_HID, "QCOM149B") Alias (\_SB.PSUB, _SUB) Name (_UID, One)  }
```

That is the **whole** device: no `_CRS`, no `_STA`, no `_DEP`, no
`_HRV`, no children, in surya **and** a52q (a52q:41589–41601, SM7125
HID `QCOM089B`, identical shape). Sister GPU0 `_DEP` (surya:30033–30045
/ a52q:41618–41630, identical):

```
{MMU0, MMU1, IMM0, IMM1, PEP0, PMIC, PILC, RPEN, TREE, SCM0}   (10)
```

Other IMM consumer: `GPU0.AVS0._DEP {MMU0, IMM0, VFE0}` (surya:38628) —
absent in merged5 by design (AVS0/VFE0 deferred, DEVICE-GAP-AUDIT);
**not** added by this patch (see §6).

## 2. Moorea BSP INF identity (decoded @3a2f39b, 109 INFs)

| INF | Models line | Service binary | Notes |
|---|---|---|---|
| `Drivers/SOC/IOMMU/qciommu7150.inf:40` | `%IOMMU.DeviceDesc% = IOMMU_Device, ACPI\QCOM149B` (plain — **no REV**, no SUBSYS) | `qciommu7150.sys` (`AddService = qciommu`, :150-158) | "Driver Frameworks IOMMU Driver" (:9). Class System. |
| `Drivers/SOC/SMMU/qcsmmu7150.inf:44,47` | `ACPI\VEN_QCOM&DEV_1409&REV_0001` ×2 (TI / plain) | `qcsmmu7150.sys` / `qcsmmuti7150.sys` | MMU0/MMU1 hardware SMMUs (SMMU7150-AUDIT). |
| `Drivers/Graphics/DXKM/qcdx7150.inf:102,106` | `ACPI\QCOM143A`; `...&DEV_143A&SUBSYS_IDP07150` (+SEC07150 via project INF patch) | DXKM | GPU0. |

149B scan: exactly **1** hit in 109 INFs (qciommu7150.inf:40); `089B`
(SM7125) **0** hits — SM7150 value `QCOM149B` is the only correct HID
for A71. Both INFs carry the same two parameter GUIDs —
`Parameters\0 {36079AE4-…}` (MMUV Type 0 = ARM SMMU500 = apps group;
qciommu CTXI lists MDP/VIDEO/ROT/VFE/JPEG/… clients) and
`Parameters\1 {9833C712-…}` (MMUV Type 1 = QCSMMU; qciommu CTXI =
single GFX/CB1 client). Inference (flagged, not needed for the patch):
IMM0 (`_UID` 0) ↔ apps-SMMU group, IMM1 (`_UID` 1) ↔ GFX-SMMU group,
mirroring MMU0/MMU1 `_UID`s — consistent with AVS0 depending on IMM0
only (VFE = apps-SMMU client).

Bind shape: plain-`ACPI\QCOM149B` INF line ⇒ ACPi.sys generated-ID
list (SUBSYS_SEC07150 forms first via PSUB alias, then plain) still
contains the plain form → binds with **no `_HRV`** (unlike QCOM1409's
REV_0001-only INF). Sister-exact copy (HID + `_SUB` alias + `_UID`)
is therefore sufficient; nothing to invent.

## 3. DT ground truth (no IMM node exists)

Mainline `sm7150.dtsi` (this lane's checkout): `gpu@5000000` (:1618,
`qcom,adreno-618.0`, reg `0x05000000/0x40000`, SPI300,
`iommus = <&adreno_smmu 0>` :1627), `gmu@506a000` (:1731,
`iommus = <&adreno_smmu 5>` :1753), `adreno_smmu: iommu@5040000`
(:1783, `qcom,sm7150-smmu-v2`/`qcom,adreno-smmu`/`qcom,smmu-v2`, reg
`0x05040000/0x10000`, `#iommu-cells` 1), `apps_smmu: iommu@15000000`
(:2315, reg `0x15000000/0x100000`), `mdss` (:1807, reg `0x0AE00000`,
`iommus = <&apps_smmu 0x800 0x440>`, SPI83 LEVEL). A71 board enables
`&gpu`/`&gmu` (`sm7150-samsung-a71.dts:1997,2013`).

Stock (`linux-android`): `msm_gpu: qcom,kgsl-3d0@5000000`
(`sdmmagpie-gpu.dtsi:49`, reg `0x5000000/0x40000`, IRQ300 LEVEL — same
GPU window/IRQ; stock KGSL `-d0` naming, no `iommus` cell) and
`kgsl_smmu: arm,smmu-kgsl@5040000` (`msm-arm-smmu-sdmmagpie.dtsi:17`,
`qcom,smmu-v2`, reg `0x5040000/0x10000`, same 10 IRQs) +
`apps_smmu` `qcom,qsmmu-v500` @`0x15000000`.

DT has exactly **2** `iommu@` nodes and no `149B` text: there is no
DT IMM node to trace a `_CRS` from. GPU stream IDs are `0` (GPU) and
`5` (GMU) into the **one** Adreno SMMU; MDSS uses apps SMMU `0x800`.
IMM0/IMM1 are ACPI/Windows-side companion devices over those same two
hardware SMMUs, not additional hardware.

## 4. Alias-vs-distinct verdict

| # | Test | MMU0/MMU1 | IMM0/IMM1 | Alias? |
|---|---|---|---|---|
| 1 | `_HID` (surya) | `QCOM1409` (both, `_UID` 0/1) | `QCOM149B` (both, `_UID` 0/1) | ✗ distinct HID |
| 2 | INF / driver | `qcsmmu7150.inf` REV_0001-only → `qcsmmu7150.sys` | `qciommu7150.inf` plain → `qciommu7150.sys` | ✗ distinct stack |
| 3 | `_CRS` | DT windows `0x15000000` / `0x05040000` + IRQs | **none** (either sister) | ✗ different shape |
| 4 | Coexistence | present in sister DSDT | present **in same DSDT, adjacent** | ✗ alias would duplicate |
| 5 | GPU0 `_DEP` (sister) | `MMU0, MMU1` listed | `IMM0, IMM1` listed **separately** | ✗ decisive |
| 6 | DT node | `apps_smmu` / `adreno_smmu` | none (header-only) | ✗ |

Name mapping sister→A71: `MMU0→MMU0`, `MMU1→MMU1` (already present,
`_HRV` patched), `IMM0→IMM0` (new), `IMM1→IMM1` (new),
`GPU0(QCOM143A)→GPU0`. The brief's "distinct ⇒ DT-traced `_CRS`"
branch does not apply: sisters carry no `_CRS` and DT has no node;
inventing one would either duplicate MMU0/MMU1 windows (resource
conflict) or fabricate addresses. Correct distinct-device form =
sister-exact header-only copy. `_CRS ⊆ DT` then holds vacuously for
IMM (empty set) and positively for GPU0's existing MDSS window
(harness §5).

## 5. Patch (`patches/gpu-imm-complete.patch`, REAL)

3 hunks vs merged5, insertion-only except one stale-comment fix:

1. `\_SB.IMM0`/`\_SB.IMM1` device blocks before GPU0 (HID `QCOM149B`,
   `_SUB` alias, `_UID` 0/1 — sister-exact).
2. GPU0 `_DEP` = sister 10-target set after `MON0` (sister position).
3. GPU0CRS comment: "No _DEP (…absent here)" → "_DEP restored above
   (GPUIMM lane)" (PILC/RPEN/TREE **do** exist in merged5; the old
   comment predates them — DEP-AUDIT TA-1).

No other device touched; MMU0/MMU1 (incl. `_HRV`) unchanged; GPU0
`_CRS`/`_DOD` unchanged. GPU0.AVS0 **not** added: its `_DEP` also
needs VFE0 (still absent) and its `_ADR`/camera shape is a separate
camera-lane decision (GPU-AUDIT/DEVICE-GAP). With IMM0 present AVS0
is 2/3 satisfiable — noted for that lane, not done here.

Windows consequence of the pre-patch state: without `_DEP`, GPU0 may
enumerate/start ahead of both IOMMU stacks (qcsmmu on MMU0/MMU1,
qciommu on IMM0/IMM1). DXKM (`QCOM143A`) binding itself does not need
`_DEP`, but a GPU driver that programs DMA translations cannot assume
the IOMMU companion devices are started — on the sisters the `_DEP`
is exactly what orders this. Conversely **with** the patch, if
qciommu is not staged/started, GPU0 start is deferred by the `_DEP`
machinery and display stays on the GOP/basicfb path — no worse than
today's unproven-bind state, and it is the sister-proven shape.
GPU acceleration still **not** claimed: GPU0 `_CRS` remains the
MDSS-only window from the GPU0CRS lane (full sister `_CRS` deferred
there for untraced windows/IRQs).

## 6. Merged7 integration (+ merged6 interaction)

- Patch is vs **merged5** (this lane's base). Transplant to merged6
  verified this lane on a scratch copy: `patch -p1` applies with
  uniform **+60 line offset**, iasl **0 Errors / 0 Warnings**
  (`logs/phase-imm-transplant.log`; merged6 GPU0 block is
  byte-identical in shape). For merged7: apply after dep-complete
  (disjoint hunks — dep touches MMU0/I2C8/AMSS/TZ15/TZ18; this patch
  touches only the IMM insertion point + GPU0).
- Merged6 DD lane (display `_DOD` work): hunks 1–2 (IMM devices,
  GPU0 `_DEP` after MON0) do not overlap `_CRS`/`_DOD` text; hunk 3
  edits one GPU0CRS comment block. If DD rewrites that comment/_CRS
  region first, rebase hunk 3 (comment-only) and keep hunks 1–2.
  No ordering constraint vs DD beyond that.
- **Staging requirement**: merged7 driver staging must include
  `qciommu7150.inf/.sys` (Moorea BSP `Drivers/SOC/IOMMU/`) alongside
  qcsmmu, or IMM0/IMM1 enumerate driverless and the new GPU0 `_DEP`
  can stall GPU0 start (device-test risk, §5). Confirm at first
  merged7 device test: Device Manager should show IMM0/IMM1 bound
  to `qciommu` and GPU0 start deferred until they start.
- Re-run `scripts/test-gpu-imm.py` on the merged7 candidate
  (expect PASS; baseline GPU0-no-_DEP/IMM-absent checks will flip
  once this patch is merged in — update those two baseline asserts
  to the merged7 reality at that point, patched checks unchanged).

## 7. Harness + seed result

`scripts/test-gpu-imm.py` (stdlib): baseline merged5 parse (GPU0 HID,
no `_DEP`, IMM absent, MMU0/MMU1 `_HRV`-patched shape); sister live
parse @d95abf4 else embedded `SISTER_*` constants; DT parse (mainline
gpu/gmu/adreno_smmu/apps_smmu/mdss + stock sdmmagpie-gpu/smmu
agreement, `iommu@` count = 2, no `149B`); Moorea INF scan live
(109 INFs) else `INF_FIXTURE` fallback (stated in INFO); temp-apply
(GNU `patch -p1` primary — `git apply` in a repo subdir silently
skips outside-prefix paths, measured) → iasl 0/0, 0 duplicate device
names, IMM sister-exact (incl. no `_CRS`/`_STA`/`_DEP`/`_HRV`),
GPU0 `_DEP` == sister 10, all targets resolve, GPU0 `_CRS` base/IRQ
⊆ DT, MMU1 unchanged.

- Normal (live clones): `logs/phase-imm-harness.log` — **PASS 28/28, exit 0**.
- Seed: `--seed` (`\_SB.MMU1`→`\_SB.MMU9` in temp GPU0 `_DEP`) →
  `logs/phase-imm-seed.log` — **FAIL, exit 1** (`patched-all-targets-
  resolve` dangling `[\_SB.MMU9]`, plus dep-set + iasl error).
- Fallback (post-cleanup, no clones, embedded constants):
  `logs/phase-imm-harness-fallback.log` — **PASS 25/25, exit 0**.
- Clone provenance + probes: `logs/phase-imm-clone.log`,
  `logs/phase-imm-probe.log`, `logs/phase-imm-inf.log`,
  `logs/phase-imm-transplant.log`.
