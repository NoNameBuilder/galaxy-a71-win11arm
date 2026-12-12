# WLANBININF1 audit — 12 driver `.bin` names, staged INF mention census (phase-wlanbininf1)

Lane WLANBININF1 (wifi priority). Read-only, Python stdlib grep/read only,
`nice -n 10`, ≤45s wall. No builds, no device, no network, no QEMU. Staged
trees read-only. Scratch only `tmp/phase-wlanbininf1/` (seed copy, removed,
verified absent).
Read first: `BINHUNT13_1-AUDIT.md` (12 literal names ZERO in 16 staged wifi
files / 4 dirs, §1-§2; `%swlfw_cal_%02d.bin` FORMAT-ONLY, §3),
`WLANSYSBIN1-AUDIT.md` (driver distinct x13 names + sys offsets, §2),
`WIFI18STAGE1-AUDIT.md` (5-row staging map, §1).
Harness: `scripts/test-wlanbininf1.py`. Logs: `logs/phase-wlanbininf1-*.log`.

Method: recursive CI-suffix `*.inf` census under the 4 BINHUNT13 scope
dirs; per file decode stated in §1, then per literal name case-insensitive
substring occurrence count (`text.lower().count(name.lower())`) plus
hit-line list (lines containing the name, CI). Cross-check basis: the
only `.bin` lines in scope (§2) — a positive control proving the grep
fires on present `.bin` tokens.

## Verdict (answer first)

**WLANBININF-MENTIONS-NAMED** — INF scope: 4 `*.inf` in 4 dirs / 16 files
(§1). Mentioned names: none — 0/12 literal names in any staged INF;
every name `INF-ABSENT` ×0 (§3 table). Format stem `wlfw_cal` ×0 in all
4 INFs (§4). Hit lines for the 12 names + stem: 0/20 cap used (§2).

## 1. Scope — dirs, INF count actuals, decode per file

BINHUNT13 scope dirs verbatim (16 files total); this lane counts only
`*.inf` (suffix CI) under the same dirs, recursive.

