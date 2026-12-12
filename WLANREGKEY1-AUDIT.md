# WLANREGKEY1 audit — registry key paths in qcwlan7150.sys (phase-wlanregkey1)

Lane WLANREGKEY1. Read-only, Python stdlib strings only, `nice -n 10`,
≤30s. No builds, no device, no network, no QEMU, no disassemblers.
Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-wlanregkey1/` (seed copy, removed, verified absent).
Read first: `DATAMSCDB1-AUDIT.md` (ASCII `DBFileName` x2
@0x1f66e1/@0x1f6711, UTF-16LE x1 @0x1df948; runs
`%s: scn->DBFileName add default PATH %s` +
`path+nameFromRegKey %s`; `BoardDataFilePath` UTF-16 nearby;
no literal registry path in its ±192 B windows),
`DATAMSCCTX1-AUDIT.md` (sys hit contexts, sys path+sha).
Harness: `scripts/test-wlanregkey1.py`.
Logs: `logs/phase-wlanregkey1-*.log`.

Method: case-insensitive byte find (lowercased bytes) for census.
Windows ±256 B per ASCII hit. Quoted runs = interior printable runs
only (runs touching a window edge are truncated and excluded):
ASCII runs 0x20-0x7e len>=4, UTF-16LE runs of (printable,0x00)
pairs >=4 chars. Run offset = run start (token start differs where
noted). `UTF16:` prefix = UTF-16LE run, others ASCII. Verbatim.
Total quoted runs 26 (13+13, ≤30 cap; the two windows overlap, so
shared runs are quoted once per hit and counted in the total).
Path-class census per window over the full ±256 B slice (edge runs
included for this byte search): `Parameters`, `CurrentControlSet`,
`Services` (ASCII CI + UTF-16LE CI) and backslash byte 0x5c.

## Verdict (answer first)

**WLANREGKEY-NO-PATH-STRINGS** — live sys size/sha MATCH
DATAMSCDB1 exactly (2604808 B, no mismatch headline); ASCII
`DBFileName` hits re-located at 0x1f66e1/@0x1f6711, no drift.
Basis: zero backslash bytes in either ±256 B window, zero
`CurrentControlSet` and zero `Services` (ASCII+UTF-16LE) in either
window, and `Parameters` x1 in hit-1 window only — as the tail of
the field name `pMpRegParameters` in a log format, not a
`\Parameters\` path segment — x0 in hit-2 window. No literal
registry path string (`...\Services\...`, `...\Parameters\...`,
any backslash path) exists in either window; registry sourcing is
named only by wording (`RegPath`, `path+nameFromRegKey`). Whole-file
Reg-API census: `RtlQueryRegistry`/`ZwOpenKey`/`RegQuery`/
`RtlReadRegistry` all x0. Gaps: strings alone cannot show the
runtime key path passed to any lookup (no disassembly in scope).

## 1. Identity spot + ASCII hit relocation vs DATAMSCDB1

| File | Size B (live) | sha256 (live) | vs DATAMSCDB1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Encoding | Audit offsets | Live actual offsets | Drift |
|---|---|---|---|
| ASCII | `[0x1f66e1, 0x1f6711]` | `[0x1f66e1, 0x1f6711]` | none |
| UTF-16LE (anchor) | `[0x1df948]` | `[0x1df948]` | none |

## 2. Windows ±256 B — interior runs with offsets (26 quoted)

Path-class column = `Parameters`/`CurrentControlSet`/`Services`/
backslash token inside that run (— = none). Per-window path-class
counts (full slice, ASCII CI + UTF-16LE CI): hit @0x1f66e1 —
`Parameters` x1, `CurrentControlSet` x0, `Services` x0,
backslash x0; hit @0x1f6711 — `Parameters` x0,
`CurrentControlSet` x0, `Services` x0, backslash x0.

### Hit ASCII @0x1f66e1 — window 0x1f65e1-0x1f67e1 (13 runs)

| Run offset | Verbatim run | Path-class token in run |
|---|---|---|
| 0x1f65f8 | `%s: len=%d pMpRegParameters->MacLocation %s` | `Parameters` (in `pMpRegParameters`) |
| 0x1f6628 | `%s: boarddata_Path+Name %s` | — |
| 0x1f6648 | `macaddress.txt` | — |
| 0x1f6658 | `%s: Not get MacLocationPath From RegPath ` | — |
| 0x1f6688 | `%s: MacLocationPathName %s` | — |
| 0x1f66a8 | `%s: alloc fail` | — |
| 0x1f66b8 | `%s: Wstring to Mstring fail` | — |
| 0x1f66d8 | `%s: scn->DBFileName add default PATH %s` | — |
| 0x1f6708 | `%s: scn->DBFileName path+nameFromRegKey %s` | — |
| 0x1f6738 | `get_macaddress_from_DPP ` | — |
| 0x1f6760 | `wait too long time: %llu us for pending frames : %d, loop= %d.` | — |
| 0x1f67a0 | `ol_ath_suspend` | — |
| 0x1f67b0 | `%s: return without suspend adapter in rejuvenate` | — |

Reading: the only path-class token is `Parameters` @0x1f6609,
the tail of `pMpRegParameters` (field name in a log format, token
@0x1f6606 for `RegParameters`) — no backslash, no key-path segment.
Registry wording, not a path: `RegPath` @0x1f6679 (in run
0x1f6658), `RegKey` @0x1f6729 (in run 0x1f6708,
`path+nameFromRegKey`). `DBFileName` token @0x1f66e1 is +9 into
run 0x1f66d8.

### Hit ASCII @0x1f6711 — window 0x1f6611-0x1f6811 (13 runs)

| Run offset | Verbatim run | Path-class token in run |
|---|---|---|
| 0x1f6628 | `%s: boarddata_Path+Name %s` | — |
| 0x1f6648 | `macaddress.txt` | — |
| 0x1f6658 | `%s: Not get MacLocationPath From RegPath ` | — |
| 0x1f6688 | `%s: MacLocationPathName %s` | — |
| 0x1f66a8 | `%s: alloc fail` | — |
| 0x1f66b8 | `%s: Wstring to Mstring fail` | — |
| 0x1f66d8 | `%s: scn->DBFileName add default PATH %s` | — |
| 0x1f6708 | `%s: scn->DBFileName path+nameFromRegKey %s` | — |
| 0x1f6738 | `get_macaddress_from_DPP ` | — |
| 0x1f6760 | `wait too long time: %llu us for pending frames : %d, loop= %d.` | — |
| 0x1f67a0 | `ol_ath_suspend` | — |
| 0x1f67b0 | `%s: return without suspend adapter in rejuvenate` | — |
| 0x1f67e8 | `non-WoW` | — |

Reading: no path-class token at all in this window (`Parameters`
@0x1f6609 lies before the window start 0x1f6611; `CurrentControlSet`
x0, `Services` x0, backslash x0 over the full slice). Same registry
wording as hit 1 (`RegPath` @0x1f6679, `path+nameFromRegKey`).
`DBFileName` token @0x1f6711 is +9 into run 0x1f6708. No UTF-16LE
runs in either window (e.g. `BoardDataFilePath` UTF-16 @0x1df8f0
from DATAMSCDB1 is far outside both windows).

Window summary: 13 + 13 = 26 runs quoted, all interior.
Path-class per window: hit 1 `Parameters` x1 only; hit 2 none.

## 3. Reg-API whole-file census (ASCII, case-insensitive)

Substring census over the whole sys (a hit would also catch
longer names sharing the prefix, e.g. `RegQueryValue...`).

| Token | Count (live) | First-hit offset |
|---|---|---|
| `RtlQueryRegistry` | 0 | — none |
| `ZwOpenKey` | 0 | — none |
| `RegQuery` | 0 | — none |
| `RtlReadRegistry` | 0 | — none |

## 4. Gaps

- No literal registry path string in either ±256 B window: no
  backslash byte at all (full-slice search, edge runs included),
  `CurrentControlSet` x0 / `Services` x0 per window, `Parameters`
  only as `pMpRegParameters` field tail in hit-1 window.
- Registry sourcing is named only by log wording (`RegPath`,
  `path+nameFromRegKey`, `pMpRegParameters->MacLocation`); the
  actual key path and lookup call are not strings in scope, and
  the four Reg-API name tokens are absent whole-file.
- Edge-touching runs excluded from §2 tables per method; the
  full-slice backslash/token census above still covers them.

## 5. Harness

`scripts/test-wlanregkey1.py` (stdlib only, `nice -n 10`, ≤30s):
live size/sha of qcwlan7150.sys vs §1; CI census of `DBFileName`
(ASCII `[0x1f66e1, 0x1f6711]`, UTF-16LE anchor `[0x1df948]`);
±256 B interior-run extraction asserted exact (26 runs,
offsets+text per §2); per-window path-class flags
(`Parameters`/`CurrentControlSet`/`Services` ASCII+UTF-16LE CI +
backslash byte count) asserted exact; whole-file Reg-API census
asserted x0 for all four tokens (§3); this audit's tokens
(verdict, sha, offsets, key runs, log formats, API names).
`--seed` copies this audit into `tmp/phase-wlanregkey1/`, flips
`WLANREGKEY-NO-PATH-STRINGS` -> `WLANREGKEY-ZZZZZZZ-NO-PATH-STRINGS`
in the copy -> token check must FAIL rc1 (expected). Scratch
removed on exit in all modes; normal mode asserts scratch absent.
Logs: `logs/phase-wlanregkey1-harness.log` (PASS rc0),
`logs/phase-wlanregkey1-seed.log` (FAIL rc1, expected),
`logs/phase-wlanregkey1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
