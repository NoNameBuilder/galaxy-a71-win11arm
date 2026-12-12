# BDWLANARCH1 audit — bdwlan30.bin/regdb.bin inside archives hunt (phase-bdwlanarch1)

Lane BDWLANARCH1. Archive-entry listing only, no extraction. No builds,
no device, no network, no QEMU. Python stdlib `zipfile`/`tarfile`
(incl. gzip-header handling for `.tar.gz`) only, `nice -n 10`, ≤45s wall
(census+listing 1.43s; per-archive cap 5s, >500MB skipped token-counted).
Read-only trees: staged spot hashes live-verified (below), nothing written
outside deliverables. Scratch only `tmp/phase-bdwlanarch1/` (census scanner,
removed, verified absent). Evidence read first: `WIFI3-AUDIT.md`
(exact loose-file scope dirs/counts + `fd` method, bdwlan30/regdb 0 hits),
`WIFI18STAGE1-AUDIT.md` rows 3/4 (both NOT-ON-DISK, MISSING),
`WIFI2-AUDIT.md` (staged locations `vendor/drivers/Drivers/WLAN/`).
Harness: `scripts/test-bdwlanarch1.py`. Logs: `logs/phase-bdwlanarch1-*.log`.

## Verdict (answer first)

**BDWLANARCH-NOT-IN-ARCHIVES** for every stdlib-listable class in scope
(zip/tar hits ZERO; tar.gz/tgz/7z zero files — partial class: lz4 only,
below). No archive entry basename (CI) matches `bdwlan`, `regdb`, or
`wlanmdsp` in any listed archive, so `bdwlan30.bin` and `regdb.bin`
(WIFI18STAGE1 rows 3/4, MISSING) gain no source here. Unsearched class:
lz4 (UNSEARCHED-CLASS, count lz4=25). Listed-class counts basis:
zip=6, tar=3, tar.gz=0, tgz=0, 7z=0, entries zip=192, tar=22738.

## 1. Scope basis (WIFI3 quoted, live walk)

