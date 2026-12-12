# QCDXSVC1-AUDIT — qcdx7150.inf service-bind entries (GPU priority)

Lane QCDXSVC1. LIGHT, read-only INF read/grep, no builds/device/network/QEMU.
Python stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-qcdxsvc1/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-qcdxsvc1-harness.log` (+ seed/postcleanup logs, §4).

## Prior quotes (read-first)

GPU12INFFW1 (`GPU12INFFW1-AUDIT.md` §2, service-bind context):
`AddService` x5 at :243/:246/:249/:252/:255, `ServiceBinary` x1 at :262;
INF `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf` 77110 B sha256
`f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`, CopyFiles
:310/:311 firmware dests.

DISPPROXYINF1 (`DISPPROXYINF1-AUDIT.md` §1–§3 scope census basis): staged
Graphics = INFx1 `qcdx7150.inf`, SYSx1 `qcdxkm7150.sys`; panel/proxy/bridge/
display-flagged INF/SYS basenames x0; trio `paneldriver.sys`/`bridgedriver.sys`/
`qcdispproxy.sys` ZERO in Graphics. This lane reads INF *contents* (that
audit opened none) for service binds + upper-layer tokens.

## Verdict: QCDXSVC-SERVICES-NAMED

One service bind only: service `QCDX` → install section `QCDX_Service` →
`%13%\qcdxkm7150.sys` (§2). No `UpperFilters`/`LowerFilters`/`KmdfService`
(§1); no Panel/Proxy/KMDA *service* names (§3) — `Display`/`Panel` token
hits are Class/registry keys, not extra `AddService` entries.

## 1. INF identity + service token census (live, CI substring)

INF live: `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`
— **MATCH** GPU12INFFW1 (spot prefix `f8c319e4…`), UTF-16LE BOM, 369 lines.

| Token (CI) | Occurrences | Hit lines |
|---|---|---|
| `AddService` | 5 | 243, 246, 249, 252, 255 |
| `ServiceBinary` | 1 | 262 |
| `UpperFilters` | 0 | — |
| `LowerFilters` | 0 | — |
| `KmdfService` | 0 | — |

## 2. Service-bind blocks (12 of ≤20 quoted hit lines)

Verbatim (stripped):

```inf
:242 [QCDX_Inst.NT.Services]
:243 AddService = QCDX, 0x00000002, QCDX_Service,
:245 [QCDX_Inst_CLS_8180.NT.Services]
:246 AddService = QCDX, 0x00000002, QCDX_Service,
:248 [QCDX_Inst_MTP_8180.NT.Services]
:249 AddService = QCDX, 0x00000002, QCDX_Service,
:251 [QCDX_Inst_CLS_7150.NT.Services]
:252 AddService = QCDX, 0x00000002, QCDX_Service,
:254 [QCDX_Inst_IDP_7150.NT.Services]
:255 AddService = QCDX, 0x00000002, QCDX_Service,
:257 [QCDX_Service]
:262 ServiceBinary = %13%\qcdxkm7150.sys
```

Following 2 lines after each `AddService` (live): blank line, then next
`[*.NT.Services]` header (last: blank, `[QCDX_Service]`) — no
`EventLog`/`AddReg` tail on the `AddService` lines themselves.

| AddService line | Owning install section | Service name | Service section | Binary |
|---|---|---|---|---|
| 243 | `[QCDX_Inst.NT.Services]` :242 | `QCDX` | `QCDX_Service` | `%13%\qcdxkm7150.sys` :262 |
| 246 | `[QCDX_Inst_CLS_8180.NT.Services]` :245 | `QCDX` | `QCDX_Service` | `%13%\qcdxkm7150.sys` :262 |
| 249 | `[QCDX_Inst_MTP_8180.NT.Services]` :248 | `QCDX` | `QCDX_Service` | `%13%\qcdxkm7150.sys` :262 |
| 252 | `[QCDX_Inst_CLS_7150.NT.Services]` :251 | `QCDX` | `QCDX_Service` | `%13%\qcdxkm7150.sys` :262 |
| 255 | `[QCDX_Inst_IDP_7150.NT.Services]` :254 | `QCDX` | `QCDX_Service` | `%13%\qcdxkm7150.sys` :262 |

Distinct services named: **1** (`QCDX`); distinct binaries: **1**
(`qcdxkm7150.sys` under `%13%`).

## 3. Upper-layer tokens (CI counts; candidates quoted ≤10)

| Token (CI) | Occurrences | Hit lines |
|---|---|---|
| `Display` | 6 | 16, 258, 274, 277, 289, 290 |
| `Panel` | 7 | 119, 125, 131, 137, 288, 289, 290 |
| `Proxy` | 0 | — (x0) |
| `KMDA` | 0 | — (x0; literal token as tasked) |
| `KMDF` (companion) | 0 | — (x0; cf. `KmdfService` §1) |

Service-name candidates among these (8 further quoted lines; total quoted
INF lines in §2+§3 = 20): the `Display` hits are device Class / service
`DisplayName` / `InstalledDisplayDrivers` (:277, cited by line) / PanelCfg
registry values, and `Panel` hits are the `QCDX_PanelcfgOverrides` AddReg
section (representative :119; same line at :125/:131/:137 per
install section) — none is an `AddService` service name, and `Proxy`/
`KMDA`/`KMDF` are x0.

```inf
:16 Class       = Display
:119 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides
:258 DisplayName   = %ServiceName%
:274 ; Display Adapter Specific Settings
:288 [QCDX_PanelcfgOverrides]
:289 HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200
:290 HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970
:339 ServiceName   = "Qualcomm(R) Adreno(TM) 618 GPU"
```

So the only display-name string behind the `QCDX_Service` entry is the
`%ServiceName%` string at :339; no panel/proxy/KMDA-class service name
occurs in this INF. Consistent with DISPPROXYINF1: no panel/proxy trio
basename staged here either — INF contents now also show no such service.

## 4. Harness

`scripts/test-qcdxsvc1.py` (stdlib only, `nice -n 10`, ≤30s/run): live INF
size/sha MATCH + UTF-16LE BOM + 369 lines, CI token counts/lines (§1 table
plus §3: `Display` 6, `Panel` 7, `Proxy` 0, `KMDA` 0, `KMDF` 0), verbatim
service lines x12 and upper-layer candidate lines x7 (+ :277
`InstalledDisplayDrivers` membership), this audit's tokens (verdict, full
sha, quoted service/upper lines). `--seed` flips the INF sha prefix in a
tmp copy under `tmp/phase-qcdxsvc1/` → FAIL rc1 (expected). Scratch
self-cleaned in all modes; post-cleanup default run PASS rc0 with scratch
absent. Logs: `logs/phase-qcdxsvc1-harness.log`,
`logs/phase-qcdxsvc1-harness-seed.log`,
`logs/phase-qcdxsvc1-harness-postcleanup.log`.

## 5. Gaps

- INF text only: proves the bind entries are *declared*; install/load/
  start execution on device stays unproven (GPU12INFFW1/GPUFW1 basis).
- `KMDA-class` read literally as token `KMDA` (x0) with `KMDF` counted as
  companion (x0); if a different KMDA-class token was meant, recount that
  token — neither KMDA- nor KMDF-family service lines exist here.
- No filters declared in this INF: any upper/lower filter would come from
  another INF/stack component (out of scope, DISPPROXYINF1 trio basis).
