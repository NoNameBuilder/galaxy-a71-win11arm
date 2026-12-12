# WIFI7PIL1 audit — PIL load-path context census (phase-wifi7pil1)

Lane WIFI7PIL1. Python stdlib strings/INF parse only (`nice -n 10`, ≤45s).
No builds, no device, no network, no QEMU, no disassemblers. Staged files
read-only (sha256 spot-checked in census + harness, identical). Scratch
only `tmp/phase-wifi7pil1/` (seed copy, removed, verified absent).
Evidence read first: `WIFI6INF1-AUDIT.md` (INF dests DIRID13 `%13%`:
`wlanmdsp.mbn`, `bdwlan.bin`; `qcpil7150.inf` :119/:129 service lines;
qcpilEXT registry-only), `WIFI4SYS1-AUDIT.md` (6 binaries scanned;
`qcpil7150.sys` 180496 B sha `5d760a69…`, `QcSkExt7150.exe` 151800 B sha
`6a0a2d71…`; `.mbn`/`wlanmdsp` ×0 in both, `WCNSS` ×1 sys @`0x1cfb8`),
`WIFI1-AUDIT.md` (§4 qcsubsys→PIL-TZ→MPSS `wlanmdsp.mbn` load unproven).
Harness: `scripts/test-wifi7pil1.py`. Logs: `logs/phase-wifi7pil1-*.log`.

## Verdict (answer first)

**WIFI7PIL-NO-LITERAL** (per binary, table §3). Neither scanned binary
contains a full `wlanmdsp.mbn` filename literal in either encoding
(`wlanmdsp`/`WLANMDSP`/`.mbn`/`VedPil` all ×0 string-hits). What exists
is PIL-TZ *mechanism* evidence in FRAGMENT-OR-FORMAT class: `for image %s`
+ `TZ processor ID: %d` format strings (sys) and `TZ_PIL_*_ID(0x%llx)` /
`for proc 0x%llx` SMC strings (exe) — the image/proc names are format
parameters (`%s`, `%d`, `0x%llx`), never literals. The filename itself
lives only in INFs/registry (`%13%\WLANMDSP.MBN` local,
`\rfs\msm\mpss\...\wlanmdsp.mbn` remote, WIFI6INF1 §2/§4). No distinct
`qcpilEXT7150` binary exists (MISSING, §2).

## 1. INF service evidence (quoted exact, UTF-16LE live)

