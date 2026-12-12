# WIFILANE2 audit — PIL loader chain + missing-firmware archive hunt (phase-wifilane2)

Lane WIFILANE2. Read-only, Python stdlib only, `nice -n 10`, ≤60s.
No builds, no device, no network, no QEMU, no disassemblers. Staged
trees/binaries read-only (sha spot-checked live, MATCH cited audits).
Scratch only `tmp/phase-wifilane2/` (census scanner, removed, verified
absent). Harness: `scripts/test-wifilane2.py`.
Logs: `logs/phase-wifilane2-*.log`.

Prior evidence read first: `WIFILANE1-AUDIT.md` (16-row demand table,
DIRID13 rows, 4 hardcoded `\SystemRoot` paths @0x1f7870–0x1f7908,
worst gap = those 4 names MISSING with no INF/disk supply);
`WIFI16HASHMAP1-AUDIT.md` / `WIFI17HASHBLOCK1-AUDIT.md`
(`[WLAN_Hashmapping]` :465, sole `Remote` :466, `Local` key ×0 in
qcsubsys INF); `WIFI7PIL1-AUDIT.md` (qcpil/qcsubsys service lines,
PIL binaries `wlanmdsp`/`.mbn` ×0, image name only as `%s`/`0x%llx`
format params); `WIFI8TZ1-AUDIT.md` / `WIFI9SHM1-AUDIT.md`
(`TZ_PIL_INIT_ID(0x%llx)`, `for proc 0x%llx`, SHMBridge sequence,
no literal proc name); `BDWLANARCH1-AUDIT.md` + `APFWTAR1-AUDIT.md`
(archive scopes/caps, zip=6/tar=3 listed, lz4 class unsearched,
AP tar 12 members `FIRMWARE_HITS=0`).

