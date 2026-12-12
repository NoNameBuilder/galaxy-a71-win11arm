# BOARDDATA1 audit — `BoardDataFilePath`/`BoardDataFileName` census in qcwlan7150.sys (phase-boarddata1)

Lane BOARDDATA1. Read-only, Python stdlib strings only, `nice -n 10`,
≤30s. No builds, no device, no network, no QEMU, no disassemblers.
Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-boarddata1/` (seed copy, removed, verified absent).
Read first: `MACLOC1-AUDIT.md` (`MacLocation` x4: UTF-16LE key name
@0x1df930, ASCII field/log hits @0x1f6615/@0x1f6664/@0x1f668c;
neighbours `->BoardDataFilePath`/`->BoardDataFileName` in
`%s: len=%d pMpRegParameters->MacLocation %s` window @0x1f65f8),
`DATAMSCDB1-AUDIT.md` (UTF-16LE `BoardDataFilePath` @0x1df8f0 near
`DBFileName` @0x1df948 + `data.msc` @0x1df960).
Harness: `scripts/test-boarddata1.py`.
Logs: `logs/phase-boarddata1-*.log`.

Method: case-insensitive byte find for census (exact hit case noted
where it differs). Windows ±128 B per hit, half-open
`[hit-128, hit+128)`. Quoted runs = interior printable runs only
(runs touching a window edge are truncated and excluded): ASCII
runs 0x20-0x7e len>=4, UTF-16LE runs of (printable,0x00) pairs
>=4 chars. Run offset = run start (token start differs where
noted). `UTF16:` prefix = UTF-16LE run, others ASCII. Verbatim.
Hits per token ≤6 cap stated (Path 2, Name 3). Overlapping windows
share runs; shared runs are quoted once in deduped cluster tables
(§2), so quoted interior runs total 21 (≤25 cap), not the per-hit
sum 30 (8+8+5+5+4).

## Verdict (answer first)

**BOARDDATA-NAMES-NAMED** — live sys size/sha MATCH MACLOC1 exactly
(2604808 B, no mismatch headline). Census: `BoardDataFilePath`
ASCII x1 @0x1f65a5 + UTF-16LE x1 @0x1df8f0 = 2 hits;
`BoardDataFileName` ASCII x2 @0x1f65dd/@0x1f7838 + UTF-16LE x1
@0x1df8c8 = 3 hits. Roles: each UTF-16LE hit is the whole
config-key-name run (`BoardDataFilePath` / `BoardDataFileName`) in
one UTF-16LE key-name sequence with `FWFileName`,
`BoardDataCtlFileName`, `LoadDppBDF`, `MacLocation`, `DBFileName`;
each first ASCII hit is the struct-field tail
`pMpRegParameters->BoardDataFilePath` /
`pMpRegParameters->BoardDataFileName` in same-format
`%s: len=%d pMpRegParameters->... %s` logs; the second ASCII
`BoardDataFileName` hit @0x1f7838 is a distinct log run
`BoarddataFileName registry exist failed,  get from DPP` (exact
case `Boarddata`, lowercase `d`) beside a cached/no-board-data
log pair and the fallback literal
`\SystemRoot\System32\drivers\qca61x4.bin`. Value-name set (§3):
8 distinct UTF-16LE whole-run names. Gaps: no literal registry or
filesystem path *value* for `BoardDataFilePath` in any window;
strings alone cannot prove runtime lookup/population (no
disassembly in scope).

## 1. Identity spot + census (live actuals)

| File | Size B (live) | sha256 (live) | vs MACLOC1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Token | Encoding | Count | Offsets (live actuals) | Exact case at hits |
|---|---|---|---|---|
| `BoardDataFilePath` | ASCII | 1 | `[0x1f65a5]` | `BoardDataFilePath` |
| `BoardDataFilePath` | UTF-16LE | 1 | `[0x1df8f0]` | `BoardDataFilePath` |
| `BoardDataFileName` | ASCII | 2 | `[0x1f65dd, 0x1f7838]` | `BoardDataFileName` @0x1f65dd; `BoarddataFileName` @0x1f7838 |
| `BoardDataFileName` | UTF-16LE | 1 | `[0x1df8c8]` | `BoardDataFileName` |
| **Total** | — | **5** | — | ≤6 cap per token |

Per-hit windows and token-in-run position:

| Hit | Window | Interior runs in window | Token position |
|---|---|---|---|
| `BoardDataFileName` UTF-16LE @0x1df8c8 | 0x1df848-0x1df948 | 8 | token = whole run @0x1df8c8 |
| `BoardDataFilePath` UTF-16LE @0x1df8f0 | 0x1df870-0x1df970 | 8 | token = whole run @0x1df8f0 |
| `BoardDataFilePath` ASCII @0x1f65a5 | 0x1f6525-0x1f6625 | 5 | +29 into run @0x1f6588 (field tail) |
| `BoardDataFileName` ASCII @0x1f65dd | 0x1f655d-0x1f665d | 5 | +29 into run @0x1f65c0 (field tail) |
| `BoardDataFileName` ASCII @0x1f7838 | 0x1f77b8-0x1f78b8 | 4 | token (CI) = run start @0x1f7838, case differs |

## 2. Windows ±128 B — deduped interior runs with offsets (21 quoted)

### UTF-16LE cluster — hits @0x1df8c8/@0x1df8f0 (10 runs)

Union window 0x1df848-0x1df970. Last column = hit(s) whose ±128 B
window contains the run as an interior run.

| Run offset | Verbatim run | Interior to hit(s) |
|---|---|---|
| 0x1df858 | UTF16:`NaNMaxReqs` | 0x1df8c8 |
| 0x1df870 | UTF16:`FWFileName` | 0x1df8c8 |
| 0x1df888 | UTF16:`BoardDataCtlFileName` | 0x1df8c8, 0x1df8f0 |
| 0x1df8b8 | `bdwlctl.bin` | 0x1df8c8, 0x1df8f0 |
| 0x1df8c8 | UTF16:`BoardDataFileName` | 0x1df8c8, 0x1df8f0 |
| 0x1df8f0 | UTF16:`BoardDataFilePath` | 0x1df8c8, 0x1df8f0 |
| 0x1df918 | UTF16:`LoadDppBDF` | 0x1df8c8, 0x1df8f0 |
| 0x1df930 | UTF16:`MacLocation` | 0x1df8c8, 0x1df8f0 |
| 0x1df948 | UTF16:`DBFileName` | 0x1df8f0 |
| 0x1df960 | `data.msc` | 0x1df8f0 |

Reading: both tokens are whole UTF-16LE runs in a sequence of
UTF-16LE config-key names: `FWFileName`,
`BoardDataCtlFileName`, `BoardDataFileName`, `BoardDataFilePath`,
`LoadDppBDF`, `MacLocation`, `DBFileName`. Bare ASCII
`bdwlctl.bin` @0x1df8b8 sits between `BoardDataCtlFileName` and
`BoardDataFileName`; bare ASCII `data.msc` @0x1df960 follows
`DBFileName`. Edge cases: `FWFileName` @0x1df870 touches the left
edge of the `BoardDataFilePath` window (starts at 0x1df870,
excluded there, quoted via the `BoardDataFileName` hit);
`DBFileName` @0x1df948 starts exactly at the right edge of the
`BoardDataFileName` window end 0x1df948, hence not interior to
that hit; `MacLocation` @0x1df930-0x1df946 is interior to the
`BoardDataFileName` hit by 2 B.

### ASCII field-log cluster — hits @0x1f65a5/@0x1f65dd (7 runs)

Union window 0x1f6525-0x1f665d.

| Run offset | Verbatim run | Interior to hit(s) |
|---|---|---|
| 0x1f6528 | `%s: scn->FWFileName add default PATH %s` | 0x1f65a5 |
| 0x1f6558 | `%s: scn->FWFileName path+nameFromRegKey %s` | 0x1f65a5 |
| 0x1f6588 | `%s: len=%d pMpRegParameters->BoardDataFilePath %s` | 0x1f65a5, 0x1f65dd |
| 0x1f65c0 | `%s: len=%d pMpRegParameters->BoardDataFileName %s` | 0x1f65a5, 0x1f65dd |
| 0x1f65f8 | `%s: len=%d pMpRegParameters->MacLocation %s` | 0x1f65a5, 0x1f65dd |
| 0x1f6628 | `%s: boarddata_Path+Name %s` | 0x1f65dd |
| 0x1f6648 | `macaddress.txt` | 0x1f65dd |

Reading (struct-field neighbours): the two ASCII hits are +29
tails of adjacent same-format field logs
`pMpRegParameters->BoardDataFilePath` @0x1f6588 (token @0x1f65a5),
`pMpRegParameters->BoardDataFileName` @0x1f65c0 (token @0x1f65dd),
`pMpRegParameters->MacLocation` @0x1f65f8 (token @0x1f6615, from
MACLOC1). Neighbouring field logs name `scn->FWFileName` with
`add default PATH %s` and `path+nameFromRegKey %s`; the
`boarddata_Path+Name` log and `macaddress.txt` literal are
interior only to the `BoardDataFileName` ASCII hit. Edge case:
the `scn->FWFileName path+nameFromRegKey` run @0x1f6558 is
edge-truncated in the @0x1f65dd window (starts 5 B before its
left edge 0x1f655d, quoted via the @0x1f65a5 hit).

### ASCII `BoardDataFileName` hit @0x1f7838 — standalone log region (4 runs)

Window 0x1f77b8-0x1f78b8. No other token hit in this window
(§3 adjacency all-empty except the token itself).

| Run offset | Verbatim run |
|---|---|
| 0x1f77d8 | `%s: Cached board data file found! Buffer = %p, Len = %d` |
| 0x1f7818 | `%s: no Board data file defined` |
| 0x1f7838 | `BoarddataFileName registry exist failed,  get from DPP` |
| 0x1f7870 | `\SystemRoot\System32\drivers\qca61x4.bin` |

Reading: token (case-insensitive) at 0x1f7838 is the start of the
run `BoarddataFileName registry exist failed,  get from DPP`
(exact case `BoarddataFileName`, two spaces after the comma —
verbatim). This is a log sentence, not a `pMpRegParameters->`
field tail and not a whole UTF-16LE key name. The only literal
filesystem path in any BoardData window is the following fallback
`\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870. Edge runs
excluded here: `igured board data file %s` @0x1f77b8 touching the
left edge and `\SystemRoot\System32\dri` @0x1f78a0 touching the
right edge.

