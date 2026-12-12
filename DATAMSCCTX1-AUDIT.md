# DATAMSCCTX1 audit — `Data.msc` hit contexts in qcwlan7150.sys/.inf (phase-datamscctx1)

Lane DATAMSCCTX1. Read-only, Python stdlib strings only, `nice -n 10`,
<=30s. No builds, no device, no network, no QEMU, no disassemblers.
Staged sys/inf read-only (sha spot-checked). Scratch only
`tmp/phase-datamscctx1/` (seed copy, removed, verified absent).
Read first: `DATAMSCREF1-AUDIT.md` (paths, counts, offsets, DIRID13
:137), `DATAMSC1-AUDIT.md` (`Data.msc` itself = ASCII TEXT debug log,
`VERSION:841122739` header, numbered `%d`/`%x`/`%u` format lines — so
sys/inf hits below are filename/format references, not file content).
Harness: `scripts/test-datamscctx1.py`. Logs: `logs/phase-datamscctx1-*.log`.

Method: case-insensitive byte find (lowercased bytes vs lowercased
`data.msc`, ASCII and UTF-16LE) for hit relocation. Sys windows
±128 B per hit. Quoted runs = interior printable runs only (runs
touching a window edge are truncated and excluded): ASCII runs
0x20-0x7e len>=4, UTF-16LE runs of (printable,0x00) pairs >=4 chars.
INF lines UTF-16 decoded (BOM), 1-based. Total quoted sys runs 17
(<=25 cap).

## Verdict (answer first)

**DATAMSCCTX-CONTEXTS-NAMED** — live sys/inf size/sha MATCH
DATAMSCREF1 exactly (no mismatch headline). All 3 sys hits re-located
at audit offsets, no drift: ASCII @0x1df960 (bare `data.msc`, between
UTF-16 neighbours), ASCII @0x206414 (inside `%s: Data.msc Version %d
...` log format), UTF-16LE @0x20607c (inside UTF-16 `%sData.msc`, no
literal dir prefix; `%s` is the runtime prefix). No open-mode string
in any ±128 B window — only a `ZwCreateFile failed` log format beside
the UTF-16 hit. INF: `data.msc` named at :124 under `[SourceDisksFiles]`
and at :150 under `[bdwlanFiles]` (DIRID13 dest :137, CopyFiles link
:47). No gaps.

## 1. Identity spot + hit relocation vs DATAMSCREF1

| File | Size B (live) | sha256 (live) | vs DATAMSCREF1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |
| `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | 28484 | `2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe` | MATCH |

| File | Encoding | Audit offset | Live actual offset | Token case at hit |
|---|---|---|---|---|
| qcwlan7150.sys | ASCII #1 | 0x1df960 | 0x1df960 MATCH | `data.msc` |
| qcwlan7150.sys | ASCII #2 | 0x206414 | 0x206414 MATCH | `Data.msc` |
| qcwlan7150.sys | UTF-16LE | 0x20607c | 0x20607c MATCH | `Data.msc` |
| qcwlan7150.inf | UTF-16LE x2 | lines 124, 150 | lines 124, 150 MATCH (ASCII x0) | `data.msc` |

Sys = ASCII x2 + UTF-16LE x1 = 3 hits, offsets `[0x1df960, 0x206414]`
/ `[0x20607c]`, identical to DATAMSCREF1. Zero drift.

## 2. Sys windows ±128 B — interior runs with offsets (17 quoted)

Run offset = run start (token start differs where noted). `UTF16:`
prefix = UTF-16LE run, others ASCII. Verbatim.

### Hit ASCII @0x1df960 — bare filename, no dir/format prefix in run

| Run offset | Verbatim run |
|---|---|
| 0x1df8f0 | UTF16:`BoardDataFilePath` |
| 0x1df918 | UTF16:`LoadDppBDF` |
| 0x1df930 | UTF16:`MacLocation` |
| 0x1df948 | UTF16:`DBFileName` |
| 0x1df960 | `data.msc` |
| 0x1df970 | UTF16:`D3TimingOpEnable` |
| 0x1df998 | UTF16:`RxFullOffloadEnable` |
| 0x1df9c0 | UTF16:`enableDMAv3` |

Reading: token is the whole ASCII run `data.msc` (lowercase), NUL-padded,
sitting directly between UTF-16 `DBFileName` (preceding neighbour name)
and UTF-16 `D3TimingOpEnable` (following). `BoardDataFilePath` /
`LoadDppBDF` earlier in the same window give board/db-file context, but
there is **no path prefix, no `%s`, no open mode** in or beside this run
inside ±128 B — a bare default-value filename token.

### Hit ASCII @0x206414 — log format, `%s:` prefix, no path

| Run offset | Verbatim run |
|---|---|
| 0x2063a8 | `diag_fw_handler` |
| 0x2063b8 | `%s: Get NULL point message from FW` |
| 0x2063e0 | `%s: Diag not Initialized or freed!` |
| 0x206410 | `%s: Data.msc Version %d doesn't match with Firmware version %d` |

