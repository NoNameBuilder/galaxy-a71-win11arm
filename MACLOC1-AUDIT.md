# MACLOC1 audit — `MacLocation` token census in qcwlan7150.sys (phase-macloc1)

Lane MACLOC1. Read-only, Python stdlib strings only, `nice -n 10`,
≤30s. No builds, no device, no network, no QEMU, no disassemblers.
Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-macloc1/` (seed copy, removed, verified absent).
Read first: `WLANREGKEY1-AUDIT.md` (`Parameters` x1 as
`pMpRegParameters->MacLocation` field tail in run @0x1f65f8;
Reg-API tokens x0; no literal registry path in its windows),
`DATAMSCDB1-AUDIT.md` (`DBFileName` from regkey path+name; UTF-16LE
`MacLocation` run @0x1df930 beside `DBFileName`/`data.msc`).
Harness: `scripts/test-macloc1.py`.
Logs: `logs/phase-macloc1-*.log`.

Method: case-insensitive byte find for census (all hits are exact-case
`MacLocation`). Windows ±128 B per hit, half-open
`[hit-128, hit+128)`. Quoted runs = interior printable runs only
(runs touching a window edge are truncated and excluded): ASCII
runs 0x20-0x7e len>=4, UTF-16LE runs of (printable,0x00) pairs
>=4 chars. Run offset = run start (token start differs where
noted). `UTF16:` prefix = UTF-16LE run, others ASCII. Verbatim.
Hits x4 (≤6 cap stated). The three ASCII windows overlap; their
shared runs are quoted once in a deduped cluster table (§2), so
quoted interior runs total 17 (≤25 cap), not the per-hit sum 27.

## Verdict (answer first)

**MACLOC-HITS-NAMED** — live sys size/sha MATCH WLANREGKEY1 exactly
(2604808 B, no mismatch headline). `MacLocation` census: ASCII x3
@0x1f6615/@0x1f6664/@0x1f668c + UTF-16LE x1 @0x1df930 = 4 hits.
Roles: UTF-16LE hit is the whole config-key-name run `MacLocation`
(beside `DBFileName` + default literal `data.msc`); ASCII hit 1 is
the struct-field tail `pMpRegParameters->MacLocation`; ASCII hits
2-3 are prefixes of the log identifiers `MacLocationPath` /
`MacLocationPathName`. Default-path adjacency (§3): only the
UTF-16LE hit window contains all three of `data.msc` (ASCII),
`DBFileName` (UTF-16LE) and `BoardDataFilePath` (UTF-16LE); each
ASCII window contains at most one of the three tokens. Gaps: no
literal path value for `MacLocation` in any window; strings alone
cannot prove its runtime source (no disassembly in scope).

## 1. Identity spot + `MacLocation` census (live actuals)

| File | Size B (live) | sha256 (live) | vs WLANREGKEY1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Encoding | Count | Offsets (live actuals) | Token case at hits |
|---|---|---|---|
| ASCII | 3 | `[0x1f6615, 0x1f6664, 0x1f668c]` | `MacLocation` x3 |
| UTF-16LE | 1 | `[0x1df930]` | `MacLocation` |
| **Total** | **4** | — | ≤6 cap |

Per-hit windows and token-in-run position:

| Hit | Window | Interior runs in window | Token position |
|---|---|---|---|
| UTF-16LE @0x1df930 | 0x1df8b0-0x1df9b0 | 8 | token = whole run @0x1df930 |
| ASCII @0x1f6615 | 0x1f6595-0x1f6695 | 5 | +29 into run @0x1f65f8 (field tail) |
| ASCII @0x1f6664 | 0x1f65e4-0x1f66e4 | 7 | +12 into run @0x1f6658 (`MacLocationPath` prefix) |
| ASCII @0x1f668c | 0x1f660c-0x1f670c | 7 | +4 into run @0x1f6688 (`MacLocationPathName` prefix) |

## 2. Windows ±128 B — deduped interior runs with offsets (17 quoted)

### UTF-16LE hit @0x1df930 — config-key-name region (8 runs)

| Run offset | Verbatim run |
|---|---|
| 0x1df8b8 | `bdwlctl.bin` |
| 0x1df8c8 | UTF16:`BoardDataFileName` |
| 0x1df8f0 | UTF16:`BoardDataFilePath` |
| 0x1df918 | UTF16:`LoadDppBDF` |
| 0x1df930 | UTF16:`MacLocation` |
| 0x1df948 | UTF16:`DBFileName` |
| 0x1df960 | `data.msc` |
| 0x1df970 | UTF16:`D3TimingOpEnable` |

Reading: the token is the whole UTF-16LE run, in a sequence of
UTF-16LE config-key names (`BoardDataFileName`,
`BoardDataFilePath`, `LoadDppBDF`, `MacLocation`, `DBFileName`).
Bare ASCII `data.msc` @0x1df960 follows `DBFileName`.

### ASCII cluster — deduped across hits @0x1f6615/@0x1f6664/@0x1f668c (9 runs)

Union window 0x1f6595-0x1f670c. Last column = hit(s) whose ±128 B
window contains the run as an interior run.

| Run offset | Verbatim run | Interior to hit(s) |
|---|---|---|
| 0x1f65c0 | `%s: len=%d pMpRegParameters->BoardDataFileName %s` | 0x1f6615 |
| 0x1f65f8 | `%s: len=%d pMpRegParameters->MacLocation %s` | 0x1f6615, 0x1f6664 |
| 0x1f6628 | `%s: boarddata_Path+Name %s` | 0x1f6615, 0x1f6664, 0x1f668c |
| 0x1f6648 | `macaddress.txt` | 0x1f6615, 0x1f6664, 0x1f668c |
| 0x1f6658 | `%s: Not get MacLocationPath From RegPath ` | 0x1f6615, 0x1f6664, 0x1f668c |
| 0x1f6688 | `%s: MacLocationPathName %s` | 0x1f6664, 0x1f668c |
| 0x1f66a8 | `%s: alloc fail` | 0x1f6664, 0x1f668c |
| 0x1f66b8 | `%s: Wstring to Mstring fail` | 0x1f6664, 0x1f668c |
| 0x1f66d8 | `%s: scn->DBFileName add default PATH %s` | 0x1f668c |

Reading (struct-field neighbours): ASCII hit 1 @0x1f6615 is the
tail of `pMpRegParameters->MacLocation` in run @0x1f65f8, in a
sequence of same-format field logs:
`%s: len=%d pMpRegParameters->BoardDataFilePath %s`
(full run @0x1f6588 — touches the left edge of hit 0x1f6615's
window, excluded from the interior table; token @0x1f65a5, see §3),
`pMpRegParameters->BoardDataFileName` @0x1f65c0, then
`pMpRegParameters->MacLocation` @0x1f65f8. Hits 2-3 are not field
names: @0x1f6664 is the prefix of `MacLocationPath` in
`%s: Not get MacLocationPath From RegPath ` and @0x1f668c is the
prefix of `MacLocationPathName` in `%s: MacLocationPathName %s` —
log identifiers beside `boarddata_Path+Name`, `macaddress.txt`
and `scn->DBFileName` formats, not literal path strings.

Window summary: per-hit interior counts 8+5+7+7 = 27, deduped
quoted runs 8+9 = 17, all interior to at least one hit window.

## 3. Default-path adjacency per hit (full ±128 B slice, ASCII+UTF-16LE CI)

Token must lie fully inside the hit's slice. Y = present (offset
quoted), N = x0 in that encoding.

| Hit | `data.msc` | `DBFileName` | `BoardDataFilePath` |
|---|---|---|---|
| UTF-16LE @0x1df930 | Y ASCII @0x1df960; UTF-16LE N | ASCII N; Y UTF-16LE @0x1df948 | ASCII N; Y UTF-16LE @0x1df8f0 |
| ASCII @0x1f6615 | N/N x0 | N/N x0 | Y ASCII @0x1f65a5; UTF-16LE N |
| ASCII @0x1f6664 | N/N x0 | N/N x0 * | N/N x0 |
| ASCII @0x1f668c | N/N x0 | Y ASCII @0x1f66e1; UTF-16LE N | N/N x0 |

* Hit @0x1f6664: `DBFileName` token @0x1f66e1 begins 3 B before
its window end 0x1f66e4, so the full token is not inside the
slice (x0 by full-token search; its run @0x1f66d8 is likewise
edge-truncated here and quoted via hit @0x1f668c). Second
`DBFileName` ASCII token @0x1f6711 lies beyond hit @0x1f668c's
window end 0x1f670c, hence not counted there.

Reading: `data.msc` adjacency Y only in the UTF-16LE key-name
window. `BoardDataFilePath` Y in that window (UTF-16LE) and in
ASCII hit 1's window (ASCII @0x1f65a5, the edge-truncated field
run of §2). `DBFileName` Y in the UTF-16LE window and in ASCII
hit 3's window only.

## 4. Gaps

- No literal filesystem or registry path value for `MacLocation`
  in any ±128 B window: the UTF-16LE hit is a bare key name, the
  ASCII hits are a struct-field log tail and `MacLocationPath` /
  `MacLocationPathName` log identifiers. Neither identifier run
  contains a path separator or a path value.
- Strings cannot prove how `pMpRegParameters->MacLocation` is
  populated or read, nor the runtime key lookup for the UTF-16LE
  `MacLocation` key name (no disassembly in scope).
- Edge-touching runs excluded from §2 interior tables per method;
  §3 token search over the full slice still covers them (noted
  where it changes a Y/N, §3 * and `BoardDataFilePath` @0x1f65a5).

## 5. Harness

`scripts/test-macloc1.py` (stdlib only, `nice -n 10`, ≤30s):
live size/sha of qcwlan7150.sys vs §1; CI census of `MacLocation`
(ASCII `[0x1f6615, 0x1f6664, 0x1f668c]`, UTF-16LE `[0x1df930]`);
±128 B interior-run extraction per hit asserted exact (per-hit
8+5+7+7, deduped 17 per §2); per-hit adjacency offsets asserted
exact for `data.msc`/`DBFileName`/`BoardDataFilePath` (ASCII+
UTF-16LE, §3); this audit's tokens (verdict, sha, offsets, key
runs, log formats). `--seed` copies this audit into
`tmp/phase-macloc1/`, flips `MACLOC-HITS-NAMED` ->
`MACLOC-ZZZZZZZ-HITS-NAMED` in the copy -> token check must FAIL
rc1 (expected). Scratch removed on exit in all modes; normal
mode asserts scratch absent.
Logs: `logs/phase-macloc1-harness.log` (PASS rc0),
`logs/phase-macloc1-seed.log` (FAIL rc1, expected),
`logs/phase-macloc1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
