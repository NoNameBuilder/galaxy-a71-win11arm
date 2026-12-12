# QCNTSEC1-AUDIT — [QC.NTARM64] section segment read in qcdx7150.inf (GPU priority)

Lane QCNTSEC1. LIGHT, read-only INF read/decode, no builds/device/network/QEMU.
Python stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-qcntsec1/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-qcntsec1-harness.log` (+ seed/postcleanup logs, §4).

## Prior quotes (read-first)

QCDXHVID1 (`QCDXHVID1-AUDIT.md`): INF `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`
77110 B sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`,
369 lines, `[QC.NTARM64]:101`, entries :102–:108 ×7 verbatim (§2 there;
`QCOM143A:102`, `ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150:107`),
`Models` literal ×0, `[Manufacturer]:99` `%QC% = QC, NTARM64`.

QCDXSVC1 (`QCDXSVC1-AUDIT.md` §1): same INF path/sha/size, UTF-16LE BOM,
369 lines — **MATCH** spot prefix `f8c319e4…`.

## Verdict: QCNTSEC-SEGMENT-NAMED

Live UTF-16LE decode lines 95–125 quoted verbatim below (§1, every nonblank
line ×26). Entries :102–:108 **MATCH** QCDXHVID1 verbatim per line (no
headline mismatch). Distinct install sections named by those entries: **2**
(`QCDX_Inst`, `QCDX_Inst_IDP_7150`, §2). Boundaries: previous header
`[Manufacturer]:98`, first header after :108 `[QCDX_Inst.NT]:110` (§3).

## 1. INF identity + segment 95–125 verbatim (live decode)

INF live: `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`
— **MATCH** QCDXHVID1/QCDXSVC1, UTF-16LE BOM (`ff fe`), 369 lines.

Segment 95–125: 31 lines total (125−95+1=31), blanks :97/:100/:109/:115/:121
(×5), nonblank ×26 quoted verbatim (stripped). Entries :102–:108 MATCH
QCDXHVID1; remaining lines are live context in the same window.

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:95 [SignatureAttributes.PETrust]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:96 PETrust = true
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:98 [Manufacturer]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:99 %QC% = QC, NTARM64
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:101 [QC.NTARM64]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:102 %QC_Device%     = QCDX_Inst,          ACPI\QCOM143A
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:103 %QC_Device%     = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:104 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0D13
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:105 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0912
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:106 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:107 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:108 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:110 [QCDX_Inst.NT]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:111 FeatureScore = D1
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:112 CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:113 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:114 AddProperty  = WDTFSOCDeviceCategory
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:116 [QCDX_Inst_CLS_8180.NT]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:117 FeatureScore = D1
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:118 CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:119 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:120 AddProperty  = WDTFSOCDeviceCategory
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:122 [QCDX_Inst_MTP_8180.NT]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:123 FeatureScore = D1
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:124 CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:125 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides
```

## 2. Install-section refs (entries :102–:108)

Per entry: RHS (after `=`) first comma-field = install section, verbatim;
4th whitespace token on the line = HWID, verbatim. Distinct install
sections **2** (≤7): `QCDX_Inst` ×4 (:102–:105), `QCDX_Inst_IDP_7150` ×3
(:106–:108).

| Line | Install section (RHS 1st field, verbatim) | 4th whitespace token / HWID (verbatim) |
|---|---|---|
| 102 | `QCDX_Inst` | `ACPI\QCOM143A` |
| 103 | `QCDX_Inst` | `ACPI\VEN_QCOM&DEV_143A` |
| 104 | `QCDX_Inst` | `ACPI\VEN_QCOM&DEV_143A&REV_0D13` |
| 105 | `QCDX_Inst` | `ACPI\VEN_QCOM&DEV_143A&REV_0912` |
| 106 | `QCDX_Inst_IDP_7150` | `ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150` |
| 107 | `QCDX_Inst_IDP_7150` | `ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150` |
| 108 | `QCDX_Inst_IDP_7150` | `ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150` |

## 3. Boundaries + span arithmetic

- Header before `[QC.NTARM64]:101`: `[Manufacturer]:98` (previous section;
  its body :99 `%QC% = QC, NTARM64`, blank :100).
- First header after last entry :108: `[QCDX_Inst.NT]:110` (blank :109 first).
- `[QC.NTARM64]` span: header :101 → next header :110 exclusive =
  110−101 = **9 lines** (:101 header, :102–:108 ×7 entries, :109 blank).
- Entries: 108−102+1 = **7 lines**.
- `[Manufacturer]` span: 101−98 = **3 lines** (:98 header, :99 entry, :100 blank).
- After last entry: 110−108 = **2** (:109 blank, :110 next header).
- Window: 95–125 = 31 lines = 26 nonblank + 5 blank (:97/:100/:109/:115/:121).

## 4. Harness

`scripts/test-qcntsec1.py` (stdlib only, `nice -n 10`, ≤30s/run): live INF
size/sha MATCH + UTF-16LE BOM + 369 lines, segment 95–125 nonblank ×26
verbatim live actuals + blanks ×5, entries :102–:108 MATCH QCDXHVID1,
install-section/4th-token lists + distinct 2 ≤7, boundaries
(`[Manufacturer]:98` / `[QCDX_Inst.NT]:110`) + span arithmetic, this
audit's tokens (verdict, full sha, boundary/segment lines). `--seed` flips
the INF sha prefix in a tmp copy under `tmp/phase-qcntsec1/` → FAIL rc1
(expected). Scratch self-cleaned in all modes; post-cleanup default run
PASS rc0 with scratch absent. Logs: `logs/phase-qcntsec1-harness.log`,
`logs/phase-qcntsec1-harness-seed.log`,
`logs/phase-qcntsec1-harness-postcleanup.log`.

## 5. Gaps

- INF text only: proves the `[QC.NTARM64]` segment/binds are *declared*;
  install/load/start on device stays unproven (QCDXHVID1/QCDXSVC1 basis).
- No literal `Models` header (QCDXHVID1 ×0): `[QC.NTARM64]:101` is the
  models section by `[Manufacturer]:99` reference, not by name.
- Segment window ends mid-section at :125 (`[QCDX_Inst_MTP_8180.NT]` body
  continues past window); boundaries in §3 concern only `:101`/`:108`.
