# WLANWIN audit — WLAN/Bluetooth Windows binds vs merged8 (phase-wlanwin)

Lane WLANWIN. Host-only static grep: `acpi/merged8/a71-merged8.dsl`
(read-only) + populated `vendor/drivers/` (110 `*.inf`, read-only).
No device ops, no git ops. Scratch only `tmp/phase-wlanwin/`
(removed at lane end). Harness: `scripts/test-wlanwin.py`.
Logs: `logs/phase-wlanwin-*.log`. Prior lanes read:
`INVENTORY.md:72-76` (WiFi/BT rows), `acpi/R08TRACE-AUDIT.md`
(WLAN MSA carve), `acpi/PILWIN-AUDIT.md` (census format),
`acpi/DEVSWEEP-AUDIT.md` (landed mid-lane; snapshot `:138-141,190-191`
agrees with this lane's census: UAR4 bound-plain, BTH0 bound-VEN-SEC,
AMSS bound-plain, QWLN no-HID).

## Verdicts (answers first)

1. **ACPI scopes: 4** — UAR4 `QCOM1418`, BTH0 `QCOM1471`, AMSS
   `QCOM141E` (all `_SUB`=SEC07150 via `\_SB.PSUB`), QWLN (no `_HID`,
   inside AMSS). Plus 1 driver-created bus child: QCMS `QCOM142B`
   (WLAN), created by qcsubsys registry `_HID`, **not** an ACPI scope.
2. **Bound plain: 2 ACPI** (UAR4 via `ACPI\QCOM1418`, AMSS via
   `ACPI\QCOM141E`) **+ WLAN child plain** (`QCMS\VEN_QCOM&DEV_142B`).
3. **SUBSYS-gated, resolved: 1** — BTH0 has **no plain line**: base
   `qcbtfmuart7150.inf` and ext `qcbtfmuart_ext7150.inf` match only
   `ACPI\VEN_QCOM&DEV_1471&SUBSYS_*`; the `&SUBSYS_SEC07150` line is
   present in both (SEC=1/1), so the gate is satisfied by the vendor
   copy as-is. WLAN child also carries SEC×2 on top of its plain line.
4. **Unbound-no-INF (ACPI): 1 by design** — QWLN (no `_HID`, resource
   holder only). Boundary false positive: `BTNS` `ACPI0011` (generic
   buttons, DEVSWEEP unbound-no-INF) is **not** a Bluetooth device.
5. **Patch verdict: NEGATIVE — no
   `patches/wlanwin-subsys-fix.patch` created.** Every SEC07150 line
   this stack needs (BT base+ext 1471, WLAN 142B ×2) already exists
   in the vendor copy, added by the existing
   `patches/moorea-a71-subsys.patch` (4 lines for 1471/142B). No
   proven SEC gap; a stack slot #7 after mcfg #6 would duplicate
   live lines. Nothing to apply-test.

## 1. merged8 WLAN/BT device table

`PSUB`: `Name (PSUB, "SEC07150")` :35; devices below carry
`Alias (\_SB.PSUB, _SUB)` unless noted. Fragment header :1390-1403
states the shape: WLAN via AMSS/QWLN + BT via UART; Moorea WLAN INF
binds the QCMS bus child, BT is BTH0 referencing UAR4.

| Scope | `_HID` | `_SUB`=SEC07150 | Evidence |
|---|---|---|---|
| `\_SB.UAR4` | `QCOM1418` | yes (:1416) | Device :1413, HID :1415; GENI SE3 HS-UART, BT transport |
| `\_SB.BTH0` | `QCOM1471` | yes (:1441) | Device :1438, HID :1440; comment :1436-1437 (VEN+SEC after phase-2 patch) |
| `\_SB.AMSS` | `QCOM141E` | yes (:1469) | Device :1466, HID :1468; modem parent, creates QCMS WLAN child (:1461-1465) |
| `\_SB.AMSS.QWLN` | — none — | no | Device :1485, `_ADR` only :1487; comment :1482-1484 (no `_HID`; QCOM142B lives on QCMS child) |