| Scope dir | Files (all, live basis) | `*.inf` (live) | INF relpath |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/` | 6 | 1 | `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/` | 4 | 1 | `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` |
| `vendor/drivers/Extensions/HexagonLoader/` | 2 | 1 | `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` |
| `vendor/drivers/Drivers/SOC/HexagonLoader/` | 4 | 1 | `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` |
| **Total** | **16** | **4** | — |

`qcwlan7150.inf` is in scope (sole INF in the WLAN dir).

| INF (relpath) | Size B | Lines (`splitlines`) | Text decode method |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | 28484 | 344 | UTF-16LE w/ BOM `FF FE` — `read_bytes().decode("utf-16")` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | 509 | UTF-16LE w/ BOM `FF FE` — `read_bytes().decode("utf-16")` |
| `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` | 4360 | 69 | UTF-16LE w/ BOM `FF FE` — `read_bytes().decode("utf-16")` |
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | 12706 | 148 | UTF-16LE w/ BOM `FF FE` — `read_bytes().decode("utf-16")` |

INF total: 4. Per-INF hit columns below are ordered
qcwlan7150 / qcsubsys7150 / qcpilEXT7150 / qcpil7150.

## 2. Hit lines (cap ≤20 total; actual 0) + CopyFiles context class

Hit lines for the 12 literal names and the `wlfw_cal` stem: 0 lines
(0/20 cap used; no line to quote, no section header assignable).
CopyFiles-section context class per hit: none — no hit exists to classify.

Positive-control context (NOT hits — different name): the only `.bin`
substring lines in all 4 scope INFs, verbatim (2 lines):

- `vendor/drivers/Drivers/WLAN/qcwlan7150.inf:125`: `bdwlan.bin = 1,`
  — nearest section header above: `[SourceDisksFiles]` @119
  (SourceDisksFiles class, not a CopyFiles list).
- `vendor/drivers/Drivers/WLAN/qcwlan7150.inf:151`: `bdwlan.bin`
  — nearest section header above: `[bdwlanFiles]` @148
  (CopyFiles-list class; `bdwlanFiles` is named in a `CopyFiles =`
  line, WIFI18STAGE1 §1).

`bdwlan.bin` is not one of the 12 searched names (`bdwlan30.bin` row 12
is distinct) — quoted only to prove the decode+grep path finds real
`.bin` tokens when present. No other scope INF contains a `.bin` line.

## 3. Per-name verdicts — 12 literal names (CI substring, decoded text)

Sys name-start / `.bin` dot offsets quoted from WLANSYSBIN1 §2.

| # | Name (exact case) | Sys name-start / `.bin` dot | Total CI hits (4 INFs) | Per-INF hits qcwlan/qcsubsys/qcpilEXT/qcpil | Files | Verdict |
|---|---|---|---|---|---|---|
| 1 | `bdwlctl.bin` | 0x1df8b8 / 0x1df8bf | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 2 | `codeswap.bin` | 0x1f74d0 / 0x1f74d8 | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 3 | `otp.bin` | 0x1f7630 / 0x1f7633 | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 4 | `otp_AR9888v1.bin` | 0x1f7638 / 0x1f7644 | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 5 | `otp_AR9888v2.bin` | 0x1f7650 / 0x1f765c | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 6 | `otp_AR6320.bin` | 0x1f7668 / 0x1f7672 | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 7 | `utf_4100016c.bin` | 0x1f7710 / 0x1f771c | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 8 | `utf.bin` | 0x1f7728 / 0x1f772b | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 9 | `qca61x4.bin` | 0x1f788d / 0x1f7894 | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 10 | `fakeBoardData_AR6320.bin` | 0x1f78bd / 0x1f78d1 | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 11 | `qwlan30.bin` | 0x1f78f5 / 0x1f78fc | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |
| 12 | `bdwlan30.bin` | 0x1f7925 / 0x1f792d | 0 | 0/0/0/0 | — none | INF-ABSENT ×0 |

Mentioned (`INF-MENTIONED`): none (0/12). No row has a file to list.

## 4. Format name — stem search

| # | Name (exact) | Sys name-start / `.bin` dot | Searched token | Total CI hits (4 INFs) | Per-INF hits | Verdict |
|---|---|---|---|---|---|---|
| 13 | `%swlfw_cal_%02d.bin` | 0x1cdc80 / 0x1cdc9e (UTF-16LE) | `wlfw_cal` | 0 | 0/0/0/0 | FORMAT-ONLY; stem INF-ABSENT ×0 |

The `%s`/`%02d` format name cannot be a literal INF token by
construction (BINHUNT13 §3); its literal stem `wlfw_cal` is likewise
×0 in every scope INF, so no INF stages or names any `wlfw_cal*` file.

## 5. Gaps

- Scope is the 4 BINHUNT13 dirs / 16 files / 4 INFs only (wifi
  priority). No whole-project INF claim; INFs elsewhere were not read.
- INF absence is not sys absence: all 13 names are in `qcwlan7150.sys`
  (WLANSYSBIN1 §2) yet none is INF-mentioned here; a sys string does
  not prove runtime demand, and INF omission does not prove a file is
  never loaded (WLANSYSBIN1 §4 gap class).
- Runtime expansions of `%swlfw_cal_%02d.bin` are not enumerable from
  the format string; only the literal stem census above is claimed.
- Counts are substring occurrences in `utf-16`-decoded text (BOM
  `FF FE` verified per file, §1); non-UTF-16 INF encodings elsewhere
  are outside scope.

## 6. Harness

`scripts/test-wlanbininf1.py` (stdlib only, `nice -n 10`, ≤45s): live
re-walk of the 4 dirs (6+4+2+4 = 16 files, 4 `*.inf` exact relpaths +
sizes); per-file BOM/decode check; per-name CI substring + hit-line
counts asserted against actuals (12 names all 0 total, 0/0/0/0 per INF,
0 hit lines vs ≤20 cap); `wlfw_cal` stem ×0; positive control
`bdwlan.bin` lines :125 `[SourceDisksFiles]` / :151 `[bdwlanFiles]`
asserted verbatim and `.bin`-line total = 2 across scope; this audit's
tokens (verdict, 13 names, sys offsets, scope/INF counts, INF-ABSENT
×0 rows, decode methods). `--seed` copies this audit into
`tmp/phase-wlanbininf1/`, flips `WLANBININF-MENTIONS-NAMED` ->
`WLANBININF-ZZZZZZZ-MENTIONS-NAMED` in the copy -> token check must
FAIL rc1 (expected). Scratch removed on exit in all modes; normal
mode asserts scratch absent.
Logs: `logs/phase-wlanbininf1-harness.log` (PASS rc0),
`logs/phase-wlanbininf1-seed.log` (FAIL rc1, expected),
`logs/phase-wlanbininf1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
