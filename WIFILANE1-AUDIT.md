# WIFILANE1 audit — wifi firmware demand-vs-supply reconciliation (phase-wifilane1)

Lane WIFILANE1. Read-only, Python stdlib only, `nice -n 10`, ≤60s.
No builds, no device, no network, no QEMU, no disassemblers. Staged
trees/binaries read-only (sha spot-checked live, MATCH cited audits —
no mismatch headline). Scratch only `tmp/phase-wifilane/` (census +
seed copy, removed, verified absent).
Harness: `scripts/test-wifilane1.py`. Logs: `logs/phase-wifilane1-*.log`.

Prior numbers quoted (read first): `WIFI18STAGE1-AUDIT.md` 5-row staging
map (3 PRESENT+MATCH: `WLANMDSP.MBN`/`bdwlan.bin`/`Data.msc`; 2
NOT-ON-DISK: `bdwlan30.bin`/`regdb.bin`); `WLANSYSBIN1-AUDIT.md`
`qcwlan7150.sys` `.bin` ×13 hits = 13 distinct names (ASCII ×12 +
UTF-16LE ×1); `BINHUNT13_1-AUDIT.md` 12/12 literal NOT-ON-DISK in
4 dirs/16 files, `%swlfw_cal_%02d.bin` FORMAT-ONLY;
`WLANBININF1-AUDIT.md` 0/12 literal names in any of 4 scope INFs,
control `qcwlan7150.inf:125`/` :151` `bdwlan.bin`;
`BOARDDATA1-AUDIT.md` value names ×8 (`BoardDataFileName`,
`BoardDataFilePath`, `MacLocation`, `DBFileName`, `FWFileName`,
`BoardDataCtlFileName`, `LoadDppBDF`, `NaNMaxReqs`);
`MACLOC1-AUDIT.md` `MacLocation` ×4 (ASCII ×3 + UTF-16LE ×1);
`DATAMSCDB1-AUDIT.md` `DBFileName` ×3 (ASCII ×2 + UTF-16LE ×1,
registry `path+nameFromRegKey` + default PATH);
`WIFI16HASHMAP1-AUDIT.md`/`WIFI17HASHBLOCK1-AUDIT.md` qcsubsys INF
`[WLAN_Hashmapping]` :465, `Remote` :466, `Local` ×0 as key token;
`WIFI5CTX1-AUDIT.md` hardcoded `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
@`0x1f7908`; `FWFILENAME1-AUDIT.md` `FWFileName` ×3, `bdwlan` ×3,
`wlanmdsp` ×0 in sys; `DATAMSC1-AUDIT.md` `Data.msc` debug-text
(`VERSION:841122739`, 11200 LF numbered lines).

Counting basis: driver = case-insensitive byte find of each extension
whole-file, ASCII and UTF-16LE; hitting offset = dot offset;
filename = walk back over filename chars `[A-Za-z0-9_.%\-]` only
(ASCII ≤64 B / UTF-16LE pairs), stopping at `\`, `/`, NUL or other
byte (WLANSYSBIN1 §method). INF text = UTF-16 decode (BOM `FF FE`),
1-based lines. Disk = basename case-insensitive exact name.

## Verdict (answer first)

**WIFILANE1-RECONCILED** — demand rows 16 (15 literal + 1 format):
literal `FOUND` ×3 (`wlanmdsp.mbn`, `bdwlan.bin`, `Data.msc`),
`MISSING` ×12 (all other literal `.bin`), `FORMAT-ONLY` ×1
(`%swlfw_cal_%02d.bin`). The 12 missing are ×0 in the 2 primary INFs
(and ×0 in the 4-INF WLANBININF1 scope) and ×0 on disk in the 16-file
staged scope and in the project name walk (§3). Worst gap: 4 missing
names carry complete hardcoded `\SystemRoot\System32\DRIVERS\…`
driver literals (§1/§6) with no INF row and no disk file to satisfy
them; `bdwlan30.bin` is the same name in both classes. `Data.msc`
class: debug-text, not calibration blob (§4). Loader path: three
constructions evidenced by quoted runs only (§6) — hardcoded literal
paths, default-prefix/`%s`-pattern composition, INF DIRID13 + Remote
mapping. Strings do not prove runtime selection of any bare name.

## 1. Driver demand — `qcwlan7150.sys` census (live sha-verify)

`vendor/drivers/Drivers/WLAN/qcwlan7150.sys` 2604808 B, sha256
`d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`
MATCH (WLANSYSBIN1/WIFI5CTX1/BOARDDATA1).

Extension census (dot offsets, live):

| Ext | ASCII count | UTF-16LE count | Distinct literal names (CI) | Notes |
|---|---|---|---|---|
| `.bin` | 12 `[0x1df8bf,0x1f74d8,0x1f7633,0x1f7644,0x1f765c,0x1f7672,0x1f771c,0x1f772b,0x1f7894,0x1f78d1,0x1f78fc,0x1f792d]` | 1 `[0x1cdc9e]` | 12 literal + 1 format | rows below |
| `.mbn` | 0 | 0 | 0 | `wlanmdsp` CI ×0/×0 — no driver `.mbn` token at all |
| `.dat` | 2 `[0x250,0x224c7c]` | 0 | 0 true filenames | both are `.data` section-name runs: `H.data` @0x24f, `.data` @0x224c7c — false positives, not demand |
| `.msc` | 2 `[0x1df964,0x206418]` | 1 `[0x206084]` | 1 (`Data.msc`, two case variants) + 1 pattern | `data.msc` @0x1df960; `Data.msc` in log @0x206410 (dot 0x206418); UTF16 `%sData.msc` @0x206078 |

`.bin` per-hit table (name-start / dot; full run if path):

| Name (exact case) | Enc | Name-start / dot | Full containing run |
|---|---|---|---|
| `bdwlctl.bin` | ASCII | 0x1df8b8 / 0x1df8bf | bare |
| `codeswap.bin` | ASCII | 0x1f74d0 / 0x1f74d8 | bare |
| `otp.bin` | ASCII | 0x1f7630 / 0x1f7633 | bare |
| `otp_AR9888v1.bin` | ASCII | 0x1f7638 / 0x1f7644 | bare |
| `otp_AR9888v2.bin` | ASCII | 0x1f7650 / 0x1f765c | bare |
| `otp_AR6320.bin` | ASCII | 0x1f7668 / 0x1f7672 | bare |
| `utf_4100016c.bin` | ASCII | 0x1f7710 / 0x1f771c | bare |
| `utf.bin` | ASCII | 0x1f7728 / 0x1f772b | bare |
| `qca61x4.bin` | ASCII | 0x1f788d / 0x1f7894 | `\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870 |
| `fakeBoardData_AR6320.bin` | ASCII | 0x1f78bd / 0x1f78d1 | `\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` @0x1f78a0 |
| `qwlan30.bin` | ASCII | 0x1f78f5 / 0x1f78fc | `\SystemRoot\System32\DRIVERS\qwlan30.bin` @0x1f78d8 |
| `bdwlan30.bin` | ASCII | 0x1f7925 / 0x1f792d | `\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908 |
| `%swlfw_cal_%02d.bin` | UTF-16LE | 0x1cdc80 / 0x1cdc9e | format pattern (`%02d` runtime var) |

Hardcoded-path runs verbatim (contiguous block 0x1f7870–0x1f7931,
WIFI5CTX1 §1-§2 neighbours included): the 4 runs above, preceded by
`` `BoarddataFileName registry exist failed,  get from DPP` ``
@0x1f7838 and `%s: no Board data file defined` @0x1f7818; followed by
`%s: Eeprom memory allocation failed` @0x1f7938. No `%s` inside any
of the 4 literal paths.

Config windows (FWFileName/DBFileName/BoardData — live offsets,
BOARDDATA1/MACLOC1/DATAMSCDB1/FWFILENAME1 runs re-verified):

- Token census CI: `FWFileName` ASCII ×2 `[0x1f6531,0x1f6561]` +
  UTF16 ×1 `@0x1df870`; `DBFileName` ASCII ×2 `[0x1f66e1,0x1f6711]` +
  UTF16 ×1 `@0x1df948`; `BoardDataFileName` ASCII ×2
  `[0x1f65dd,0x1f7838]` + UTF16 ×1 `@0x1df8c8`;
  `BoardDataFilePath` ASCII ×1 `@0x1f65a5` + UTF16 ×1 `@0x1df8f0`;
  `BoardDataCtlFileName` UTF16 ×1 `@0x1df888`; `MacLocation`
  ASCII ×3 `[0x1f6615,0x1f6664,0x1f668c]` + UTF16 ×1 `@0x1df930`.
- UTF16 key-name sequence (whole runs): `NaNMaxReqs` @0x1df858,
  `FWFileName` @0x1df870, `BoardDataCtlFileName` @0x1df888, bare
  ASCII `bdwlctl.bin` @0x1df8b8, `BoardDataFileName` @0x1df8c8,
  `BoardDataFilePath` @0x1df8f0, `LoadDppBDF` @0x1df918,
  `MacLocation` @0x1df930, `DBFileName` @0x1df948, bare ASCII
  `data.msc` @0x1df960, `D3TimingOpEnable` @0x1df970.
- ASCII field logs: `%s: scn->FWFileName add default PATH %s`
  @0x1f6528; `%s: scn->FWFileName path+nameFromRegKey %s` @0x1f6558;
  `%s: len=%d pMpRegParameters->BoardDataFilePath %s` @0x1f6588;
  `->BoardDataFileName` @0x1f65c0; `->MacLocation` @0x1f65f8;
  `%s: boarddata_Path+Name %s` @0x1f6628; `macaddress.txt` @0x1f6648;
  `%s: scn->DBFileName add default PATH %s` @0x1f66d8;
  `%s: scn->DBFileName path+nameFromRegKey %s` @0x1f6708.
- Bare default prefix: `\SystemRoot\System32\drivers\` @0x1f6508
  (trailing `\`, no filename), beside UTF16 `IoGetDriverDirectory`
  @0x1f64d8 and the two `scn->FWFileName` logs above.
- BDF patterns: UTF16 `%sbdwlanu.b%s` @0x1cdf18, `%sbdwlan.b%s`
  @0x1cdf38, beside ASCII `no dpp bdf, try OS folder` @0x1cded8,
  `%s: BDF file : %ls ` @0x1cdf58. Neither contains a literal
  `.bin` (`.b` + `%s` only).
- DB patterns: UTF16 `%sData.msc` @0x206078, beside ASCII
  `%s: ZwCreateFile failed Status = 0x%X, trying to read default db file`
  @0x206030, `%s: DB file : %ls ` @0x206090; log
  `%s: Data.msc Version %d doesn't match with Firmware version %d`
  @0x206410.

