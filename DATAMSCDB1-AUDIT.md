# DATAMSCDB1 audit — `DBFileName` config source in qcwlan7150.sys (phase-datamscdb1)

Lane DATAMSCDB1. Read-only, Python stdlib strings only, `nice -n 10`,
≤30s. No builds, no device, no network, no QEMU, no disassemblers.
Staged sys read-only (sha spot-checked). Scratch only
`tmp/phase-datamscdb1/` (seed copy, removed, verified absent).
Read first: `DATAMSCCTX1-AUDIT.md` (sys hits ASCII 0x1df960/0x206414
UTF16 0x20607c; bare `data.msc` between UTF-16 `DBFileName`/
`D3TimingOpEnable`; `%sData.msc` beside `ZwCreateFile failed...default
db file`, `%s: DB file : %ls`; INF `data.msc` SourceDisksFiles:124 /
bdwlanFiles:150; sys path+sha), `DATAMSCREF1-AUDIT.md` (scope counts:
8 wifi INF/sys, token named only in qcwlan7150.sys/.inf).
Harness: `scripts/test-datamscdb1.py`. Logs: `logs/phase-datamscdb1-*.log`.

Method: case-insensitive byte find (lowercased bytes vs lowercased
`DBFileName`, ASCII and UTF-16LE) for census. Windows ±192 B per hit.
Quoted runs = interior printable runs only (runs touching a window
edge are truncated and excluded): ASCII runs 0x20-0x7e len>=4,
UTF-16LE runs of (printable,0x00) pairs >=4 chars. Run offset = run
start (token start differs where noted). `UTF16:` prefix = UTF-16LE
run, others ASCII. Verbatim. Total quoted runs 30 (11+10+9, ≤30 cap;
the two ASCII-hit windows overlap, so their shared runs are quoted
once per hit and counted in the total).

## Verdict (answer first)

**DATAMSCDB-SOURCE-NAMED** — live sys size/sha MATCH DATAMSCCTX1
exactly (2604808 B, no mismatch headline). `DBFileName` census:
ASCII x2 @0x1f66e1/@0x1f6711 + UTF-16LE x1 @0x1df948 = 3 hits (≤4 cap).
Source named at strings level: the UTF-16LE hit is the config-key
name `DBFileName` itself, with bare ASCII `data.msc` immediately
following it in the same string region (default-value token, Y in
that window only); the two ASCII hits are log formats naming the
same field — `%s: scn->DBFileName add default PATH %s` and
`%s: scn->DBFileName path+nameFromRegKey %s` — i.e. populated from a
default PATH and from a registry-key path+name. Gaps: no literal
registry path string in any ±192 B window, and strings alone cannot
prove the value/type assignment (no disassembly in scope).

## 1. Identity spot + `DBFileName` census vs DATAMSCCTX1

