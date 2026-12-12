# PANELCFGALL1-AUDIT — all PanelCfg* value lines census in qcdx7150.inf (GPU priority)

Lane PANELCFGALL1. LIGHT, read-only INF read/decode, no builds/device/network/QEMU.
Python stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-panelcfgall1/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-panelcfgall1-harness.log` (+ seed/postcleanup logs, §4).

## Prior quotes (read-first)

PANELCFG1 (`PANELCFG1-AUDIT.md`): INF UTF-16LE 369 lines, sha
`f8c319e4…e15b`, `[QCDX_PanelcfgOverrides]:288` span 288–291 values
`PanelCfg1BrightnessMinLuminance=200` / `PanelCfg1BrightnessMaxLuminance=319970`
`%REG_DWORD%` — verbatim there:
`HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200`
(`:289`), `…, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970` (`:290`);
`PanelcfgOverrides` hits ×5 at [119,125,131,137,288] (119/125/131 = `AddReg`
refs in other Inst sections).

IDPSEC1 (`IDPSEC1-AUDIT.md` §2–§3): `[QCDX_Inst_IDP_7150.NT]:134` span
:134–:139, `AddReg` extra `QCDX_PanelcfgOverrides` at :137 — verbatim:
`AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides`;
base `[QCDX_Inst.NT]:110` `AddReg` (:113) lacks that extra ref.

## Verdict: PANELCFGALL-VALUES-NAMED

Live INF sha **MATCH** (§1). Case-insensitive decoded grep `PanelCfg` whole
file: hits ×7 at [119,125,131,137,288,289,290] (§1), in 5 sections (§2).
Distinct registry value-names ×2 from the `HKR` data lines (:289/:290, §3).
No `PanelCfg*` name sits left of `=` on any hit line (§3, ×0 reading).

## 1. INF identity + PanelCfg hits (live decode, whole file)

INF live: `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`
— **MATCH** PANELCFG1/IDPSEC1, UTF-16LE BOM (`ff fe`), 369 lines.

Decoded case-insensitive grep `PanelCfg`: hits ×7 (≤30 rows, all rows;
stripped verbatim):

| Line | Full line (stripped, verbatim) |
|---|---|
| 119 | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 125 | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 131 | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 137 | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 288 | `[QCDX_PanelcfgOverrides]` |
| 289 | `HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200` |
| 290 | `HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970` |

Remainder beyond cap: ×0 (7 ≤ 30). Broader `PanelCfg` token adds exactly the
×2 `HKR` data lines (:289/:290) beyond PANELCFG1's `PanelcfgOverrides` ×5.

## 2. Section attribution (nearest header above, ≤15 lines)

Per hit: nearest section header at or above the hit line (header itself at
:288, distance 0). All ×7 distances ≤3 (≤15 satisfied).

| Hit line(s) | Nearest header above (verbatim) | Header line | Distance(s) |
|---|---|---|---|
| 119 | `[QCDX_Inst_CLS_8180.NT]` | 116 | 3 |
| 125 | `[QCDX_Inst_MTP_8180.NT]` | 122 | 3 |
| 131 | `[QCDX_Inst_CLS_7150.NT]` | 128 | 3 |
| 137 | `[QCDX_Inst_IDP_7150.NT]` | 134 | 3 |
| 288, 289, 290 | `[QCDX_PanelcfgOverrides]` | 288 | 0, 1, 2 |

Grouped counts per section (hits ×7 in sections ×5):

| Section (header line) | Hits | Lines |
|---|---|---|
| `[QCDX_Inst_CLS_8180.NT]` (:116) | 1 | 119 |
| `[QCDX_Inst_MTP_8180.NT]` (:122) | 1 | 125 |
| `[QCDX_Inst_CLS_7150.NT]` (:128) | 1 | 131 |
| `[QCDX_Inst_IDP_7150.NT]` (:134) | 1 | 137 |
| `[QCDX_PanelcfgOverrides]` (:288) | 3 | 288, 289, 290 |

## 3. Value-name set (distinct PanelCfg* names, ≤15 names)

Literal left-of-`=` reading: lines with a `PanelCfg*` name left of `=` ×0 —
:119/:125/:131/:137 have LHS `AddReg` (`QCDX_PanelcfgOverrides` is an RHS
ref token, not a value-name), :288 is a header (no `=`), :289/:290 are `HKR`
data lines (no `=`).

Actual INF `AddReg` syntax (PANELCFG1 §3 parse): comma fields on the `HKR`
data lines = `HKR` | subkey | **value-name** | class token | value token.
Distinct PanelCfg-prefixed value-names ×2 (≤15), span order, exact strings:

| # | Value-name (3rd comma field, verbatim) | Hit line(s) |
|---|---|---|
| 1 | `PanelCfg1BrightnessMinLuminance` | 289 |
| 2 | `PanelCfg1BrightnessMaxLuminance` | 290 |

Both: subkey `Miniport\DISPLAY\Config`, class `%REG_DWORD%`, values
`200` (:289) / `319970` (:290) as written (PANELCFG1 §2–§3).

## 4. Harness

`scripts/test-panelcfgall1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
INF size/sha MATCH + UTF-16LE BOM + 369 lines, CI `PanelCfg` hits
[119,125,131,137,288,289,290] ×7 verbatim, header census 31 + attribution
(§2 headers/lines/distances ≤15, grouped counts ×7/×5), left-of-`=` names ×0,
value-names ×2 with hit lines (:289/:290) + class/value tokens, this audit's
tokens (verdict, full sha, all hit lines). `--seed` flips the INF sha prefix
in a tmp copy under `tmp/phase-panelcfgall1/` → FAIL rc1 (expected). Scratch
self-cleaned in all modes; post-cleanup default run PASS rc0 with scratch
absent. Logs: `logs/phase-panelcfgall1-harness.log`,
`logs/phase-panelcfgall1-harness-seed.log`,
`logs/phase-panelcfgall1-harness-postcleanup.log`.

## 5. Gaps

- INF text only: proves the `PanelCfg*` refs/header/values are *declared*;
  install/load/start on device stays unproven (IDPSEC1/PANELCFG1 basis).
- Value-name reading stated both ways (§3): left-of-`=` ×0 vs actual `HKR`
  3rd-field ×2 — neither hidden; `QCDX_PanelcfgOverrides` appears only as
  `AddReg` RHS ref (:119/:125/:131/:137) + header (:288), never as a
  registry value-name in the live census.
- `AddReg` refs land in 4 Inst sections (CLS_8180/MTP_8180/CLS_7150/IDP_7150,
  §2), not IDP-only in absolute terms; IDP-only holds vs base
  `[QCDX_Inst.NT]:110` (IDPSEC1 §3).
- Class token kept literal (`%REG_DWORD%`): `[Strings]` expansion outside the
  hit lines; effect of `200`/`319970` on device unproven (name-literal only).
