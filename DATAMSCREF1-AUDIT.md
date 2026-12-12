# DATAMSCREF1 audit — `Data.msc` filename references in staged wifi drivers/INFs (phase-datamscref1)

Lane DATAMSCREF1. Read-only, Python stdlib byte scan only, `nice -n 10`,
≤45s. No builds, no device, no network, no QEMU, no disassemblers.
Staged files read-only (sha spot-checked). Scratch only
`tmp/phase-datamscref1/` (seed copy, removed, verified absent).
Read first: `DATAMSCFMT1-AUDIT.md` (staged `Data.msc` 648168 B,
sha `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b`,
11200 LF lines, digit-lines 9861, wlan CI x1435),
`WIFI18STAGE1-AUDIT.md` (row 5: DIRID13 dest via `bdwlanFiles      = 13`
qcwlan7150.inf :137, CopyFiles entry `data.msc` :150),
`WIFI6INF1-AUDIT.md` (`bdwlanFiles` CopyFiles lines + 4 INF paths).
Harness: `scripts/test-datamscref1.py`. Logs: `logs/phase-datamscref1-*.log`.

Method: case-insensitive byte counts of `data.msc` ASCII and UTF-16LE
(lowercased bytes vs lowercased pat, non-overlapping `count`, offsets
by `find`). INF lines UTF-16LE decoded, 1-based. Sys windows ±64 B
around each hit.

## Verdict (answer first)

**DATAMSCREF-REFS-NAMED** — `Data.msc`/`data.msc` named in 2 files
only of 8 staged wifi INF/sys in scope: `qcwlan7150.inf` x2 (UTF-16LE,
lines 124, 150) and `qcwlan7150.sys` x3 (ASCII x2 @0x1df960,
@0x206414; UTF-16LE x1 @0x20607c). Other 6 files x0. Control:
inside `Data.msc` itself token x0 ASCII / x0 UTF-16LE — refs are
filenames in drivers, not self-content. No gaps in scope.

## 1. Scope enumeration (dirs quoted from WIFI6INF1 §1 / WIFI18STAGE1)

Dirs: `vendor/drivers/Drivers/WLAN/`,
`vendor/drivers/Drivers/Subsystems/CombinedSubsystem/`,
`vendor/drivers/Extensions/HexagonLoader/`,
`vendor/drivers/Drivers/SOC/HexagonLoader/`.
Files `*.inf`/`*.sys` under those dirs (recursive): 8 total, ≤30 so
no cap, no remainder.

| # | File (path order in dir) | Size B | sha256 spot |
|---|---|---|---|
| 1 | `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | 28484 | `2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe` MATCH WIFI6/WIFI18 |
| 2 | `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` MATCH WIFI6/WIFI18 |
| 3 | `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` MATCH WIFI6/WIFI18 |
| 4 | `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys` | 784600 | `ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb` MATCH WIFI18 |
| 5 | `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys` | 783752 | `6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047` live |
| 6 | `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` | 4360 | `5d7ddf99c18c01806873065518505d0d9755cc9883379fbd5274e4c102c4915a` MATCH WIFI6 |
| 7 | `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | 12706 | `e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc` MATCH WIFI6 |
| 8 | `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys` | 180496 | `5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826` live |

## 2. Census `Data.msc` CI per file (ASCII / UTF-16LE / total)

| File | ASCII | UTF-16LE | Total |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | 0 | 2 | 2 |
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2 | 1 | 3 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 0 | 0 | 0 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys` | 0 | 0 | 0 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys` | 0 | 0 | 0 |
| `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` | 0 | 0 | 0 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | 0 | 0 | 0 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys` | 0 | 0 | 0 |
| **Total named** | **2** | **3** | **5** |

### INF hits (verbatim path:line, ≤15; actual 2)

- `vendor/drivers/Drivers/WLAN/qcwlan7150.inf:124`: `data.msc   = 1,`
- `vendor/drivers/Drivers/WLAN/qcwlan7150.inf:150`: `data.msc`

### Sys hits (windows ±64B, ≤10/file; actual 3, all in one file, printable runs)

File `vendor/drivers/Drivers/WLAN/qcwlan7150.sys`:

- ASCII @`0x1df960`: window contains UTF-16LE neighbours `MacLocation`,
  `DBFileName` then NUL padding then plain `data.msc` then NULs then
  UTF-16LE `D3TimingOpenable`/`RxFullOf…` (non-printable collapsed).
- ASCII @`0x206414`: `%s: Data.msc Version %d doesn't match with Firmware version %d`
  (preceded by `%s: Diag not Initialized or freed!`).
- UTF-16LE @`0x20607c`: `%sData.msc` (preceded by ASCII
  `trying to read default db file`, followed by `%s: DB file : %ls`).

Count-only vs windows: 3/3 shown above, no truncation needed.

## 3. Self-reference control + DIRID13 re-quote

- Control file: `vendor/drivers/Drivers/WLAN/Data.msc`, 648168 B,
  sha256 `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b`
  MATCH DATAMSCFMT1. Token inside itself: ASCII x0, UTF-16LE x0,
  total x0. So INF/sys hits are filename references, not content echo
  (file is numbered debug text per DATAMSCFMT1, no header name).
- DIRID13 line for `data.msc`, live re-quoted from INF:
  `vendor/drivers/Drivers/WLAN/qcwlan7150.inf:137`: `bdwlanFiles      = 13`
  i.e. `[bdwlanFiles]` (entry :150) dest DIRID 13 / `%13%`. Matches
  WIFI18STAGE1 row 5 / WIFI6INF1 §2-3.

## 4. Harness

`scripts/test-datamscref1.py` (stdlib only, `nice -n 10`, ≤45s):
live enumeration of 4 dirs (8 files, exact relpaths); per-file
ASCII/UTF-16LE counts for all 8 (table above); INF lines 124/137/150
exact (`data.msc   = 1,`, `bdwlanFiles      = 13`, `data.msc`); sys
offsets ASCII [0x1df960, 0x206414] UTF-16LE [0x20607c] in
qcwlan7150.sys; `Data.msc` size/sha + self-count x0/x0; this audit's
tokens (verdict, sha, counts, lines, offsets). `--seed` copies this
audit into `tmp/phase-datamscref1/`, flips `DATAMSCREF-REFS-NAMED` ->
`DATAMSCREF-ZZZZZZZ-NAMED` in the copy -> token check must FAIL rc1
(expected). Scratch removed on exit in all modes; normal mode asserts
scratch absent. Logs: `logs/phase-datamscref1-harness.log` (PASS rc0),
`logs/phase-datamscref1-seed.log` (FAIL rc1, expected),
`logs/phase-datamscref1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