Token grep negatives (DSL): `BLTH` 0, `ATH` 0, `QCA63` 0, `QCA639` 0.
Raw hits: `WLAN` 9 (comments + QWLN), `WIFI` 1 (comment text only).
No `Device (WLAN|WIFI|BLTH|ATH…)` scope; no
`Name (_HID, "QCOM142B")` statement (`QCOM142B` in comments
:1396,1398,1462,2766 only). Device-name
`BT` hits are exactly BTH0 and BTNS (`ACPI0011` :1336-1339, generic
button device with `_SUB` — DEVSWEEP-AUDIT `:129,209`:
unbound-no-INF, `_SUB` inert; not a radio). Adjacent same-HID scope:
`\_SB.UARD` `QCOM1418` (SE8 debug UART, DEVSWEEP `:113` bound-plain
via same INF; merged8 comment :1402-1403 says UARD is not reused for
BT — UAR4 is the BT transport).

## 2. vendor/drivers INF census

Rule (reproduced by harness): relative path contains a token
(`wlan`/`ath`/`wifi`/`bt`/`bluetooth`/`qca639`, case-insensitive,
priority path > HardwareID > Class) → **path-token**; else a Models
HardwareID (token after comma containing `\`) contains a token →
**HWID-token-only**; else a `Class=` line contains a token →
**Class-token-only**. Total INFs scanned: 110. Results: path-token
4, HWID-token-only 0, Class-token-only 0, distinct token INFs 4.
`ath`/`wifi`/`qca639` produce no path/Class/HardwareID hit anywhere
(`ath` in free text is `Path`/`Datapath` noise outside these fields;
`wifi` free-text hits are netvwifibus includes / notifier service).

| INF (path-token 4) | Class | Service | SEC07150 |
|---|---|---|---:|
| `Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf` | Bluetooth | none local: `[Bt1.NT.Services] include=bth.inf, needs=BthMini.NT.Services` | 0 |
| `Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf` | Bluetooth | `AddService = QcBluetooth, 0x00000002, BTUART_Service`; `ServiceBinary = %13%\qcbtfmuart7150.sys` | 1 |
| `Drivers/WLAN/qcwlan7150.inf` | Net | `AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog` (×2 ndi sections); `ServiceBinary  = %13%\qcwlan7150.sys` | 2 |
| `Extensions/Bluetooth/qcbtfmuart_ext7150.inf` | Extension | none (`[QCABTNVMEXT]` empty; HW AddReg NVM tags only) | 1 |

HID binders the token census misses (no token in path/HWID/Class) —
found by HID binding instead: `Drivers/SOC/UART/qcuart7150.inf`
(Class Ports; `AddService = qcuart…`, `%13%\qcuart7150.sys`, SEC=0;
binds UAR4/UARD `QCOM1418`) and
`Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`
(Class SYSTEM, SEC=2; binds AMSS plain and registers the QCOM142B
WLAN child — §5 selected lines). Patch-application evidence in the
vendor copy: the four SEC lines of
`patches/moorea-a71-subsys.patch` for this stack are live
(BT base :45, BT ext :23, WLAN :32,:35 in vendor line numbering;
patch adds exactly those 4, verified by harness
`patch_added_sec(1471)==2`, `(142B)==2`).

## 3. Bind verdict per device

Bound plain = exact plain-HID Models match. SUBSYS-gated = Models
exist only in `&SUBSYS_*` form (no plain fallback).

| Device (HID) | Primary binder | SEC07150 in INF? | Verdict |
|---|---|---|---|
| UAR4 `QCOM1418` (_SUB yes) | `qcuart7150.inf`: `ACPI\QCOM1418` | 0 — none needed (plain) | **bound plain** (`_SUB` ranks only) |
| BTH0 `QCOM1471` (_SUB yes) | `qcbtfmuart7150.inf`: `ACPI\VEN_QCOM&DEV_1471&SUBSYS_*` ×5, no plain | **1 present** (+ext 1) | **SUBSYS-gated — bound** via SEC07150 (no plain fallback) |
| AMSS `QCOM141E` (_SUB yes) | `qcsubsys7150.inf`: `ACPI\QCOM141E` ×2 | 2 (AMSS sections) | **bound plain** + SEC-ready; also creates WLAN child |
| QWLN (no HID, no _SUB) | none (ACPI) | n/a | **unbound-no-INF (ACPI)** by design; resource holder inside AMSS |
| WLAN child `QCOM142B` (QCMS bus, driver-created) | `qcwlan7150.inf`: `QCMS\VEN_QCOM&DEV_142B` plain + `&SUBSYS_*` | **2 present** (both ndi sections) | **bound plain** + SEC-ready |
| UARD `QCOM1418` (adjacent, same HID) | `qcuart7150.inf`: `ACPI\QCOM1418` | 0 | **bound plain** (not the BT transport; see §1) |
| BTNS `ACPI0011` (BT-name false positive) | none | 0 | **unbound-no-INF**; generic buttons, not Bluetooth |
| AddVSC radios (`QCA_SHB\UART_H4_CHE`, `SystemBusQc\SMD_BT`) | `qcbtaddvscregistry7150.inf` (bth.inf miniport) | 0 | bus-child HWIDs for inbox bth.inf, not merged8 ACPI binds |

Dependency shape (merged8): BTH0 `_DEP {PEP0, PMIC, UAR4}` :1442;
UAR4 `_DEP {PEP0, MMU0}` :1418; AMSS `_DEP {PEP0, GLNK, PILC, RFS0,
RPEN, SSDD}` :1471 with `_SUB` added so SEC07150 propagates to the
QCMS child ID (:1461-1464). QWLN `_DEP {PEP0, MMU0}` :1488 carries
the WLAN MMIO/IRQs incl. the MSA range (§4).

## 4. WLAN MSA carve purpose (local evidence only)

Carve: `{"WLAN MSA", 0x9A700000, 0x00180000, AddMem, MEM_RES,
SYS_MEM_CAP, Reserv, WRITE_BACK_XN}` — descriptor split out of the
stock DXE Heap window (`patches/a71pkg-memmap-msa.patch`; R08TRACE
§1,§3: `MEM_RES`/`Reserv` gets a resource HOB only, no allocation
HOB; token identical FD3–FD11).

| Evidence (local) | Token |
|---|---|
| memmap-msa patch comment | `wlan_msa_mem 0x9A700000+0x180000` … "split it out Reserved … so DXE Conventional allocation cannot hand the MSA to Windows before the WLAN driver claims it" |
| merged8 QWLN `_CRS` :1499 | `Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)` — same addr+size as third range, alongside WLAN MMIO `0x18800000+0x800000` |
| `qcpilEXT7150.inf:51` | `HKR, SubsystemLoad\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000` — exact size match |
| `qcwlan7150.inf:97,121,145`, `qcsubsys7150.inf:466` | WLAN firmware `%13%\WLANMDSP.MBN` (local) / `WlanPathMapping, Remote, …\wlanmdsp.mbn` (remote MPSS path) |

**Inference (marked):** the carve is the firmware-load reservation
for the WLAN subsystem (WCNSS load name in qcpilEXT)
that backs `wlanmdsp.mbn`, kept `MEM_RES`/`Reserv` so DXE cannot
allocate it away before the WLAN/QCMS driver claims it via QWLN.
Basis is name+address+size token agreement across the four rows
above; no local file states the WCNSS/`WLAN MSA` identity in one
sentence, so the identity step is inference, the tokens are fact.

## 5. Models verbatim (token census + HID binders)

### Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf | Class = Bluetooth | SEC07150=0
%BthRadio1% = Bt1, QCA_SHB\UART_H4_CHE
%BthRadio2% = Bt1, SystemBusQc\SMD_BT

### Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf | Class = Bluetooth | SEC07150=1
%UartBtAPQ7150% = QCABTUART, ACPI\VEN_QCOM&DEV_1471&SUBSYS_IDP07150
%UartBtAPQ7150% = QCABTUART, ACPI\VEN_QCOM&DEV_1471&SUBSYS_SEC07150
%UartBtAPQ7150% = QCABTUART, ACPI\VEN_QCOM&DEV_1471&SUBSYS_IDPA7150
%UartBtAPQ7150% = QCABTUART, ACPI\VEN_QCOM&DEV_1471&SUBSYS_QRD07150
%UartBtAPQ7150% = QCABTUART, ACPI\VEN_QCOM&DEV_1471&SUBSYS_QRDA7150

### Drivers/WLAN/qcwlan7150.inf | Class = Net | SEC07150=2
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B&SUBSYS_IDP07150
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150
%WLAN.DeviceDesc% = QcWlan.ndi.NTARM64,        QCMS\VEN_QCOM&DEV_142B&SUBSYS_QRD07150
%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_IDPA7150
%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150
%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_QRDA7150

### Extensions/Bluetooth/qcbtfmuart_ext7150.inf | Class = Extension | SEC07150=1
%MSM7150_BT_NVM_Ext% = QCABTNVMEXT, ACPI\VEN_QCOM&DEV_1471&SUBSYS_QRD07150
%MSM7150_BT_NVM_Ext% = QCABTNVMEXT, ACPI\VEN_QCOM&DEV_1471&SUBSYS_QRDA7150
%MSM7150_BT_NVM_Ext% = QCABTNVMEXT, ACPI\VEN_QCOM&DEV_1471&SUBSYS_IDP07150
%MSM7150_BT_NVM_Ext% = QCABTNVMEXT, ACPI\VEN_QCOM&DEV_1471&SUBSYS_SEC07150
%MSM7150_BT_NVM_Ext% = QCABTNVMEXT, ACPI\VEN_QCOM&DEV_1471&SUBSYS_IDPA7150

### Binder misses (selected lines): Drivers/SOC/UART/qcuart7150.inf | Class = Ports | SEC07150=0
%Device_Description% = UART_Install, ACPI\QCOM1418

### Binder misses (selected lines): Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf | Class = SYSTEM | SEC07150=2
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM,   ACPI\QCOM141E
%AMSS.DeviceDesc%    = SUBSYS_Device_AMSS_MSM_MQBI, ACPI\QCOM141E
HKR, Desktop\0, "_HID",             %REG_SZ%,    "QCOM142B"
HKR, Mobile\0, "_HID",             %REG_SZ%,    "QCOM142B"

## 6. Patch verdict

**Patch verdict: NEGATIVE — no `patches/wlanwin-subsys-fix.patch`
created, no stack slot #7.** Proof chain: (a) BTH0 is the only
SUBSYS-only family and both its INFs already carry
`&SUBSYS_SEC07150` (SEC=1/1); (b) WLAN child carries SEC×2 plus a
plain line; (c) UAR4/AMSS bind plain with SEC present-or-unneeded.
The four needed lines are exactly the 1471/142B lines of the
pre-existing `patches/moorea-a71-subsys.patch`, already live in
the vendor copy (harness counts patch-added == vendor-present ==
2+2). A new patch would add duplicate Models lines. Current
staging stack ends at #6 mcfg (`patches/mcfg-subsys-fix.patch`,
applied by `stage-drivers-mcfgstack.patch` step 6); no #7 slot is
warranted. Conditional-file rule therefore omits the patch.

## 7. Harness

`scripts/test-wlanwin.py` (stdlib only): merged8 parse (UAR4/BTH0/
AMSS HID+`_SUB`, QWLN no-HID, BTNS ACPI0011, BLTH/ATH/QCA63(9)
negatives, no `_HID QCOM142B`, PSUB `SEC07150`, QWLN MSA range);
INVENTORY WiFi/BT rows; vendor live grep (110-INF census, exact
4-INF path-token set, SEC counts bt 1 / bt-ext 1 / wlan 2 /
addvsc 0 / uart 0 / qcsubsys 2, BT no-plain assertion, WLAN plain
+ SEC×2, UAR4/AMSS plain, child-creation registry, AddVSC HWIDs,
service lines); MSA evidence tokens (memmap-msa patch, R08TRACE,
qcpilEXT WCNSS `0x180000`, WLANMDSP paths); patch verdict tokens
(moorea patch adds 1471×2 + 142B×2, NEGATIVE token + inference
marker in this audit, no wlanwin patch file); seed flips
`1471→9999` in a tmp copy of `qcbtfmuart7150.inf` under
`tmp/phase-wlanwin/test-wlanwin-seed/` → SEC bound check must FAIL
(`--seed-only` exits 1, `SEED-ONLY RESULT: FAIL (expected…)`);
scratch removed on exit either way. Logs:
`logs/phase-wlanwin-harness.log` (PASS rc0),
`logs/phase-wlanwin-seed.log` (seed FAIL rc1, expected),
`logs/phase-wlanwin-census.log`,
`logs/phase-wlanwin-harness-postcleanup.log`,
`logs/phase-wlanwin-seed-postcleanup.log`,
`logs/phase-wlanwin-final-check.log`.

## Cleanup

Scratch only `tmp/phase-wlanwin/`; deleted before finish, verified
absent, harness re-run PASS post-cleanup. No other paths written
besides this audit, `scripts/test-wlanwin.py`, and
`logs/phase-wlanwin-*.log`.