## 2. INF supply — 2 primary INFs (UTF-16 decode, verbatim)

`qcwlan7150.inf` 28484 B sha
`2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe`
(344 lines); `qcsubsys7150.inf` 41340 B sha
`e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab`
(509 lines). MATCH WIFI18STAGE1 anchors.

### qcwlan7150.inf — every firmware-class row

| Lines | Verbatim |
|---|---|
| :47, :72 | `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles` |
| :97 | `HKR,, Local,, %13%\WLANMDSP.MBN` |
| :121 | `wlanmdsp.mbn = 1,` ([SourceDisksFiles] @119) |
| :124 | `data.msc   = 1,` |
| :125 | `bdwlan.bin = 1,` (control, WLANBININF1 §2) |
| :136 | `QcWlan.CopyFiles = 13` ([DestinationDirs] @135) |
| :137 | `bdwlanFiles      = 13` |
| :138 | `WlanFWFiles      = 13` |
| :141 | `qcwlan7150.sys,,, 2` ([QcWlan.CopyFiles] @140) |
| :145 | `wlanmdsp.mbn` ([WlanFWFiles] @143) |
| :150 | `data.msc` ([bdwlanFiles] @148) |
| :151 | `bdwlan.bin` (control) |
| :57, :78 | `AddService = qcwlan, 2, QcWlan.Service, QcWlan.EventLog` |
| :165 | `ServiceBinary  = %13%\qcwlan7150.sys` ([QcWlan.Service] @160) |

