# GPUWIN audit — GPU/display Windows binds vs merged8 (phase-gpuwin)

Lane GPUWIN. Host-only static grep: `acpi/merged8/a71-merged8.dsl`
(read-only) + populated `vendor/drivers/` (110 `*.inf`, read-only).
No device ops, no git ops. Scratch only `tmp/phase-gpuwin/`
(removed at lane end). Harness: `scripts/test-gpuwin.py`.
Logs: `logs/phase-gpuwin-*.log`. Prior lanes read:
`INVENTORY.md:22-34` (panel/GPU rows), `acpi/PILWIN-AUDIT.md`
(census method), `acpi/AUDWIN-AUDIT.md` (bind-verdict format),
`acpi/SUBSYS-AUDIT.md` §1b/§2/§4 (143A family rule),
`acpi/FD10FV-AUDIT.md:51` (DisplayReEnablerDxe dropped note).

## Verdicts (answers first)

1. **GPU/display ACPI devices: 6 scopes inventoried — 1 core
   (`\_SB.GPU0`), 1 child (`GPU0.MON0`), 4 adjacent `_DEP` stack
   (MMU0, MMU1, IMM0, IMM1). HID-bearing scopes bound: 5/5.**
   GPU0 binds plain `ACPI\QCOM143A`; IMM0/IMM1 bind plain
   `ACPI\QCOM149B`; MMU0/MMU1 bind REV-qualified
   `…&DEV_1409&REV_0001` (no plain line in that INF).
   **SUBSYS-gated-unresolved: 0. Unbound HID-bearing: 0.**
2. **Contrary to the lane premise, the Moorea BSP tree does carry
   a GPU driver**: `Drivers/Graphics/DXKM/qcdx7150.inf`, the only
   `Class = Display` INF in all 110 vendor INFs (strings:
   `"Qualcomm(R) Adreno(TM) 618 GPU"`). No external-source GPU INF
   is needed for binding, and no in-tree audit names an external
   WoA GPU repo (the only external INF named in-tree is audio
   `tas256X_win`, AUDWIN §2). Static bind-ready ≠ exercised:
   sisters still mark GPU ❌ in Windows (`INVENTORY.md:31-34`).
3. **Gap list (exact): `\_SB.GPU0.MON0` only** — `_ADR`-only child,
   no `_HID`, no INF by design (same reading as PILWIN QWLN).
   No MDP/DSI/DSS/DISP/MDSS/DPU/PANEL device exists in merged8
   (0 Device scopes); the MDSS window lives inside GPU0.
