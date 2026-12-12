# IDPSEC1-AUDIT — QCDX_Inst_IDP_7150.* section spans in qcdx7150.inf (GPU priority)

Lane IDPSEC1. LIGHT, read-only INF read/decode, no builds/device/network/QEMU.
Python stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-idpsec1/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-idpsec1-harness.log` (+ seed/postcleanup logs, §4).

## Prior quotes (read-first)

QCNTSEC1 (`QCNTSEC1-AUDIT.md`): INF `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`
77110 B sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`,
369 lines, `[QC.NTARM64]:101`, entries :102–:108 (`QCDX_Inst` ×4,
`QCDX_Inst_IDP_7150` ×3 at :106–:108), `[QCDX_Inst.NT]:110` first header
after :108.

QCDXSVC1 (`QCDXSVC1-AUDIT.md` §1–§2): same INF sha/size, `AddService` ×5
at :243/:246/:249/:252/:255 (IDP at :255 under `[QCDX_Inst_IDP_7150.NT.Services]:254`),
`ServiceBinary = %13%\qcdxkm7150.sys` ×1 at :262.

GPU12INFFW1 (`GPU12INFFW1-AUDIT.md` §1–§2): same INF sha/size, `.mbn`
CopyFiles dests at :310/:311 in `[QCDX.Files.NTarm_11]:307`; `CopyFiles`
×5 at :112/:118/:124/:130/:136.

## Verdict: IDPSEC-SECTIONS-NAMED

Live INF sha **MATCH** (§1). Token `QCDX_Inst_IDP_7150` decoded hits ×5:
3 models entries (:106–:108, not headers) + **2 headers**
(`[QCDX_Inst_IDP_7150.NT]:134`, `[QCDX_Inst_IDP_7150.NT.Services]:254`, §1).
Primary IDP span :134–:139 (6 lines, 5 nonblank, 1 blank) quoted §2.
Vs base `[QCDX_Inst.NT]:110` span :110–:115, IDP-only substantive ref is
the extra `QCDX_PanelcfgOverrides` on the `AddReg` line :137 (§3).

## 1. INF identity + IDP headers/spans (live decode)

INF live: `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`
— **MATCH** QCNTSEC1/QCDXSVC1/GPU12INFFW1, UTF-16LE BOM (`ff fe`), 369 lines.

Decoded substring grep `QCDX_Inst_IDP_7150`: hits ×5 at lines
106, 107, 108, 134, 254 — :106–:108 are `[QC.NTARM64]` model entries
(`ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150`,
`ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150`,
`ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150`), not headers.

| # | Header (verbatim) | Header line | Span (to next header, exclusive) | Next header | Span lines | Nonblank | Blanks |
|---|---|---|---|---|---|---|---|
| 1 | `[QCDX_Inst_IDP_7150.NT]` | 134 | :134–:139 | `[QCDX_MftRegistration]:140` | 140−134 = 6 | 5 | 1 (:139) |
| 2 | `[QCDX_Inst_IDP_7150.NT.Services]` | 254 | :254–:256 | `[QCDX_Service]:257` | 257−254 = 3 | 2 | 1 (:256) |

Header count: **2**. No other `[QCDX_Inst_IDP_7150.*]` header in live
header census (31 `[` headers total :14–:332; cf. §5).

Services span verbatim (stripped; second IDP span, for `AddService` ref):

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:254 [QCDX_Inst_IDP_7150.NT.Services]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:255 AddService = QCDX, 0x00000002, QCDX_Service,
```

## 2. Primary IDP section segment (first 30 nonblank, verbatim)

Primary = `[QCDX_Inst_IDP_7150.NT]:134`. Span holds only 5 nonblank
lines total, so first-30-nonblank = all 5; blanks in span ×1 (:139).
No `AddService` line in this primary span (it lives in the
`.NT.Services` span :255, §1/§3). `CopyFiles`/`AddReg` ref lines :136/:137
are the substantive refs here.

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:134 [QCDX_Inst_IDP_7150.NT]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:135 FeatureScore = D1
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:136 CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:137 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:138 AddProperty  = WDTFSOCDeviceCategory
```

