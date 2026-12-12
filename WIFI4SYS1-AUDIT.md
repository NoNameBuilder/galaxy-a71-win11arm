# WIFI4SYS1 audit — strings census of staged wifi driver binaries (phase-wifi4sys1)

Lane WIFI4SYS1. Strings census only. No builds, no device, no network,
no QEMU, no disassemblers. Python stdlib strings extraction only
(`nice -n 10`, ≤45s). Evidence read first: `WIFI3-AUDIT.md` (NOT-ON-DISK
verdicts, 264393-file scope, staged WLANMDSP/bdwlan shas, variant
unproven), `WIFI1-AUDIT.md` (sys-hardcoded `bdwlan30` evidence, INF binds
`QCOM142B`/qcsubsys child), `WIFI2-AUDIT.md` (staged tree paths, sys
tokens). Harness: `scripts/test-wifi4sys1.py`. Logs:
`logs/phase-wifi4sys1-*.log`. Scratch only `tmp/phase-wifi4sys1/`
(census script + seed copy, removed after, verified absent). Staged
files read-only; sha256 spot-checked before (census log) and after
(harness log) — identical.

## Verdict (answer first)

**Mixed per-file table** (no single enum fits both missing files):

| Missing file | Verdict per binary evidence | Basis (1 line) |
|---|---|---|
| `bdwlan30.bin` | **HARDCODED-ONLY** → `WIFI4SYS-HARDFAIL-EVIDENCE` for the exact-name path | Exact `\SystemRoot\System32\DRIVERS\bdwlan30.bin` ×1 in `qcwlan7150.sys`; zero fallback/default/generic token within ±40 chars of any firmware string; sole `fallback` string in the binary is unrelated (below). A second constructed-name path exists (`%sbdwlan.b%s` patterns) but its resolution to the staged generic `bdwlan.bin` on A71 is **unproven** (string adjacency only, no disassembly per caps). |
| `regdb.bin` | **NO-TOKEN** (`FALLBACK-TOKENS-PRESENT` does not apply; no name, no fallback needed) | `regdb` count 0 in all 6 scanned binaries and all checked INFs. Load path elsewhere: Android/hakios QMI lane (WIFI2 §4). Missing `regdb.bin` is **not** hardfail evidence from the Windows binaries. |
| `WLANMDSP.MBN` (present, control case) | **NO-TOKEN** in binaries; load path INF-registry (named) | Name 0 in all 6 binaries; path driven by `WlanPathMapping` registry token + INF lines (§4). File present on disk anyway (WIFI3 row 1). |

## 1. Target binaries — found/missing per quoted path

Quoted in WIFI1/WIFI3 audits: `qcwlan7150.sys` is the only wifi
`.sys` named as a binary (WIFI1 §3/§6, WIFI2 §3). Chain binaries named
in WIFI1 §4/§7 (`qcsubsys`, `qcpil`, TFTP) were scanned as adjuncts —
all six live paths checked:

| # | Path | Status | Size B | sha256 (before = after) |
|---|---|---|---|---|
| 1 | `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | FOUND (quoted) | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` |
| 2 | `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys` | FOUND (adjunct) | 784600 | `ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb` |
| 3 | `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys` | FOUND (adjunct) | 783752 | `6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047` |
| 4 | `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys` | FOUND (adjunct) | 180496 | `5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826` |
| 5 | `vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe` | FOUND (adjunct) | 151800 | `6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81` |
| 6 | `vendor/drivers/Drivers/SOC/Transports/QcTftpKmdf.sys` | FOUND (adjunct) | 251608 | `6f908cd04f7337ff7f869ab0a006214bbf21e82232ba55279e8572473dd6ad32` |

No quoted binary path is missing (6 found / 0 missing). Firmware files
`vendor/drivers/Drivers/WLAN/bdwlan30.bin` and `.../regdb.bin` remain
MISSING (WIFI3 NOT-ON-DISK, re-confirmed by harness spot-absence).
Method: printable ASCII strings ≥4 chars (`[\x20-\x7e]{4,}`) + UTF-16LE
strings ≥4 chars (`(?:[\x20-\x7e]\x00){4,}`), stdlib `re`. Counts below
are case-insensitive substring hits over the extracted string list.
Full census: `logs/phase-wifi4sys1-census.log`.

## 2. Token census per binary

