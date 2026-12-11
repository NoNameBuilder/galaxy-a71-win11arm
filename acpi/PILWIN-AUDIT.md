# PILWIN audit — PIL subsystem Windows binds vs merged8 (phase-pilwin)

Lane PILWIN. Host-only static grep: `acpi/merged8/a71-merged8.dsl`
(read-only) + populated `vendor/drivers/` (110 `*.inf`, read-only).
No device ops, no git ops. Scratch only `tmp/phase-pilwin/`
(removed at lane end). Harness: `scripts/test-pilwin.py`.
Logs: `logs/phase-pilwin-*.log`. Prior lanes read:
`INVENTORY.md:77-81` (modem/GNSS PIL regions), `acpi/PILFW-AUDIT.md`
(Windows-side firmware loading), `PILPGMRECOVER-AUDIT.md` +
`PILEXTRECOVER-AUDIT.md` (pil-pgm/pil-ext patch scopes).

## Verdicts (answers first)

1. **Core PIL devices: 8 bound, 0 SUBSYS-gated-unresolved,
   0 unbound.** PILC, AMSS (modem), ADSP, CDSP, PDSR, TFTP, SSDD,
   RFS0 each have a plain-HID Models match in `vendor/drivers`
   (exact `ACPI\QCOMxxxx`), and every PIL *extension* section
   that matches only via `&SUBSYS_SEC07150` already carries that
   line in the vendor copy (pil-pgm + pil-ext applied: SEC
   counts qcpilEXT 1, ext_mpss 3, ext_adsp 3, ext_cdsp 3).
2. **Adjacent PIL-stack devices: 6 bound plain** (SCM0, QSM,
   ARPC, ARPD, IPA, GPS). Their `_SUB` alias, where present,
   is inert for matching: base INFs bind the plain HID (same
   reading as merged8 comments at ARPD/GPS/IPA).
3. **No ACPI device: QWLN** (no `_HID`, resource holder inside
   AMSS; WLAN child `QCMS\VEN_QCOM&DEV_142B` is driver-created
   by qcsubsys and carries 2 `&SUBSYS_SEC07150` lines in
   `qcwlan7150.inf`).
4. **Negatives: no `VENUS`, `MODEM`, `SLPI`, `GFXSUC`, `MBA`
   Device scope in merged8** (0 hits). VENUS/GFXSUC/IPA/MBA/
   WCNSS appear only as `SubsystemLoad\<X>` alignment/
   reservation registry keys in `qcpilEXT7150.inf` — no ACPI
   scope, no Models line, no BSP image traced (PILFW §table).
5. **Patch verdict: NEGATIVE — no
   `patches/pilwin-subsys-fix.patch` created.** No proven
   SUBSYS gap in the pil stack. One residual adjacent case
   preserved, not patched: `mcfg_subsys_ext7150.inf` (SEC=0,
   `SUBSYS_Device_AMSS_NON_QSIP_Ext` section, 0
   `SubsystemLoad`/`ImagePath` keys — modem-config file copy,
   not PIL load; variant section outside pil-pgm/pil-ext
   scope, cf. qcsubsys `AMSS_NM` APQ variant also unpatched).

## 1. merged8 PIL device inventory

`PSUB`: `Name (PSUB, "SEC07150")` :35; devices below carry
`Alias (\_SB.PSUB, _SUB)` unless noted. Scope path is
`\_SB.<name>` except QWLN (`\_SB.AMSS.QWLN`).

| Scope | `_HID` | `_SUB`=SEC07150 | Evidence |
|---|---|---|---|
| `\_SB.PILC` | `QCOM14DF` | yes (:1620) | Device :1617 |
| `\_SB.AMSS` | `QCOM141E` | yes (:1469) | Device :1466, modem parent |
| `\_SB.ADSP` | `QCOM141D` | yes (:2580) | Device :2576 |
| `\_SB.CDSP` | `QCOM1423` | yes (:2600) | Device :2596 |
| `\_SB.PDSR` | `QCOM14DC` | yes (:1628) | Device :1625 |
| `\_SB.TFTP` | `QCOM148B` | yes (:1637) | Device :1634 |
| `\_SB.SSDD` | `QCOM1422` | yes (:1646) | Device :1643 |
| `\_SB.RFS0` | `QCOM1417` | yes (:1659) | Device :1655 |
| `\_SB.AMSS.QWLN` | — none — | no | Device :1485, `_ADR` only |

