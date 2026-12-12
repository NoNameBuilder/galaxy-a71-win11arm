# WIFI15INFPATH1 audit — qcsubsys7150.inf path values (phase-wifi15infpath1)

Lane WIFI15INFPATH1. Python stdlib read/grep only, `nice -n 10`, ≤30s/run.
No builds, no device, no network, no QEMU. INF read-only (sha spot-checked
live + harness, identical). Scratch only `tmp/phase-wifi15infpath1/`
(seed copy, removed, verified absent). Evidence read first:
`WIFI14WLANPD1-AUDIT.md` (sys-side fragments exact: `msm/modem/wlan_pd`
@0x36d58 ×1, `WlanPathMapping` U @0x36cd0, `Remote` @0x36cf0,
`C:\Windows\System32\qcdsp2.MBN` @0x36c10, DriverData rfs ramdumps paths
@0x36e50/@0x36f28; full path not constructible from sys alone; its §3
quotes INF :466 Remote line), `WIFI13SUBSYS1-AUDIT.md` (§3 INF path/sha,
own service `:447 ServiceBinary = %13%\qcsubsys7150.sys`, `:466 Remote`
line), `WIFI6INF1-AUDIT.md` (§2/§4 qcsubsys section map: `Drivers_Dir`
only, `wlanmdsp.mbn` ×1 only at :466, `WLAN_Hashmapping` AddReg
:134/:142/:150).
Harness: `scripts/test-wifi15infpath1.py`. Logs: `logs/phase-wifi15infpath1-*.log`.

Counting basis (all §2/§3 counts): case-insensitive substring over
decoded UTF-16LE lines (`str.lower()` contains/count). `lines` = lines
with ≥1 hit; `occ` = total substring occurrences. Whole file = 509 lines.

## Verdict (answer first)

**WIFI15INFPATH-VALUES-NAMED** — INF live sha **MATCH** (§1).
`:466` block section is `[WLAN_Hashmapping]` (:465): the Remote image
path value lives there (§1/§2). PD name path `msm/modem/wlan_pd` is a
[Strings] value (:507) used by [AMSS_PDInfo] `PDName` (:190) (§2/§3).
Gaps: `DriverData` ×0 lines / ×0 occ and `ramdumps` ×0/×0 in this INF
(sys-only fragments, §2); no `Local` WlanPathMapping value in this INF
(only `Remote` :466; `Local` hits are the words in comments
`non localizable` :475 / `localizable` :485), and no section named
`*RFS*`/`*DriverData*` (§3 section list).

## 1. INF verify + lines 440-490 (live, exact, no adjustment)

Staged path: `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`