Counting basis: INF = UTF-16 decode (BOM `FF FE`), 1-based lines,
section header = stripped line starting `[`. Driver windows (§2) =
ASCII runs `[\x20-\x7e]{4,}` with start offset in
`[center−160, center+160]`, center = run-start of each hardcoded
path; UTF-16LE runs in the same ranges = ×0 (checked). Archive
match (§3) = member basename (after last `/` or `\`), CI exact for
the 12 names, CI substring for stems `wlfw`/`otp_`.

## Verdict (answer first)

**WIFILANE2-CHAIN-EVIDENCED-REMOTE-INF-ONLY** — loader-chain service
binds are fully line-evidenced in all 3 INFs (§1: qcsubsys ×9
`AddService`, qcpil `qcPILC`, qcwlan ×2, all `StartType = 3`, all
`ServiceBinary = %13%\…sys`). The 4 driver hardcoded paths are
complete literals with **no format verb in the path run itself**
(§2: `%ls` ×0 in every window; `%s` appears only in neighbouring
log runs). Archive hunt: **all 12 missing names + both stems ZERO**
across the 9 listable archives in BDWLANARCH1 scopes (§3; zip=192 +
tar=22738 entries, lz4=25 loose files CONTENTS-UNSEARCHED).
Remote path `\rfs\msm\mpss\…` is supplied **only** by the single
INF line qcsubsys :466 — every segment has zero evidence in the
quoted driver windows (§4, gap list there). No source for the 12
missing firmware files was found in any listable archive.

## 1. Loader-chain INF audit (UTF-16LE, verbatim)

| INF (staged path) | Size B | sha256 (live) | Lines |
|---|---|---|---:|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` | 509 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | 12706 | `e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc` | 148 |
| `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | 28484 | `2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe` | 344 |

All MATCH prior pins (WIFILANE1/WIFI16/WIFI7). No `Dependencies =`
line in any of the 3 INFs (WIFI7 §1, re-confirmed by line scan here
for the service rows below).

### 1a. qcsubsys7150.inf — every section header (56, live order)

```
13:[Version] 22:[DestinationDirs] 25:[SourceDisksNames] 28:[SourceDisksFiles] 32:[ControlFlags] 39:[Manufacturer] 42:[WDTFSOCDeviceCategory] 45:[Standard.NTARM64.10.0...16299] 64:[Standard.NTARM64.10.0...18912] 83:[SUBSYS_TI_Device.NT] 88:[SUBSYS_TI_Device.NT.HW] 91:[SUBSYS_Device.NT] 96:[SUBSYS_Device.NT.HW] 99:[SUBSYS_TI_Device_ADSP.NT] 104:[SUBSYS_TI_Device_ADSP.NT.HW] 107:[SUBSYS_Device_ADSP.NT] 112:[SUBSYS_Device_ADSP.NT.HW] 116:[SUBSYS_TI_Device.NT.Services] 119:[SUBSYS_Device.NT.Services] 122:[SUBSYS_TI_Device_ADSP.NT.Services] 125:[SUBSYS_Device_ADSP.NT.Services] 128:[SUBSYS_Device_AMSS_MSM.NT] 133:[SUBSYS_Device_AMSS_MSM.NT.HW] 136:[SUBSYS_Device_AMSS_MSM_MQBI.NT] 141:[SUBSYS_Device_AMSS_MSM_MQBI.NT.HW] 144:[SUBSYS_Device_AMSS_APQ_A.NT] 149:[SUBSYS_Device_AMSS_APQ_A.NT.HW] 152:[SUBSYS_TI_Device_AMSS_MPTM.NT] 155:[SUBSYS_TI_Device_AMSS_MPTM.NT.HW] 158:[SUBSYS_Device_AMSS_MPTM.NT] 161:[SUBSYS_Device_AMSS_MPTM.NT.HW] 165:[SUBSYS_Device_AMSS_MSM.NT.Services] 168:[SUBSYS_Device_AMSS_MSM_MQBI.NT.Services] 171:[SUBSYS_Device_AMSS_APQ_A.NT.Services] 174:[SUBSYS_TI_Device_AMSS_MPTM.NT.Services] 177:[SUBSYS_Device_AMSS_MPTM.NT.Services] 180:[SUBSYSACL] 183:[Drivers_Dir] 188:[AMSS_PDInfo] 193:[AMSS_Children_MSM] 250:[AMSS_Children_MSM_MQBI] 291:[AMSS_Children_APQ_A] 304:[ADSP_PDInfo] 309:[ADSP_Children] 368:[SUBSYSReg] 402:[SUBSYSReg_AMSS_COMMON] 417:[SUBSYSReg_AMSS_MSM] 420:[SUBSYSReg_AMSS_APQ_A] 424:[SUBSYSReg_AMSS_MPTM] 435:[SUBSYS_TI_Service_Inst] 442:[SUBSYS_Service_Inst] 450:[SUBSYSINST] 460:[SUBSYS_Device.NT.Wdf] 462:[SUBSYS_wdfsect] 465:[WLAN_Hashmapping] 474:[Strings]
```

AddService / ServiceBinary / StartType rows (complete set, live):

| Line | Verbatim |
|---|---|
| :117 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst` |
| :120 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst` |
| :123 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst` |
| :126 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst` |
| :166 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst` |
| :169 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst` |
| :172 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst` |
| :175 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst` |
| :178 | `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst` |
| :438 | `StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)` ([SUBSYS_TI_Service_Inst] @435) |
| :440 | `ServiceBinary = %13%\qcsubsysti7150.sys` |
| :445 | `StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)` ([SUBSYS_Service_Inst] @442) |
| :447 | `ServiceBinary = %13%\qcsubsys7150.sys` |

Counts: `AddService = qcsubsys` ×9 (TI ×4, plain ×5); `ServiceBinary`
×2; `StartType` ×2 (both `3`). Kmdf bind :461
`KmdfService = qcsubsys, SUBSYS_wdfsect`. Install dest :23
`Drivers_Dir = 13` (sole DIRID row, [DestinationDirs] @22).

WlanPathMapping / Remote rows — full table (complete set: ×1 row):

| Line | Verbatim | Split (comma, stripped) |
|---|---|---|
| :465 | `[WLAN_Hashmapping]` | section header |
| :466 | `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` | `HKR` / `WlanPathMapping` / `Remote` / `%REG_SZ%` / `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` |

Referrers pulling the section in (no other `Remote`/`WlanPathMapping`
line exists in this INF): :134
`AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo`,
:142 (`…_MSM_MQBI,…` variant), :150 (`…_APQ_A,…` variant). `Local`
value-name key ×0 in this INF (WIFI17: CI `local` hits are only the
comments `non localizable` :475 / `localizable` :485). Span :465-473
after :466 is blank/comments only (WIFI17 §1).

PIL / image-load key rows in this INF (complete PIL_TZ set; this INF
has **no** PIL service entry — `qcPILC`/`PIL_Service_Inst` ×0 here):

| Line | Section | Verbatim |
|---|---|---|
| :374 | SUBSYSReg | `HKR, 0\ADSP, "Interfaces", %REG_MULTI_SZ%, %GUID_DEVINTERFACE_PIL_TZ%,               %GUID_DEVINTERFACE_FASTRPC%, %GUID_DEVINTERFACE_GLINK%` |
| :377 | SUBSYSReg | `HKR, 0\CDSP, "Interfaces", %REG_MULTI_SZ%, %GUID_DEVINTERFACE_PIL_TZ%,               %GUID_DEVINTERFACE_FASTRPC%, %GUID_DEVINTERFACE_GLINK%` |
| :380 | SUBSYSReg | `HKR, 0\SPSS, "Interfaces", %REG_MULTI_SZ%, %GUID_DEVINTERFACE_PIL_TZ%` |
| :403 | SUBSYSReg_AMSS_COMMON | `;Interfaces needed for AMSS Image` (comment) |
| :404 | SUBSYSReg_AMSS_COMMON | `HKR, 0\AMSS, "Interfaces", %REG_MULTI_SZ%, %GUID_TFTP_INTERFACE%, %GUID_DEVINTERFACE_PIL_TZ%, %GUID_DEVINTERFACE_GLINK%` |
| :499 | Strings | `;The GUIDs are as defined in QCDK header files- pilapi.h, tftp_api.h, and fastrpc_api.h in order listed` (comment) |
| :500 | Strings | `GUID_DEVINTERFACE_PIL_TZ  = "{E2EB84C1-4068-4994-A48F-F3AC0D38DC29}"` |

No `0\WCNSS`/WLAN PIL interface row in this INF (WLAN rows here are
PDInfo/hashmapping only, WIFI16 §2); no `SubsystemLoad` key; no
firmware/image filename other than :466.

### 1b. qcpil7150.inf — every section header (19, live order)

```
13:[Version] 22:[DestinationDirs] 26:[SourceDisksNames] 29:[SourceDisksFiles] 33:[ControlFlags] 40:[Manufacturer] 43:[QC.NTARM64.10.0...16299] 46:[PIL_Device.NT] 50:[PIL_Device.NT.HW] 53:[PILACL] 56:[Drivers_Dir] 61:[WDTFSOCDeviceCategory] 66:[SubsysReg_common] 98:[SubsysReg_7150] 118:[PIL_Device.NT.Services] 122:[PIL_Service_Inst] 132:[PIL_Device.NT.Wdf] 134:[PIL_wdfsect] 137:[Strings]
```

AddService / ServiceBinary / StartType rows (complete set, live):

| Line | Verbatim |
|---|---|
| :119 | `AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst` ([PIL_Device.NT.Services] @118) |
| :125 | `StartType      = 3               ; SERVICE_DEMAND_START(3)` ([PIL_Service_Inst] @122) |
| :129 | `ServiceBinary  = %13%\qcpil7150.sys` |

Full [PIL_Service_Inst] block :122-129 also carries :124
`ServiceType    = 1               ; SERVICE_KERNEL_DRIVER`, :126
`ErrorControl   = 1               ; SERVICE_ERROR_NORMAL`, :127
`LoadOrderGroup = Base            ; First of all driver groups to load`,
:128 `Tag            = 1               ; First to load within the "Base" driver group`.
Kmdf bind :133 `KmdfService = qcPILC, PIL_wdfsect`. Install dests:
:23 `DefaultDestDir = 13`; [Drivers_Dir] :57 `qcpil7150.sys`, :58
`QcSkExt7150.exe`. `WlanPathMapping`/`Remote` rows ×0 in this INF.

PIL / image-load key rows (key rows verbatim; the ×16 WMI
Autologger PIL logging rows :80-95 are summarised as one range row):

| Line | Verbatim |
|---|---|
| :9 | `;    Installs the Peripheral Image Loader (PIL) driver.` (comment) |
| :44 | `%PIL.DeviceDesc% = PIL_Device, ACPI\QCOM14DF` |
| :51 | `Addreg = PILACL, SubsysReg_common, SubsysReg_7150` ([PIL_Device.NT.HW] @50) |
| :64 | `;Below registry keys controls Subsystem image Memory Alignement, Memory Reservation & Memory Address.` (comment, sic) |
| :67 | `HKLM, SYSTEM\ControlSet001\Control\Session Manager,                                                   PlatformExecute, 0x00010000,  "async secure %13%\QcSkExt7150.exe"` |
| :79 | `;PIL and ELf Parser WPP logging` (comment, sic) |
| :80-95 | WMI Autologger rows under `…\WMI\Autologger\PIL` (×2 GUID subkeys `{4b2ae6cb-…50e/f}`, `{C1FE9AE2-…}`; BufferSize/Guid/Start/Enabled/EnableFlags/EnableLevel/MatchAnyKeyword) — logging only, no image filename |
| :100 | `HKR, PilConfig, CryptoClockAddress,    %REG_DWORD%, 0` ([SubsysReg_7150] @98) |
| :101 | `HKR, PilConfig, CryptoClockEnableMask, %REG_DWORD%, 0` |
| :102 | `HKR, PilConfig, DisableMasterMPU,      %REG_DWORD%, 0` |
| :103 | `HKR, PilConfig, HypProtectionEnabled,  %REG_DWORD%, 1` |
| :107-112 | PGCM/IMEM rows: `HKR, PGCM, BaseAddress, %REG_DWORD%, 0x8D000000` (:107) … `HKR, IMEM, Offset,      %REG_DWORD%, 0x94C` (:112) — subsystem-image memory carveout per :64 comment |
| :140-142 | `DiskId1        = "Qualcomm Peripheral Image Loader (PIL) Driver Installation Disk #1"` / `PIL.DeviceDesc = "Qualcomm(R) Peripheral Image Loader Device"` / `PIL.SVCDESC    = "Qualcomm(R) Peripheral Image Loader Device"` ([Strings]) |

No firmware filename, no `SubsystemLoad`, no `WCNSS`/`mpss` token in
this INF (re-scan: `wcnss`/`subsystemload`/`mpss` ×0; `image` hits
are only :9/:64/:140-142 above). The image name the PIL driver loads
is never named here — consistent with WIFI7 (`for image %s` format
params in `qcpil7150.sys`).

### 1c. qcwlan7150.inf — service section (compact case)

Pins in §1 table (344 lines). AddService rows :57 and :78, both
`AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog`
([QcWlan.ndi.NTARM64.Services] @54, [QcWlan.NMODEM.ndi.NTARM64.Services]
@75). Service section verbatim:

```
160: [QcWlan.Service]
161: DisplayName    = %QcWlan.Service.DispName%
162: ServiceType    = 1 ;%SERVICE_KERNEL_DRIVER%
163: StartType      = 3 ;%SERVICE_DEMAND_START%
164: ErrorControl   = 1 ;%SERVICE_ERROR_NORMAL%
165: ServiceBinary  = %13%\qcwlan7150.sys
166: LoadOrderGroup = NDIS
```

Counts here: `AddService` ×2, `ServiceBinary` ×1 (:165), `StartType`
×1 (:163, =3). `WlanPathMapping`/`Remote` ×0 in this INF; the Local
counterpart row is :97 `HKR,, Local,, %13%\WLANMDSP.MBN`
([QcWlan.addPath.AddReg] @96) — used in §4.

Chain summary (lines only): qcsubsys `AddService ×9 → StartType 3 →
%13%\qcsubsys7150.sys` (:447, TI :440); qcpil `AddService qcPILC ×1 →
StartType 3, LoadOrderGroup Base, Tag 1 → %13%\qcpil7150.sys` (:129);
qcwlan `AddService ×2 → StartType 3, LoadOrderGroup NDIS →
%13%\qcwlan7150.sys` (:165). `%13%` = DIRID 13 dest (each INF's
[DestinationDirs] above); no INF names another INF's service binary
as a dependency.

## 2. Driver loader windows — `qcwlan7150.sys` around the 4 hardcoded paths

`vendor/drivers/Drivers/WLAN/qcwlan7150.sys` 2604808 B, sha256
`d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`
MATCH. Centers = the 4 path run-starts (WIFILANE1 §1):
`0x1f7870` qca61x4, `0x1f78a0` fakeBoardData_AR6320, `0x1f78d8`
qwlan30, `0x1f7908` bdwlan30. Per-window runs (start in
`[center−160, center+160]`, ASCII ≥4): **7 runs in every window**
(7/7/7/7); the windows overlap one contiguous block, so the quoted
union is **10 distinct runs** (≤20 cap) — quoted verbatim once:

```
0x1f77d8 A '%s: Cached board data file found! Buffer = %p, Len = %d'
0x1f7818 A '%s: no Board data file defined'
0x1f7838 A 'BoarddataFileName registry exist failed,  get from DPP'
0x1f7870 A '\SystemRoot\System32\drivers\qca61x4.bin'
0x1f78a0 A '\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin'
0x1f78d8 A '\SystemRoot\System32\DRIVERS\qwlan30.bin'
0x1f7908 A '\SystemRoot\System32\DRIVERS\bdwlan30.bin'
0x1f7938 A '%s: Eeprom memory allocation failed'
0x1f7960 A '%s: BMI operation failed: %d'
0x1f7980 A 'Board extended Data download address: 0x%x'
```

UTF-16LE runs in any of the 4 ranges: ×0. Per-window format-verb
parse (`%s`/`%ls` asked; all verbs shown) and membership:

| Window (center, range) | Runs (offsets) | Verbs in window | `%ls` |
|---|---|---|---:|
| @0x1f7870 `[0x1f77d0,0x1f7910]` | 1f77d8, 1f7818, 1f7838, 1f7870, 1f78a0, 1f78d8, 1f7908 | `%s`×2, `%p`×1, `%d`×1 (all in the 2 log runs; path runs ×0 verbs) | ×0 |
| @0x1f78a0 `[0x1f7800,0x1f7940]` | 1f7818, 1f7838, 1f7870, 1f78a0, 1f78d8, 1f7908, 1f7938 | `%s`×2 (log runs only) | ×0 |
| @0x1f78d8 `[0x1f7838,0x1f7978]` | 1f7838, 1f7870, 1f78a0, 1f78d8, 1f7908, 1f7938, 1f7960 | `%s`×2, `%d`×1 (log runs only) | ×0 |
| @0x1f7908 `[0x1f7868,0x1f79a8]` | 1f7870, 1f78a0, 1f78d8, 1f7908, 1f7938, 1f7960, 1f7980 | `%s`×2, `%d`×1, `%x`×1 (log runs only) | ×0 |

Path-construction table (one row per demanded file):

| File | Prefix template (entire run) | Name source evidenced in window |
|---|---|---|
| `qca61x4.bin` | literal `\SystemRoot\System32\drivers\` + `qca61x4.bin` — whole run @0x1f7870, verbs ×0 | literal suffix in same run; no `%s`/`%ls` argument, no registry-name verb in run |
| `fakeBoardData_AR6320.bin` | literal `\SystemRoot\System32\drivers\` + `fakeBoardData_AR6320.bin` @0x1f78a0, verbs ×0 | literal suffix in same run |
| `qwlan30.bin` | literal `\SystemRoot\System32\DRIVERS\` + `qwlan30.bin` @0x1f78d8 (upper-case `DRIVERS`), verbs ×0 | literal suffix in same run |
| `bdwlan30.bin` | literal `\SystemRoot\System32\DRIVERS\` + `bdwlan30.bin` @0x1f7908 (upper-case `DRIVERS`), verbs ×0 | literal suffix in same run |

Reading (quoted runs only): there is **no prefix+variable
composition** in these windows — unlike the bare prefix
`\SystemRoot\System32\drivers\` @0x1f6508 elsewhere in the binary
(WIFILANE1 §1, outside these ±160B ranges), each path here is
complete in its own run. Neighbouring context runs
`%s: no Board data file defined` @0x1f7818 and
`BoarddataFileName registry exist failed,  get from DPP` @0x1f7838
precede the block and `%s: Eeprom memory allocation failed`
@0x1f7938 follows it; file-order adjacency names a board-data
fallback neighbourhood but does **not** prove which run supplies
which filename at runtime (strings-only cap, as WIFILANE1 §7).

## 3. Archive hunt — 12 missing names + stems `wlfw`/`otp_`

Scopes = the 10 BDWLANARCH1 roots verbatim (same walk: `os.walk`,
no symlink follow; `a71/uefi` top-level `Build`/`.git` excluded).
Live census total at hunt time: 296125 files walked (BDWLANARCH1
saw 295177 post-churn; trees grew, archive census unchanged —
harness pins the archive census, not the file total, per
BDWLANARCH1 precedent).

Method: extension CI census (`.zip`/`.tar`/`.tar.gz`/`.tgz`/`.7z`/
`.lz4`); `zipfile` infolist / `tarfile` (`r:*`) member **names
only** — 0 B extracted from any member (≤1MB/member cap, nothing
approached); nested archives inside members not recursed; `.lz4`
files counted only, CONTENTS-UNSEARCHED (no lz4 lib in stdlib).

Per-scope census (live actuals; cols zip/tar/tar.gz/tgz/7z/lz4):

| Scope dir | zip | tar | tar.gz | tgz | 7z | lz4 |
|---|---:|---:|---:|---:|---:|---:|
| `/home/signalss/galaxy-a71-win11arm` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71-mainline` | 0 | 0 | 0 | 0 | 0 | 25 |
| `/home/signalss/a71/uefi` (excl. Build/.git) | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/hakios` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/hakios-devices` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/artifacts` | 0 | 1 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/UniXNU` | 6 | 2 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/UniXNU-sweet` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/xnu-12377-hakios` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/xnu-12377-hakios-deps` | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **6** | **3** | **0** | **0** | **0** | **25** |

Listed archives + member counts (actuals, 9 listable; paths
abbreviated `/home/signalss/a71/…`, full paths in census log):

| Class | Archive | Size B | Entries |
|---|---|---:|---:|
| zip | `UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/java/org/brotli/integration/fuzz_data.zip` | 23854 | 59 |
| zip | `UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/java/org/brotli/integration/test_corpus.zip` | 3587214 | 18 |
| zip | `UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli/java/org/brotli/integration/test_data.zip` | 2857520 | 19 |
| zip | `UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/java/org/brotli/integration/fuzz_data.zip` | 23854 | 59 |
| zip | same `…/BrotliCustomDecompressLib/…/test_corpus.zip` | 3587214 | 18 |
| zip | same `…/BrotliCustomDecompressLib/…/test_data.zip` | 2857520 | 19 |
| tar | `UniXNU/out/feeds/…/BaseTools/…/brotli/js/test_data.tar` | 2877440 | 19 |
| tar | `UniXNU/out/feeds/…/BrotliCustomDecompressLib/…/brotli/js/test_data.tar` | 2877440 | 19 |
| tar | `artifacts/android/dt.tar` | 22504960 | 22700 |

Totals: listed zip=6 tar=3; entries zip=192, tar=22738; skipped 0,
errors 0 (no archive >500MB in scope; 7z=0 files, so the
`NO-STD-LIST` class hides nothing — BDWLANARCH1 §4).

Per-name results (member basename, CI exact for the 12; CI
substring for stems):

| Name / stem | Result |
|---|---|
| `bdwlctl.bin`, `codeswap.bin`, `otp.bin`, `otp_AR9888v1.bin`, `otp_AR9888v2.bin`, `otp_AR6320.bin`, `utf_4100016c.bin`, `utf.bin`, `qca61x4.bin`, `fakeBoardData_AR6320.bin`, `qwlan30.bin`, `bdwlan30.bin` | **ZERO ×12** — no member in any of the 9 archives |
| stem `wlfw` | **ZERO** |
| stem `otp_` | **ZERO** (implies no `otp_AR*` member either) |

LZ4 class: loose `.lz4` files = **25** (all under
`/home/signalss/a71-mainline/tmp/stock_*_scratch/`, `boot.img.lz4`×1
+ `dtbo.img.lz4`×24) — counted only, **CONTENTS-UNSEARCHED**.
Prior APFWTAR1 (outside these scopes, not re-listed here): AP tar
12 member names (`boot.img.lz4` … `super.img.lz4`,
`meta-data/fota.zip`) with `FIRMWARE_HITS=0` and `LZ4_MEMBERS=10`
contents unsearched; none of those 12 member names matches any
name/stem above either, and `fota.zip` was not recursed there or
here.

## 4. MPSS remote-path chain — who supplies each segment?

Remote value (sole supplier): qcsubsys :466
`HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`
— one literal string, installed under the AMSS device keys via the
AddReg referrers :134/:142/:150 (§1a). Segment-by-segment supply
(`driver windows` = the 10 quoted runs in §2, the only driver
evidence tasked here):

| # | Segment | Supplied by INF :466? | In driver windows (§2 runs)? | Sys-wide check (`qcwlan7150.sys`, CI bytes) |
|---|---|---|---|---|
| 1 | `\rfs` | yes — literal head of :466 value | ×0 | `\rfs\` ×0 A/×0 U |
| 2 | `\msm` | yes — :466 | ×0 | `msm` ×0 A/×0 U |
| 3 | `\mpss` | yes — :466 | ×0 | `mpss` ×0 A/×0 U |
| 4 | `\readonly` | yes — :466 | ×0 | `readonly` ×0 A/×0 U |
| 5 | `\firmware` | yes — :466 | ×0 as path segment | `\firmware\` ×0 A/×0 U (word `firmware` exists elsewhere in sys, never as this segment) |
| 6 | `\image` | yes — :466 | ×0 as path segment | `\image\` ×0 A/×0 U |
| 7 | `\wlanmdsp.mbn` | yes — :466 tail | ×0 | `wlanmdsp` ×0 A/×0 U (WIFILANE1 §1) |
| — | whole joined path | yes — single :466 literal | ×0 — no run joins any prefix to `wlanmdsp.mbn` | `WlanPathMapping` ×0 A/×0 U |

Local counterpart (separate INF, separate tree): qcwlan :97
`HKR,, Local,, %13%\WLANMDSP.MBN` supplies DIRID-13 tree + filename
under a `Local` value name; qcsubsys INF has `Local` key ×0 (§1a).
The driver windows supply a **third**, unrelated tree
(`\SystemRoot\System32\DRIVERS\…`, §2) for four *other* filenames —
none is `wlanmdsp.mbn`.

Gap list (segments/joins with zero evidence outside INF :466):

1. Segments 1–6 (`\rfs\msm\mpss\readonly\firmware\image`): INF-only.
   Zero driver-window evidence; sys-wide `\rfs\`/`msm`/`mpss`/
   `readonly`/`\firmware\`/`\image\` ×0 in `qcwlan7150.sys`.
2. Join: no quoted run composes prefix+`wlanmdsp.mbn` for the
   Remote tree in any binary scoped here (qcwlan sys `wlanmdsp` ×0;
   PIL binaries `wlanmdsp`/`.mbn` ×0 per WIFI7 — proc/image only as
   `0x%llx`/`%s` format params per WIFI8/WIFI9).
3. Reader: no strings-only evidence that any driver reads the
   `WlanPathMapping/Remote` registry value (`WlanPathMapping` ×0 in
   qcwlan sys) or selects Local-vs-Remote at runtime.
4. Population: whether the `\rfs\msm\mpss\…` tree or the DIRID13
   `%13%\WLANMDSP.MBN` file is populated/loaded on device — zero
   evidence in this host-only lane (no device, no QEMU).

Net: the chain INF-install → registry-value is evidenced; every
segment beyond the INF literal, and the runtime reader, are gaps.

## 5. Gaps (consolidated)

- Strings/INF lines do not prove runtime execution, selection, or
  ordering (§1 chain, §2 adjacency, §4 reader) — no disassembly in
  scope, per caps.
- Format expansions remain unenumerable: PIL `for image %s` /
  `for proc 0x%llx` (WIFI7/8/9), qcwlan `%swlfw_cal_%02d.bin` and
  `%sbdwlan.b%s` patterns (WIFILANE1 §6) — none named in §2 windows
  (`%ls` ×0 there, paths are literals).
- Archive absence is name-listing scoped (§3): loose `.lz4`×25 and
  AP-tar `.lz4` members CONTENTS-UNSEARCHED; nested archives
  (`fota.zip`) not recursed; container contents under other
  suffixes (`.img` etc.) out of census, as BDWLANARCH1 §4.
- `%13%`/DIRID13 resolution and Remote-vs-Local runtime join are
  cited INF semantics (WIFILANE1 §7), not live-OS proven here.
- `qcpilEXT7150.inf` (extension INF, no service — WIFI7 §1) is
  outside the §1b pair and was not re-audited this round.

## 6. Harness

`scripts/test-wifilane2.py` (stdlib only, `nice -n 10`, ≤60s):
live INF size/sha/line pins ×3; exact section-header lists
(qcsubsys ×56, qcpil ×19, line+name); exact
AddService/ServiceBinary/StartType row sets ×3 INFs + qcwlan
[QcWlan.Service] :160-166 block; qcsubsys :466 Remote split +
referrers + `Local` key ×0 + PIL_TZ rows :374/:377/:380/:404/:500;
qcpil PIL rows (:44/:51/:64/:67/:100-103/:107-112 spot, :140-142)
+ `WlanPathMapping`/`Remote` ×0; sys sha pin; §2 windows
re-extracted (7 runs/window, union 10 exact, per-window verb
counts incl. `%ls` ×0, 4 literal paths ×1 at offsets); §4 segment
checks (`\rfs\`/`msm`/`mpss`/`readonly`/`\firmware\`/`\image\`/
`wlanmdsp` ×0 sys-wide A+U, none in windows, all present in :466);
§3 re-walk of the 10 scopes (per-scope census pins, 9-archive
entry counts, 12 names + `wlfw`/`otp_` ZERO, lz4=25 counted,
0 extraction); audit tokens (verdict, shas, :466 line, window
runs). `--seed` copies this audit into `tmp/phase-wifilane2/`,
flips `WIFILANE2-CHAIN-EVIDENCED-REMOTE-INF-ONLY` →
`WIFILANE2-ZZZZZZZ-CHAIN-EVIDENCED-REMOTE-INF-ONLY` in the copy →
token check must FAIL rc1 (expected). Scratch removed on exit in
all modes; normal mode asserts scratch absent.
Logs: `logs/phase-wifilane2-census.log` (pre-parse census,
read-only), `logs/phase-wifilane2-harness.log` (PASS rc0),
`logs/phase-wifilane2-seed.log` (FAIL rc1, expected),
`logs/phase-wifilane2-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