Adjacent PIL-stack scopes (same `_DEP` closure / loader chain,
not core image-load targets):

| Scope | `_HID` | `_SUB` | Evidence |
|---|---|---|---|
| `\_SB.SCM0` | `QCOM140B` | **no** | Device :121; TZ/SCM called by qcpil (PILFW) |
| `\_SB.QSM` | `QCOM1420` | **no** | Device :2716, `_DEP` includes PILC |
| `\_SB.ARPC` | `QCOM1460` | yes (:2570) | Device :2566, ADSP/CDSP `_DEP` target |
| `\_SB.ARPD` | `QCOM148A` | yes (:2663) | Device :2655 |
| `\_SB.IPA` | `QCOM1470` | yes (:2849) | Device :2845 |
| `\_SB.GPS` | `QCOM1472` | yes (:3116) | Device :3112 |

Token grep negatives (DSL, Device/`_HID` lines): `VENUS` 0,
`MODEM` 0 (AMSS is the modem scope), `SLPI` 0, `GFXSUC` 0,
`MBA` 0. PILC is in AMSS/ADSP/CDSP/QSM `_DEP` packages.

## 2. vendor/drivers PIL INF census

Rule (reproduced by harness): relative path contains a token
(`pil`/`qcpil`/`remoteproc`/`adsp`/`cdsp`/`modem`/`venus`,
case-insensitive) → **path-token**; else a Models HardwareID
(part after first comma) contains a token → **HWID-token-only**;
else a `Class=` line contains a token → **Class-token**.
Total INFs scanned: 110. Results: path-token 9, HWID-token-only
5, Class-token 0, distinct token INFs 14.

Path-token (9): `Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf`,
`Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf`,
`Drivers/Cellular/ModemBridge/qcmbrg7150.inf`,
`Drivers/SOC/HexagonLoader/qcpil7150.inf`,
`Extensions/HexagonLoader/qcpilEXT7150.inf`,
`Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf`,
`Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf`,
`Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf`,
`Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf`.

HWID-token-only (5): `Drivers/Audio/ADCM/qcadcm7150.inf`
(`ADSP\QCOM1424`), `Drivers/Audio/Slimbus/qcslimbus7150.inf`
(`ADSP\QCOM1410`), `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`
(`ADSP\DEADCODE` test lines), `Drivers/USBFn/Interfaces/ufnserialcomposite.inf`
(`USBFN\MODEM` children), `Extensions/Audio/ACDB/qcacsp7150.inf`
(`ADSP\VEN_QCOM&DEV_1424&SUBSYS_*`).

Token census misses three core binders (no token in path/HWID/
Class) — found by HID binding instead: `qcpdsr.inf` (PDSR),
`QcTftpKmdf.inf` (TFTP), `qcremotefs7150.inf` ×3 copies (RFS0).
Verbatim Models for all token INFs + binders in §5.

Patch application evidence in vendor copy: pil-pgm values
present (`qcpil7150.inf` PGCM `0x8D000000`/`0x8C00000` :107-108;
ext_mpss MODEM `0x8D000000`/`0x8C00000`; ext_mpss SEC=3) and
pil-ext values present (ext_adsp ADSP reservation `0x2800000`;
SEC counts above). Patch files themselves: pil-pgm adds 3 SEC
lines (141E/14DF/14DC in ext_mpss), pil-ext adds 7 SEC lines
(14DF×3, 14DC×2, 141D, 1423) — matches PILPGMRECOVER /
PILEXTRECOVER audits.

## 3. Bind verdict per device

Bound = exact plain-HID Models match. SUBSYS-ready = ext
section carries `&SUBSYS_SEC07150` for that DEV. SEC counts
are `SEC07150` substring lines in the vendor INF.

