# ESPFW checklist — PIL subsystem firmware (Moorea BSP @3a2f39b, traced rows only)

Source BSP: `Project-Aloha/windows_silicon_qcom_moorea`
@ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (strings/config
evidence in `acpi/PILFW-AUDIT.md`, `logs/phase-pilfw-extract.log`).

Destination semantics (traced, all rows): INF `[DestinationDirs]`
dir **13** = `%13%` = installed `System32\drivers`. In an installed
Windows image that is `C:\Windows\System32\drivers\<file>`; in a
WinPE stage it is the PE ramdisk analog
`X:\Windows\System32\drivers\<file>` (PE image injection target).
**No traced loader reads firmware from the ESP** (see audit
negatives): ESP destination is `none traced` for every row —
deploy by offline driver injection into the Windows/PE image
(`CopyFiles` + registry), not by copying to ESP FAT.

| filename | subsystem | source (BSP path) | destination (%13% = System32\drivers) | loader evidence |
|---|---|---|---|---|
| qcmpss7150.mbn | modem | Extensions/Subsystems/Modem/qcmpss7150.mbn (60827184 B) | %13%\qcmpss7150.mbn | ext_mpss INF:32,61 `Files_MPSS = 13` :25; `AmssSwImagePath` :65 |
| RAMS.bin | modem | Extensions/Subsystems/Modem/RAMS.bin (884 B) | %13%\RAMS.bin | ext_mpss INF:33,62; `Resources\BinaryPath` :68 |
| modemuw.jsn | modem | Extensions/Subsystems/Modem/modemuw.jsn (713 B) | %13%\modemuw.jsn | ext_mpss INF:30,104 `JSON_Files`; `json\modemuw path` :109 |
| modemr.jsn | modem | Extensions/Subsystems/Modem/modemr.jsn (719 B) | %13%\modemr.jsn | ext_mpss INF:31,105; `json\modemr path` :111 |
| qcadsp7150.mbn | adsp | Extensions/Subsystems/Audio/qcadsp7150.mbn (14934572 B) | %13%\qcadsp7150.mbn | ext_adsp INF:119,153 `MBNFiles_ADSP = 13` :67; `AdspImagePath` :157 |
| adsps.jsn | adsp | Extensions/Subsystems/Audio/adsps.jsn | %13%\adsps.jsn | ext_adsp INF:116,453 `JSON_Files = 13` :68; path :459 |
| adspua.jsn | adsp | Extensions/Subsystems/Audio/adspua.jsn | %13%\adspua.jsn | ext_adsp INF:117,454; path :461 |
| adspr.jsn | adsp | Extensions/Subsystems/Audio/adspr.jsn | %13%\adspr.jsn | ext_adsp INF:118,455; path :463 |
| qccdsp7150.mbn | cdsp | Extensions/Subsystems/Compute/qccdsp7150.mbn (2922004 B) | %13%\qccdsp7150.mbn | ext_cdsp INF:89,124 `Files_CDSP = 13` :53; `CdspImagePath` :129 |
| RCDS.bin | cdsp | Extensions/Subsystems/Compute/RCDS.bin (1172 B) | %13%\RCDS.bin | ext_cdsp INF:90,125; `Resources\BinaryPath` :141 |
| cdspr.jsn | cdsp | Extensions/Subsystems/Compute/cdspr.jsn | %13%\cdspr.jsn | ext_cdsp INF:88,333 `JSON_Files = 13` :54; path :337 |
| WLANMDSP.MBN | wlan | Drivers/WLAN/WLANMDSP.MBN (3983056 B) | %13%\WLANMDSP.MBN | qcwlan INF:119,143 `WlanFWFiles = 13` :136; `Local` :95; Remote RFS path qcsubsys INF:464 |
| bdwlan.bin | wlan | Drivers/WLAN/bdwlan.bin (26328 B) | %13%\bdwlan.bin | qcwlan INF:123,149 `bdwlanFiles = 13` :135 |
| apbtfw10.tlv | bt | Drivers/Bluetooth/BTFMUART/apbtfw10.tlv (56052 B) | %13%\apbtfw10.tlv | qcbtfmuart INF:32,62 `BTUART.Files = 13` :17 |
| apbtfw11.tlv | bt | Drivers/Bluetooth/BTFMUART/apbtfw11.tlv (230260 B) | %13%\apbtfw11.tlv | qcbtfmuart INF:33,63 |
| crbtfw11.tlv | bt | Drivers/Bluetooth/BTFMUART/crbtfw11.tlv (29368 B) | %13%\crbtfw11.tlv | qcbtfmuart INF:27,57; sys strings `crbtfw11.tlv` |
| crbtfw20.tlv | bt | Drivers/Bluetooth/BTFMUART/crbtfw20.tlv (56180 B) | %13%\crbtfw20.tlv | qcbtfmuart INF:28,58 |
| crbtfw21.tlv | bt | Drivers/Bluetooth/BTFMUART/crbtfw21.tlv (230260 B) | %13%\crbtfw21.tlv | qcbtfmuart INF:29,59 |
| apnv10.bin | bt | Drivers/Bluetooth/BTFMUART/apnv10.bin (1243 B) | %13%\apnv10.bin | qcbtfmuart INF:30,60 |
| apnv11.bin | bt | Drivers/Bluetooth/BTFMUART/apnv11.bin (4875 B) | %13%\apnv11.bin | qcbtfmuart INF:31,61 |
| crnv11.bin | bt | Drivers/Bluetooth/BTFMUART/crnv11.bin (2798 B) | %13%\crnv11.bin | qcbtfmuart INF:24,54 |
| crnv20.bin | bt | Drivers/Bluetooth/BTFMUART/crnv20.bin (3936 B) | %13%\crnv20.bin | qcbtfmuart INF:25,55 |
| crnv21.bin | bt | Drivers/Bluetooth/BTFMUART/crnv21.bin (4710 B) | %13%\crnv21.bin | qcbtfmuart INF:26,56 |

