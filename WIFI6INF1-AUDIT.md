# WIFI6INF1 audit — staged wifi INF firmware destination census (phase-wifi6inf1)

Lane WIFI6INF1. Python stdlib INF text parse only (`nice -n 10`, ≤30s).
No builds, no device, no network, no QEMU. Staged INFs read-only
(sha256 spot-checked before in census, after in harness — identical).
Scratch only `tmp/phase-wifi6inf1/` (seed copy, removed on exit, verified
absent). Evidence read first: `WIFI5CTX1-AUDIT.md` (sys literal
`\SystemRoot\System32\DRIVERS\bdwlan30.bin` @A `0x1f7908`; siblings
`qwlan30.bin`/`qca61x4.bin`/`fakeBoardData_AR6320.bin` same prefix;
INFs `%13%` = `Windows\System32\drivers`), `WIFI1-AUDIT.md` (§3 INF table
binds `QCOM142B`/qcsubsys, §7 `%13%` copy claims), `WIFI2-AUDIT.md`
(staged tree `vendor/drivers/Drivers/WLAN/` holds `Data.msc`,
`WLANMDSP.MBN`, `bdwlan.bin`, `qcwlan7150.cat/.inf/.sys`),
`GPUFW1-AUDIT.md` (CopyFiles×2 format example — not needed, wifi INF
format unambiguous). Harness: `scripts/test-wifi6inf1.py`. Logs:
`logs/phase-wifi6inf1-*.log`.

## Verdict (answer first)

**WIFI6INF-DEST-NAMED.** All firmware the INFs install lands via DIRID
`13` (`%13%` = `Windows\System32\drivers`, WIFI1 §7 / WIFI5CTX1 §3) —
the same directory as the sys literal prefix. Divergences are filename
level only: INF installs `bdwlan.bin`, sys requests `bdwlan30.bin`
(ABSENT from every INF and from disk); `WLANMDSP.MBN` local copy matches
the directory but its sys token is ABSENT and its remote RFS path
diverges by design. `regdb` ABSENT everywhere. Staging spec: a future
lane must place a real `bdwlan30.bin` at
`\SystemRoot\System32\DRIVERS\bdwlan30.bin` (or prove the
`%sbdwlan.b%s` pattern fallback on device, WIFI2 §3) — INF CopyFiles
alone will never create that name.

## 1. INF census — every wifi INF quoted in WIFI1

WIFI1 §3 table quotes 3 INFs; §7 additionally quotes `qcpil7150.inf` by
path. All 4 found live (UTF-16LE, BOM `fffe`). No other WIFI1-quoted
wifi INF path exists to check missing.

| INF (staged path) | Found | Size B | sha256 (live) |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | FOUND | 28484 | `2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | FOUND | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` |
| `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` | FOUND | 4360 | `5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a` |
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | FOUND | 12706 | `e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc` |

## 2. CopyFiles + DestinationDirs parse (per firmware file)

Method: stdlib line parse of UTF-16LE INFs; sections tracked by
`[…]` headers. Firmware = `.bin`/`.mbn`/`.ini` entries (plus `data.msc`,
the only other payload named in a firmware CopyFiles section).
Result: exactly 3 firmware CopyFiles entries in all 4 INFs, all in
`qcwlan7150.inf`, all dest DIRID `13`. `.ini` entries: 0 in all 4 INFs.

| Firmware file | CopyFiles section (exact line) | DestinationDirs mapping (exact line) | Referenced by (exact line) |
|---|---|---|---|
| `wlanmdsp.mbn` | `[WlanFWFiles]` :145 `wlanmdsp.mbn` | :138 `WlanFWFiles      = 13` | :47 `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles` (×2: :47, :72); `[SourceDisksFiles]` :121 `wlanmdsp.mbn = 1,` |
| `bdwlan.bin` | `[bdwlanFiles]` :151 `bdwlan.bin` | :137 `bdwlanFiles      = 13` | :47/:72 (above); `[SourceDisksFiles]` :125 `bdwlan.bin = 1,` |
| `data.msc` | `[bdwlanFiles]` :150 `data.msc` | :137 `bdwlanFiles      = 13` | :47/:72 (above); `[SourceDisksFiles]` :124 `data.msc   = 1,` |