| Device (HID) | Primary binder (plain match) | SEC lines needed / present | Verdict |
|---|---|---|---|
| PILC `QCOM14DF` | `qcpil7150.inf`: `ACPI\QCOM14DF` | ext: qcpilEXT 1, ext_mpss 1/3, ext_adsp 1/3, ext_cdsp 1/3 — present | **bound** (plain) + ext SUBSYS-ready |
| AMSS `QCOM141E` | `qcsubsys7150.inf`: `ACPI\QCOM141E` (×2 sections) | base SEC 2 (amss patch); ext_mpss 1/3 present | **bound** + SUBSYS-ready |
| ADSP `QCOM141D` | `qcsubsys7150.inf`: `ACPI\QCOM141D` (×2) | ext_adsp 1/3 present | **bound** + SUBSYS-ready |
| CDSP `QCOM1423` | `qcsubsys7150.inf`: `ACPI\QCOM1423` (×2) | ext_cdsp 1/3 present | **bound** + SUBSYS-ready |
| PDSR `QCOM14DC` | `qcpdsr.inf`: `ACPI\QCOM14DC` (×2) | ext JSN sections: 1 each in ext_mpss/ext_adsp/ext_cdsp present | **bound** + ext SUBSYS-ready |
| TFTP `QCOM148B` | `QcTftpKmdf.inf`: `ACPI\QCOM148B`, SEC=0 | none needed (plain) | **bound** plain |
| SSDD `QCOM1422` | `qcsubsys7150.inf`: `ACPI\QCOM1422` (×2) | none needed (plain) | **bound** plain |
| RFS0 `QCOM1417` | `qcremotefs7150.inf` ×3: `ACPI\QCOM1417`, SEC=0 | none needed (plain) | **bound** plain |
| SCM0 `QCOM140B` (adj) | `qcscm7150.inf`: `ACPI\QCOM140B`, SEC=0, no `_SUB` | none | **bound** plain |
| QSM `QCOM1420` (adj) | `qcsubsys7150.inf`: `ACPI\QCOM1420` (×2), no `_SUB` | none | **bound** plain |
| ARPC `QCOM1460` (adj) | `qcadsprpc7150.inf`: `ACPI\QCOM1460` (×2), SEC=0 | none needed (plain) | **bound** plain |
| ARPD `QCOM148A` (adj) | `qcadsprpcd7150.inf`: `ACPI\QCOM148A` (×2), SEC=0 | none needed (plain) | **bound** plain |
| IPA `QCOM1470` (adj) | `qcipa7150.inf`: `ACPI\QCOM1470` (×2), SEC=0 | none needed (plain) | **bound** plain |
| GPS `QCOM1472` (adj) | `qcgnss7150.inf`: `ACPI\QCOM1472` (×2), SEC=0 | none needed (plain) | **bound** plain |
| QWLN (no HID) | none (ACPI) | n/a | **unbound-no-INF (ACPI)** by design; driver-created QCMS child bound via `qcwlan7150.inf` SEC×2 |
| VENUS/MODEM/SLPI/GFXSUC/MBA | none | n/a | **unbound-no-INF / not enumerated** in merged8 |

No core device is SUBSYS-gated-unresolved: every DEV whose
*extension* section exists only in `&SUBSYS_*` form has the
SEC07150 line in the vendor copy, and every core device also
has a plain-HID base match, so `_SUB` is load-bearing only
for extension ranking, never for primary binding.

## 4. Firmware loading path (Windows-side)