| INF (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | 12706 | `e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc` |
| `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` | 4360 | `5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` |

`qcpil7150.inf` — PIL service, all ×1 (line numbers live):

```
:119 AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst
:122 [PIL_Service_Inst]
:123 DisplayName    = %PIL.SVCDESC%
:124 ServiceType    = 1               ; SERVICE_KERNEL_DRIVER
:125 StartType      = 3               ; SERVICE_DEMAND_START(3)
:126 ErrorControl   = 1               ; SERVICE_ERROR_NORMAL
:127 LoadOrderGroup = Base            ; First of all driver groups to load
:128 Tag            = 1               ; First to load within the "Base" driver group
:129 ServiceBinary  = %13%\qcpil7150.sys
:133 KmdfService = qcPILC, PIL_wdfsect
```

Dependencies: **no** `Dependencies =` line in this INF (ordering is
`LoadOrderGroup = Base` + `Tag = 1` only). No fw filename anywhere.

`qcpilEXT7150.inf` — **no service at all**: no `AddService`, no
`ServiceBinary`, no `StartType`, no `CopyFiles` (extension/registry INF
only, class `Extension`, matches `ACPI\VEN_QCOM&DEV_14DF&SUBSYS_*`).
PIL-relevant lines (WCNSS reservation only, no filename):

```
:44  HKR, SubsystemLoad\WCNSS,  MemoryAlignment, %REG_DWORD%, 0x00100000
:51  HKR, SubsystemLoad\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000
```

`qcsubsys7150.inf` — **no PIL service entry there** (`qcPILC` /
`PIL_Service_Inst` ×0). Its two services are subsys-only: `AddService =
qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst` ×4 /
`..., SUBSYS_Service_Inst` ×5 →

```
:438 StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)
:440 ServiceBinary = %13%\qcsubsysti7150.sys
:447 ServiceBinary = %13%\qcsubsys7150.sys
```

No `Dependencies =` line in any of the 3 INFs (qcsubsys :494
`SSDD.DeviceDesc = "Qualcomm(R) Subsystem Dependency Device"` is a
Strings description, not a service dependency).

## 2. Binaries — found/missing + token counts

Counts = case-insensitive substring hits over extracted strings
(ASCII `[\x20-\x7e]{4,}` + UTF-16LE `(?:[\x20-\x7e]\x00){4,}`, WIFI4SYS1
method). Windows below = extracted strings with start offset in
`[center−128, center+128]`.

| Binary (staged path) | Status | Size B | sha256 | strings |
|---|---|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys` | FOUND | 180496 | `5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826` | 1392 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe` | FOUND (distinct file co-packaged in SOC HexagonLoader; installed by `qcpil7150.inf` `[Drivers_Dir]` per WIFI6INF1 §2) | 151800 | `6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81` | 1294 |
| `qcpilEXT7150.*` binary in `vendor/drivers/Extensions/HexagonLoader/` | **MISSING** — dir holds only `qcpilEXT7150.inf` + `qcpilext7150.cat`; no `.sys`/`.exe` | — | — | — |

Token counts (string-hits, counts first):

| Token (CI) | `qcpil7150.sys` | `QcSkExt7150.exe` |
|---|---:|---:|
| `PIL` | 21 | 62 |
| `VedPil` | 0 | 0 |
| `.mbn` | 0 | 0 |
| `WLANMDSP` / `wlanmdsp` | 0 | 0 |
| `TZ` | 5 | 38 |
| `SCM` | 0 | 1 (`0x117a0`, see §2 exe note) |
| `WCNSS` | 1 (`0x1cfb8`) | 0 |

`VedPil` note: exact CI token ×0 in both encodings, both binaries.
Substring `ved` hits are `Received`/`reserved` false positives (e.g. sys
`0x25e88 …interface arrival notification`, exe `0x11c18 INFO: Received SMC…`)
— no `VedPil` interface/name string exists in either binary.

### 2a. `qcpil7150.sys` windows (±128B, quoted runs)

Window @`0x25f18` (PIL-TZ cluster; TZ **present**, SCM/mbn/wlanmdsp absent):

```
0x25ed0 A 'PIL: Received GUID_TREE_SK_INTERFACE interface removal notification'
0x25f18 A 'PIL-TZ Interface published'
0x25f38 A 'Tree Io-Target open failed, PIL-TZ Interface revoked.'
0x25f70 A 'PIL-TZ Interface revoked.'
```

Same cluster, strings just below window start (offsets live):
`0x25e30 U '\Device\PIL'`, `0x25e48 U '\DosDevices\PIL'`,
`0x25e68 U 'SubsystemLoad'`, `0x25e88 A 'PIL: Received GUID_TREE_SK_INTERFACE interface arrival notification'`.
TZ string-hits here are the 3 PIL-TZ lines above; the other 2 TZ hits
sit in the format cluster below.

Window @`0x1bb80` (PILConfig; TZ/SCM/mbn absent):

```
0x1bb30 U 'IMEM'
0x1bb50 U 'PGCM'
0x1bb80 U 'PILConfig'
0x1bb98 U 'DoNotReturnMemoryToHLOS'
0x1bbe8 U 'BaseAddress'
0x1bc00 U 'CryptoClockEnableMask'
```

Format cluster @`0x1ac00` (image-name formats; this is the load-path
evidence — name is `%s`, proc is `%d`, no literal):

```
0x1abb0 A '%s: Error: Tree ELF image authentication failed with status 0x%X for image %s'
0x1ac00 A '%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'
0x1ac70 A '%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'
```

Adjacent `%s…for image %s` siblings (live, same shape):
`0x1ab48 A '%s: Error: Tree initialization for ELF file authentication failed with status 0x%X for image %s'`;
`0x1ace8 A '%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s'`.
Five `%s`-image format strings total; zero `wlanmdsp`/`.mbn`/`.bin`
string in the binary (`firmware` ×0, `.bin` ×0, `mdsp`/`mpss` ×0).

Remaining PIL string-hits (21 total) are source paths
(`0x1a6c0 A 'Z:\b\WP\pil\rel\10.5\sys\driver.c'` … `0x1bfb0 A '…\qcpil8180.pdb'`),
`0x1b8f0 A 'PIL_FILE_CONTEXT'` / `0x1b908 A 'PIL_DEVICE_CONTEXT'`,
`0x1a9d0 A 'Warning: (PIL SetCryptoClock) Setting cryptoclock with ACPI override value!'`,
version strings `0x26e18 U 'qcpil8180.sys'` — none names a loadable fw file.

Window @`0x1cfb8` (sole `WCNSS` hit; subsystem-name table, **not** in any
PIL ±128 window — nearest PIL string `0x1bfb0`, Δ`0x1008`; TZ/SCM absent):

```
0x1cf98 A 'MODEM'
0x1cfa8 A 'ADSP'
0x1cfb8 A 'WCNSS'
0x1cfc8 A 'VENUS'
0x1cfd8 A 'SLPI'
0x1cfe8 A 'GFXSUC'
0x1d008 A 'CDSP'
0x1d018 A 'SPSS'
```

### 2b. `QcSkExt7150.exe` windows (±128B, quoted runs)

Window @`0x11c18` (TZ_PIL cluster; TZ **present** in-window, SCM absent
in-window — sole SCM hit is @`0x117a0`, Δ`0x478` below nearest PIL string):

```
0x11bd0 A 'INFO: HYP_MEM_PROTECT_ASSIGN (0x%llx) successfully completed in SKExt.'
0x11c18 A 'INFO: Received SMC TZ_PIL_INIT_ID.'
0x11c40 A 'INFO: SMC Id TZ_PIL_INIT_ID(0x%llx) successfully completed in SKExt.'
0x11c90 A 'ERROR: SMC Id TZ_PIL_INIT_ID(0x%llx) failed with error code 0x%x.'
```

Window @`0x12510` (proc-as-parameter + call target):

```
0x124a0 A '%s: INFO: Deleting Node 0x%llx proc 0x%x'
0x124d0 A '%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).'
0x12510 A 'Received SMC TZ_PIL_INIT_ID for proc 0x%llx.'
0x12540 A 'call_pil_init_image_api_ns'
0x12560 A '%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown.'
```

Window @`0x18080` (PILSubsys API names; no filename, no TZ/SCM token):

```
0x18018 A '%s CPnonpxl check failed'
0x18038 A 'video_set_state'
0x18048 A '%s Init-and-start failed'
0x18068 A '%s Invalid state'
0x18080 A 'PILSubsys_bringUp'
0x18098 A '%s [%lx]'
0x180a8 A 'PILSubsys_tearDown'
0x180c0 A 'PILSubsys_setState'
0x180d8 A 'PILSubsys_memAssign'
0x180f0 A 'PILSourceNS_getData'
```

Binary-wide outside windows: `0x117a0 A '%s: ERROR: First SMC to SKExtension is not memory donate SMC from SCM driver.'`
(the sole `SCM` hit; not within ±128B of any PIL string);
`0x18198 A 'pil_init_image_api_ns'`; `0x18250 A 'pil_init_image_to_tz'`.
`firmware` ×3 hits are `GetSystemFirmwareTable` CSRT strings
(`0x12de0`/`0x12f50`/`0x19c28`), not fw filenames. Remaining PIL hits
(62 total) are the `TZ_PIL_*_ID` SMC log family + `pil_*_api_ns` names +
`Z:\b\WP\pil\…` source paths — proc/image always `0x%llx`/`%x` parameters.

## 3. Load-class per group (evidence quoted in §2)

Classes: **REQUESTS-FILENAME** = full literal filename requested;
**FRAGMENT-OR-FORMAT** = pieces/format parameters only;
**NO-TOKEN** = token absent. Groups split filename vs mechanism.

| Binary | Group | Class | Evidence |
|---|---|---|---|
| `qcpil7150.sys` | `wlanmdsp.mbn` filename literal | **NO-TOKEN** | `wlanmdsp`/`WLANMDSP`/`.mbn`/`VedPil` ×0 string-hits (§2); no window contains them |
| `qcpil7150.sys` | PIL-TZ load mechanism | **FRAGMENT-OR-FORMAT** | `for image %s` ×5, `TZ processor ID: %d` @`0x1ac00`/`0x1ac70`, `PIL-TZ Interface published` @`0x25f18`, `SubsystemLoad` U @`0x25e68`, isolated `WCNSS` fragment @`0x1cfb8`; TZ present in windows, SCM ×0 binary-wide |
| `QcSkExt7150.exe` | `wlanmdsp.mbn` filename literal | **NO-TOKEN** | same ×0 tokens (§2) |
| `QcSkExt7150.exe` | PIL-TZ/SMC mechanism | **FRAGMENT-OR-FORMAT** | `TZ_PIL_INIT_ID(0x%llx)` @`0x11c40`, `for proc 0x%llx` @`0x12510`, `pil_init_image_api_ns` @`0x18198`; TZ ×38 binary-wide, SCM ×1 @`0x117a0` but **not** in any PIL ±128 window (Δ`0x478`) |
| `qcpilEXT7150.*` (distinct binary) | any | **NO-TOKEN (MISSING file)** | Extensions dir = INF+CAT only; EXT INF has no CopyFiles/service (§1/§2) |

Net: the load path is **mechanism-evidenced, filename-literal-absent**.
Which image name fills `%s`/`0x%llx` at runtime (and whether qcsubsys
passes `wlanmdsp.mbn`/proc-WCNSS) cannot be shown by strings — that is
exactly WIFI1's unproven link, unchanged. The INF registry pair remains
the only place the literal filename exists (WIFI6INF1 §4).

## 4. Verdict

| Binary | Verdict |
|---|---|
| `qcpil7150.sys` | **WIFI7PIL-NO-LITERAL** |
| `QcSkExt7150.exe` (EXT-co-packaged distinct file) | **WIFI7PIL-NO-LITERAL** |
| `qcpilEXT7150.*` distinct binary | **WIFI7PIL-NO-LITERAL** (file MISSING; EXT INF registry-only) |

Overall lane verdict: **WIFI7PIL-NO-LITERAL**. `WIFI7PIL-LOADPATH-EVIDENCED`
would require a full `wlanmdsp.mbn` literal (REQUESTS-FILENAME) in at
least one PIL binary — ×0 in both, both encodings. PIL-TZ mechanism is
evidenced only as FRAGMENT-OR-FORMAT.

## 5. Harness

`scripts/test-wifi7pil1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
re-parse of all 3 INFs (size+sha pins, exact service lines incl.
`ServiceBinary  = %13%\qcpil7150.sys`, EXT no-service asserts, qcsubsys
service counts, `Dependencies` absent ×3); staged binary size+sha pins;
EXT-dir listing assert (INF+CAT only); live strings re-extraction
(string counts 1392/1294, token counts PIL/VedPil/.mbn/wlanmdsp/TZ/SCM/WCNSS,
exact offsets @`0x25f18`/`0x25e68`/`0x1cfb8`/`0x1ac00`/`0x11c18`/`0x117a0`/`0x18198`,
±128B window equality for the 3 quoted windows, SCM-not-in-PIL-window
Δ`0x478`); this audit's tokens (verdict, all 5 sha256s, service lines,
quoted strings). `--seed` copies this audit into `tmp/phase-wifi7pil1/`,
flips `qcpil7150.sys`→`qcpil7150.sss` in the copy → token check must
FAIL rc1 (expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi7pil1-census.log` (pre-parse hashes, read-only),
`logs/phase-wifi7pil1-harness.log` (PASS rc0),
`logs/phase-wifi7pil1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi7pil1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