Full `[DestinationDirs]` of `qcwlan7150.inf` (:135-138): `QcWlan.CopyFiles = 13`,
`bdwlanFiles      = 13`, `WlanFWFiles      = 13`. Non-firmware control in
same scheme: `[QcWlan.CopyFiles]` :141 `qcwlan7150.sys,,, 2` → `13`.

Other three INFs install no firmware files at all:

- `qcsubsys7150.inf`: `[DestinationDirs]` sole mapping :23 `Drivers_Dir = 13`;
  `[Drivers_Dir]` :184-185 lists only `qcsubsys7150.sys` /
  `qcsubsysti7150.sys`. `wlanmdsp.mbn` occurs ×1 in this INF, only as the
  RFS registry value in §4 — never in CopyFiles/`[SourceDisksFiles]`
  (`[SourceDisksFiles]` :29-30 lists only the two `.sys`).
- `qcpilEXT7150.inf`: no `[DestinationDirs]`, no `CopyFiles` directive,
  no `.bin`/`.mbn`/`.ini` token at all (registry-extension INF only).
- `qcpil7150.inf`: `[DestinationDirs]` sole line :23 `DefaultDestDir = 13`
  (no explicit `Drivers_Dir` mapping line); `[Drivers_Dir]` :57-58 lists
  only `qcpil7150.sys` / `QcSkExt7150.exe`. No firmware-extension token.

Token counts (case-insensitive, live): `wlanmdsp.mbn` = qcwlan ×3
(:97 Local, :121 SourceDisks, :145 section), qcsubsys ×1 (:466),
qcpilEXT/qcpil ×0. `bdwlan.bin` = qcwlan ×2 (:125, :151), others ×0.
`data.msc` = qcwlan ×2 (:124, :150), others ×0. `bdwlan30` ×0,
`regdb` ×0, `.ini` ×0 in all 4 INFs.

RFS sections: no section named `*RFS*` exists in any of the 4 INFs. The
sole `\rfs\` token in all 4 is qcsubsys `[WLAN_Hashmapping]` :466 (§4).

## 3. Firmware destination table vs sys literal

Sys literal (WIFI5CTX1): `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
@`0x1f7908` ×1 ASCII in `qcwlan7150.sys` (2604808 B, sha256
`d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`,
re-spotted by harness). MATCH = INF dest DIRID `13`/`%13%` resolves to
the same `\System32\drivers` directory as the literal prefix
(WIFI1 §7 / WIFI5CTX1 §3). On-disk = `vendor/drivers/Drivers/WLAN/`.

| File | INF install dest | On disk | Sys literal / token | Verdict |
|---|---|---|---|---|
| `WLANMDSP.MBN` | DIRID `13` via `WlanFWFiles      = 13`; registered local copy `%13%\WLANMDSP.MBN` (:97) | present, 3983056 B, sha `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` | `wlanmdsp` token ×0/×0 in sys (WIFI5CTX1 §3); remote `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` (qcsubsys :466) | **MATCH** (local dir) / **DIVERGE** (remote RFS path, by design) / sys token **ABSENT** |
| `bdwlan.bin` | DIRID `13` via `bdwlanFiles      = 13` | present, 26328 B, sha `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` | `bdwlan.bin` ×0 in sys; sys requests `bdwlan30.bin` (above) | **DIVERGE** (directory MATCH, filename DIVERGE) |
| `bdwlan30.bin` | **ABSENT** — ×0 in all 4 INFs, no CopyFiles/SourceDisks entry | **ABSENT** (not in WLAN dir) | `\SystemRoot\System32\DRIVERS\bdwlan30.bin` ×1 @`0x1f7908` | **ABSENT** — staging spec mismatch: INF never installs the name the sys requests |
| `regdb.bin` / any `regdb*` | **ABSENT** — ×0 in all 4 INFs | **ABSENT** | `regdb` ×0 in sys | **ABSENT** (INF, disk, sys) |
| `data.msc` (other fw-adjacent) | DIRID `13` via `bdwlanFiles      = 13` | present as `Data.msc` (case differs; Linux `data.msc` path absent), 648168 B, sha `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b` | `data.msc` token ×2 ASCII / ×1 UTF-16LE in sys (count only, no path literal in WIFI5CTX1 window) | **MATCH** (dir; token present, no DRIVERS literal quoted) |
| `qwlan30.bin`, `qca61x4.bin`, `fakeBoardData_AR6320.bin` (sys siblings, WIFI5CTX1 §1-2) | **ABSENT** — ×0 all 4 INFs | **ABSENT** | sys literals `\SystemRoot\System32\DRIVERS\qwlan30.bin` etc. ×1 each | **ABSENT** (sys-only names; INF installs none) |
| any `.ini` firmware | **ABSENT** — `.ini` ×0 all 4 INFs, no `.ini` CopyFiles entry | — | no `.ini` literal in WIFI5CTX1 ±256B window | **ABSENT** |