| File | Size B (live) | sha256 (live) | vs DATAMSCCTX1 |
|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` | MATCH |

| Encoding | Count | Offsets (live actuals) | Token case at hit |
|---|---|---|---|
| ASCII | 2 | `[0x1f66e1, 0x1f6711]` | `DBFileName` x2 |
| UTF-16LE | 1 | `[0x1df948]` | `DBFileName` |
| **Total** | **3** | — | — |

## 2. Sys windows ±192 B — interior runs with offsets (30 quoted)

`data.msc` in-window = ASCII or UTF-16LE `data.msc` (case-insens.)
inside the same ±192 B slice. Per hit Y/N below.

### Hit UTF-16LE @0x1df948 — key name, `data.msc` default literal Y (ASCII only)

Window 0x1df888-0x1dfa08. `data.msc`: ASCII **Y** (@0x1df960),
UTF-16LE N.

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
| 0x1df998 | UTF16:`RxFullOffloadEnable` |
| 0x1df9c0 | UTF16:`enableDMAv3` |
| 0x1df9d8 | UTF16:`NumOfMapRegisters` |

Reading: the token is the whole UTF-16LE run `DBFileName` at
0x1df948, in a run of UTF-16LE config-key names
(`BoardDataFileName`, `BoardDataFilePath`, `LoadDppBDF`,
`MacLocation`, ... `D3TimingOpEnable`, `RxFullOffloadEnable`).
Bare ASCII `data.msc` @0x1df960 sits directly after it (+0x18 from
run start; 20 B UTF-16LE run + 4 B NUL pad), before
`D3TimingOpEnable` — no path prefix, no `%s`, no open mode in or
beside the run. This is the only window with the default literal.

### Hit ASCII @0x1f66e1 — log format, default PATH; `data.msc` N/N

Window 0x1f6621-0x1f67a1. `data.msc`: ASCII N, UTF-16LE N.

| Run offset | Verbatim run |
|---|---|
| 0x1f6628 | `%s: boarddata_Path+Name %s` |
| 0x1f6648 | `macaddress.txt` |
| 0x1f6658 | `%s: Not get MacLocationPath From RegPath ` |
| 0x1f6688 | `%s: MacLocationPathName %s` |
| 0x1f66a8 | `%s: alloc fail` |
| 0x1f66b8 | `%s: Wstring to Mstring fail` |
| 0x1f66d8 | `%s: scn->DBFileName add default PATH %s` |
| 0x1f6708 | `%s: scn->DBFileName path+nameFromRegKey %s` |
| 0x1f6738 | `get_macaddress_from_DPP ` |
| 0x1f6760 | `wait too long time: %llu us for pending frames : %d, loop= %d.` |

Reading: token at 0x1f66e1 is +9 into the run at 0x1f66d8. The log
names `scn->DBFileName` (a struct field) with `add default PATH %s`:
a default-path prefix is added at runtime. Nearby registry-wording
tokens are about the MacLocation/boarddata path+name
(`%s: boarddata_Path+Name %s`, `%s: Not get MacLocationPath From
RegPath `, `%s: MacLocationPathName %s`), not a literal registry
path. No `data.msc` literal in window.

### Hit ASCII @0x1f6711 — log format, RegKey source; `data.msc` N/N

Window 0x1f6651-0x1f67d1. `data.msc`: ASCII N, UTF-16LE N.

| Run offset | Verbatim run |
|---|---|
| 0x1f6658 | `%s: Not get MacLocationPath From RegPath ` |
| 0x1f6688 | `%s: MacLocationPathName %s` |
| 0x1f66a8 | `%s: alloc fail` |
| 0x1f66b8 | `%s: Wstring to Mstring fail` |
| 0x1f66d8 | `%s: scn->DBFileName add default PATH %s` |
| 0x1f6708 | `%s: scn->DBFileName path+nameFromRegKey %s` |
| 0x1f6738 | `get_macaddress_from_DPP ` |
| 0x1f6760 | `wait too long time: %llu us for pending frames : %d, loop= %d.` |
| 0x1f67a0 | `ol_ath_suspend` |

Reading: token at 0x1f6711 is +9 into the run at 0x1f6708. The log
names the same field with `path+nameFromRegKey %s`: the path+name
is read from a registry key at runtime. Combined with the previous
hit, strings name two sources for `scn->DBFileName` — default PATH
added, and path+name from RegKey. No literal registry path and no
`data.msc` literal in window. (The `%sData.msc` format @0x206078
from DATAMSCCTX1 lies outside all three ±192 B windows.)

Window summary: 11 + 10 + 9 = 30 runs quoted, all interior.
Default literal `data.msc` in-window per hit: UTF-16LE hit **Y**
(ASCII @0x1df960), ASCII hits **N/N**.

## 3. Adjacent config keys — UTF-16LE suffixed runs in windows (≤15; actual 5)

Filter: UTF-16LE interior runs in the §2 windows whose name ends
with `Enable`, `Path`, `File` or `Name`. All 5 are in the UTF-16LE
`DBFileName` window; the two ASCII-hit windows contain 0 UTF-16LE
runs, hence 0 keys there. `enableDMAv3` @0x1df9c0 is in-window in
§2 but excluded here: `enable` is a prefix, not a suffix.
`LoadDppBDF`/`MacLocation`/`NumOfMapRegisters` carry no listed
suffix.

| Run offset | Key name | Suffix class |
|---|---|---|
| 0x1df8c8 | UTF16:`BoardDataFileName` | `Name` (FileName) |
| 0x1df8f0 | UTF16:`BoardDataFilePath` | `Path` |
| 0x1df948 | UTF16:`DBFileName` | `Name` (FileName) |
| 0x1df970 | UTF16:`D3TimingOpEnable` | `Enable` |
| 0x1df998 | UTF16:`RxFullOffloadEnable` | `Enable` |

## 4. Gaps

- No literal registry path (e.g. a `...\Parameters\...` string) in
  any ±192 B window; registry sourcing is named only by the
  `path+nameFromRegKey` log wording and the UTF-16LE key-name run.
- Strings cannot prove the default-value assignment, value type, or
  lookup code path for `DBFileName` -> `data.msc`; adjacency in the
  UTF-16LE key-name region plus the two `scn->DBFileName` log
  formats are the whole in-scope evidence (disassembly out of caps).
- Edge-touching runs excluded per method; nothing else truncated.

## 5. Harness

`scripts/test-datamscdb1.py` (stdlib only, `nice -n 10`, ≤30s):
live size/sha of qcwlan7150.sys vs §1; CI census of `DBFileName`
(ASCII `[0x1f66e1, 0x1f6711]`, UTF-16LE `[0x1df948]`); ±192 B
interior-run extraction asserted exact (30 runs, offsets+text per
§2); `data.msc` in-window flags per hit (Y ascii-only / N,N / N,N);
suffixed UTF-16LE key table (§3, 5 keys) re-derived by suffix
filter; this audit's tokens (verdict, sha, offsets, key runs, log
formats). `--seed` copies this audit into `tmp/phase-datamscdb1/`,
flips `DATAMSCDB-SOURCE-NAMED` -> `DATAMSCDB-ZZZZZZZ-SOURCE-NAMED`
in the copy -> token check must FAIL rc1 (expected). Scratch
removed on exit in all modes; normal mode asserts scratch absent.
Logs: `logs/phase-datamscdb1-harness.log` (PASS rc0),
`logs/phase-datamscdb1-seed.log` (FAIL rc1, expected),
`logs/phase-datamscdb1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
