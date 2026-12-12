# BINHUNT13_1 audit — 13 driver `.bin` names, scoped wifi name hunt (phase-binhunt13)

Lane BINHUNT13_1 (wifi priority). Read-only, Python stdlib `os.walk` /
name-match only, `nice -n 10`, ≤45s wall. No builds, no device, no
network, no QEMU. Staged trees read-only. Scratch only
`tmp/phase-binhunt13/` (seed copy, removed, verified absent).
Read first: `WLANSYSBIN1-AUDIT.md` (13 distinct `.bin` names verbatim
+ sys offsets, §2; `bdwlan30.bin` NOT-ON-DISK per WIFI18STAGE1),
`DATAMSCREF1-AUDIT.md` (8-file wifi scope dirs verbatim, §1),
`WIFI3-AUDIT.md` (walk scope method: recursive basename
case-insensitive census per pattern, §1).
Harness: `scripts/test-binhunt13.py`. Logs: `logs/phase-binhunt13-*.log`.

Method: recursive `os.walk` of the 4 DATAMSCREF1 scope dirs (all files,
not only `*.inf`/`*.sys`), basename case-insensitive exact match per
literal name (WIFI3 basename-CI method, stdlib `os.walk` per caps; no
`fd`). Per found name: paths+sizes, ≤3 rows/name, else `ZERO` token.
The `%`-format name is skipped as a literal (token `NO-LITERAL`).
Stem spot: basename CI prefix `otp` and CI prefix `wlfw`, ≤15 rows.

## Verdict (answer first)

**BINHUNT13-RESULTS-NAMED** — 12 literal names x0 in scope: all
`NOT-ON-DISK` (scoped, §1-§3 table). Found names: none (0/12). The
13th name `%swlfw_cal_%02d.bin` is `FORMAT-ONLY` (`NO-LITERAL`, not a
literal filename). Scopes: 6+4+2+4 = 16 files. Stem prefixes in scope:
`otp` x0, `wlfw` x0 (§4). Only `.bin` filename in scope (context):
`vendor/drivers/Drivers/WLAN/bdwlan.bin`, 26328 B.

## 1. Scopes (DATAMSCREF1 §1 dirs verbatim; WIFI3 basename-CI method)

DATAMSCREF1 enumerated 8 `*.inf`/`*.sys` under these 4 dirs; this walk
counts every file under the same dirs, recursive.

| Scope dir | Files (live) |
|---|---|
| `vendor/drivers/Drivers/WLAN/` | 6 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/` | 4 |
| `vendor/drivers/Extensions/HexagonLoader/` | 2 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/` | 4 |
| **Total** | **16** |

## 2. Per-name results — 12 literal names (basename CI exact)

Sys name-start / `.bin` dot offsets quoted from WLANSYSBIN1 §2 (live
sys census there; no sys read in this lane).

| # | Name (exact case) | Sys name-start / `.bin` dot | Walk result (4 scopes / 16 files) | Verdict |
|---|---|---|---|---|
| 1 | `bdwlctl.bin` | 0x1df8b8 / 0x1df8bf | ZERO x0 | NOT-ON-DISK |
| 2 | `codeswap.bin` | 0x1f74d0 / 0x1f74d8 | ZERO x0 | NOT-ON-DISK |
| 3 | `otp.bin` | 0x1f7630 / 0x1f7633 | ZERO x0 | NOT-ON-DISK |
| 4 | `otp_AR9888v1.bin` | 0x1f7638 / 0x1f7644 | ZERO x0 | NOT-ON-DISK |
| 5 | `otp_AR9888v2.bin` | 0x1f7650 / 0x1f765c | ZERO x0 | NOT-ON-DISK |
| 6 | `otp_AR6320.bin` | 0x1f7668 / 0x1f7672 | ZERO x0 | NOT-ON-DISK |
| 7 | `utf_4100016c.bin` | 0x1f7710 / 0x1f771c | ZERO x0 | NOT-ON-DISK |
| 8 | `utf.bin` | 0x1f7728 / 0x1f772b | ZERO x0 | NOT-ON-DISK |
| 9 | `qca61x4.bin` | 0x1f788d / 0x1f7894 | ZERO x0 | NOT-ON-DISK |
| 10 | `fakeBoardData_AR6320.bin` | 0x1f78bd / 0x1f78d1 | ZERO x0 | NOT-ON-DISK |
| 11 | `qwlan30.bin` | 0x1f78f5 / 0x1f78fc | ZERO x0 | NOT-ON-DISK |
| 12 | `bdwlan30.bin` | 0x1f7925 / 0x1f792d | ZERO x0 | NOT-ON-DISK |

No found paths/sizes to table for rows 1-12: `ZERO` x0 each, ≤3
rows/name cap not reached. Rows 9-12 sys full paths (WLANSYSBIN1 §2):
`\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870,
`\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` @0x1f78a0,
`\SystemRoot\System32\DRIVERS\qwlan30.bin` @0x1f78d8,
`\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908.

## 3. Format name — 13th distinct name

| # | Name (exact) | Sys name-start / `.bin` dot | Walk result | Verdict |
|---|---|---|---|---|
| 13 | `%swlfw_cal_%02d.bin` | 0x1cdc80 / 0x1cdc9e (UTF-16LE) | NO-LITERAL (skipped, `%02d` expands at runtime) | FORMAT-ONLY |

## 4. Stem-family spot — `otp` / `wlfw` prefixes (same scopes)

≤15 rows quoted cap; actual rows quoted: 0.

| Prefix (basename CI) | Matches in scopes | Count |
|---|---|---|
| `otp` | ZERO (no rows) | x0 |
| `wlfw` | ZERO (no rows) | x0 |

Family presence basis: neither `otp*` nor `wlfw*` filenames present in
the 4 scopes / 16 files, so rows 3-6 (`otp*`) and the `wlfw`-format
name have no staged family member in scope either.

## 5. Gaps

- NOT-ON-DISK basis is scoped: 4 DATAMSCREF1 dirs / 16 files only
  (wifi priority). No whole-project or whole-disk absence claim; the
  broader WIFI3 10-tree scope was not re-walked in this lane.
- A `.bin` string in sys does not prove runtime demand for that name
  (WLANSYSBIN1 §4); hunt here is filename presence only.
- `%swlfw_cal_%02d.bin` runtime expansions are not enumerable from the
  string alone, so it has no literal staged-name match by construction.

## 6. Harness

`scripts/test-binhunt13.py` (stdlib only, `os.walk`/name-match,
`nice -n 10`, ≤45s): live re-walk of the 4 dirs (6+4+2+4 = 16 files,
exact relpaths); per-name basename-CI asserted against actuals
(12 literal names all ZERO x0, ≤3 rows/name); stem `otp`/`wlfw`
prefixes x0 each; `bdwlan.bin` 26328 B context; this audit's tokens
(verdict, 13 names, sys offsets, scope counts, ZERO/NO-LITERAL/
FORMAT-ONLY classes). `--seed` copies this audit into
`tmp/phase-binhunt13/`, flips `BINHUNT13-RESULTS-NAMED` ->
`BINHUNT13-ZZZZZZZ-RESULTS-NAMED` in the copy -> token check must
FAIL rc1 (expected). Scratch removed on exit in all modes; normal
mode asserts scratch absent.
Logs: `logs/phase-binhunt13-harness.log` (PASS rc0),
`logs/phase-binhunt13-seed.log` (FAIL rc1, expected),
`logs/phase-binhunt13-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