4. **Patch verdict: NEGATIVE — no
   `patches/gpuwin-subsys-fix.patch` created.** The one SEC line
   this family could want (`DEV_143A&SUBSYS_SEC07150`, routing to
   `QCDX_Inst_IDP_7150`) already exists in the vendor copy —
   added by `patches/moorea-a71-subsys.patch` (stage stack #1) —
   and plain `ACPI\QCOM143A` in the same INF binds regardless
   (SUBSYS-AUDIT §4 Graphics row). A stack-#7 patch would
   duplicate stack #1. Details §4.

## 1. merged8 GPU/display inventory

`PSUB`: `Name (PSUB, "SEC07150")` :35; devices below carry
`Alias (\_SB.PSUB, _SUB)` unless noted. All scopes under `\_SB`
except MON0 (`\_SB.GPU0.MON0`).

| Scope | `_HID` | `_SUB`=SEC07150 | Evidence |
|---|---|---|---|
| `\_SB.GPU0` | `QCOM143A` | yes (:997) | Device :994; `_UID Zero` :998, `_CLS` display class :999, `_HRV 0x7C` :1000, `_DEP` 10 targets :1009-1021 (MMU0/MMU1/IMM0/IMM1/PEP0/PMIC/PILC/RPEN/TREE/SCM0), `_CRS` MDSS `0x0AE00000+0x151000` IRQ `0x73` :1033-1041, `_DOD {Zero}` stub :1046 |
| `\_SB.GPU0.MON0` | — none — | no | Device :1001, `_ADR` Return Zero :1003 only |

Adjacent GPU-stack scopes (GPU0 `_DEP` closure, same windows):

| Scope | `_HID` | `_SUB` | Evidence |
|---|---|---|---|
| `\_SB.MMU0` | `QCOM1409` | yes (:303) | Device :299, APPS SMMU; `_HRV 0x0001` :304 |
| `\_SB.MMU1` | `QCOM1409` | yes (:404) | Device :400, Adreno SMMU analog (:399 comment); `_HRV 0x0001` :405 |
| `\_SB.IMM0` | `QCOM149B` | yes (:979) | Device :976, IOMMU companion; `_UID Zero` :980 |
| `\_SB.IMM1` | `QCOM149B` | yes (:986) | Device :983; `_UID One` :987 |

Token grep negatives (DSL, Device scopes): `MDP` 0, `DSI` 0,
`DSS` 0, `DISP` 0, `MDSS` 0, `DPU` 0, `PANEL` 0, `ADRENO` 0,
`KGSL` 0 Device scopes. The display fragment at :2431-2460 is
comment-only NEGATIVE by design (no Scope/Device/_HID/_CRS):
MDSS window, IRQ and `_DOD` live inside GPU0; an invented
MDP/DISP node would match no INF. `\_SB.GPU0` is also referenced
by HPDF notify (:532) and TZ5 `_TZD` (:2284).

## 2. vendor/drivers GPU/display INF census

Rule (as PILWIN): relative path contains a token
(`gpu`/`adreno`/`kgsl`/`display`/`dsi`/`mdp`, case-insensitive)
→ **path-token**; else a Models HardwareID (part after first
comma, `;` comment stripped) contains a token →
**HWID-token-only**; else a `Class=` line contains a token →
**Class-token**. Total INFs scanned: 110. Results:
path-token 0, HWID-token-only 0, Class-token 1
(`qcdx7150.inf`, `Class = Display` — also the only Display-class
INF in the tree). Distinct token INFs: 1.

Token census misses the two adjacent binders (no token in
path/HWID/Class) — found by HID binding instead:
`qciommu7150.inf` (IMM0/IMM1), `qcsmmu7150.inf` (MMU0/MMU1).
Full-text token notes (not path/HWID/Class, excluded by rule):
`adreno` appears only in qcdx `DiskDesc`/`*DeviceDesc` strings
(:336-339, incl. VC675 PAD string); `kgsl`/`dsi` 0 hits in all
110 INF texts; `mdp` hits are IOMMU/SMMU registry comment/`HKR`
lines (`//MDP`, `EnableMdpAttrIndxWa`), no Models line.

Verbatim Models (§5 has full dump), Class + SEC counts:

| INF | Class | Models (HWIDs) | SEC07150 lines |
|---|---|---|---|
| `Drivers/Graphics/DXKM/qcdx7150.inf` | Display | `ACPI\QCOM143A`; `ACPI\VEN_QCOM&DEV_143A`; `…&DEV_143A&REV_0D13`; `…&DEV_143A&REV_0912`; `…&DEV_143A&SUBSYS_IDP07150`; `…&DEV_143A&SUBSYS_SEC07150`; `…&DEV_143A&SUBSYS_IDPA7150` (:102-108) | 1 |
| `Drivers/SOC/IOMMU/qciommu7150.inf` | System | `ACPI\QCOM149B` (:40) | 0 |
| `Drivers/SOC/SMMU/qcsmmu7150.inf` | System | `ACPI\VEN_QCOM&DEV_1409&REV_0001` ×2 (:44 TI, :47 plain) — no plain `ACPI\QCOM1409` line | 0 |

Pristine check this lane (read-only, other lane's tree
`tmp/phase-drivers2/moorea-pristine`): pristine `qcdx7150.inf`
SEC07150 = 0, Models :102-107 = vendor minus the SEC line —
i.e. the vendor SEC line came from the applied stack-#1 patch
(`moorea-a71-subsys.patch` qcdx hunk, +1 line), not from BSP.

## 3. Bind verdict per device

Bound = exact Models match (plain / VEN-plain / REV / SUBSYS).
SEC counts are `SEC07150` substring lines in the vendor INF.

| Device (HID) | Primary binder | Verdict |
|---|---|---|
| GPU0 `QCOM143A` | `qcdx7150.inf`: `ACPI\QCOM143A` (:102) + `ACPI\VEN_QCOM&DEV_143A` (:103), SEC=1 | **bound plain-HID**; SEC line present → also SUBSYS-ready, routes to `QCDX_Inst_IDP_7150` (:107) |
| MMU0 `QCOM1409` (adj) | `qcsmmu7150.inf`: `…&DEV_1409&REV_0001` ×2, SEC=0, no plain | **bound (REV-qualified)** — `_HRV 0x0001` matches the REV token BSP authors chose; marquee residual = on-device ID list |
| MMU1 `QCOM1409` (adj, Adreno SMMU) | same INF/lines as MMU0 | **bound (REV-qualified)** |
| IMM0 `QCOM149B` (adj) | `qciommu7150.inf`: `ACPI\QCOM149B` (:40), SEC=0 | **bound plain-HID** |
| IMM1 `QCOM149B` (adj) | same line as IMM0 (`_UID One` distinguishes) | **bound plain-HID** |
| MON0 (no HID) | none (ACPI) | **unbound-no-INF (ACPI)** by design — `_ADR` child of GPU0, no `_HID` to match |
| MDP/DSI/DSS/DISP/MDSS/DPU panel | none | **not enumerated** in merged8 — no ACPI device, no panel INF (see §5) |

Gap list (exact): **`\_SB.GPU0.MON0` only** (no-HID child, by
design). Every HID-bearing GPU/display scope has a Models match
in the vendor tree. No external-source INF needed for any of
them; static bind-ready only — GPU-on-Windows remains
unexercised on A71/sisters per `INVENTORY.md:31-34`, and qcdx
REV lines (`0D13`/`0912`) do not match GPU0 `_HRV 0x7C`
(inert for A71; plain/VEN/SUBSYS lines are the live matches).

## 4. SEC07150 need assessment (SUBSYS-AUDIT §families)

Rule (§2/§4): plain suffices iff the same INF carries a
same-DEV plain line; SUBSYS-only families need the SEC line.

| Bound GPU INF | Family shape | SEC07150 in vendor? | Verdict |
|---|---|---|---|
| `qcdx7150.inf` (143A) | plain + VEN-plain + REV + SUBSYS (IDP/IDPA) | **yes ×1** (:107, stack #1) | **not needed anew** — plain binds to generic `QCDX_Inst`; the SEC line (install-selecting, to `QCDX_Inst_IDP_7150`) already staged via `moorea-a71-subsys.patch` (SUBSYS-AUDIT §4 DXKM row: patched). New `#7` patch would duplicate #1 |
| `qciommu7150.inf` (149B) | plain only | no | not needed — plain present |
| `qcsmmu7150.inf` (1409) | REV-only (×2 sections), no plain, no SUBSYS shape anywhere in file | no | not proven needed — REV token is the file's BSP gating shape; inventing a `&SUBSYS_SEC07150` line would create a shape this INF never carries (SUBSYS §2 caution). Residual: on-device hardware-ID confirmation |

**Patch verdict: NEGATIVE — no
`patches/gpuwin-subsys-fix.patch` created.** No proven SEC gap
in the bound GPU INFs: qcdx SEC line present (stack #1),
qciommu plain binds, qcsmmu REV shape is deliberate. No
apply-test needed for a non-existent patch; harness asserts
the qcdx SEC line's provenance (1 added line in
`moorea-a71-subsys.patch`) and this NEGATIVE token.

## 5. Display panel path (census only)

No DSI panel ACPI device exists to bind: merged8 has no
MDP/DSI/DISP Device scope and `vendor/drivers` has no panel
INF (token census §2 — only qcdx touches Display class), so
the S6E3FA9 panel is not Windows-driver-bound via ACPI.
Boot display is UEFI DisplayDxe GOP driving the panel directly
(`INVENTORY.md:24-27`; DisplayReEnablerDxe was dropped from
FD10, `acpi/FD10FV-AUDIT.md:51` — a DXE module drop, not a
Windows panel driver), and GPU0 carries only the MDSS `_CRS`
window + `_DOD {Zero}` stub (:1033-1046).

## 6. Models verbatim (census + HID binders)

### Drivers/Graphics/DXKM/qcdx7150.inf | Class       = Display | SEC07150=1
%QC_Device%     = QCDX_Inst,          ACPI\QCOM143A
%QC_Device%     = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A
%QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0D13
%QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0912
%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150
%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150
%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150

### Drivers/SOC/IOMMU/qciommu7150.inf | Class       = System | SEC07150=0
%IOMMU.DeviceDesc% = IOMMU_Device, ACPI\QCOM149B

### Drivers/SOC/SMMU/qcsmmu7150.inf | Class       = System | SEC07150=0
%SMMU.DeviceDesc% = SMMU_Device_7150_TI, ACPI\VEN_QCOM&DEV_1409&REV_0001
%SMMU.DeviceDesc% = SMMU_Device_7150, ACPI\VEN_QCOM&DEV_1409&REV_0001

## 7. Harness

`scripts/test-gpuwin.py` (stdlib only): merged8 parse (GPU0
HID+`_SUB`, MON0 no-HID, adjacent MMU0/MMU1/IMM0/IMM1
HID+`_SUB`, MDP/DSI/DSS/DISP/MDSS/DPU/PANEL/ADRENO/KGSL
negatives, PSUB `SEC07150`); vendor live grep (110-INF census,
path-token 0 / HWID-only 0 / Class-token 1 exact sets,
Display-class == {qcdx} only, SEC counts qcdx 1 / qciommu 0 /
qcsmmu 0, plain bound lines 143A/149B, REV lines 1409, qcdx SEC
DEV line, `kgsl`/`dsi` 0-hit negatives in HWIDs, moorea-a71
patch 143A-SEC added == 1, NEGATIVE patch verdict token in
this audit, no `patches/gpuwin-subsys-fix.patch`); seed flips
`QCOM143A→QCOM9999` in a tmp copy of `qcdx7150.inf` under
`tmp/phase-gpuwin/test-gpuwin-seed/` → bound check must FAIL
(`--seed-only` exits 1, `SEED-ONLY RESULT: FAIL (expected…)`);
scratch removed on exit either way. Logs:
`logs/phase-gpuwin-harness.log` (PASS rc0),
`logs/phase-gpuwin-seed.log` (seed FAIL rc1, expected),
`logs/phase-gpuwin-harness-postcleanup.log`,
`logs/phase-gpuwin-seed-postcleanup.log`,
`logs/phase-gpuwin-census.log`, `logs/phase-gpuwin-merged8.log`,
`logs/phase-gpuwin-final-check.log`.