Traced deployable rows: **23** (modem 4, adsp 4, cdsp 3, wlan 2, bt 10).
ESP destination for every row above: **none traced** (loader reads
`%13%` after driver install; see audit). Do not copy these to ESP
expecting a loader to find them there.

## Group rows (traced as sets, not single filenames)

| filename | subsystem | source (BSP path) | destination (%13% = System32\drivers) | loader evidence |
|---|---|---|---|---|
| ADSP/*.so (38 files) | adsp | Extensions/Subsystems/Audio/ADSP/ | %13%\ADSP\*.so | ext_adsp INF DestinationDirs `= 13, \ADSP` :24-65; FastRPC `Local` mappings :284+ — PD payloads served over FastRPC/RFS, not the PIL image itself |
| CDSP/*.so (25 files) | cdsp | Extensions/Subsystems/Compute/CDSP/ | %13%\CDSP\*.so | ext_cdsp INF DestinationDirs `= 13, \CDSP` :24-51; FastRPC `Local` mappings :221+ |

## UNKNOWN rows (explicit — not deployable from traced evidence)

| filename | subsystem | source (BSP path) | destination (%13% = System32\drivers) | loader evidence |
|---|---|---|---|---|
| tz.mbn | tz | UNKNOWN — 0 hits for `tz.mbn`/`qctz` in all BSP .sys/.inf/.dll (binary search); no `*.mdt` anywhere in BSP | UNKNOWN — TZ is resident (bootloader-loaded); Windows reaches it via qcpil PIL-TZ interface + SCM (`qcscm7150`, QCOM140B), not a Windows-loaded file | qcpil.sys `PIL-TZ Interface published`; qcsubsys INF:498 `GUID_DEVINTERFACE_PIL_TZ` |
| crbtfw10.tlv | bt | UNKNOWN — named in qcbtfmuart7150.sys strings, absent from BSP dir and BT INF CopyFiles | UNKNOWN | sys A@0x4b5a0 only |
| crbtfw30.tlv | bt | UNKNOWN — sys-strings only, absent BSP/INF | UNKNOWN | sys A@0x4b5e0 only |
| crbtfw32.tlv | bt | UNKNOWN — sys-strings only, absent BSP/INF | UNKNOWN | sys A@0x4b5f0 only |
| rampatch_tlv_3.0.tlv | bt | UNKNOWN — sys-strings only, absent BSP/INF | UNKNOWN | sys A@0x4ac70 only |
| rampatch_tlv_3.2.tlv | bt | UNKNOWN — sys-strings only, absent BSP/INF | UNKNOWN | sys A@0x4b298 only |
| bdwlan30.bin | wlan | UNKNOWN — hardcoded sys string `\SystemRoot\System32\DRIVERS\bdwlan30.bin`; BSP/INF ship `bdwlan.bin` | UNKNOWN which board-data variant A71 WLAN PD wants | qcwlan.sys A@0x1f7908 vs qcwlan INF `bdwlan.bin` |
| *.mdt segments | modem | UNKNOWN — 0 `*.mdt` files in BSP tree; no `.mdt` string in relevant .sys/.inf | UNKNOWN — Windows BSP uses single `.mbn` images, not MDT segment sets | full-tree extension scan (audit) |
| ESP copy of any row above | all | UNKNOWN — no `\EFI\` path string in qcpil/TFTP/qcsubsys/qcwlan .sys | UNKNOWN/none — no loader traced reading ESP FAT | binary search (audit) |
