# WIFI16HASHMAP1 audit — qcsubsys7150.inf wlan_pd / hashmapping lines (phase-wifi16hashmap1)

Lane WIFI16HASHMAP1. Python stdlib read/grep only, `nice -n 10`, ≤30s/run.
No builds, no device, no network, no QEMU. INF read-only (sha spot-checked
live + harness, identical). Scratch only `tmp/phase-wifi16hashmap1/`
(seed copy, removed, verified absent). Evidence read first:
`WIFI15INFPATH1-AUDIT.md` (INF path/sha, `[WLAN_Hashmapping]` :465 block
verbatim, `Remote` :466, token counts `wlan_pd` 9 lines/10 occ,
`msm/modem` ×1 :507, `WLAN_Hashmapping` ×4), `WIFI6INF1-AUDIT.md`
(§2/§4 qcsubsys sections: `[DestinationDirs]` `Drivers_Dir = 13` only,
`wlanmdsp.mbn` ×1 only at :466, AddReg `:134/:142/:150` pull
`WLAN_Hashmapping`), `WIFI14WLANPD1-AUDIT.md` (sys counterpart:
`msm/modem/wlan_pd` @0x36d58 ×1, `WlanPathMapping`/`Remote`/`Local`
UTF-16 names, full path only in INF :466).
Harness: `scripts/test-wifi16hashmap1.py`.
Logs: `logs/phase-wifi16hashmap1-*.log`.

Counting basis (§2/§3): case-insensitive substring over decoded UTF-16LE
lines (`str.lower()` contains/count). `lines` = lines with ≥1 hit;
`occ` = total substring occurrences. Whole file = 509 lines.

## Verdict (answer first)

**WIFI16HASHMAP-LINES-NAMED** — INF live sha **MATCH** (§1).
56 sections live (§1, hashmapping-adjacent flagged). Hashmapping-family
union (CI tokens `wlan_pd|modem|rfs|hashmapping`) = 22 lines; plus the
3 non-blank remainder lines of the `[WLAN_Hashmapping]` span
(:468-:470 comments) = **25 non-blank lines quoted verbatim** (§2).
Sole path-mapping assignment is :466 `Remote` →
`\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` (§3).
Gaps: no `Local` value name anywhere in this INF (only `Remote` :466;
CI `local` hits are the comment words `non localizable` :475 /
`localizable` :485, §3); no second hashmapping entry after :466 (span
:465-:473 is header + sole Remote line + comments/blanks, §2); most
`modem` hits are comments/descriptions, not paths (§2/§3).

## 1. INF verify + every section header (live, exact)

Staged path: `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`