Reading: token `Data.msc` starts at 0x206414, i.e. +4 into the run at
0x206410. The `%s:` is a log-tag format placeholder, **not a directory
prefix**: the run is a version-mismatch message comparing `Data.msc`
version `%d` against firmware version `%d`. Preceding runs are `diag_fw`
log formats; no path, no open-mode string in window.

### Hit UTF-16LE @0x20607c — `%sData.msc`, runtime `%s` prefix, ZwCreateFile log

| Run offset | Verbatim run |
|---|---|
| 0x206010 | `dbglog_read_database` |
| 0x206030 | `%s: ZwCreateFile failed Status = 0x%X, trying to read default db file` |
| 0x206078 | UTF16:`%sData.msc` |
| 0x206090 | `%s: DB file : %ls ` |
| 0x2060a8 | `%s: read default db file failed Status = 0x%X` |

Reading: token `Data.msc` starts at 0x20607c, i.e. +4 (one UTF-16 `%s`)
into the wide run at 0x206078. The only prefix is **`%s` with no literal
directory characters in the string** — any directory/path must be
supplied by the `%s` argument at runtime. Immediate string neighbours:
preceding ASCII `dbglog_read_database` and the `ZwCreateFile failed ...
trying to read default db file` message; following `%s: DB file : %ls `
(format consuming the wide filename) and a read-default-db-file failure
message. **No literal open-mode string** (`r`/`rb`/`w`/flags) appears in
this window; file creation is only named (`ZwCreateFile`) in the log
format, its arguments are not strings here.

Window summary: 8 + 4 + 5 = 17 runs quoted, all interior.

## 3. INF context around the 2 UTF-16LE hits (<=6 contiguous lines per hit)

Chain links (verbatim): `:47` `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles`
installs the `[bdwlanFiles]` section; `:137` `bdwlanFiles      = 13`
(DIRID13 dest); `:119` `[SourceDisksFiles]` with `:116` `1 = %DiskId1%,,`
(source disk 1).

Hit :124, under `[SourceDisksFiles]` (:119) — source-disk naming:

```
121: wlanmdsp.mbn = 1,
122:
123:
124: data.msc   = 1,
125: bdwlan.bin = 1,
```

Hit :150, under `[bdwlanFiles]` (:148) — CopyFiles/dest naming:

```
148: [bdwlanFiles]
149:
150: data.msc
151: bdwlan.bin
```

So `data.msc` is declared on source disk 1 (:124) and installed via
`bdwlanFiles` (:150 -> :47 CopyFiles -> :137 DIRID 13). Full lines:
`vendor/drivers/Drivers/WLAN/qcwlan7150.inf:124`: `data.msc   = 1,`;
`vendor/drivers/Drivers/WLAN/qcwlan7150.inf:150`: `data.msc`;
`vendor/drivers/Drivers/WLAN/qcwlan7150.inf:137`: `bdwlanFiles      = 13`.

## 4. Harness

`scripts/test-datamscctx1.py` (stdlib only, `nice -n 10`, <=30s):
live size/sha of qcwlan7150.sys/.inf vs §1 tokens; CI re-location of
3 sys hits (ASCII `[0x1df960, 0x206414]`, UTF-16LE `[0x20607c]`) and
INF UTF-16 x2 / ASCII x0; ±128 B interior-run extraction asserted
exact (17 runs, offsets+text per §2); INF lines 47/116/119/124/137/
148/150/151 exact; this audit's tokens (verdict, both shas, offsets,
key runs, INF lines). `--seed` copies this audit into
`tmp/phase-datamscctx1/`, flips `DATAMSCCTX-CONTEXTS-NAMED` ->
`DATAMSCCTX-ZZZZZZZ-CONTEXTS-NAMED` in the copy -> token check must
FAIL rc1 (expected). Scratch removed on exit in all modes; normal
mode asserts scratch absent. Logs: `logs/phase-datamscctx1-harness.log`
(PASS rc0), `logs/phase-datamscctx1-seed.log` (FAIL rc1, expected),
`logs/phase-datamscctx1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