| INF (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` |

MATCH (41340 B / `e1f7c403…c26ab`, identical to WIFI13 §3 / WIFI6 §1).
UTF-16LE BOM `fffe`, 509 lines. Range quoted below is exactly
440-490 as requested (no adjustment); line-number prefix is audit
formatting only, rest verbatim (blank lines shown as empty after prefix):

```
440: ServiceBinary = %13%\qcsubsysti7150.sys
441: AddReg        = SUBSYSINST
442: [SUBSYS_Service_Inst]
443: DisplayName   = %SUBSYS.SVCDESC%
444: ServiceType   = 1               ; SERVICE_KERNEL_DRIVER
445: StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)
446: ErrorControl  = 1               ; SERVICE_ERROR_NORMAL
447: ServiceBinary = %13%\qcsubsys7150.sys
448: AddReg        = SUBSYSINST
449:
450: [SUBSYSINST]
451: HKR, Parameters\DIAG, "FreeReservedMemory",    %REG_DWORD%, 1
452: HKR, Parameters,      "DogBiteRegDump",        %REG_DWORD%, 1
453: HKR, Parameters,      "DebugSmp2pTimeout",     %REG_DWORD%, 1
454: HKR, Parameters,      "ADSPRestartEnabled",    %REG_DWORD%, 0
455: HKR, Parameters,      "AMSSRestartEnabled",    %REG_DWORD%, 1
456: HKR, Parameters,      "CdspRestartEnabled",    %REG_DWORD%, 0
457: HKR, Parameters,      "SpssRestartEnabled",    %REG_DWORD%, 0
458: HKR, Parameters,      "AMSSIgnoreWdogEnabled", %REG_DWORD%, 1
459:
460: [SUBSYS_Device.NT.Wdf]
461: KmdfService = qcsubsys, SUBSYS_wdfsect
462: [SUBSYS_wdfsect]
463: KmdfLibraryVersion = 1.25
464:
465: [WLAN_Hashmapping]
466: HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn
467:
468: ;***************************************************************************************************************************
469: ;    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME
470: ;***************************************************************************************************************************
471:
472:
473:
474: [Strings]
475: ; non localizable
476: REG_SZ                 = 0x00000000
477: REG_DWORD              = 0x00010001
478: REG_BINARY             = 0x00000001
479: REG_MULTI_SZ           = 0x00010000
480: SPSVCINST_ASSOCSERVICE = 0x00000002
481: REG_QWORD              = 0x000B0001
482: FASTRPC                = 1
483: TFTP                   = 2
484:
485: ; localizable
486: QUALCOMM                  = "Qualcomm Technologies, Incorporated"
487: DiskId1                   = "Qualcomm Combined Subsystem Driver Installation Disk"
488: ADSP.DeviceDesc           = "Qualcomm(R) Aqstic(TM)"
489: AMSS.DeviceDesc           = "Snapdragon (TM) X15 LTE Modem"
490: AMSS_NM.DeviceDesc        = "Qualcomm(R) System Manager Device"
```

Reading: own (non-TI) service block `[SUBSYS_Service_Inst]` :442-448
owns `:447 ServiceBinary = %13%\qcsubsys7150.sys` (WIFI13 §3); TI
tail `:440 ServiceBinary = %13%\qcsubsysti7150.sys` belongs to the
preceding `[SUBSYS_TI_Service_Inst]` (:435, outside range). The only
path-mapping line in 440-490 is sole-entry section
`[WLAN_Hashmapping]` :465-466 Remote value below.

## 2. Path token grep — whole INF (live counts, hit lines ≤15/token)

| Token (CI) | Lines | Occ | Hit line numbers |
|---|---:|---:|---|
| `wlan_pd` | 9 | 10 | 190, 191, 203, 231, 260, 280, 301, 506, 507 |
| `msm/modem` | 1 | 1 | 507 |
| `rfs` | 1 | 1 | 466 |
| `DriverData` | 0 | 0 | — ABSENT |
| `WlanPathMapping` | 1 | 1 | 466 |
| `ramdumps` | 0 | 0 | — ABSENT |
| `wlanmdsp` (extra, context) | 1 | 1 | 466 |
| `WLAN_Hashmapping` (extra, context) | 4 | 4 | 134, 142, 150, 465 |

`wlan_pd` occ 10 > lines 9 because :507 carries two hits
(`WLAN_PD_NAME` key + `msm/modem/wlan_pd` value, case-sensitive lower
`wlan_pd` occurs only there). All 9 `wlan_pd` hit lines verbatim:

```
190: HKR, PDInfo\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%
191: HKR, PDInfo\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%
203: HKR, Desktop\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%
231: HKR, Mobile\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%
260: HKR, Desktop\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%
280: HKR, Mobile\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%
301: HKR, Desktop\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%
506: GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"
507: WLAN_PD_NAME  = "msm/modem/wlan_pd"
```

Single-hit path lines verbatim (§1 repeats :466):

```
466: HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn
507: WLAN_PD_NAME  = "msm/modem/wlan_pd"
```

So INF supplies both halves WIFI14WLANPD1 found fragmentary/sys-side:
PD-name path value `msm/modem/wlan_pd` (:507, consumed at :190 as
`%WLAN_PD_NAME%`) and full Remote image path
`\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` (:466). It does
not supply the sys-side DriverData ramdumps paths (×0).

## 3. Registry/path sections elsewhere (AddReg/HKR)

`DriverData`: **ABSENT** token (×0 lines, ×0 occ, whole INF) — no
AddReg/HKR line references it; likewise `ramdumps` ABSENT (×0/×0).
Sections present (56, live order):
`[Version] [DestinationDirs] [SourceDisksNames] [SourceDisksFiles] [ControlFlags] [Manufacturer] [WDTFSOCDeviceCategory] [Standard.NTARM64.10.0...16299] [Standard.NTARM64.10.0...18912] [SUBSYS_TI_Device.NT] [SUBSYS_TI_Device.NT.HW] [SUBSYS_Device.NT] [SUBSYS_Device.NT.HW] [SUBSYS_TI_Device_ADSP.NT] [SUBSYS_TI_Device_ADSP.NT.HW] [SUBSYS_Device_ADSP.NT] [SUBSYS_Device_ADSP.NT.HW] [SUBSYS_TI_Device.NT.Services] [SUBSYS_Device.NT.Services] [SUBSYS_TI_Device_ADSP.NT.Services] [SUBSYS_Device_ADSP.NT.Services] [SUBSYS_Device_AMSS_MSM.NT] [SUBSYS_Device_AMSS_MSM.NT.HW] [SUBSYS_Device_AMSS_MSM_MQBI.NT] [SUBSYS_Device_AMSS_MSM_MQBI.NT.HW] [SUBSYS_Device_AMSS_APQ_A.NT] [SUBSYS_Device_AMSS_APQ_A.NT.HW] [SUBSYS_TI_Device_AMSS_MPTM.NT] [SUBSYS_TI_Device_AMSS_MPTM.NT.HW] [SUBSYS_Device_AMSS_MPTM.NT] [SUBSYS_Device_AMSS_MPTM.NT.HW] [SUBSYS_Device_AMSS_MSM.NT.Services] [SUBSYS_Device_AMSS_MSM_MQBI.NT.Services] [SUBSYS_Device_AMSS_APQ_A.NT.Services] [SUBSYS_TI_Device_AMSS_MPTM.NT.Services] [SUBSYS_Device_AMSS_MPTM.NT.Services] [SUBSYSACL] [Drivers_Dir] [AMSS_PDInfo] [AMSS_Children_MSM] [AMSS_Children_MSM_MQBI] [AMSS_Children_APQ_A] [ADSP_PDInfo] [ADSP_Children] [SUBSYSReg] [SUBSYSReg_AMSS_COMMON] [SUBSYSReg_AMSS_MSM] [SUBSYSReg_AMSS_APQ_A] [SUBSYSReg_AMSS_MPTM] [SUBSYS_TI_Service_Inst] [SUBSYS_Service_Inst] [SUBSYSINST] [SUBSYS_Device.NT.Wdf] [SUBSYS_wdfsect] [WLAN_Hashmapping] [Strings]`.

PD-path AddReg/HKR lines elsewhere (12 lines quoted, ≤15):

```
134: AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo
142: AddReg = SUBSYSACL, AMSS_Children_MSM_MQBI, WLAN_Hashmapping, AMSS_PDInfo
150: AddReg = SUBSYSACL, AMSS_Children_APQ_A, WLAN_Hashmapping, AMSS_PDInfo
188: [AMSS_PDInfo]
189: HKR, PDInfo,   "NumPDs", %REG_DWORD%, 0x00000001
190: HKR, PDInfo\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%
191: HKR, PDInfo\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%
304: [ADSP_PDInfo]
305: HKR, PDInfo,   "NumPDs", %REG_DWORD%, 0x00000001
306: HKR, PDInfo\0, "PDName", %REG_SZ%,    %AUDIO_PD_NAME%
307: HKR, PDInfo\0, "GUID",   %REG_SZ%,    %GUID_AUDIO_PD%
507: WLAN_PD_NAME  = "msm/modem/wlan_pd"
```

Reading: three AMSS `.HW` sections pull in `WLAN_Hashmapping`
(→ sole :466 Remote image path) plus `AMSS_PDInfo` (→ :190 PDName =
`%WLAN_PD_NAME%` = :507 `msm/modem/wlan_pd`). ADSP pair :304-307 is the
parallel audio PD (`%AUDIO_PD_NAME%`), quoted as contrast only. No
other AddReg/HKR line in the INF names a DriverData/PD filesystem path.

## 4. Harness

`scripts/test-wifi15infpath1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live INF size/sha/BOM/509-line pin (MATCH, 41340 B /
`e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab`);
lines 440-490 exact 51-line equality + `:465/:466` block + `:447`
own ServiceBinary; §2 token lines/occ exact (`wlan_pd` 9/10,
`msm/modem` 1/1, `rfs` 1/1, `DriverData` 0/0, `WlanPathMapping` 1/1,
`ramdumps` 0/0, `wlanmdsp` 1/1, `WLAN_Hashmapping` 4/4); §3 extra
lines :134/:142/:150/:190/:191/:506/:507 exact, sections ×56,
DriverData/ramdumps ABSENT asserts; this audit's tokens (verdict
**WIFI15INFPATH-VALUES-NAMED**, sha, :466 Remote line, :507 line).
`--seed` copies this audit into `tmp/phase-wifi15infpath1/`, flips
`msm/modem/wlan_pd` → `msm/modem/wlan_zz` in the copy → token check
must FAIL rc1 (expected). Scratch removed on exit in all modes;
normal mode asserts scratch absent. Logs:
`logs/phase-wifi15infpath1-census.log` (pre-parse sha + tokens,
read-only), `logs/phase-wifi15infpath1-harness.log` (PASS rc0),
`logs/phase-wifi15infpath1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi15infpath1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