WIFI3 §1 scope (loose-file walk, 264393 files, `fd --no-ignore -t f`):
`/home/signalss/galaxy-a71-win11arm` 31335, `/home/signalss/a71-mainline`
176666, `/home/signalss/a71/uefi` (excl. `Build`, `.git`) 18800,
`/home/signalss/a71/hakios` 1799, `/home/signalss/a71/hakios-devices` 1723,
`/home/signalss/a71/artifacts` 5, `/home/signalss/a71/UniXNU` 13835,
`/home/signalss/a71/UniXNU-sweet` 59, `/home/signalss/a71/xnu-12377-hakios`
11455, `/home/signalss/a71/xnu-12377-hakios-deps` 8716; total 264393
(`bdwlan30.bin`: 0 hits, `regdb.bin`: 0 hits, NOT-ON-DISK; not in scope
`/home/signalss/a71/tmp`). This lane walks the same 10 roots live
(`os.walk`, no symlink follow, hidden/tmp subtrees under a root included,
`a71/uefi` top-level `Build`/`.git` excluded as in WIFI3): live total
295177 files at re-baselined census (trees grew since WIFI3; per-scope
file totals in `logs/phase-bdwlanarch1-census.log` only). Churn note: the
first census (322929 files) counted a concurrent lane's
`tmp/phase-fd18build1/` mirror under the galaxy root (zip=6 tar=2 lz4=3
of that initial `zip=12 tar=5 lz4=28`); that scratch was removed mid-lane
by its owner, so counts below are re-baselined to the post-removal live
actuals and pinned by the harness. Method: extension census CI
(`.zip`/`.tar`/`.tar.gz`/`.tgz`/`.7z`, plus `.lz4` count), then
name-only entry listing, no extraction, direct entries only (an archive
nested inside an archive entry is not recursed — no extraction cap).
Entry match: basename (after last `/` or `\`), CI substring search for
`bdwlan` / `regdb` / `wlanmdsp`.

## 2. Archive census per dir/ext (live actuals, post-churn)

| Scope dir | zip | tar | tar.gz | tgz | 7z | lz4 |
|---|---|---|---|---|---|---|
| `/home/signalss/galaxy-a71-win11arm` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71-mainline` | 0 | 0 | 0 | 0 | 0 | 25 |
| `/home/signalss/a71/uefi` (excl. `Build`, `.git`) | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/hakios` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/hakios-devices` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/artifacts` | 0 | 1 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/UniXNU` | 6 | 2 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/UniXNU-sweet` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/xnu-12377-hakios` | 0 | 0 | 0 | 0 | 0 | 0 |
| `/home/signalss/a71/xnu-12377-hakios-deps` | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **zip=6** | **tar=3** | **tar.gz=0** | **tgz=0** | **7z=0** | **lz4=25** |

Archives total (zip+tar+tar.gz+tgz+7z): 9. Tokens: zip=6, tar=3,
tar.gz=0, tgz=0, 7z=0, lz4=25.

## 3. Entry listing results (zip+tar, name-only, no extraction)

| Class | Listed | Entries | Hits (bdwlan/regdb/wlanmdsp basename CI) | Skipped | Errors |
|---|---|---|---|---|---|
| zip | 6 | zip=192 | 0 — ZERO | 0 | 0 |
| tar | 3 | tar=22738 | 0 — ZERO | 0 | 0 |
| tar.gz | 0 (no files) | 0 | 0 — ZERO files | 0 | 0 |
| tgz | 0 (no files) | 0 | 0 — ZERO files | 0 | 0 |
| 7z | 0 listed (`NO-STD-LIST`, stdlib cannot list; no tools installed) | — | unlistable, count 7z=0 | 0 | 0 |

- Caps applied, none triggered: per-archive ≤5s (largest/slowest:
  `/home/signalss/a71/artifacts/android/dt.tar`, 22504960 B, 22700
  entries, 0.83s; all others ≤0.01s); >500MB skip token `SKIP-GT500MB`
  ×0; timeout/error ×0. Full per-archive path+size+entries table:
  `logs/phase-bdwlanarch1-census.log` (6 zips are Brotli test-corpus
  copies under `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/...`;
  2 of 3 tars are the matching `test_data.tar` copies, 3rd is artifacts
  `dt.tar`).
- Hit table: empty. Entry sizes would come from the zip central
  directory / tar header; no matching entry exists to quote.
- Read-only spot (staged trees untouched, live):
  `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN` 3983056 B
  `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e`,
  `vendor/drivers/Drivers/WLAN/bdwlan.bin` 26328 B
  `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9`
  (WIFI2/WIFI3 pins, MATCH).
- Consequence for WIFI18STAGE1 rows 3/4: archives in WIFI3 scope hold
  no `bdwlan30.bin`/`regdb.bin` (nor any `bdwlan`/`regdb`/`wlanmdsp`
  entry) at listing level; rows 3/4 stay NOT-ON-DISK, MISSING. The
  staged loose `WLANMDSP.MBN`/`bdwlan.bin` copies remain the only
  on-disk wifi firmware sources.

## 4. Unsearched classes (partial — verdict scope limit)

- lz4: `UNSEARCHED-CLASS` count lz4=25 (a71-mainline 25, all under its
  `tmp/stock_*_scratch/` trees; galaxy-a71-win11arm 0 post-churn, all
  other scopes 0). No stdlib lz4 in Python, so lz4 blob contents were
  not searched and no claim is made about them (loose-file names were
  already covered by WIFI3's walk).
- 7z: `NO-STD-LIST` but count 7z=0 in scope, so nothing is hidden by
  the stdlib limit today.
- Out of census by spec: other/no-extension containers and nested
  archives inside entries (direct-entry listing only, no extraction).

## 5. Harness

`scripts/test-bdwlanarch1.py` (stdlib only, `nice -n 10`, ≤45s/run):
live re-walk of the same 10 roots asserting per-scope and total census
pins (zip=6 tar=3 tar.gz=0 tgz=0 7z=0 lz4=25), live re-listing of the
same archives (≤5s/archive signal cap, >500MB `SKIP-GT500MB`, 7z
`NO-STD-LIST`) asserting listed zip=6 tar=3, entries zip=192
tar=22738, hits 0, skipped/errors 0, staged spot sha pins (x2), and
this audit's tokens (verdict `BDWLANARCH-NOT-IN-ARCHIVES`, counts,
`UNSEARCHED-CLASS`, `NO-STD-LIST`, `264393`, `295177`). `--seed` copies
this audit into `tmp/phase-bdwlanarch1/`, flips `zip=6` → `zip=999`
in the copy → token check must FAIL rc1 (expected). Scratch removed on
exit in all modes; normal mode asserts scratch absent. Logs:
`logs/phase-bdwlanarch1-census.log`,
`logs/phase-bdwlanarch1-harness.log` (PASS rc0),
`logs/phase-bdwlanarch1-seed.log` (FAIL rc1, expected),
`logs/phase-bdwlanarch1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
