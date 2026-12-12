# WLANSYSBIN1 audit — qcwlan7150.sys `.bin` filename census, whole file (phase-wlansysbin1)

Lane WLANSYSBIN1 (wifi priority). Read-only, Python stdlib strings only,
`nice -n 10`, ≤30s. No builds, no device, no network, no QEMU, no
disassemblers. Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-wlansysbin1/` (seed copy, removed, verified absent).
Read first: `BDWLCTL1-AUDIT.md` (sys hit method: case-insensitive byte
find, `bdwlctl.bin` ASCII x1 @0x1df8b8, staged x0 in 4-dir scope),
`FWFILENAME1-AUDIT.md` (`bdwlan` pooled x3, `wlanmdsp` x0 in sys;
`bdwlctl.bin` @0x1df8b8 the only in-window `.bin` there),
`WIFI5CTX1-AUDIT.md` (driver hardcodes `bdwlan30.bin`:
`\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908),
`WIFI18STAGE1-AUDIT.md` (5-row staging map: `WLANMDSP.MBN` /
`bdwlan.bin` / `Data.msc` PRESENT MATCH, `bdwlan30.bin` / `regdb.bin`
NOT-ON-DISK).
Harness: `scripts/test-wlansysbin1.py`. Logs: `logs/phase-wlansysbin1-*.log`.