Window summary: per-hit interior counts 8+8+5+5+4 = 30, deduped
quoted runs 10+7+4 = 21, all interior to at least one hit window.

## 3. Value-set table + per-hit slice adjacency

Distinct config value-name strings in the §2 windows (≤12;
actual 8). Counting rule: whole-run UTF-16LE key names in the
UTF-16LE cluster. The ASCII hits repeat the same names as
struct-field tails (`pMpRegParameters->BoardDataFilePath`,
`pMpRegParameters->BoardDataFileName`,
`pMpRegParameters->MacLocation`, `scn->FWFileName`), not as
separate value names, so they do not add rows. Bare ASCII
filename literals (`bdwlctl.bin` @0x1df8b8, `data.msc` @0x1df960,
`macaddress.txt` @0x1f6648) and the fallback path
`\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870 are default
values/paths, not value names, and are excluded from this table
(quoted in §2).

| # | Exact value-name string | Run offset | Hits whose window contains it |
|---|---|---|---|
| 1 | `BoardDataFileName` | UTF16 @0x1df8c8 (whole run) | 0x1df8c8, 0x1df8f0 |
| 2 | `BoardDataFilePath` | UTF16 @0x1df8f0 (whole run) | 0x1df8c8, 0x1df8f0 |
| 3 | `MacLocation` | UTF16 @0x1df930 (whole run) | 0x1df8c8, 0x1df8f0 |
| 4 | `DBFileName` | UTF16 @0x1df948 (whole run) | 0x1df8f0 only |
| 5 | `FWFileName` | UTF16 @0x1df870 (whole run) | 0x1df8c8 only |
| 6 | `BoardDataCtlFileName` | UTF16 @0x1df888 (whole run) | 0x1df8c8, 0x1df8f0 |
| 7 | `LoadDppBDF` | UTF16 @0x1df918 (whole run) | 0x1df8c8, 0x1df8f0 |
| 8 | `NaNMaxReqs` | UTF16 @0x1df858 (whole run) | 0x1df8c8 only |

Per-hit slice adjacency (full ±128 B slice, ASCII+UTF-16LE CI;
token must lie fully inside the slice). `DBFileName` ASCII tokens
@0x1f66e1/@0x1f6711 (DATAMSCDB1) lie outside every BoardData
window below.

| Hit | `MacLocation` | `DBFileName` | `BoardDataFilePath` | `BoardDataFileName` |
|---|---|---|---|---|
| UTF16 @0x1df8c8 | Y UTF16 @0x1df930 | N/N x0 (starts at window end) | Y UTF16 @0x1df8f0 | Y UTF16 @0x1df8c8 |
| UTF16 @0x1df8f0 | Y UTF16 @0x1df930 | Y UTF16 @0x1df948 | Y UTF16 @0x1df8f0 | Y UTF16 @0x1df8c8 |
| ASCII @0x1f65a5 | Y ASCII @0x1f6615 | N/N x0 | Y ASCII @0x1f65a5 | Y ASCII @0x1f65dd |
| ASCII @0x1f65dd | Y ASCII @0x1f6615 | N/N x0 | Y ASCII @0x1f65a5 | Y ASCII @0x1f65dd |
| ASCII @0x1f7838 | N/N x0 | N/N x0 | N/N x0 | Y ASCII @0x1f7838 |

Reading: the two UTF-16LE hits share one key-name region (all
four neighbour tokens present as UTF-16LE in the @0x1df8f0
window; `DBFileName` only there). The two first-cluster ASCII
hits share the field-log region (both BoardData tokens + the
`MacLocation` field tail, no `DBFileName`). The standalone
@0x1f7838 hit neighbours none of the four tokens.

## 4. Gaps

- No literal registry path and no filesystem path *value* for
  `BoardDataFilePath` in any ±128 B window: the UTF-16LE hit is a
  bare key name, the ASCII hit is a `pMpRegParameters->` field
  log tail. The `boarddata_Path+Name` log wording @0x1f6628 is
  interior only to the neighbouring `BoardDataFileName` ASCII
  hit, not a path value.
- The only path literal in any window is the fallback
  `\SystemRoot\System32\drivers\qca61x4.bin` @0x1f7870 beside the
  standalone `BoarddataFileName` (lowercase `d`) log run; strings
  do not prove it is the default for either BoardData token.
- Bare ASCII literals `bdwlctl.bin` @0x1df8b8 and `data.msc`
  @0x1df960 sit in the UTF-16LE key-name sequence, but adjacency
  alone cannot assign them to `BoardDataFileName` /
  `BoardDataFilePath` / `DBFileName`.
- Strings cannot prove how `pMpRegParameters->BoardDataFilePath`
  / `->BoardDataFileName` are populated or read, nor the runtime
  registry lookup for the UTF-16LE key names (no disassembly in
  scope).
- Edge-touching runs excluded from §2 interior tables per method;
  §3 slice search still covers them (noted where it changes a
  Y/N: `DBFileName` @0x1df948 at the @0x1df8c8 window end).

## 5. Harness

`scripts/test-boarddata1.py` (stdlib only, `nice -n 10`, ≤30s):
live size/sha of qcwlan7150.sys vs §1; CI census of both tokens
(Path ASCII `[0x1f65a5]`, UTF-16LE `[0x1df8f0]`; Name ASCII
`[0x1f65dd, 0x1f7838]`, UTF-16LE `[0x1df8c8]`); exact-case assert
`BoarddataFileName` @0x1f7838; ±128 B interior-run extraction
per hit asserted exact (per-hit 8+8+5+5+4, deduped 21 per §2);
per-hit adjacency offsets asserted exact for `MacLocation` /
`DBFileName` / `BoardDataFilePath` / `BoardDataFileName`
(ASCII+UTF-16LE, §3); this audit's tokens (verdict, sha, offsets,
key runs, log formats). `--seed` copies this audit into
`tmp/phase-boarddata1/`, flips `BOARDDATA-NAMES-NAMED` ->
`BOARDDATA-ZZZZZZZ-NAMES-NAMED` in the copy -> token check must
FAIL rc1 (expected). Scratch removed on exit in all modes;
normal mode asserts scratch absent.
Logs: `logs/phase-boarddata1-harness.log` (PASS rc0),
`logs/phase-boarddata1-seed.log` (FAIL rc1, expected),
`logs/phase-boarddata1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