Blank after :138: :139 ×1 (then `[QCDX_MftRegistration]:140`).

## 3. Diff vs QCDX_Inst base section (line-string set from quoted segments)

Base primary `[QCDX_Inst.NT]:110`, span :110–:115 (next header
`[QCDX_Inst_CLS_8180.NT]:116`), 6 lines = 5 nonblank + 1 blank (:115),
quoted verbatim (basis for the set diff):

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:110 [QCDX_Inst.NT]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:111 FeatureScore = D1
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:112 CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:113 AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:114 AddProperty  = WDTFSOCDeviceCategory
```

Base services span (basis for `AddService` compare), :242–:244
(next `[QCDX_Inst_CLS_8180.NT.Services]:245`), blank :244:

```inf
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:242 [QCDX_Inst.NT.Services]
vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf:243 AddService = QCDX, 0x00000002, QCDX_Service,
```

Method: stripped line-string set, IDP primary nonblank set (§2) minus
base primary nonblank set (above). Exact-string IDP-only lines ×3
(≤15):

1. `[QCDX_Inst_IDP_7150.NT]` — header itself (:134; base counterpart `[QCDX_Inst.NT]:110`).
2. `CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3` — IDP :136; whitespace-only vs base :112 (4 spaces after `NTarm_10,` vs 1), referenced sections identical ×5 (`NTarm_13/11/10/10_2/10_3`).
3. `AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides` — IDP :137; substantive: extra ref `QCDX_PanelcfgOverrides` absent from base :113.

Whitespace-normalised, header-excluded: IDP-only ×1 = the `AddReg` line
above; ref-token IDP-only = `QCDX_PanelcfgOverrides` only. Shared exact:
`FeatureScore = D1`, `AddProperty  = WDTFSOCDeviceCategory`.
Services: IDP :255 `AddService = QCDX, 0x00000002, QCDX_Service,` is
byte-identical to base :243 — normalised IDP-only there is header only
(`[QCDX_Inst_IDP_7150.NT.Services]` vs `[QCDX_Inst.NT.Services]`).
So `CopyFiles`/`AddService` refs add nothing IDP-specific; `AddReg`
adds `QCDX_PanelcfgOverrides`. (Not a NONE diff: exact IDP-only ×3.)

## 4. Harness

`scripts/test-idpsec1.py` (stdlib only, `nice -n 10`, ≤30s/run): live INF
size/sha MATCH + UTF-16LE BOM + 369 lines, token hits [106,107,108,134,254],
IDP headers ×2 with names/lines + spans to next header (:134→140,
:254→257) + span arithmetic, primary segment ×5 nonblank verbatim +
blank :139, base primary/services spans verbatim + blanks, exact/
normalised set diffs (§3: ×3 / AddReg-only / `AddService` identical),
this audit's tokens (verdict, full sha, headers, ref lines). `--seed`
flips the INF sha prefix in a tmp copy under `tmp/phase-idpsec1/` → FAIL
rc1 (expected). Scratch self-cleaned in all modes; post-cleanup default
run PASS rc0 with scratch absent. Logs:
`logs/phase-idpsec1-harness.log`,
`logs/phase-idpsec1-harness-seed.log`,
`logs/phase-idpsec1-harness-postcleanup.log`.

## 5. Gaps

- INF text only: proves the IDP sections/refs are *declared*; install/
  load/start on device stays unproven (QCNTSEC1/QCDXSVC1 basis).
- Primary/services IDP spans are tiny (6/3 lines): the 30-nonblank cap
  never binds (§2). No `[QCDX_Inst_IDP_7150.NT.Components]`/
  `.NT.HW`-style header exists in the live census — only the 2 headers
  in §1 (base-only `[QCDX_Inst.NT.Components]:267` noted, out of diff scope).
- Exact-string diff counts the `CopyFiles` whitespace variant (:136 vs
  :112) as IDP-only; token-wise its 5 refs are identical to base — §3
  states both readings so neither is hidden.