Method: case-insensitive byte find of `.bin` whole-file, ASCII and
UTF-16LE (`.bin` encoded UTF-16LE), hit offset = dot offset. Filename
extraction per hit: walk back ≤32 B before the dot over filename chars
only — ASCII bytes `[A-Za-z0-9_.\-%]`, stopping at `\`, `/`, NUL or any
other byte; UTF-16LE `(printable,0x00)` pairs, ≤32 B = ≤16 chars.
Filename = that preceding run + the exact `.bin` bytes at the hit
(all hits exact lower-case `.bin`). No hit truncated at the 32 B cap:
every run ends at a NUL byte, a `\`, or a non-pair before any cap.
Paths are therefore reduced to basename; full containing runs are
quoted for the 4 path hits in §2.

## Verdict (answer first)

**WLANSYSBIN-NAMES-NAMED** — live sys size/sha MATCH (2604808 B, no
mismatch headline). Whole-file `.bin` hits: ASCII x12 + UTF-16LE x1
= 13 hits, 13 distinct filename strings (§2). Reconciled vs
WIFI18STAGE1 quotes (§3): matched x1 (`bdwlan30.bin`, NOT-ON-DISK,
WIFI18 row 3 / WIFI5CTX1 hardcode), unmatched x12 (no WIFI18 row or
token; no new disk walk in this lane, so no FOUND/NOT-ON-DISK class
assignable from WIFI18 for those 12). FOUND via WIFI18 among the
13 distinct names: x0. Gaps §4.

## 1. Identity spot + census (live actuals)

| File | Size B (live) | sha256 (live) | vs BDWLCTL1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Token | Encoding | Count | Dot offsets (live actuals) |
|---|---|---|---|
| `.bin` | ASCII | 12 | `[0x1df8bf, 0x1f74d8, 0x1f7633, 0x1f7644, 0x1f765c, 0x1f7672, 0x1f771c, 0x1f772b, 0x1f7894, 0x1f78d1, 0x1f78fc, 0x1f792d]` |
| `.bin` | UTF-16LE | 1 | `[0x1cdc9e]` |
| **Total** | — | **13** | distinct names 13 (§2) |

## 2. Filename extraction — per hit (13 hits, 13 distinct)

| # | Encoding | Filename (exact case) | Name start | `.bin` dot | Full containing run (if differs) |
|---|---|---|---|---|---|
| 1 | ASCII | `bdwlctl.bin` | 0x1df8b8 | 0x1df8bf | same (bare) |
| 2 | ASCII | `codeswap.bin` | 0x1f74d0 | 0x1f74d8 | same (bare) |
| 3 | ASCII | `otp.bin` | 0x1f7630 | 0x1f7633 | same (bare) |
| 4 | ASCII | `otp_AR9888v1.bin` | 0x1f7638 | 0x1f7644 | same (bare) |
| 5 | ASCII | `otp_AR9888v2.bin` | 0x1f7650 | 0x1f765c | same (bare) |
| 6 | ASCII | `otp_AR6320.bin` | 0x1f7668 | 0x1f7672 | same (bare) |
| 7 | ASCII | `utf_4100016c.bin` | 0x1f7710 | 0x1f771c | same (bare) |
| 8 | ASCII | `utf.bin` | 0x1f7728 | 0x1f772b | same (bare) |
| 9 | ASCII | `qca61x4.bin` | 0x1f788d | 0x1f7894 | `\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870 |
| 10 | ASCII | `fakeBoardData_AR6320.bin` | 0x1f78bd | 0x1f78d1 | `\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin` @0x1f78a0 |
| 11 | ASCII | `qwlan30.bin` | 0x1f78f5 | 0x1f78fc | `\SystemRoot\System32\DRIVERS\qwlan30.bin` @0x1f78d8 |
| 12 | ASCII | `bdwlan30.bin` | 0x1f7925 | 0x1f792d | `\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908 |
| 13 | UTF-16LE | `%swlfw_cal_%02d.bin` | 0x1cdc80 | 0x1cdc9e | same (format pattern, `%02d` var) |

Distinct counts: ASCII 12 names, all distinct; UTF-16LE 1 name,
disjoint from ASCII; pooled distinct = 13. Rows 9-12 are the
contiguous `\SystemRoot\System32\drivers\` path block of WIFI5CTX1
§1 (`qca61x4.bin` / `fakeBoardData_AR6320.bin` / `qwlan30.bin` /
`bdwlan30.bin`). Row 1 is the BDWLCTL1 hit (`bdwlctl.bin`
@0x1df8b8). Row 13 is the only UTF-16LE hit and a format pattern
(`%swlfw_cal_%02d.bin`), not a literal filename: `%02d` expands at
runtime, so no single staged name matches it literally.

## 3. Reconcile vs WIFI18STAGE1 quotes (no new walk)

Per-name exact-token (case-insensitive) search of
`WIFI18STAGE1-AUDIT.md` text only; class taken from its row quotes.
No staged-tree walk in this lane.

| Distinct `.bin` name | In WIFI18 quotes? | Class from WIFI18 |
|---|---|---|
| `bdwlan30.bin` | yes, row 3 | NOT-ON-DISK (`bdwlan30.bin` NOT-ON-DISK, `\SystemRoot\System32\DRIVERS\bdwlan30.bin` @0x1f7908, WIFI5CTX1 hardcode) |
| `bdwlctl.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `codeswap.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `otp.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `otp_AR9888v1.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `otp_AR9888v2.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `otp_AR6320.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `utf_4100016c.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `utf.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `qca61x4.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `fakeBoardData_AR6320.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `qwlan30.bin` | no | UNMATCHED vs WIFI18 (no row/token) |
| `%swlfw_cal_%02d.bin` | no | UNMATCHED vs WIFI18 (no row/token); format pattern, see §2 row 13 |

Matched: 1 (`bdwlan30.bin` -> NOT-ON-DISK). Unmatched explicit list
(12): `bdwlctl.bin`, `codeswap.bin`, `otp.bin`, `otp_AR9888v1.bin`,
`otp_AR9888v2.bin`, `otp_AR6320.bin`, `utf_4100016c.bin`, `utf.bin`,
`qca61x4.bin`, `fakeBoardData_AR6320.bin`, `qwlan30.bin`,
`%swlfw_cal_%02d.bin`. FOUND via WIFI18 among distinct names: x0.

Notes on the unmatched names (cited audits only, no new claim):
`bdwlctl.bin` is NOT-ON-DISK in BDWLCTL1's scoped 4-dir/16-file hunt,
but that is not a WIFI18 row, so it stays UNMATCHED-vs-WIFI18 here.
The other 11 have no staged class in any cited quote above.

Reverse check — WIFI18 rows with no literal `.bin` hit in sys
(complete demand picture, wifi priority):

| WIFI18 row | Name | WIFI18 status | Literal `.bin` hit in sys? |
|---|---|---|---|
| 1 | `WLANMDSP.MBN` | PRESENT, MATCH (3983056 B) | no — `.mbn`; `wlanmdsp` x0 in sys (FWFILENAME1 §3) |
| 2 | `bdwlan.bin` | PRESENT, MATCH (26328 B) | no literal hit; UTF-16LE patterns `%sbdwlan.b%s` @0x1cdf38 and `%sbdwlanu.b%s` @0x1cdf18 contain `.b`, not a `.bin` hit (FWFILENAME1 §3) |
| 3 | `bdwlan30.bin` | NOT-ON-DISK | yes — ASCII §2 row 12 |
| 4 | `regdb.bin` | NOT-ON-DISK | no — not in the 13 distinct names |
| 5 | `Data.msc` (INF `data.msc`) | PRESENT (as `Data.msc`), MATCH | no — `.msc`, not `.bin` |

## 4. Gaps

- A `.bin` string in sys does not prove runtime demand for that name:
  strings alone cannot prove selection, branch, or lookup (no
  disassembly in scope). The `otp_*` / `utf_*` / `codeswap.bin`
  cluster (§2 rows 2-8) is a bare-name table with no path literal;
  which entries execute on A71 is unproven here.
- `%swlfw_cal_%02d.bin` is a format pattern: its runtime expansions
  are not enumerable from the string alone, so it has no literal
  staged-name match by construction.
- UNMATCHED vs WIFI18 != proven NOT-ON-DISK: this lane ran no disk
  walk (per task), so unmatched names carry no on-disk class beyond
  the BDWLCTL1 scoped note for `bdwlctl.bin` (§3). No whole-disk or
  whole-project absence claim is made for any unmatched name.
- Extraction is basename-only within the ≤32 B cap (§2 method);
  directory context survives only in the 4 quoted full-path runs.
  No hit was truncated at the cap, so no longer basename is hidden
  by the cap in this file.

## 5. Harness

`scripts/test-wlansysbin1.py` (stdlib only, `nice -n 10`, ≤30s):
live sys size/sha vs §1; CI census of `.bin` ASCII (12 dot offsets)
+ UTF-16LE (1 dot offset) asserted exact; filename extraction per
§2 method asserted exact (13 hits, 13 distinct names, name-start +
dot offsets, exact `.bin` case); per-name WIFI18 token reconcile
asserted (`bdwlan30.bin` present/NOT-ON-DISK, other 12 names absent
from WIFI18 text); reverse-row checks (`WLANMDSP.MBN` / `bdwlan.bin`
/ `regdb.bin` / `data.msc` tokens in WIFI18, UTF-16LE patterns
`%sbdwlan.b%s` @0x1cdf38 + `%sbdwlanu.b%s` @0x1cdf18 in sys, none of
rows 1/2/4/5 names in the distinct `.bin` list); this audit's tokens
(verdict, sha, offsets, names, classes). `--seed` copies this audit
into `tmp/phase-wlansysbin1/`, flips `WLANSYSBIN-NAMES-NAMED` ->
`WLANSYSBIN-ZZZZZZZ-NAMES-NAMED` in the copy -> token check must
FAIL rc1 (expected). Scratch removed on exit in all modes; normal
mode asserts scratch absent.
Logs: `logs/phase-wlansysbin1-harness.log` (PASS rc0),
`logs/phase-wlansysbin1-seed.log` (FAIL rc1, expected),
`logs/phase-wlansysbin1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
