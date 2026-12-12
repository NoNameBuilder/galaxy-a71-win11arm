# QCDXHVID1-AUDIT — qcdx7150.inf hardware-ID bind census (GPU priority)

Lane QCDXHVID1. LIGHT, read-only INF read/grep, no builds/device/network/QEMU.
Python stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-qcdxhvid1/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-qcdxhvid1-harness.log` (+ seed/postcleanup logs, §4).

## Prior quotes (read-first)

QCDXSVC1 (`QCDXSVC1-AUDIT.md`): INF `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`
77110 B sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`,
`AddService`×5 QCDX→`qcdxkm7150.sys:262`; Models section not quoted there.

GPU1 (`GPU1-AUDIT.md` §1–§2): GPU0 `Device (GPU0)` :994, `_HID "QCOM143A"` :996,
`_SUB` alias PSUB=`SEC07150` :997, `_HRV 0x7C` :1000, `_DEP` 10-target :1009-1021,
`_CRS` mdss-only :1037-1038; INF binds at `qcdx7150.inf:102` plain `ACPI\QCOM143A`,
`:103` `ACPI\VEN_QCOM&DEV_143A`, `:107` `…&DEV_143A&SUBSYS_SEC07150`.

## Verdict: QCDXHVID-BINDS-NAMED

GPU0 HID/`_SUB` match live Models entries (§4 table): plain `ACPI\QCOM143A` :102,
`VEN_QCOM&DEV_143A` :103, and A71-exact `SUBSYS_SEC07150` :107. REV-qualified
PAD lines :104/:105 are inert vs `_HRV 0x7C` (GPU1 G4). No literal `Models`
header (×0): functional models section is `[QC.NTARM64]:101` via
`[Manufacturer]:99` `%QC% = QC, NTARM64`.

## 1. INF identity + HWID token census (live, CI substring)

INF live: `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`
— **MATCH** QCDXSVC1 (spot prefix `f8c319e4…`), UTF-16LE BOM, 369 lines.

| Token (CI) | Occurrences | Hit lines |
|---|---|---|
| `QCOM143A` | 1 | 102 |
| `ACPI` | 7 | 102, 103, 104, 105, 106, 107, 108 |
| `QC_` | 23 | 102, 103, 104, 105, 106, 107, 108, 143, 150, 158, 165, 174, 181, 189, 196, 205, 212, 220, 227, 337, 338, 341, 342 |
| `VEN_` | 7 | 103, 104, 105, 106, 107, 108, 271 |
| `DEV_` | 7 | 103, 104, 105, 106, 107, 108, 271 |
| `SUBSYS` | 3 | 106, 107, 108 |

Hit lines quoted (12 of ≤20; stripped, path+line verbatim). `QC_` hits
143–227 are `%QC_ENCODE_H264%`/`%QC_ENCODE_HEVC%` MediaFoundation registry
refs (16 lines, counted above, not quoted under cap); definitions :341/:342 quoted.

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:102 %QC_Device%     = QCDX_Inst,          ACPI\QCOM143A
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:103 %QC_Device%     = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:104 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0D13
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:105 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0912
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:106 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:107 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:108 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:271 ComponentIDs = VEN_QCOM&DEV_143A&SWC_QDCM7150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:337 QC_Device     = "Qualcomm(R) Adreno(TM) 618 GPU"
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:338 QC_Device_PAD = "Qualcomm(R) Adreno(TM) 675 GPU"
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:341 QC_ENCODE_H264 = "QCOM Hardware Encoder - H264"
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:342 QC_ENCODE_HEVC = "QCOM Hardware Encoder - HEVC"
```

Note: :271 is `VEN_`/`DEV_` outside Models scope (`[QDCMlib_Inst]:270`
component IDs, §2) — Models-scope `VEN_`/`DEV_` = 6 lines :103–:108.

## 2. Models-section structure

Literal `[*.Models]` / token `Models` (CI): **×0**. Functional chain:
`[Manufacturer]:98` → :99 `%QC% = QC, NTARM64` → models section `[QC.NTARM64]:101`.

Section headers containing `Models`/`NT` (CI `.nt` substring; `Models`×0):
×17 — :101 `[QC.NTARM64]`, :110 `[QCDX_Inst.NT]`, :116 `[QCDX_Inst_CLS_8180.NT]`,
:122 `[QCDX_Inst_MTP_8180.NT]`, :128 `[QCDX_Inst_CLS_7150.NT]`,
:134 `[QCDX_Inst_IDP_7150.NT]`, :242 `[QCDX_Inst.NT.Services]`,
:245 `[QCDX_Inst_CLS_8180.NT.Services]`, :248 `[QCDX_Inst_MTP_8180.NT.Services]`,
:251 `[QCDX_Inst_CLS_7150.NT.Services]`, :254 `[QCDX_Inst_IDP_7150.NT.Services]`,
:267 `[QCDX_Inst.NT.Components]`, :292 `[QCDX.Files.NTarm_13]`,
:307 `[QCDX.Files.NTarm_11]`, :313 `[QCDX.Files.NTarm_10]`,
:323 `[QCDX.Files.NTarm_10_2]`, :326 `[QCDX.Files.NTarm_10_3]`.

HWID entries under first (functional) Models header `[QC.NTARM64]:101`
(7 of ≤10; next header `[QCDX_Inst.NT]:110`):

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:99 %QC% = QC, NTARM64
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:101 [QC.NTARM64]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:102 %QC_Device%     = QCDX_Inst,          ACPI\QCOM143A
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:103 %QC_Device%     = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:104 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0D13
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:105 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0912
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:106 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:107 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:108 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150
```