| INF (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` |

MATCH (41340 B / `e1f7c403…c26ab`, identical to WIFI15 §1 / WIFI6 §1).
UTF-16LE BOM `fffe`, 509 lines, **56 section headers** (live order,
`line:[name]`):

```
13:[Version] 22:[DestinationDirs] 25:[SourceDisksNames] 28:[SourceDisksFiles] 32:[ControlFlags] 39:[Manufacturer] 42:[WDTFSOCDeviceCategory] 45:[Standard.NTARM64.10.0...16299] 64:[Standard.NTARM64.10.0...18912] 83:[SUBSYS_TI_Device.NT] 88:[SUBSYS_TI_Device.NT.HW] 91:[SUBSYS_Device.NT] 96:[SUBSYS_Device.NT.HW] 99:[SUBSYS_TI_Device_ADSP.NT] 104:[SUBSYS_TI_Device_ADSP.NT.HW] 107:[SUBSYS_Device_ADSP.NT] 112:[SUBSYS_Device_ADSP.NT.HW] 116:[SUBSYS_TI_Device.NT.Services] 119:[SUBSYS_Device.NT.Services] 122:[SUBSYS_TI_Device_ADSP.NT.Services] 125:[SUBSYS_Device_ADSP.NT.Services] 128:[SUBSYS_Device_AMSS_MSM.NT] 133:[SUBSYS_Device_AMSS_MSM.NT.HW] 136:[SUBSYS_Device_AMSS_MSM_MQBI.NT] 141:[SUBSYS_Device_AMSS_MSM_MQBI.NT.HW] 144:[SUBSYS_Device_AMSS_APQ_A.NT] 149:[SUBSYS_Device_AMSS_APQ_A.NT.HW] 152:[SUBSYS_TI_Device_AMSS_MPTM.NT] 155:[SUBSYS_TI_Device_AMSS_MPTM.NT.HW] 158:[SUBSYS_Device_AMSS_MPTM.NT] 161:[SUBSYS_Device_AMSS_MPTM.NT.HW] 165:[SUBSYS_Device_AMSS_MSM.NT.Services] 168:[SUBSYS_Device_AMSS_MSM_MQBI.NT.Services] 171:[SUBSYS_Device_AMSS_APQ_A.NT.Services] 174:[SUBSYS_TI_Device_AMSS_MPTM.NT.Services] 177:[SUBSYS_Device_AMSS_MPTM.NT.Services] 180:[SUBSYSACL] 183:[Drivers_Dir] 188:[AMSS_PDInfo] 193:[AMSS_Children_MSM] 250:[AMSS_Children_MSM_MQBI] 291:[AMSS_Children_APQ_A] 304:[ADSP_PDInfo] 309:[ADSP_Children] 368:[SUBSYSReg] 402:[SUBSYSReg_AMSS_COMMON] 417:[SUBSYSReg_AMSS_MSM] 420:[SUBSYSReg_AMSS_APQ_A] 424:[SUBSYSReg_AMSS_MPTM] 435:[SUBSYS_TI_Service_Inst] 442:[SUBSYS_Service_Inst] 450:[SUBSYSINST] 460:[SUBSYS_Device.NT.Wdf] 462:[SUBSYS_wdfsect] 465:[WLAN_Hashmapping] 474:[Strings]
```

Hashmapping-adjacent sections flagged (semantic = names/pulls the
hashmapping or its PD pair; file-neighbour = next/prev header):

| Flag | Section (header line) | Span | Why (live lines) |
|---|---|---|---|
| SELF | `[WLAN_Hashmapping]` :465 | 465-473 | sole entry :466 (§2/§3) |
| FILE-NEIGHBOUR (prev) | `[SUBSYS_wdfsect]` :462 | 462-464 | header before :465 |
| FILE-NEIGHBOUR (next) | `[Strings]` :474 | 474-509 | header after :465; holds :506/:507 defs |
| REFERRER | `[SUBSYS_Device_AMSS_MSM.NT.HW]` :133 | 133-135 | :134 AddReg lists it |
| REFERRER | `[SUBSYS_Device_AMSS_MSM_MQBI.NT.HW]` :141 | 141-143 | :142 AddReg lists it |
| REFERRER | `[SUBSYS_Device_AMSS_APQ_A.NT.HW]` :149 | 149-151 | :150 AddReg lists it |
| PDINFO-CONSUMER | `[AMSS_PDInfo]` :188 | 188-192 | :190 PDName=`%WLAN_PD_NAME%`, :191 GUID |
| GUID-CONSUMER | `[AMSS_Children_MSM]` :193 | 193-249 | :203/:231 `SurpriseRemovePD` `%GUID_WLAN_PD%` |
| GUID-CONSUMER | `[AMSS_Children_MSM_MQBI]` :250 | 250-290 | :260/:280 same |
| GUID-CONSUMER | `[AMSS_Children_APQ_A]` :291 | 291-303 | :301 same |
| STRINGS-DEF | `[Strings]` :474 | 474-509 | :506 GUID value, :507 PD-name value |

No other section name contains `hashmapping`/`wlan_pd`/`rfs` (CI);
`[ADSP_PDInfo]` :304 is the parallel audio PD, not flagged (no wlan /
hashmapping token in its lines, §2 union has none there).

## 2. Hashmapping-family lines — full table (25 non-blank lines)

Basis: union of CI token lines `wlan_pd` (9 lines/10 occ:
190,191,203,231,260,280,301,506,507), `modem` (9/9:
54,73,381,405,425,432,489,491,507), `rfs` (1/1: 466), `hashmapping`
(4/4: 134,142,150,465) = 22 lines (overlap only :507, counted once).
Plus every non-blank line of the `[WLAN_Hashmapping]` span 465-473 not
already in union: :468/:469/:470 comments (blanks :467/:471/:472/:473
not quoted). Total quoted = 25.

| Line | Section | Token(s) CI | Verbatim |
|---:|---|---|---|
| 54 | Standard.NTARM64.10.0...16299 | modem | `;Modem Configurations` |
| 73 | Standard.NTARM64.10.0...18912 | modem | `;Modem Configurations` |
| 134 | SUBSYS_Device_AMSS_MSM.NT.HW | hashmapping | `AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo` |
| 142 | SUBSYS_Device_AMSS_MSM_MQBI.NT.HW | hashmapping | `AddReg = SUBSYSACL, AMSS_Children_MSM_MQBI, WLAN_Hashmapping, AMSS_PDInfo` |
| 150 | SUBSYS_Device_AMSS_APQ_A.NT.HW | hashmapping | `AddReg = SUBSYSACL, AMSS_Children_APQ_A, WLAN_Hashmapping, AMSS_PDInfo` |
| 190 | AMSS_PDInfo | wlan_pd | `HKR, PDInfo\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%` |
| 191 | AMSS_PDInfo | wlan_pd | `HKR, PDInfo\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%` |
| 203 | AMSS_Children_MSM | wlan_pd | `HKR, Desktop\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%` |
| 231 | AMSS_Children_MSM | wlan_pd | `HKR, Mobile\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%` |
| 260 | AMSS_Children_MSM_MQBI | wlan_pd | `HKR, Desktop\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%` |
| 280 | AMSS_Children_MSM_MQBI | wlan_pd | `HKR, Mobile\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%` |
| 301 | AMSS_Children_APQ_A | wlan_pd | `HKR, Desktop\0, "SurpriseRemovePD", %REG_SZ%,    %GUID_WLAN_PD%` |
| 381 | SUBSYSReg | modem | `;SHUT--Flag to enable modem shutdown (1 is enabled, 0 is disabled)` |
| 405 | SUBSYSReg_AMSS_COMMON | modem | `;SHUT--Flag to enable modem shutdown (1 is enabled, 0 is disabled)` |
| 425 | SUBSYSReg_AMSS_MPTM | modem | `;VLMT--Mappings for Modem Proc from performance percentage to thermal mitigation level` |
| 432 | SUBSYSReg_AMSS_MPTM | modem | `HKR, AMSS_MPTM, "QMIDeviceName", %REG_SZ%, "modem"` |
| 465 | WLAN_Hashmapping | hashmapping | `[WLAN_Hashmapping]` |
| 466 | WLAN_Hashmapping | rfs | `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` |
| 468 | WLAN_Hashmapping | — (in-span comment) | `;***************************************************************************************************************************` |
| 469 | WLAN_Hashmapping | — (in-span comment) | `;    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME` |
| 470 | WLAN_Hashmapping | — (in-span comment) | `;***************************************************************************************************************************` |
| 489 | Strings | modem | `AMSS.DeviceDesc           = "Snapdragon (TM) X15 LTE Modem"` |
| 491 | Strings | modem | `AMSSMPThermal.DeviceDesc  = "Qualcomm(R) Modem Limiting Thermal Device"` |
| 506 | Strings | wlan_pd | `GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"` |
| 507 | Strings | wlan_pd + modem | `WLAN_PD_NAME  = "msm/modem/wlan_pd"` |

`wlan_pd` ×9 lines / ×10 occ: two hits on :507 only (key
`WLAN_PD_NAME` + value `msm/modem/wlan_pd`). `msm/modem` ×1/×1 at
:507. `WlanPathMapping` ×1/×1, `wlanmdsp` ×1/×1, `Remote` ×1/×1, all
only :466. CI `local` ×2/×2 at :475 `; non localizable` /
:485 `; localizable` — neither is a value name (see §3 gap).

## 3. Destination semantics — key/value split per line (lines only)

Split rule: `HKR,` lines split on commas
(`HKR, <subkey>, <value-name>, <type>, <data>` → Key = subkey +
value-name, Value = `<type>, <data>`); `AddReg = …` → Key `AddReg`,
Value = tail; `key = value` ([Strings]) → split on first `=`;
header/comments → no assignment (Key `—`, Value = full verbatim line).
Key components are stripped of split padding; HKR Values keep the
`<type>, <data>` tail as in §2.

| Line | Key (verbatim component) | Value (verbatim component) |
|---:|---|---|
| 54 | — comment | `;Modem Configurations` |
| 73 | — comment | `;Modem Configurations` |
| 134 | `AddReg` | `SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo` |
| 142 | `AddReg` | `SUBSYSACL, AMSS_Children_MSM_MQBI, WLAN_Hashmapping, AMSS_PDInfo` |
| 150 | `AddReg` | `SUBSYSACL, AMSS_Children_APQ_A, WLAN_Hashmapping, AMSS_PDInfo` |
| 190 | `PDInfo\0 / "PDName"` | `%REG_SZ%,    %WLAN_PD_NAME%` |
| 191 | `PDInfo\0 / "GUID"` | `%REG_SZ%,    %GUID_WLAN_PD%` |
| 203 | `Desktop\0 / "SurpriseRemovePD"` | `%REG_SZ%,    %GUID_WLAN_PD%` |
| 231 | `Mobile\0 / "SurpriseRemovePD"` | `%REG_SZ%,    %GUID_WLAN_PD%` |
| 260 | `Desktop\0 / "SurpriseRemovePD"` | `%REG_SZ%,    %GUID_WLAN_PD%` |
| 280 | `Mobile\0 / "SurpriseRemovePD"` | `%REG_SZ%,    %GUID_WLAN_PD%` |
| 301 | `Desktop\0 / "SurpriseRemovePD"` | `%REG_SZ%,    %GUID_WLAN_PD%` |
| 381 | — comment | `;SHUT--Flag to enable modem shutdown (1 is enabled, 0 is disabled)` |
| 405 | — comment | `;SHUT--Flag to enable modem shutdown (1 is enabled, 0 is disabled)` |
| 425 | — comment | `;VLMT--Mappings for Modem Proc from performance percentage to thermal mitigation level` |
| 432 | `AMSS_MPTM / "QMIDeviceName"` | `%REG_SZ%, "modem"` |
| 465 | — section header | `[WLAN_Hashmapping]` |
| 466 | `WlanPathMapping / Remote` | `%REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` |
| 468 | — comment | `;***************************************************************************************************************************` |
| 469 | — comment | `;    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME` |
| 470 | — comment | `;***************************************************************************************************************************` |
| 489 | `AMSS.DeviceDesc` | `"Snapdragon (TM) X15 LTE Modem"` |
| 491 | `AMSSMPThermal.DeviceDesc` | `"Qualcomm(R) Modem Limiting Thermal Device"` |
| 506 | `GUID_WLAN_PD` | `"{AAC57310-BE12-4727-8523-76C215D1EC39}"` |
| 507 | `WLAN_PD_NAME` | `"msm/modem/wlan_pd"` |

Reading (lines only, no join invented):

- **Remote dest exact:** :466 Key `WlanPathMapping / Remote`, Value
  `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` — the sole
  `Remote` / `WlanPathMapping` / `rfs` / `wlanmdsp` line in the INF.
  Referenced, not defined, by the three AddReg tails :134/:142/:150
  (each also pulls `AMSS_PDInfo`).
- **No Local dest in INF:** no key/value row above carries a `Local`
  value name; sys-side `Local` (WIFI14) has no INF counterpart line.
  CI `local` hits :475/:485 are comment substrings (`localizable`).
- **PD path resolution inside INF:** :190 `"PDName"` =
  `%WLAN_PD_NAME%` → :507 `"msm/modem/wlan_pd"` (the `msm/modem`×1 +
  `wlan_pd` value). GUID parallel: :191/:203/:231/:260/:280/:301
  (`%GUID_WLAN_PD%`) → :506 `"{AAC57310-BE12-4727-8523-76C215D1EC39}"`.
- **`modem` ≠ path elsewhere:** :432 value `"modem"` is a
  `QMIDeviceName`, not a filesystem path; :54/:73/:381/:405/:425 are
  comments, :489/:491 are DeviceDesc strings. Only :507 `modem` is a
  path segment (`msm/modem/wlan_pd`).

## 4. Harness

`scripts/test-wifi16hashmap1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live INF size/sha/BOM/509-line pin (MATCH, 41340 B /
`e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab`);
exact 56-section `(line, name)` list; CI token lines/occ exact
(`wlan_pd` 9/10, `modem` 9/9, `rfs` 1/1, `hashmapping` 4/4,
`WlanPathMapping` 1/1, `remote` 1/1, `local` 2/2 comments,
`msm/modem` 1/1); family union ×22 + in-span remainder = 25 non-blank
lines exact verbatim + owning section per line; §3 split asserts
(:466 components, :190/:507 PD pair, :134 AddReg tail, :432 modem);
this audit's tokens (verdict **WIFI16HASHMAP-LINES-NAMED**, sha,
:466 Remote line, :507 line). `--seed` copies this audit into
`tmp/phase-wifi16hashmap1/`, flips `msm/modem/wlan_pd` →
`msm/modem/wlan_zz` in the copy → token check must FAIL rc1
(expected). Scratch removed on exit in all modes; normal mode asserts
scratch absent. Logs: `logs/phase-wifi16hashmap1-census.log`
(pre-parse sha + tokens/sections, read-only),
`logs/phase-wifi16hashmap1-harness.log` (PASS rc0),
`logs/phase-wifi16hashmap1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi16hashmap1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