Complete `.bin/.mbn/.dat/.msc` line set in this INF = :97/:121/:124/
:125/:145/:150/:151 only. The 12 literal `.bin` names: CI ×0 here
(and ×0 in qcsubsys INF below; ×0/0/0/0 over the 4-INF
WLANBININF1 scope). No other DIRID rows: DIRID `13` ×3 (:136-138).

### qcsubsys7150.inf — firmware, mapping, service rows

| Lines | Verbatim |
|---|---|
| :23 | `Drivers_Dir = 13` ([DestinationDirs] @22; sole DIRID row) |
| :29-30 | `qcsubsys7150.sys   = 1` / `qcsubsysti7150.sys = 1` ([SourceDisksFiles] @28; firmware-class `.bin/.mbn/.dat/.msc` rows ×0) |
| :84,:92,:100,:108,:129,:137,:145 | `CopyFiles   = Drivers_Dir` ×7 |
| :184-185 | `qcsubsys7150.sys` / `qcsubsysti7150.sys` ([Drivers_Dir] @183) |
| :134/:142/:150 | `AddReg = SUBSYSACL, AMSS_Children_MSM, WLAN_Hashmapping, AMSS_PDInfo` (+ MQBI/APQ_A variants) |
| :190-191 | `HKR, PDInfo\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%` / `HKR, PDInfo\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%` |
| :440/:447 | `ServiceBinary = %13%\qcsubsysti7150.sys` / `ServiceBinary = %13%\qcsubsys7150.sys` |
| :461 | `KmdfService = qcsubsys, SUBSYS_wdfsect` |
| :465-466 | `[WLAN_Hashmapping]` / `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` |
| :506-507 | `GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"` / `WLAN_PD_NAME  = "msm/modem/wlan_pd"` |

