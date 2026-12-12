# FWFILENAME1 audit — `FWFileName` token census in qcwlan7150.sys (phase-fwfilename1)

Lane FWFILENAME1 (wifi priority). Read-only, Python stdlib strings only,
`nice -n 10`, ≤30s. No builds, no device, no network, no QEMU, no
disassemblers. Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-fwfilename1/` (seed copy, removed, verified absent).
Read first: `BOARDDATA1-AUDIT.md` (value-name set x8 — `BoardDataFileName`/
`BoardDataFilePath`, `MacLocation`, `DBFileName`, `FWFileName`,
`BoardDataCtlFileName`, `LoadDppBDF`, `NaNMaxReqs` — as whole UTF-16LE
config-key-name runs @0x1df858-0x1df960, plus ASCII `scn->FWFileName`
field logs @0x1f6528/@0x1f6558; window method verbatim),
`MACLOC1-AUDIT.md` (config-window method: same UTF-16LE key-name region,
`data.msc` / `bdwlctl.bin` bare ASCII literals between key names).
Harness: `scripts/test-fwfilename1.py`.
Logs: `logs/phase-fwfilename1-*.log`.

Method: case-insensitive byte find for census (exact hit case noted
where it differs). Windows ±128 B per hit, half-open
`[hit-128, hit+128)`. Quoted runs = interior printable runs only
(runs touching a window edge are truncated and excluded): ASCII
runs 0x20-0x7e len>=4, UTF-16LE runs of (printable,0x00) pairs
>=4 chars. Run offset = run start (token start differs where
noted). `UTF16:` prefix = UTF-16LE run, others ASCII. Verbatim.
Hits x3 (≤6 cap stated). Overlapping ASCII windows share runs;
shared runs are quoted once in deduped cluster tables (§2), so
quoted interior runs total 14 (≤25 cap), not the per-hit sum 17
(7+5+5).

## Verdict (answer first)

**FWFILENAME-HITS-NAMED** — live sys size/sha MATCH BOARDDATA1 exactly
(2604808 B, no mismatch headline). Census: `FWFileName` ASCII x2
@0x1f6531/@0x1f6561 + UTF-16LE x1 @0x1df870 = 3 hits, all exact case.
Roles: UTF-16LE hit is the whole config-key-name run `FWFileName`
in the value-name sequence of BOARDDATA1 §3 (between `NaNMaxReqs`
and `BoardDataCtlFileName`); ASCII hits are `scn->FWFileName`
tails (+9 into their runs) in logs
`%s: scn->FWFileName add default PATH %s` and
`%s: scn->FWFileName path+nameFromRegKey %s`, beside the bare
default-path prefix `\SystemRoot\System32\drivers\` @0x1f6508
(no filename suffix). Firmware-name adjacency (§3): `bdwlan` CI
x3 whole-file (ASCII x1 @0x1f7925, UTF-16LE x2
@0x1cdf1c/@0x1cdf3c), `wlanmdsp` CI x0/x0; nearest `bdwlan` hit to
the first `FWFileName` hit (@0x1df870) is @0x1cdf3c, 71988 B
(0x11934) away. In-window (§3): no `bdwlan` / `wlanmdsp` string in
any `FWFileName` window; the only in-window `.bin` string is
`bdwlctl.bin` @0x1df8b8 in the UTF-16LE hit window (between
`BoardDataCtlFileName` and `BoardDataFileName`, not assignable to
`FWFileName` by adjacency alone). Gaps: no firmware filename
default *value* (`bdwlan*.bin` / `wlanmdsp*.bin`) in any window;
strings alone cannot prove runtime lookup/population (no
disassembly in scope).

## 1. Identity spot + census (live actuals)

| File | Size B (live) | sha256 (live) | vs BOARDDATA1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Token | Encoding | Count | Offsets (live actuals) | Exact case at hits |
|---|---|---|---|---|
| `FWFileName` | ASCII | 2 | `[0x1f6531, 0x1f6561]` | `FWFileName` x2 |
| `FWFileName` | UTF-16LE | 1 | `[0x1df870]` | `FWFileName` |
| **Total** | — | **3** | — | ≤6 cap |

Per-hit windows and token-in-run position:

| Hit | Window | Interior runs in window | Token position |
|---|---|---|---|
| `FWFileName` UTF-16LE @0x1df870 | 0x1df7f0-0x1df8f0 | 7 | token = whole run @0x1df870 |
| `FWFileName` ASCII @0x1f6531 | 0x1f64b1-0x1f65b1 | 5 | +9 into run @0x1f6528 (`scn->FWFileName` tail) |
| `FWFileName` ASCII @0x1f6561 | 0x1f64e1-0x1f65e1 | 5 | +9 into run @0x1f6558 (`scn->FWFileName` tail) |

## 2. Windows ±128 B — deduped interior runs with offsets (14 quoted)

### UTF-16LE hit @0x1df870 — config-key-name region (7 runs)

| Run offset | Verbatim run |
|---|---|
| 0x1df7f8 | UTF16:`txThrottlingWindowsLevel4` |
| 0x1df830 | UTF16:`bugcheckInMemLeak` |
| 0x1df858 | UTF16:`NaNMaxReqs` |
| 0x1df870 | UTF16:`FWFileName` |
| 0x1df888 | UTF16:`BoardDataCtlFileName` |
| 0x1df8b8 | `bdwlctl.bin` |
| 0x1df8c8 | UTF16:`BoardDataFileName` |

Reading: token is the whole UTF-16LE run, in the BOARDDATA1
value-name sequence (`NaNMaxReqs`, `FWFileName`,
`BoardDataCtlFileName`, `BoardDataFileName`, …). Bare ASCII
`bdwlctl.bin` @0x1df8b8 (72 B / 0x48 after the token start) sits
between `BoardDataCtlFileName` and `BoardDataFileName` — the
sequence slot BOARDDATA1 already flagged as unassignable by
adjacency. Edge case: UTF16:`BoardDataFilePath` @0x1df8f0
starts exactly at this window's right edge 0x1df8f0, hence is
not interior and not in the half-open slice.

### ASCII cluster — hits @0x1f6531/@0x1f6561 (7 runs)

Union window 0x1f64b1-0x1f65e1. Last column = hit(s) whose ±128 B
window contains the run as an interior run.

| Run offset | Verbatim run | Interior to hit(s) |
|---|---|---|
| 0x1f64c0 | `hif_open failed!` | 0x1f6531 |
| 0x1f64d8 | UTF16:`IoGetDriverDirectory` | 0x1f6531 |
| 0x1f64e2 | UTF16:`DriverDirectory` | 0x1f6561 |
| 0x1f6508 | `\SystemRoot\System32\drivers\` | 0x1f6531, 0x1f6561 |
| 0x1f6528 | `%s: scn->FWFileName add default PATH %s` | 0x1f6531, 0x1f6561 |
| 0x1f6558 | `%s: scn->FWFileName path+nameFromRegKey %s` | 0x1f6531, 0x1f6561 |
| 0x1f6588 | `%s: len=%d pMpRegParameters->BoardDataFilePath %s` | 0x1f6561 |

Reading (same underlying run, two window views): UTF16
`IoGetDriverDirectory` @0x1f64d8 (interior to @0x1f6531) and
UTF16 `DriverDirectory` @0x1f64e2 (the suffix left interior by
@0x1f6561's left edge 0x1f64e1, 1 B before the suffix start) are
one UTF-16LE string seen through two overlapping windows; both
rows are quoted per the mechanical interior-run rule. The only
default-path literal in either ASCII window is the bare prefix
`\SystemRoot\System32\drivers\` @0x1f6508 (trailing backslash,
no filename), between the driver-directory name and the two
`scn->FWFileName` logs (`add default PATH`, `path+nameFromRegKey`).
Edge-truncated runs excluded here: `cation failed!` @0x1f64b1
touching @0x1f6531's left edge; the `BoardDataFilePath` field
log @0x1f6588 touching @0x1f6531's right edge (quoted via
@0x1f6561); the `BoardDataFileName` field log @0x1f65c0 touching
@0x1f6561's right edge (not interior to any `FWFileName` hit).

Window summary: per-hit interior counts 7+5+5 = 17, deduped
quoted runs 7+7 = 14, all interior to at least one hit window.

## 3. Firmware-name adjacency — `bdwlan` / `wlanmdsp` / `.bin`

Whole-file token counts (case-insensitive, live actuals).
Pooled = ASCII + UTF-16LE hits sorted. First `FWFileName` hit =
lowest pooled offset = UTF-16LE @0x1df870.

| Token | ASCII count/offsets | UTF-16LE count/offsets | Pooled | Nearest hit to first `FWFileName` @0x1df870 |
|---|---|---|---|---|
| `bdwlan` | x1 `[0x1f7925]` | x2 `[0x1cdf1c, 0x1cdf3c]` | x3 `[0x1cdf1c, 0x1cdf3c, 0x1f7925]` | `@0x1cdf3c` (UTF-16LE), distance 71988 B (0x11934), preceding |
| `wlanmdsp` | x0 `[]` | x0 `[]` | x0 `[]` | none — distance n/a |

`bdwlan` containing runs (verbatim, for context; not FW windows):
ASCII token @0x1f7925 is +29 into run @0x1f7908
`\SystemRoot\System32\DRIVERS\bdwlan30.bin`; UTF-16LE token
@0x1cdf1c is +2 chars into run @0x1cdf18 UTF16:`%sbdwlanu.b%s`;
UTF-16LE token @0x1cdf3c is +2 chars into run @0x1cdf38
UTF16:`%sbdwlan.b%s`. Per-encoding nearest to @0x1df870:
ASCII-only nearest @0x1f7925, distance 98485 B (0x180b5),
following; UTF-16LE nearest is the pooled nearest @0x1cdf3c
above. `wlanmdsp` has no containing run (x0 both encodings).

Per-hit in-window Y/N (full ±128 B slice, ASCII+UTF-16LE CI;
token must lie fully inside the slice). `N/N` = ASCII N /
UTF-16LE N (x0 in that encoding).

| Hit | `bdwlan` | `wlanmdsp` | `.bin` |
|---|---|---|---|
| UTF-16LE @0x1df870 | N/N x0 | N/N x0 | Y ASCII @0x1df8bf (inside `bdwlctl.bin` @0x1df8b8); UTF-16LE N |
| ASCII @0x1f6531 | N/N x0 | N/N x0 | N/N x0 |
| ASCII @0x1f6561 | N/N x0 | N/N x0 | N/N x0 |

Reading: the UTF-16LE window's only `.bin` string is
`bdwlctl.bin` — it contains `bdwl` but not the `bdwlan` token,
and it sits in the `BoardDataCtlFileName`/`BoardDataFileName`
slot, 72 B after `FWFileName`. Neither ASCII window contains
any `bdwlan` / `wlanmdsp` / `.bin` string; their default-value
context is the bare path prefix `\SystemRoot\System32\drivers\`
@0x1f6508 plus the `add default PATH` / `path+nameFromRegKey`
log wording (§2), with no filename literal.

## 4. Gaps

- No firmware filename default *value* for `FWFileName` in any
  ±128 B window: no `bdwlan*.bin`, no `wlanmdsp*.bin`, and no
  `.bin` string at all besides `bdwlctl.bin` @0x1df8b8 in the
  UTF-16LE key-name sequence. Adjacency alone cannot assign
  `bdwlctl.bin` to `FWFileName`.
- `wlanmdsp` occurs x0 whole-file (ASCII and UTF-16LE), so no
  in-sys default firmware name of that form is present as a
  string; the nearest `bdwlan` string is 71988 B from the first
  `FWFileName` hit (far outside any window).
- The ASCII windows' default-path literal is a bare prefix
  (`\SystemRoot\System32\drivers\`, no filename). The log
  wording (`add default PATH %s`, `path+nameFromRegKey %s`)
  names the mechanism but strings do not prove the runtime
  registry value, the appended filename, or which code path
  composes them (no disassembly in scope).
- Edge-touching runs excluded from §2 interior tables per
  method (left/right edge cases noted in §2); §3 slice search
  still covers them (the `BoardDataFilePath` @0x1df8f0 at the
  UTF-16LE window end changes no Y/N in §3).

## 5. Harness

`scripts/test-fwfilename1.py` (stdlib only, `nice -n 10`, ≤30s):
live size/sha of qcwlan7150.sys vs §1; CI census of `FWFileName`
(ASCII `[0x1f6531, 0x1f6561]`, UTF-16LE `[0x1df870]`, exact case);
whole-file CI census of `bdwlan` (ASCII `[0x1f7925]`, UTF-16LE
`[0x1cdf1c, 0x1cdf3c]`) and `wlanmdsp` (`[]`/`[]`) with nearest-hit
distances to first `FWFileName` hit @0x1df870 asserted (71988 B
pooled / 98485 B ASCII-only) and `bdwlan` containing-run bytes;
±128 B interior-run extraction per hit asserted exact (per-hit
7+5+5, deduped 14 per §2); per-hit adjacency offsets asserted
exact for `bdwlan`/`wlanmdsp`/`.bin` (ASCII+UTF-16LE, §3); this
audit's tokens (verdict, sha, offsets, key runs, log formats,
distances). `--seed` copies this audit into
`tmp/phase-fwfilename1/`, flips `FWFILENAME-HITS-NAMED` ->
`FWFILENAME-ZZZZZZZ-HITS-NAMED` in the copy -> token check must
FAIL rc1 (expected). Scratch removed on exit in all modes;
normal mode asserts scratch absent.
Logs: `logs/phase-fwfilename1-harness.log` (PASS rc0),
`logs/phase-fwfilename1-seed.log` (FAIL rc1, expected),
`logs/phase-fwfilename1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