## 4. Install-logic note (sections/services referencing fw files)

Quoted lines only; a section "references" a fw file only if its line
names the file or the CopyFiles section that carries it.

- `qcwlan7150.inf` — placement: `[QcWlan.ndi.NTARM64]` :47 and
  `[QcWlan.NMODEM.ndi.NTARM64]` :72 both carry
  `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles`
  (the sole route by which `wlanmdsp.mbn`/`bdwlan.bin`/`data.msc` reach
  DIRID `13`). Inbox bus files are separate: :40/:65
  `Needs              = VWiFiBus.CopyFiles`.
  Service: :57/:78 `AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog`
  → `[QcWlan.Service]` :165 `ServiceBinary  = %13%\qcwlan7150.sys` —
  names no fw file. Registry: `[QcWlan.I.addPath]` :94
  `AddReg = QcWlan.addPath.AddReg` → :97 `HKR,, Local,, %13%\WLANMDSP.MBN`
  (reached via `[*.Interfaces]` :88/:91). No AddReg/Service line names
  `bdwlan.bin` or `data.msc`; board-data selection is sys-side
  (WIFI5CTX1/WIFI2 §3).
- `qcsubsys7150.inf` — placement: `CopyFiles   = Drivers_Dir` ×7
  (:84/:92/:100/:108/:129/:137/:145) → `[Drivers_Dir]` `.sys` files only
  (§2). ServiceBinary lines :440 `ServiceBinary = %13%\qcsubsysti7150.sys`,
  :447 `ServiceBinary = %13%\qcsubsys7150.sys` — no fw file. Firmware
  reference is registry-only: AMSS AddReg lines :134/:142/:150 each list
  `WLAN_Hashmapping` → :466
  `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`.
  Paired with qcwlan :97 `Local`, this is the RFS/TFTP load route
  (WIFI1 §4); it copies no file.
- `qcpilEXT7150.inf` — no CopyFiles/service; :40
  `Addreg = SubsysReg_common, SubsysReg_7150` → :51
  `HKR, SubsystemLoad\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000`
  (reservation only, no fw filename).
- `qcpil7150.inf` — :47 `CopyFiles   = Drivers_Dir`; :119
  `AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst` →
  :129 `ServiceBinary  = %13%\qcpil7150.sys`. No fw filename anywhere.

Net install logic: fw *files* are placed solely by qcwlan CopyFiles →13;
fw *loading* for `WLANMDSP.MBN` additionally uses the Local/Remote
registry pair; `bdwlan.bin` placement has no INF registry/service
naming, and `bdwlan30.bin` has no INF presence at all (§3 ABSENT).

## 5. Harness

`scripts/test-wifi6inf1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live re-parse of all 4 INFs (size+sha pins, exact DestinationDirs
mappings, CopyFiles section entries, per-INF token counts incl.
`bdwlan30`/`regdb`/`.ini` =0, CopyFiles-directive counts, Local/Remote/
ServiceBinary/WCNSS lines); staged-fw presence+sha (`WLANMDSP.MBN`,
`bdwlan.bin`, `Data.msc` present; `bdwlan30.bin`/`regdb.bin`/`data.msc`
absent); sys spot-check (size+sha, `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
×1, `bdwlan.bin`/`wlanmdsp`/`regdb` ×0); this audit's tokens (verdict
`WIFI6INF-DEST-NAMED`, all 4 INF sha256s, sys literal, dest lines).
`--seed` copies this audit into `tmp/phase-wifi6inf1/`, flips
`WlanFWFiles      = 13`→`= 99` in the copy → token check must FAIL rc1
(expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi6inf1-census.log` (pre-parse hashes, read-only),
`logs/phase-wifi6inf1-harness.log` (PASS rc0),
`logs/phase-wifi6inf1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi6inf1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
