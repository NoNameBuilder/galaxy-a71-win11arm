# PANELCFG1-AUDIT — QCDX_PanelcfgOverrides section(s) in qcdx7150.inf (GPU priority)

Lane PANELCFG1. LIGHT, read-only INF read/decode, no builds/device/network/QEMU.
Python stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-panelcfg1/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-panelcfg1-harness.log` (+ seed/postcleanup logs, §4).

## Prior quotes (read-first)

IDPSEC1 (`IDPSEC1-AUDIT.md` §2–§3): INF
`vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, `[QCDX_Inst_IDP_7150.NT]:134`
span :134–:139, IDP-only substantive `AddReg` extra `QCDX_PanelcfgOverrides`
at :137 — verbatim:
`AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides`;
`CopyFiles` at :136 whitespace-only vs base :112.

QCNTSEC1 (`QCNTSEC1-AUDIT.md` §3): section-boundary method — a section span
runs from its header to the next header exclusive (span lines = next header
line − header line), e.g. `[QC.NTARM64]:101` → `[QCDX_Inst.NT]:110` = 9 lines.

## Verdict: PANELCFG-SECTIONS-NAMED

Live INF sha **MATCH** (§1). Decoded token `PanelcfgOverrides` hits ×5:
`AddReg` refs :119/:125/:131/:137 + **1 header**
(`[QCDX_PanelcfgOverrides]:288`, §1). AddReg :137 re-quoted **MATCH**
IDPSEC1 verbatim (§1). Primary (only) section span :288–:291 (4 lines,
3 nonblank, 1 blank) quoted §2; distinct registry value-names ×2 (§3).
Lone-section result: other `PanelcfgOverrides` sections ×0 (§2).

## 1. INF identity + PanelcfgOverrides grep / headers (live decode)

INF live: `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`
— **MATCH** IDPSEC1/QCNTSEC1, UTF-16LE BOM (`ff fe`), 369 lines.

Decoded substring grep `PanelcfgOverrides`: hits ×5 at lines
119, 125, 131, 137, 288 (stripped, verbatim):

| Line | Kind | Verbatim (stripped) |
|---|---|---|
| 119 | `AddReg` ref | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 125 | `AddReg` ref | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 131 | `AddReg` ref | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 137 | `AddReg` ref | `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` |
| 288 | header | `[QCDX_PanelcfgOverrides]` |

Header lines list (section name + line# actuals), count **1**:

| # | Header (verbatim) | Header line |
|---|---|---|
| 1 | `[QCDX_PanelcfgOverrides]` | 288 |

AddReg :137 re-quoted verbatim (live decode, stripped):

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:137 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides
```

— **MATCH** IDPSEC1 §2/§3 :137 verbatim (no headline mismatch). All four
`AddReg` refs :119/:125/:131/:137 are exact-string identical live.

## 2. Span segments (header → next header, exclusive; QCNTSEC1 method)

| # | Header (verbatim) | Header line | Span (to next header, exclusive) | Next header | Span lines | Nonblank | Blanks |
|---|---|---|---|---|---|---|---|
| 1 | `[QCDX_PanelcfgOverrides]` | 288 | :288–:291 | `[QCDX.Files.NTarm_13]:292` | 292−288 = 4 | 3 | 1 (:291) |

Header count: **1** (31 `[` headers total in live census :14–:332).
Other `PanelcfgOverrides` sections ×0 — no other header + first-5-nonblank
segment exists to quote.

Primary = `[QCDX_PanelcfgOverrides]:288` (the only section). Span holds
only 3 nonblank lines total, so first-30-nonblank = all 3; blanks in span
×1 (:291). The 30-nonblank cap never binds.

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:288 [QCDX_PanelcfgOverrides]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:289 HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:290 HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970
```

Blank after :290: :291 ×1 (then `[QCDX.Files.NTarm_13]:292`).

## 3. Value table (distinct value-names from quoted span, ≤25 rows)

Parse per quoted non-header line: comma fields (stripped) =
`HKR` | registry subkey | **value-name** | **class token** | **value token**.
Distinct value-names ×2, in span order, value/class tokens verbatim as written:

| # | Value-name (3rd field, verbatim) | Subkey (2nd field, verbatim) | Class token (4th field, verbatim) | Value token (5th field, verbatim) |
|---|---|---|---|---|
| 1 | `PanelCfg1BrightnessMinLuminance` | `Miniport\DISPLAY\Config` | `%REG_DWORD%` | `200` |
| 2 | `PanelCfg1BrightnessMaxLuminance` | `Miniport\DISPLAY\Config` | `%REG_DWORD%` | `319970` |

Rows ×2 (≤25). Both rows: root field `HKR`, same subkey, same class token
`%REG_DWORD%` as written in the span (no expansion used here).

## 4. Harness

`scripts/test-panelcfg1.py` (stdlib only, `nice -n 10`, ≤30s/run): live INF
size/sha MATCH + UTF-16LE BOM + 369 lines, token hits [119,125,131,137,288],
header census 31 + `PanelcfgOverrides` headers ×1 (:288), span to next header
(:288→292) + span arithmetic (292−288=4), primary segment ×3 nonblank
verbatim + blank :291, `AddReg` :137 verbatim MATCH IDPSEC1 (+ :119/:125/:131
identical), value table ×2 (names/class/value tokens above), this audit's
tokens (verdict, full sha, header, ref lines). `--seed` flips the INF sha
prefix in a tmp copy under `tmp/phase-panelcfg1/` → FAIL rc1 (expected).
Scratch self-cleaned in all modes; post-cleanup default run PASS rc0 with
scratch absent. Logs: `logs/phase-panelcfg1-harness.log`,
`logs/phase-panelcfg1-harness-seed.log`,
`logs/phase-panelcfg1-harness-postcleanup.log`.

## 5. Gaps

- INF text only: proves the `QCDX_PanelcfgOverrides` section/refs/values are
  *declared*; install/load/start on device stays unproven (IDPSEC1 basis).
- Single tiny section (4-line span): the 30-nonblank and first-5 caps never
  bind (§2). No arch/OS-suffixed variant header (e.g. `.NT`/`.NTARM64`) exists
  in the live census — only `[QCDX_PanelcfgOverrides]:288`.
- Class token kept literal as written (`%REG_DWORD%`): its `[Strings]`
  expansion is outside the quoted span (§3) and no DWORD semantics beyond the
  literal token are inferred here. Brightness meaning of value-names
  (`PanelCfg1BrightnessMinLuminance`/`PanelCfg1BrightnessMaxLuminance`) is
  name-literal only; effect of `200`/`319970` on device is unproven.