Service bind lines `AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%,
SUBSYS_TI_Service_Inst` / `…SUBSYS_Service_Inst` ×9
(:117/:120/:123/:126/:166/:169/:172/:175/:178). `Local` key token ×0
in this INF (WIFI17HASHBLOCK1); sole firmware-class line is :466.

Context (outside primary 2-INF scope, bind only):
`qcpil7150.inf` (`Drivers/SOC/HexagonLoader/`, 12706 B) :30
`qcpil7150.sys   = 1`, :47 `CopyFiles   = Drivers_Dir`, :57
`qcpil7150.sys`, :119 `AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst`,
:129 `ServiceBinary  = %13%\qcpil7150.sys`, :133
`KmdfService = qcPILC, PIL_wdfsect`; `qcpilEXT7150.inf` has no
AddService/ServiceBinary row (catalog only :20).

## 3. Disk supply hunt — scoped name walk

Method: recursive `os.walk`, basename CI exact per demanded name,
name-only (no content scan). Primary scope = BINHUNT13 4 dirs:

| Scope dir | Files (live) |
|---|---|
| `vendor/drivers/Drivers/WLAN/` | 6 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/` | 4 |
| `vendor/drivers/Extensions/HexagonLoader/` | 2 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/` | 4 |
| **Total** | **16** |

Secondary scope (census-time): project root excl `.git`,
32692 files walked (incl. scratch census present then; harness does
not pin this total). Results identical on the demanded set: the 12
literal `.bin` + format literal ×0 project-wide; the 3 found names
also appear once each as byte-identical duplicates under
`tmp/phase-drivers2/moorea-pristine/Drivers/WLAN/` (same sha, not
primary staged supply). Other `.bin`×23/`.mbn`×22-suffix files exist
project-wide but none matches a demanded name.

Per demanded name (primary scope; FOUND = staged path):

| Name | Disk result |
|---|---|
| 12 literal `.bin` (rows §5) | ×0 — NOT-ON-DISK (scoped) |
| `%swlfw_cal_%02d.bin` | ×0 literal (format, §5) |
| `wlanmdsp.mbn` | FOUND `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN` 3983056 B `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` |
| `bdwlan.bin` | FOUND `vendor/drivers/Drivers/WLAN/bdwlan.bin` 26328 B `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` |
| `Data.msc` | FOUND `vendor/drivers/Drivers/WLAN/Data.msc` 648168 B `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b` |

Archives: suffix/name walk project-wide for `.zip/.tar/.lz4/.tgz/.7z/.gz`
→ ×0 each, 0 archive-like names, so no member listing was possible
(method cap: name-listing only, no container opened). Content inside
other containers (e.g. `.img`/`.efi` suffix files) = UNSEARCHED.

## 4. Data.msc identity (re-verified head)