Per PILFW-AUDIT (verified live in vendor INFs this lane):
Windows drivers do not read `.mdt` segment files or the ESP —
INF `CopyFiles` installs single-image `.mbn` files to `%13%`
(`System32\drivers`) at install time (`%13%\qcmpss7150.mbn`,
`%13%\qcadsp7150.mbn`, `%13%\qccdsp7150.mbn`, plus `RAMS.bin`/
`RCDS.bin`, `.jsn` JSON and ADSP/CDSP PD `.so` sets under
`%13%\ADSP\` / `%13%\CDSP\`), registry `*ImagePath` values
point there, qcsubsys drives the load through qcpil's PIL-TZ
interface, and the in-driver TFTP server (`QcTftpKmdf`,
`QCOM148B`) serves RFS-path files separately. Live negatives
this lane: `.mdt` occurs in 0 of 110 vendor INFs and in none
of `qcpil7150.sys` / `QcTftpKmdf.sys` / `qcsubsys7150.sys`
bytes (bounded scan); PILFW's full-BSP scan likewise found
0 `*.mdt` files and no `tz.mbn`/`qctz` loader (TZ is
bootloader-resident, reached via SCM `QCOM140B` + PIL-TZ).

## 5. Models verbatim (token census + HID binders)


### Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf | Class       = SYSTEM | SEC07150=0
%ADSPRPC.DeviceDesc% = ADSPRPC_TI_Device, ACPI\QCOM1460
%ADSPRPC.DeviceDesc% = ADSPRPC_Device, ACPI\QCOM1460

### Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf | Class       = SYSTEM | SEC07150=0
%ADSPRPCD.DeviceDesc% = ADSPRPCD_TI_Device, ACPI\QCOM148A
%ADSPRPCD.DeviceDesc% = ADSPRPCD_Device, ACPI\QCOM148A

### Drivers/Cellular/ModemBridge/qcmbrg7150.inf | Class       = System | SEC07150=0
%MBRG.DeviceDesc% = MBRG_Device, ACPI\QCOM1407

### Drivers/SOC/HexagonLoader/qcpil7150.inf | Class       = System | SEC07150=0
%PIL.DeviceDesc% = PIL_Device, ACPI\QCOM14DF

### Extensions/HexagonLoader/qcpilEXT7150.inf | Class       = Extension | SEC07150=1
%PIL.DeviceDesc% = PIL_Device_Ext, ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDP07150
%PIL.DeviceDesc% = PIL_Device_Ext, ACPI\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150
%PIL.DeviceDesc% = PIL_Device_Ext, ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDPA7150
%PIL.DeviceDesc% = PIL_Device_Ext, ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRD07150
%PIL.DeviceDesc% = PIL_Device_Ext, ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRDA7150

### Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf | Class       = Extension | SEC07150=3
%ADSP.DeviceDesc% = SUBSYS_Device_ADSP_ext, ACPI\VEN_QCOM&DEV_141D&SUBSYS_IDP07150
%ADSP.DeviceDesc% = SUBSYS_Device_ADSP_ext, ACPI\VEN_QCOM&DEV_141D&SUBSYS_SEC07150
%ADSP.DeviceDesc% = SUBSYS_Device_ADSP_ext, ACPI\VEN_QCOM&DEV_141D&SUBSYS_IDPA7150
%ADSP.DeviceDesc% = SUBSYS_Device_ADSP_ext, ACPI\VEN_QCOM&DEV_141D&SUBSYS_QRD07150
%ADSP.DeviceDesc% = SUBSYS_Device_ADSP_ext, ACPI\VEN_QCOM&DEV_141D&SUBSYS_QRDA7150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDP07150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDPA7150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRD07150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRDA7150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_IDP07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_SEC07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_IDPA7150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_QRD07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_QRDA7150

### Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf | Class       = Extension | SEC07150=3
%CDSP.DeviceDesc% = SUBSYS_Device_CDSP_ext, ACPI\VEN_QCOM&DEV_1423&SUBSYS_IDP07150
%CDSP.DeviceDesc% = SUBSYS_Device_CDSP_ext, ACPI\VEN_QCOM&DEV_1423&SUBSYS_SEC07150
%CDSP.DeviceDesc% = SUBSYS_Device_CDSP_ext, ACPI\VEN_QCOM&DEV_1423&SUBSYS_IDPA7150
%CDSP.DeviceDesc% = SUBSYS_Device_CDSP_ext, ACPI\VEN_QCOM&DEV_1423&SUBSYS_QRD07150
%CDSP.DeviceDesc% = SUBSYS_Device_CDSP_ext, ACPI\VEN_QCOM&DEV_1423&SUBSYS_QRDA7150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDP07150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDPA7150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRD07150
%PIL.DeviceDesc%  = PIL_Device_Ext,         ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRDA7150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_IDP07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_SEC07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_IDPA7150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_QRD07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,    ACPI\VEN_QCOM&DEV_14DC&SUBSYS_QRDA7150

### Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf | Class       = Extension | SEC07150=3
%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_MSM_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150
%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_MSM_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150
%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_MSM_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150
%PIL.DeviceDesc%  = PIL_Device_Ext,             ACPI\VEN_QCOM&DEV_14DF&SUBSYS_IDP07150
%PIL.DeviceDesc%  = PIL_Device_Ext,             ACPI\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150
%PIL.DeviceDesc%  = PIL_Device_Ext,             ACPI\VEN_QCOM&DEV_14DF&SUBSYS_QRD07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,        ACPI\VEN_QCOM&DEV_14DC&SUBSYS_IDP07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,        ACPI\VEN_QCOM&DEV_14DC&SUBSYS_SEC07150
%PDSR.DeviceDesc% = PDSR_Device_JSN_EXT,        ACPI\VEN_QCOM&DEV_14DC&SUBSYS_QRD07150

### Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf | Class       = Extension | SEC07150=0
%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150
%AMSS.DeviceDesc% = SUBSYS_Device_AMSS_NON_QSIP_Ext, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150

### Drivers/Audio/ADCM/qcadcm7150.inf | Class       = SYSTEM | SEC07150=0
%ADCM.DeviceDesc% = ADCM_Device, ADSP\QCOM1424

### Drivers/Audio/Slimbus/qcslimbus7150.inf | Class       = SYSTEM | SEC07150=0
%qcslimbus.DeviceDesc% = qcslimbus_Device, ADSP\QCOM1410

### Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf | Class       = SYSTEM | SEC07150=2
%ADSP.DeviceDesc%           = SUBSYS_TI_Device_ADSP, ACPI\QCOM141D
%SERVICEMANAGER.DeviceDesc% = SUBSYS_TI_Device,      ACPI\QCOM1420
%TEST.DeviceDesc%           = SUBSYS_TI_Device,      ADSP\DEADCODE
%TEST.DeviceDesc%           = SUBSYS_TI_Device,      QCMS\DEADCODE
%SSDD.DeviceDesc%           = SUBSYS_TI_Device,      ACPI\QCOM1422
%CDSP.DeviceDesc%           = SUBSYS_TI_Device,      ACPI\QCOM1423
%SPSS.DeviceDesc%           = SUBSYS_TI_Device,      ACPI\QCOM1499
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150
%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDPA7150
%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRDA7150
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\QCOM141E
%AMSSMPThermal.DeviceDesc% = SUBSYS_TI_Device_AMSS_MPTM, ACPI\QCOM14AF
%ADSP.DeviceDesc%           = SUBSYS_Device_ADSP, ACPI\QCOM141D
%SERVICEMANAGER.DeviceDesc% = SUBSYS_Device,      ACPI\QCOM1420
%TEST.DeviceDesc%           = SUBSYS_Device,      ADSP\DEADCODE
%TEST.DeviceDesc%           = SUBSYS_Device,      QCMS\DEADCODE
%SSDD.DeviceDesc%           = SUBSYS_Device,      ACPI\QCOM1422
%CDSP.DeviceDesc%           = SUBSYS_Device,      ACPI\QCOM1423
%SPSS.DeviceDesc%           = SUBSYS_Device,      ACPI\QCOM1499
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDP07150
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRD07150
%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\VEN_QCOM&DEV_141E&SUBSYS_IDPA7150
%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\VEN_QCOM&DEV_141E&SUBSYS_QRDA7150
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\QCOM141E
%AMSSMPThermal.DeviceDesc% = SUBSYS_Device_AMSS_MPTM, ACPI\QCOM14AF

### Drivers/USBFn/Interfaces/ufnserialcomposite.inf | Class       = Ports | SEC07150=0
%QCCompositeDevice.DeviceDesc0_SER% = UfnBus_Child_00_SER, USBFN\DIAG
%QCCompositeDevice.DeviceDesc1_SER% = UfnBus_Child_01_SER, USBFN\MODEM
%QCCompositeDevice.DeviceDesc2_SER% = UfnBus_Child_02_SER, USBFN\NMEA
%QCCompositeDevice.DeviceDesc3_SER% = UfnBus_Child_03_SER, USBFN\TRACE
%QCCompositeDevice.DeviceDesc0_NET% = UfnBus_Child_00_NET, USBFN\DIAG
%QCCompositeDevice.DeviceDesc1_NET% = UfnBus_Child_01_NET, USBFN\NMEA
%QCCompositeDevice.DeviceDesc2_NET% = UfnBus_Child_02_NET, USBFN\MODEM
%QCCompositeDevice.DeviceDesc3_NET% = UfnBus_Child_03_NET, USBFN\RMNET
%QCCompositeDevice.DeviceDesc0_DPL% = UfnBus_Child_00_DPL, USBFN\DIAG
%QCCompositeDevice.DeviceDesc1_DPL% = UfnBus_Child_01_DPL, USBFN\MODEM
%QCCompositeDevice.DeviceDesc2_DPL% = UfnBus_Child_02_DPL, USBFN\RMNET
%QCCompositeDevice.DeviceDesc3_DPL% = UfnBus_Child_03_DPL, USBFN\DPL
%QCCompositeDevice.DeviceDesc0_CCID% = UfnBus_Child_00_CCID, USBFN\CCID
%QCCompositeDevice.DeviceDesc1_CCID% = UfnBus_Child_01_CCID, USBFN\DIAG
%QCCompositeDevice.DeviceDesc0_SER2% = UfnBus_Child_00_SER2, USBFN\DIAG
%QCCompositeDevice.DeviceDesc1_SER2% = UfnBus_Child_01_SER2, USBFN\DIAG_MDM
%QCCompositeDevice.DeviceDesc2_SER2% = UfnBus_Child_02_SER2, USBFN\MODEM
%QCCompositeDevice.DeviceDesc3_SER2% = UfnBus_Child_03_SER2, USBFN\NMEA
%QCCompositeDevice.DeviceDesc4_SER2% = UfnBus_Child_04_SER2, USBFN\RMNET

### Extensions/Audio/ACDB/qcacsp7150.inf | Class       = Extension | SEC07150=0
%ACSP.DeviceDesc% = Extension_Device_CLS, ADSP\VEN_QCOM&DEV_1424&SUBSYS_CLS07150   ; This is the parent INF that we get installed with
%ACSP.DeviceDesc% = Extension_Device_QSP, ADSP\VEN_QCOM&DEV_1424&SUBSYS_QSIP7150   ; This is the parent INF that we get installed with

### Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf | Class       = SYSTEM | SEC07150=0
%PDSR.DeviceDesc% = PDSR_TI_Device, ACPI\QCOM14DC
%PDSR.DeviceDesc% = PDSR_Device, ACPI\QCOM14DC

### Drivers/SOC/Transports/QcTftpKmdf.inf | Class       = SYSTEM | SEC07150=0
%QcTftpKmdf.DeviceDesc% = QcTftpKmdf_Device, ACPI\QCOM148B

### Drivers/Cellular/RemoteFS/Normal/qcremotefs7150.inf | Class       = System | SEC07150=0
%REMOTEFS.DeviceDesc% = REMOTEFS_Device, ACPI\QCOM1417

### Drivers/SOC/System/SCM/qcscm7150.inf | Class       = SYSTEM | SEC07150=0
%SCM.DeviceDesc% = SCM_Device, ACPI\QCOM140B

### Drivers/Cellular/IPA/qcipa7150.inf | Class       = System | SEC07150=0
%ipa.DeviceDesc% = ipa_TI_Device, ACPI\QCOM1470
%ipa.DeviceDesc% = ipa_Device, ACPI\QCOM1470

### Drivers/GPS/qcgnss7150.inf | Class       = SYSTEM | SEC07150=0
%DevDesc% = qcgnss_Inst, ACPI\QCOM1472
%DevDesc% = qcgnss_Inst_win11, ACPI\QCOM1472

### Drivers/WLAN/qcwlan7150.inf | Class       = Net | SEC07150=2
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B&SUBSYS_IDP07150
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B&SUBSYS_QRD07150
%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_IDPA7150
%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150
%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_QRDA7150

## 6. Harness

`scripts/test-pilwin.py` (stdlib only): merged8 parse (core 8
HID+`_SUB`, adjacent 6 HID/`_SUB` incl. SCM0/QSM no-`_SUB`,
QWLN no-HID, VENUS/MODEM/SLPI/GFXSUC/MBA negatives, PSUB
`SEC07150`); vendor live grep (110-INF census, path-token 9 /
HWID-only 5 / Class 0 exact sets, SEC counts qcpil 0 /
qcpilEXT 1 / ext_mpss 3 / ext_adsp 3 / ext_cdsp 3 / qcsubsys 2,
plain bound lines per core HID, ext SEC DEV lines, pil-pgm/
pil-ext winner values, `.mdt` negatives in INFs + 3 `.sys`,
`%13%` image paths, patch SEC counts 3/7, NEGATIVE patch
verdict token in this audit); seed flips `QCOM14DF→QCOM9999`
in a tmp copy of `qcpil7150.inf` under
`tmp/phase-pilwin/test-pilwin-seed/` → bound check must FAIL
(`--seed-only` exits 1, `SEED-ONLY RESULT: FAIL (expected…)`);
scratch removed on exit either way. Logs:
`logs/phase-pilwin-harness.log` (PASS rc0),
`logs/phase-pilwin-seed.log` (seed FAIL rc1, expected),
`logs/phase-pilwin-harness-postcleanup.log`,
`logs/phase-pilwin-seed-postcleanup.log`,
`logs/phase-pilwin-census.log`, `logs/phase-pilwin-final-check.log`.
