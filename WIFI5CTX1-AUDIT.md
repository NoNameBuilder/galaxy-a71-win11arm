# WIFI5CTX1 audit — exact bdwlan30 request context in qcwlan7150.sys (phase-wifi5ctx1)

Lane WIFI5CTX1. Exact path/format context (±256B window) for the
`bdwlan30` request, to spec the staging destination. Strings/bytes
only — no builds, no device, no network, no QEMU, no disassemblers
(Python stdlib, `nice -n 10`, ≤30s). Evidence read first:
`WIFI4SYS1-AUDIT.md` (binary `vendor/drivers/Drivers/WLAN/qcwlan7150.sys`,
exact string `\SystemRoot\System32\DRIVERS\bdwlan30.bin` @A `0x1f7908`,
method ASCII/UTF-16LE, HARDCODED-ONLY ×1, no fallback ±40 chars),
`WIFI3-AUDIT.md` (`bdwlan30.bin` NOT-ON-DISK in 264393-file scope),
`WIFI1-AUDIT.md` (sys path chain: qcsubsys/qcpil/TFTP, INF binds
`QCOM142B`/qcsubsys child, `%13%` = `Windows\System32\drivers`).
Harness: `scripts/test-wifi5ctx1.py`. Logs:
`logs/phase-wifi5ctx1-*.log`. Scratch only `tmp/phase-wifi5ctx1/`
(seed copy, removed on exit, verified absent). Binary read-only:
sha256 spot-checked before (census log) and after (harness) — identical.

## Verdict (answer first)

**WIFI5CTX-PATHSPEC-NAMED.** The contiguous literal at `0x1f7908` names
every dest-spec element — root, directory, filename, extension — with
no format specifier to resolve. UNRESOLVED dest-spec elements: none.
Sibling pattern: in-binary `.bin` siblings share the same
`\SystemRoot\System32\drivers\` prefix; `WLANMDSP` itself has no
in-binary window (token absent, §3).

## 1. Token relocation — offset, encoding, contiguous string, ±256B window

Binary: `vendor/drivers/Drivers/WLAN/qcwlan7150.sys`, 2604808 B,
sha256 `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`
(WIFI4SYS1 §1 reproduced exactly).

Method: printable ASCII strings ≥4 chars (`[\x20-\x7e]{4,}`) + UTF-16LE
strings ≥4 chars (`(?:[\x20-\x7e]\x00){4,}`), stdlib `re`; merged list
in file order by offset. Census: `logs/phase-wifi5ctx1-census.log`.

- Substring `bdwlan30` (case-insensitive): **exactly ×1, ASCII**,
  substring offset `0x1f7925`. UTF-16LE count 0. Encoding: **ASCII**.
- Contiguous string containing it: start `0x1f7908`, end `0x1f7931`
  (exclusive), length 41 B, byte before `0x00`, byte after `0x00`.
  Exact bytes→text: `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
  (hex `5c53797374656d526f6f745c53797374656d33325c445249564552535c6264776c616e33302e62696e`).
  Prefix before `bdwlan30` is 29 chars: `\SystemRoot\System32\DRIVERS\`
  (`0x1f7925 - 0x1f7908 = 0x1d`). No `%s`/`%ws` in the string — a
  complete literal path, reproduced ×1, matching WIFI4SYS1 §2/§3.

Window definition: centre = contiguous string start `0x1f7908`;
window `[0x1f7808, 0x1f7a08)` (centre ±256B). Runs below = full
merged-list strings overlapping the window (13 runs ≤40; no UTF-16LE
run falls in the window):

| Offset | Run (exact) |
|---|---|
| `0x1f77d8` | `%s: Cached board data file found! Buffer = %p, Len = %d` |
| `0x1f7818` | `%s: no Board data file defined` |
| `0x1f7838` | `BoarddataFileName registry exist failed,  get from DPP` |
| `0x1f7870` | `\SystemRoot\System32\drivers\qca61x4.bin` |
| `0x1f78a0` | `\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` |
| `0x1f78d8` | `\SystemRoot\System32\DRIVERS\qwlan30.bin` |
| `0x1f7908` | `\SystemRoot\System32\DRIVERS\bdwlan30.bin` |
| `0x1f7938` | `%s: Eeprom memory allocation failed` |
| `0x1f7960` | `%s: BMI operation failed: %d` |
| `0x1f7980` | `Board extended Data download address: 0x%x` |
| `0x1f79b0` | `%s: file size error!` |
| `0x1f79c8` | `%s: one binary magic num is error: %d` |
| `0x1f79f0` | `%s: one binary first tag offset is error: %d` |

## 2. Neighbor strings (10 preceding + 10 following, file order)

Exact merged-list neighbors of the target at `0x1f7908`
(ASCII-only locally; identical under ASCII-only extraction).
Flags: PATH = path fragment · FMT = format specifier (log —
`%wZ` = wide `UNICODE_STRING` pointer) · SIB = sibling firmware
name · REG = registry key/value token.

Preceding:

| Offset | String | Flags |
|---|---|---|
| `0x1f7758` | `%s: no firmware file defined` | FMT `%s` |
| `0x1f7778` | `%s: Firmware file %wZ` | FMT `%s %wZ` |
| `0x1f7790` | `%s: no Patch file defined` | FMT `%s` |
| `0x1f77b0` | `%s: Configured board data file %s` | FMT `%s %s` (board-data selection) |
| `0x1f77d8` | `%s: Cached board data file found! Buffer = %p, Len = %d` | FMT `%s %p %d` |
| `0x1f7818` | `%s: no Board data file defined` | FMT `%s` |
| `0x1f7838` | `BoarddataFileName registry exist failed,  get from DPP` | REG `BoarddataFileName` (+ `DPP` fallback source named) |
| `0x1f7870` | `\SystemRoot\System32\drivers\qca61x4.bin` | PATH + SIB `.bin` |
| `0x1f78a0` | `\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` | PATH + SIB `.bin` |
| `0x1f78d8` | `\SystemRoot\System32\DRIVERS\qwlan30.bin` | PATH + SIB `.bin` (paired name: `qwlan30` vs `bdwlan30`) |

Target: `0x1f7908` `\SystemRoot\System32\DRIVERS\bdwlan30.bin` — PATH, no FMT.

Following:

| Offset | String | Flags |
|---|---|---|
| `0x1f7938` | `%s: Eeprom memory allocation failed` | FMT `%s` (post-open path) |
| `0x1f7960` | `%s: BMI operation failed: %d` | FMT `%s %d` |
| `0x1f7980` | `Board extended Data download address: 0x%x` | board-data download (no `%s`) |
| `0x1f79b0` | `%s: file size error!` | FMT `%s` |
| `0x1f79c8` | `%s: one binary magic num is error: %d` | FMT `%s %d` |
| `0x1f79f0` | `%s: one binary first tag offset is error: %d` | FMT `%s %d` |
| `0x1f7a20` | `%s: bin id: %X, bin len: %X, next tag offset: %X` | FMT `%s %X` |
| `0x1f7a60` | `%s: tag offset is error: bin id: %d, bin len: %d, tag offset: %d ` | FMT `%s %d` |
| `0x1f7aa8` | `fw sign is true.` | — |
| `0x1f7ac0` | `fw sign is false.` | — |

No `.ini`/`.mbn` sibling and no other registry token appears in the
±10 neighbors or the ±256B window. The only REG token in window is
`BoarddataFileName` (@`0x1f7838`, 0xd0 before the target): a registry
*value-name* token with a `get from DPP` (direct-packet-peer?) error
string — it names an alternate selection source for board data, not a
directory. Which branch executes is control flow; strings alone do
not prove it (WIFI4SYS1 caveat unchanged).

## 3. Dest-spec table + sibling comparison

| Element | Value (quoted from window) | Source offset |
|---|---|---|
| Root | `\SystemRoot` | `0x1f7908` |
| Directory | `\System32\DRIVERS\` | `0x1f7908` |
| Filename | `bdwlan30.bin` | `0x1f7925` (substring) |
| Extension | `.bin` | `0x1f7908` string tail |
| Format specifiers / variables | none — literal path, no `%s`/`%ws`/`%wZ` in the contiguous string | `0x1f7908`–`0x1f7931` |

Implied staging destination: `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
literal — i.e. `<SystemRoot>\System32\drivers\bdwlan30.bin` on the
target. Corroboration (INF-side, not window): `%13%` resolves to
`Windows\System32\drivers` (WIFI1 §7), the same driver directory the
INF `CopyFiles` staging uses. UNRESOLVED dest-spec elements: **none**
(→ `WIFI5CTX-PATHSPEC-NAMED`).