Staged `vendor/drivers/Drivers/WLAN/Data.msc` 648168 B, sha256
`cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b`
MATCH (WIFI18STAGE1 row 5 / DATAMSC1). First 3 lines verbatim
(line 3 keeps its trailing space):

```
VERSION:841122739

5,IIII,COEX_MWS_ANT_DIVERSITY: chnmsk completed Rx:0x%x, Tx:0x%x, Cal:%d, ReqId:%d 
```

Class: **debug-text** (DATAMSC1: ASCII text, `VERSION:841122739`
header + 11200 LF numbered WLAN debug-format lines; re-verified head
only here). Not evidenced calibration blob.

## 5. Reconciliation table (16 rows)

Driver offsets = §1 name-start/dot. INF = §2 CI census (primary 2
INFs; 4-INF scope agrees ×0 for the 12). Disk = §3 CI basename.

| # | Demanded name | Driver token evidence | INF row evidence | Disk evidence | Verdict |
|---|---|---|---|---|---|
| 1 | `bdwlctl.bin` | ASCII bare @0x1df8b8/0x1df8bf (in UTF16 key sequence §1) | ×0 | ×0/16, ×0 proj | MISSING |
| 2 | `codeswap.bin` | ASCII bare @0x1f74d0/0x1f74d8 | ×0 | ×0/16, ×0 proj | MISSING |
| 3 | `otp.bin` | ASCII bare @0x1f7630/0x1f7633 | ×0 | ×0/16, ×0 proj | MISSING |
| 4 | `otp_AR9888v1.bin` | ASCII bare @0x1f7638/0x1f7644 | ×0 | ×0/16, ×0 proj | MISSING |
| 5 | `otp_AR9888v2.bin` | ASCII bare @0x1f7650/0x1f765c | ×0 | ×0/16, ×0 proj | MISSING |
| 6 | `otp_AR6320.bin` | ASCII bare @0x1f7668/0x1f7672 | ×0 | ×0/16, ×0 proj | MISSING |
| 7 | `utf_4100016c.bin` | ASCII bare @0x1f7710/0x1f771c | ×0 | ×0/16, ×0 proj | MISSING |
| 8 | `utf.bin` | ASCII bare @0x1f7728/0x1f772b | ×0 | ×0/16, ×0 proj | MISSING |
| 9 | `qca61x4.bin` | `\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870 | ×0 | ×0/16, ×0 proj | MISSING |
| 10 | `fakeBoardData_AR6320.bin` | `\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` @0x1f78a0 | ×0 | ×0/16, ×0 proj | MISSING |
| 11 | `qwlan30.bin` | `\SystemRoot\System32\DRIVERS\qwlan30.bin` @0x1f78d8 | ×0 | ×0/16, ×0 proj | MISSING |
| 12 | `bdwlan30.bin` | `\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908 | ×0 | ×0/16, ×0 proj | MISSING |
| 13 | `%swlfw_cal_%02d.bin` | UTF16 pattern @0x1cdc80/0x1cdc9e | stem `wlfw_cal` ×0 | no literal possible | FORMAT-ONLY |
| 14 | `wlanmdsp.mbn` | sys `.mbn` ×0, `wlanmdsp` ×0/×0 | qcwlan :121/:145 DIRID13, :97 `Local %13%\WLANMDSP.MBN`; qcsubsys :466 `Remote \rfs\…\wlanmdsp.mbn` | FOUND staged (upper-case name) | FOUND |
| 15 | `bdwlan.bin` | literal ×0; pattern `%sbdwlan.b%s` @0x1cdf38 (+`%sbdwlanu.b%s` @0x1cdf18) | qcwlan :125/:151 DIRID13 `bdwlanFiles = 13` | FOUND staged | FOUND |
| 16 | `Data.msc` | `data.msc` @0x1df960, `Data.msc` log @0x206410, `%sData.msc` @0x206078 | qcwlan `data.msc` :124/:150 DIRID13 (case differs) | FOUND staged `Data.msc` (debug-text §4) | FOUND |

Row 14 divergence by design-of-evidence: local DIRID13 dest and
Remote RFS dest both evidenced; no sys string joins them.
`regdb.bin` (WIFI18 row 4) has no driver token in §1 (`.bin` census
has no `regdb` name) — not a demanded row here.