Device-desc strings: `%QC_Device%`→:337 `"Qualcomm(R) Adreno(TM) 618 GPU"`,
`%QC_Device_PAD%`→:338 `"Qualcomm(R) Adreno(TM) 675 GPU"` (§1 quotes).

## 3. 7150-name HWIDs (Models scope :101–:109)

Token `7150` (CI) in Models scope: **3 lines** :106, :107, :108 (quoted §2,
≤10) — install section `QCDX_Inst_IDP_7150` plus `SUBSYS_IDP07150` /
`SUBSYS_SEC07150` (contains `7150`) / `SUBSYS_IDPA7150`. Lines :102–:105
carry no `7150` token. Whole-INF `7150` = 93 lines / 111 occurrences
(filenames/sections, out of scope); :271 `SWC_QDCM7150` is Components scope,
not Models. So 7150-named binds exist but only as the three SUBSYS lines.

## 4. Bind table vs GPU0 (GPU1 §1 ACPI context)

| GPU0 ACPI (GPU1) | INF HWID (live) | Install section | Desc string | Match |
|---|---|---|---|---|
| `_HID QCOM143A` :996 | `ACPI\QCOM143A` :102 | `QCDX_Inst` | `%QC_Device%`→618 GPU :337 | plain exact |
| `_HID QCOM143A` | `ACPI\VEN_QCOM&DEV_143A` :103 | `QCDX_Inst` | `%QC_Device%`→618 | VEN/DEV exact |
| `_HRV 0x7C` :1000 | `…&REV_0D13` :104, `…&REV_0912` :105 | `QCDX_Inst` | `%QC_Device_PAD%`→675 :338 | inert (G4) |
| `_SUB SEC07150` (:997 PSUB) | `…&SUBSYS_SEC07150` :107 | `QCDX_Inst_IDP_7150` | `%QC_Device%`→618 | **A71-exact SUBSYS** |
| — (other boards) | `…&SUBSYS_IDP07150` :106, `…&SUBSYS_IDPA7150` :108 | `QCDX_Inst_IDP_7150` | `%QC_Device%`→618 | IDP variants |

## 5. Harness

`scripts/test-qcdxhvid1.py` (stdlib only, `nice -n 10`, ≤30s/run): live INF
size/sha MATCH + UTF-16LE BOM + 369 lines, CI token counts/lines (§1 table:
`QCOM143A` 1, `ACPI` 7, `QC_` 23, `VEN_` 7, `DEV_` 7, `SUBSYS` 3, `Models` 0,
whole-INF `7150` 93 lines/111 occ), `.nt` headers ×17 verbatim list,
functional Models entries :102–:108 verbatim + :99/:271/:337/:338,
Models-scope `7150` = :106–:108, this audit's tokens (verdict, full sha,
quoted HWID lines). `--seed` flips the INF sha prefix in a tmp copy under
`tmp/phase-qcdxhvid1/` → FAIL rc1 (expected). Scratch self-cleaned in all
modes; post-cleanup default run PASS rc0 with scratch absent. Logs:
`logs/phase-qcdxhvid1-harness.log`, `logs/phase-qcdxhvid1-harness-seed.log`,
`logs/phase-qcdxhvid1-harness-postcleanup.log`.

## 6. Gaps

- INF text only: proves HWIDs *declared*; device install/load stays unproven
  (GPU1 G1 `_CRS` mdss-only gap stands — bind ≠ start).
- No literal `Models` header: `[QC.NTARM64]:101` is the models section by
  `[Manufacturer]:99` reference (INF convention), not by name.
- REV lines :104/:105 (`0D13`/`0912`) do not match GPU0 `_HRV 0x7C`; live
  matches are plain/VEN/SUBSYS lines (GPU1 G4, no action).