| Binary | strings | bdwlan | bdwlan30 | regdb | wlanmdsp | .mbn | .bin | fallback | default | generic |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qcwlan7150.sys` | 21059 | 3 | 1 | 0 | 0 | 0 | 13 | 1 | 62 | 1 |
| `qcsubsys7150.sys` | 4518 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| `qcsubsysti7150.sys` | 4492 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 |
| `qcpil7150.sys` | 1392 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `QcSkExt7150.exe` | 1294 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `QcTftpKmdf.sys` | 1938 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |

Load-path tokens: `WlanPathMapping` — qcsubsys7150.sys ×1 (U
`0x36cd0`), qcsubsysti7150.sys ×1 (U `0x36b50`), all others ×0.
`WCNSS` — qcpil7150.sys ×1 (A `0x1cfb8`), qcsubsys7150.sys ×3 (vote/
event enum strings), qcsubsysti7150.sys ×3, qcwlan7150.sys ×1
(version-log string `0x189cf0`), QcSkExt/TFTP ×0.

`.bin` names in `qcwlan7150.sys` (count=13, one line, name@offset):
`%swlfw_cal_%02d.bin`@0x1cdc80 U; `bdwlctl.bin`@0x1df8b8 A;
`codeswap.bin`@0x1f74d0 A; `otp.bin`@0x1f7630 A; `otp_AR9888v1.bin`@0x1f7638 A;
`otp_AR9888v2.bin`@0x1f7650 A; `otp_AR6320.bin`@0x1f7668 A;
`utf_4100016c.bin`@0x1f7710 A; `utf.bin`@0x1f7728 A;
`\SystemRoot\System32\drivers\qca61x4.bin`@0x1f7870 A;
`\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin`@0x1f78a0 A;
`\SystemRoot\System32\DRIVERS\qwlan30.bin`@0x1f78d8 A;
`\SystemRoot\System32\DRIVERS\bdwlan30.bin`@0x1f7908 A.
No generic `bdwlan.bin` string exists in either encoding (WIFI2 §3
reproduced). `.mbn` names exist only in the two qcsubsys binaries
(count=4 each: `qcdsp1v2.MBN`, `qcdsp2.MBN`, `qcadsp.mbn`, `qccdsp.mbn`
— DSP images, not WLAN). No other binary contains any `.bin`/`.mbn`
firmware string.

## 3. Quoted strings (binary + offset; adjacency only — not control flow)

`qcwlan7150.sys`:
- `0x1cdf18 U '%sbdwlanu.b%s'`
- `0x1cdf38 U '%sbdwlan.b%s'`
- `0x1f7908 A '\SystemRoot\System32\DRIVERS\bdwlan30.bin'`
- `0x1cded8 A 'no dpp bdf, try OS folder'` (neighbour strings: `0x1cdeb8 A '%s: Try BDF file fail : %ls '`, `0x1cdef8 U '%02X'`, `0x1cdf58 A '%s: BDF file : %ls '`, `0x1cdf70 A '%s: Fail to open BDF file'`)
- `0x1f7838 A 'BoarddataFileName registry exist failed,  get from DPP'`
- `0x1f78d8 A '\SystemRoot\System32\DRIVERS\qwlan30.bin'`
- `0x1be390 A 'total weight is greater than %d fallback to default values'` — the binary's only `fallback` string; 63728 B from the nearest firmware string; ROC-weight context, not firmware loading.
- `0x200c70 A 'COEX_GENERIC_ERROR'` — the binary's only `generic` string; coexistence-error enum, not a firmware fallback.
- `0x1ce2a0 A '%s, no cal data, send default'` — nearest `default` string to the BDF block; cal-data path, not board-data selection.

Raw ±40-char context around each of the three `bdwlan` hits (census
log `CTX40` lines) contains only `%02X`/`in` fragments, `%s: BDF file`
log text, `qwlan30.bin`, and `%s: Eeprom memory allocation fail` — no
`fallback`/`default`/`generic` token in any ±40-char window.
`default` count=62 in this binary is generic config/channel/ROC text
(e.g. registry-default log lines); none sits within ±40 chars of a
firmware name. The constructed patterns `%sbdwlan.b%s` /
`%sbdwlanu.b%s` with adjacent `%02X` and `no dpp bdf, try OS folder`
show a *pattern-construction* BDF path exists in-string-table —
whether any A71 execution resolves it to the staged generic
`bdwlan.bin` cannot be shown or excluded by strings alone (WIFI2 §3
variant verdict NO stands).

Adjunct binaries:
- `qcsubsys7150.sys 0x36cd0 U 'WlanPathMapping'`; `0x36d58 A 'msm/modem/wlan_pd'`; `0x37550 A '[HLOS] Fatal error: Wlan firmware path is not found during restart request'`
- `qcpil7150.sys 0x1cfb8 A 'WCNSS'`
- `QcTftpKmdf.sys 0x1f47f A 'CGeneric'`; `default`×2 are `imp_WppRecorder*Default*` imports — tracing symbols, not firmware.
- `QcSkExt7150.exe`: zero hits for every token in §2.

## 4. INF cross-check (UTF-16LE, staged entries quoted in WIFI1)

- `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` (28484 B): `:47` and
  `:72` `CopyFiles = QcWlan.CopyFiles, bdwlanFiles, WlanFWFiles`;
  `:97` `HKR,, Local,, %13%\WLANMDSP.MBN`; `:121` `wlanmdsp.mbn = 1,`;
  `:125` `bdwlan.bin = 1,`; `:148` `[bdwlanFiles]`; `:151` `bdwlan.bin`.
  Counts: `bdwlan30`=0, `regdb`=0, `bdwlan.bin`=2, `wlanmdsp`=3.
- `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`:
  `:466` `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`.
  Counts: `bdwlan30`=0, `regdb`=0, `wlanmdsp`=1.
- `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf`: `:51`
  `HKR, SubsystemLoad\WCNSS, MemoryReservation, %REG_DWORD%, 0x00180000`
  (+`:44` MemoryAlignment). Counts: `bdwlan30`=0, `regdb`=0, `bdwlan.bin`=0.
- `qcpil7150.inf` / `QcTftpKmdf.inf`: `bdwlan`/`regdb`/`wlanmdsp` all 0.

No INF stages `bdwlan30.bin` or `regdb.bin`; the only staged board-data
file is generic `bdwlan.bin` (WIFI1 §3, WIFI2 §1 reproduced exactly).
`WLANMDSP.MBN` staging is INF-driven (`Local` `:97` + `WlanPathMapping`
Remote `:466`), matching the NO-TOKEN binary result: the name lives in
INF/registry, not in sys strings.

## 5. Per-file verdicts

| File | Verdict | Evidence |
|---|---|---|
| `bdwlan30.bin` | **HARDCODED-ONLY** | Single exact path ×1 (`qcwlan7150.sys` A `0x1f7908`); no fallback/default/generic token within ±40 chars of it or of the two pattern strings; binary-wide sole `fallback`/`generic` strings are unrelated (§3). Caveat: pattern path `%sbdwlan.b%s` + `no dpp bdf, try OS folder` exists in the same binary — if A71 execution takes that path *and* resolves it to generic `bdwlan.bin`, the hardcode never fires. Strings alone prove neither branch; no disassembly per caps. Exact-name path = hard fail if taken. |
| `regdb.bin` | **NO-TOKEN** | `regdb` ×0 in 6/6 binaries, 0 in all checked INFs. Named load path elsewhere: hakios/Android `.regdb` QMI send (WIFI2 §4). Windows driver shows no demand for the file; whether its regulatory DB is embedded remains unproven, but no binary evidence makes the absence fatal. |
| `WLANMDSP.MBN` | **NO-TOKEN** (control) | `wlanmdsp` ×0 in 6/6 binaries; load path named in INF registry (`WlanPathMapping` token in qcsubsys sys ×2 variants + INF `:466`) and `Local %13%` mapping (qcwlan INF `:97`), served via TFTP RFS (WIFI1 §4). Demonstrates NO-TOKEN ≠ missing-file problem — same shape as `regdb.bin`. |

Overall lane verdict: **mixed per-file table** above (`bdwlan30.bin`
HARDCODED-ONLY/hardfail-evidence for the exact path; `regdb.bin`
NO-TOKEN). WIFI3's NOT-ON-DISK census is unchanged; the only new fact
is that the Windows binaries themselves demand `bdwlan30.bin` by exact
name once, offer an unproven pattern alternative, and never name
`regdb.bin` at all.

## 6. Harness

`scripts/test-wifi4sys1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live re-extraction (ASCII+UTF-16LE strings) from all 6 cited binaries;
asserts exact token counts + the three `bdwlan` offsets + sha256/sizes
(before-census values — a mismatch proves staged-file drift); INF
counts/lines; spot-absence of `bdwlan30.bin`/`regdb.bin` in the staged
WLAN dir; this audit's tokens (verdict table rows, all six sha256s).
`--seed` copies this audit into `tmp/phase-wifi4sys1/`, flips the
`bdwlan count=3` token to a wrong count in the copy → token check must
FAIL rc1 (expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi4sys1-census.log`,
`logs/phase-wifi4sys1-harness.log` (PASS rc0),
`logs/phase-wifi4sys1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi4sys1-harness-postcleanup.log` (PASS rc0 after cleanup).