Sibling firmware comparison (same method, same binary):

- `WLANMDSP` token: **absent** in `qcwlan7150.sys` — ASCII
  case-insensitive count 0, UTF-16LE count 0 (WIFI4SYS1 §2 `wlanmdsp`
  count 0 reproduced). No ±256B window exists to list (0 runs ≤20).
  Its load path is INF/registry-driven (WIFI4SYS1 §4: qcsubsys INF
  `WlanPathMapping, Remote, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`;
  qcwlan INF `Local,, %13%\WLANMDSP.MBN`).
- Same directory pattern? **As literal strings: no** — WLANMDSP's
  remote pattern is `\rfs\msm\mpss\readonly\firmware\image\`
  (TFTP/RFS-served), not `\SystemRoot\System32\DRIVERS\`.
  Functionally its local copy lands in the same `%13%` drivers dir.
- In-binary `.bin` siblings **do** share the pattern: `qwlan30.bin`
  (@`0x1f78d8`, immediately preceding, identical prefix incl. uppercase
  `DRIVERS`), `qca61x4.bin` (@`0x1f7870`) and
  `fakeBoardData_AR6320.bin` (@`0x1f78a0`) with lowercase `drivers`.
  The `bdwlan30`/`qwlan30` pair sits in one contiguous path block
  (`0x1f7870`–`0x1f7931`) of four literal `\SystemRoot\...` paths.

Out-of-window note (unchanged from WIFI4SYS1, not part of this spec):
constructed patterns `'%sbdwlanu.b%s'` @U `0x1cdf18` and
`'%sbdwlan.b%s'` @U `0x1cdf38` (0x299d0 before the exact string) plus
`'no dpp bdf, try OS folder'` @A `0x1cdeb8` show a pattern-construction
BDF path exists in the string table; whether A71 execution resolves it
to the staged generic `bdwlan.bin` is unproven by strings alone.
This lane specifies only the exact-name destination above.

## 4. Harness

`scripts/test-wifi5ctx1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live re-extraction from `qcwlan7150.sys` (read-only); asserts size +
sha256, substring offset `0x1f7925` ×1 ASCII / UTF-16LE ×0, contiguous
string at `0x1f7908` exact + NUL-terminated, the 13-run ±256B window
list, the exact 10+10 neighbor lists, `WLANMDSP` counts 0/0 in this
binary, and this audit's tokens (verdict, offsets, full path, sha256).
`--seed` copies this audit into `tmp/phase-wifi5ctx1/`, flips
`0x1f7908`→`0x1f7909` in the copy → token check must FAIL rc1
(expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi5ctx1-census.log`,
`logs/phase-wifi5ctx1-harness.log` (PASS rc0),
`logs/phase-wifi5ctx1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi5ctx1-harness-postcleanup.log` (PASS rc0 after cleanup).