## 6. Loader-path conclusion (quoted runs only)

Three constructions are evidenced; nothing else is claimed:

1. **Hardcoded literal** — complete paths, no format specifier:
   `\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870,
   `\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` @0x1f78a0,
   `\SystemRoot\System32\DRIVERS\qwlan30.bin` @0x1f78d8,
   `\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908.
   All 4 names MISSING on disk and in INFs (§5 rows 9-12).
2. **Prefix/`%s`-pattern composition** — bare prefix
   `\SystemRoot\System32\drivers\` @0x1f6508 beside
   `%s: scn->FWFileName add default PATH %s` /
   `path+nameFromRegKey %s` and the `scn->DBFileName` pair (§1);
   patterns `%sbdwlan.b%s` @0x1cdf38, `%sbdwlanu.b%s` @0x1cdf18,
   `%sData.msc` @0x206078, `%swlfw_cal_%02d.bin` @0x1cdc80.
   `%s`/`%02d` expand at runtime (unenumerable strings-only);
   no literal `bdwlan.bin`/`wlanmdsp` value exists in sys.
3. **INF install/mapping** — DIRID `13` rows (qcwlan :136-138,
   qcsubsys :23 `Drivers_Dir = 13`; `%13%` = `Windows\System32\drivers`
   per WIFI6INF1/WIFI18STAGE1 cited) install `wlanmdsp.mbn`/
   `bdwlan.bin`/`data.msc` and the `.sys` binaries; qcwlan :97
   `Local,, %13%\WLANMDSP.MBN` vs qcsubsys :466
   `Remote \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`
   (`Local` key ×0 in qcsubsys INF). Bind chain evidenced:
   `AddService = qcwlan` (:57/:78) → `ServiceBinary %13%\qcwlan7150.sys`
   (:165); `AddService = qcsubsys` ×9 → `ServiceBinary %13%\qcsubsys7150.sys`
   (:447, TI :440); PIL context `AddService = qcPILC` (qcpil :119).

For the 8 bare names (rows 1-8) no path construction is evidenced
in sys at all — bare runs only, no prefix run attached.

## 7. Gaps

- A driver string does not prove runtime demand/selection/branch
  (no disassembly in scope): bare rows 1-8 may be table entries
  for other hardware; hardcoded rows 9-12 may never execute on A71.
- Format expansions (`%swlfw_cal_%02d.bin`, `%sbdwlan.b%s`,
  `%sData.msc` prefixes) are not enumerable from strings alone.
- Disk absence is name-walk scoped (16-file staged + project
  filesystem names); container contents UNSEARCHED (§3), and
  runtime-created/generated files cannot be excluded strings-only.
- `%13%`/DIRID13 resolution and Remote-vs-Local runtime join are
  cited INF semantics, not live-OS proven in this lane.
- `.dat` ×2 are `.data` section-name false positives (§1);
  `.txt` tokens (`macaddress.txt` etc.) are outside the tasked
  extension set and carry no row here.

## 8. Harness

`scripts/test-wifilane1.py` (stdlib only, `nice -n 10`, ≤60s):
live sys sha/size pin; independent re-extract of `.bin/.mbn/.dat/.msc`
ASCII+UTF16 census (exact dot offsets, names, `.data` false-positive
runs, hardcoded runs @0x1f7870-0x1f7908, token offsets §1);
INF verbatim line pins (§2 indices both INFs) + 12-name CI ×0 in
4 scope INFs + `bdwlan.bin` control; 4-dir walk exact 16 files +
project name walk (12 missing ×0, 3 found staged sha/size,
archive suffixes ×0); `Data.msc` sha + first-3-lines exact;
audit tokens (verdict, shas, offsets, names). `--seed` copies this
audit into `tmp/phase-wifilane/`, flips `WIFILANE1-RECONCILED` →
`WIFILANE1-ZZZZZZZ-RECONCILED` in the copy → token check must FAIL
rc1 (expected). Scratch removed on exit in all modes; normal mode
asserts scratch absent.
Logs: `logs/phase-wifilane1-census.log` (pre-parse census, read-only),
`logs/phase-wifilane1-harness.log` (PASS rc0),
`logs/phase-wifilane1-seed.log` (FAIL rc1, expected),
`logs/phase-wifilane1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
