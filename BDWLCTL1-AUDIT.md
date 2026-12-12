# BDWLCTL1 audit — `bdwlctl.bin` token census + staged hunt (phase-bdwlctl1)

Lane BDWLCTL1 (wifi priority). Read-only, Python stdlib strings/name-walk
only, `nice -n 10`, ≤45s. No builds, no device, no network, no QEMU, no
disassemblers. Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-bdwlctl1/` (seed copy, removed, verified absent).
Read first: `FWFILENAME1-AUDIT.md` (in-window `.bin` only `bdwlctl.bin`
@0x1df8b8 in the FWFileName UTF-16LE window @0x1df870, between
`BoardDataCtlFileName` and `BoardDataFileName`; `FWFileName` x3),
`WIFI18STAGE1-AUDIT.md` (`bdwlan30.bin` NOT-ON-DISK, WIFI3 scope quotes),
`DATAMSCREF1-AUDIT.md` (4 wifi dirs, 8-file INF/sys scope enumerated there).
Harness: `scripts/test-bdwlctl1.py`. Logs: `logs/phase-bdwlctl1-*.log`.

Method: case-insensitive byte find for census (exact hit case noted).
Windows ±96 B per hit, half-open `[hit-96, hit+96)`. Quoted runs =
interior printable runs only (runs touching a window edge are truncated
and excluded): ASCII runs 0x20-0x7e len>=4, UTF-16LE runs of
(printable,0x00) pairs >=4 chars. Filename hunt: recursive walk of the
DATAMSCREF1 scope dirs, case-insensitive.

## Verdict (answer first)

**BDWLCTL1-FOUND / BDWLCTL-NOT-ON-DISK** — sys token FOUND: live sys
size/sha MATCH (2604808 B, no mismatch headline), `bdwlctl` ASCII x1
@0x1df8b8, UTF-16LE x0. Staged file NOT-ON-DISK in scope:
`bdwlctl.bin` CI x0 and stem `bdwlctl` x0 in all 4 scope dirs
(16 files total). Sibling `*ctl*.bin` filenames x0 in same scopes.

## 1. Identity spot + census (live actuals)

| File | Size B (live) | sha256 (live) | vs FWFILENAME1/WIFI18 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Token | Encoding | Count | Offsets (live actuals) | Exact case at hits |
|---|---|---|---|---|
| `bdwlctl` | ASCII | 1 | `[0x1df8b8]` | `bdwlctl` |
| `bdwlctl` | UTF-16LE | 0 | `[]` | — |
| `bdwlctl.bin` | ASCII | 1 | `[0x1df8b8]` | `bdwlctl.bin` |
| `bdwlctl.bin` | UTF-16LE | 0 | `[]` | — |
| **Total (`bdwlctl`)** | — | **1** | ≤4 cap | 1 hit |

## 2. Window ±96 B — interior runs (5 quoted, 1 hit)

Hit `bdwlctl` ASCII @0x1df8b8, window 0x1df858-0x1df918
(`[0x1df858, 0x1df918)`). Token = whole ASCII run @0x1df8b8
(`bdwlctl.bin`).

| Run offset | Verbatim run |
|---|---|
| 0x1df870 | UTF16:`FWFileName` |
| 0x1df888 | UTF16:`BoardDataCtlFileName` |
| 0x1df8b8 | `bdwlctl.bin` |
| 0x1df8c8 | UTF16:`BoardDataFileName` |
| 0x1df8f0 | UTF16:`BoardDataFilePath` |

Reading: bare ASCII `bdwlctl.bin` @0x1df8b8 sits between
`BoardDataCtlFileName` @0x1df888 and `BoardDataFileName` @0x1df8c8
(72 B / 0x48 after `FWFileName` @0x1df870), in the config-key-name
sequence of FWFILENAME1 §2. Edge case: UTF16:`NaNMaxReqs` @0x1df858
starts exactly at this window's left edge 0x1df858, hence is not
interior and not quoted above.

## 3. Staged hunt — DATAMSCREF1 scope dirs (filename CI, recursive)

Dirs quoted from DATAMSCREF1 §1. All files under each dir counted.

| Scope dir | Files (live) | `bdwlctl.bin` CI exact | stem `bdwlctl` in filename |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/` | 6 | ZERO x0 | ZERO x0 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/` | 4 | ZERO x0 | ZERO x0 |
| `vendor/drivers/Extensions/HexagonLoader/` | 2 | ZERO x0 | ZERO x0 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/` | 4 | ZERO x0 | ZERO x0 |
| **Total** | **16** | **ZERO x0** | **ZERO x0** |

No found paths/sizes to table: `bdwlctl.bin` NOT-ON-DISK in these
scopes. Only `.bin` filename in scope (context):
`vendor/drivers/Drivers/WLAN/bdwlan.bin`, 26328 B.

## 4. Sibling ctl names spot — `*ctl*.bin` filenames, same scopes

| Scope dir | `*ctl*.bin` CI filenames |
|---|---|
| `vendor/drivers/Drivers/WLAN/` | ZERO x0 |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/` | ZERO x0 |
| `vendor/drivers/Extensions/HexagonLoader/` | ZERO x0 |
| `vendor/drivers/Drivers/SOC/HexagonLoader/` | ZERO x0 |
| **Total** | **×0** |

## 5. Gaps

- Adjacency alone (`bdwlctl.bin` between `BoardDataCtlFileName` and
  `BoardDataFileName`) cannot prove runtime registry assignment;
  strings alone cannot prove lookup/population (no disassembly in scope).
- NOT-ON-DISK basis is scoped: 4 DATAMSCREF1 dirs / 16 files only,
  not a whole-project or whole-disk claim.
- Sibling spot is filename-only (`*ctl*.bin`), same 4 dirs / 16 files.

## 6. Harness

`scripts/test-bdwlctl1.py` (stdlib only, `nice -n 10`, ≤45s):
live sys size/sha vs §1; CI census of `bdwlctl` + `bdwlctl.bin`
(ASCII `[0x1df8b8]`, UTF-16LE `[]`, exact case); ±96 B interior runs
asserted exact (5 per §2); live recursive enumeration of the 4 dirs
(6+4+2+4 = 16 files, exact relpaths), `bdwlctl.bin` CI x0 + stem
`bdwlctl` x0 + sibling `*ctl*.bin` x0 asserted; `bdwlan.bin` 26328 B
context; this audit's tokens (verdicts, sha, offsets, runs, dirs,
counts). `--seed` copies this audit into `tmp/phase-bdwlctl1/`, flips
`BDWLCTL1-FOUND` -> `BDWLCTL1-ZZZZZZZ-FOUND` in the copy -> token
check must FAIL rc1 (expected). Scratch removed on exit in all modes;
normal mode asserts scratch absent.
Logs: `logs/phase-bdwlctl1-harness.log` (PASS rc0),
`logs/phase-bdwlctl1-seed.log` (FAIL rc1, expected),
`logs/phase-bdwlctl1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
