# WEBHAKIOS3-AUDIT — files touched by 7 A71-subject hakios commits (WEBHAKIOS2 matches)

Scope: web fetch only. No emulation/QEMU, no builds, no binary downloads,
no git ops (no clone/fetch in repo). GitHub API webfetch only (7 fetches, cap ≤8).
Scratch only `tmp/phase-webhakios3/` (seed copy, deleted at end).
Logs `logs/phase-webhakios3-*.log`. Date: 2026-12-12.
Source list: `WEBHAKIOS2-AUDIT.md` §3 — 7 A71 subjects (rows 1, 2, 4, 7, 13, 17, 19
of its 20-row union table; `VERDICT-A71: FOUND-7-IN-ENUMERATED-98`). All other
hunt tokens in WEBHAKIOS2 subjects were ABSENT (`DxeCore`/`GCD`/`MemoryMap`/
`Heap`/`memmap`/`Windows`/`hang`/`assert`/`fix-boot` literal; `fix` 9 / `boot` 7
split union noted there only).

## 1. Fetch log (in order tried)

HTTP code not shown by fetch tool; status = JSON payload returned OK with
matching `sha` and `files[]` present, unless noted as 404/STOP.

| ID | URL | Status | Result |
|---|---|---|---|
| F1 | https://api.github.com/repos/NoNameBuilder/hakios/commits/ec42a8f | OK (payload returned) | `sha: ec42a8faaf563170256cc8602b7c45c55a732b9f`, `files` length 1 |
| F2 | https://api.github.com/repos/NoNameBuilder/hakios/commits/8482d62 | OK (payload returned) | `sha: 8482d627a4440f62afd2683d365fb0667399f5b2`, `files` length 1 |
| F3 | https://api.github.com/repos/NoNameBuilder/hakios/commits/5df496b | OK (payload returned) | `sha: 5df496bc1f4fadaf14f849c4452e3e63a375b216`, `files` length 8 |
| F4 | https://api.github.com/repos/NoNameBuilder/hakios/commits/45887cd | OK (payload returned) | `sha: 45887cd2ed35516d122629a42cff92d28a9bf417`, `files` length 8 |
| F5 | https://api.github.com/repos/NoNameBuilder/hakios/commits/789276b | OK (payload returned) | `sha: 789276b1bf0cea41d823e98d786b792c00e1ea42`, `files` length 3 |
| F6 | https://api.github.com/repos/NoNameBuilder/hakios/commits/b401f96 | OK (payload returned) | `sha: b401f961cc05537454c7f3ad3846ee5957c3b83c`, `files` length 3 |
| F7 | https://api.github.com/repos/NoNameBuilder/hakios/commits/1a4556f | OK (payload returned) | `sha: 1a4556f4ae5a67000efa880b0f9551868147dc49`, `files` length 5 |

Short shas as in WEBHAKIOS2-AUDIT resolved by API; no 404, no STOP.
Fetched count: 7 of 7.

## 2. Per-commit table

Filename hunt tokens (case-insensitive substring in `files[].filename`):
`MemoryMap` / `memmap` / `DxeCore` / `GCD` / `Heap` / `a71Pkg` (any path).
`a71/...` paths do NOT count as `a71Pkg` hits.
Body hunt tokens (case-insensitive substring in `commit.message` body,
i.e. lines after subject; subject itself excluded, noted where relevant):
`Windows` / `Darwin` / `XNU` / `heap` / `GCD`.
Subject verbatim from WEBHAKIOS2-AUDIT.md §3 (also first line of fetched message).

| # | sha prefix (full sha) | subject verbatim (WEBHAKIOS2) | files count | hunt hits (verbatim filenames) | body-token hits |
|---|---|---|---|---|---|
| 1 | ec42a8f (`ec42a8faaf563170256cc8602b7c45c55a732b9f`) | a71: ramdisk jobs to /dev/null, drop syslogd | 1 | NONE | Darwin (case-insensitive, via `DARWIN_JOBS`): `21 raw plists inherited /dev/console fds and flooded the text console (device-reported dup lines 2026-12-10). Inject StandardOut/ErrorPath=/dev/null for all DARWIN_JOBS except backboardd (kept verbatim: its stderr is the first-frame diagnostic). Drop com.apple.syslogd (plist Disabled anyway; sole /dev/klog reader; logd remains).` — Windows ABSENT, XNU ABSENT, heap ABSENT, GCD ABSENT. Case-sensitive `Darwin`: ABSENT (only uppercase `DARWIN_JOBS`). |
| 2 | 8482d62 (`8482d627a4440f62afd2683d365fb0667399f5b2`) | docs: consolidated A71 bring-up status | 1 | NONE | ABSENT (all: Windows/Darwin/XNU/heap/GCD). Body: `Five domain audits (boot/display/touch/gpu/wifi): hardware, implemented, host-proven, blockers, next steps. Candidate lineage through cand66 host-only. 209 lines.` |
| 3 | 5df496b (`5df496bc1f4fadaf14f849c4452e3e63a375b216`) | a71: wifi-wcn3990 live wifi{} (radio-model 2, msa 0x97500000/0x180000) | 8 | NONE | ABSENT (all). Body: `Schema mirror of hakios bit 24. No driver yet; bootarg text says so. board_test 12/12.` |
| 4 | 45887cd (`45887cd2ed35516d122629a42cff92d28a9bf417`) | board mirror: panel-s6e3fa9 schema + a71 panel{} row | 8 | NONE | ABSENT (all; no body — message is subject only). |
| 5 | 789276b (`789276b1bf0cea41d823e98d786b792c00e1ea42`) | loader: no second screen on device; A71 log to boot slack by default | 3 | NONE | ABSENT (all). Body first line: `User order: delete the second screen completely (no echo_kernel_log on any bio!=NULL device path; QEMU bio==NULL echo kept). Root cause of zero slack writes: cand69 loader built without -DLOG_PARTITION=u"boot" -DLOG_PARTITION_OFFSET=0x3000000ULL, so bio was NULL every boot. build.sh now defaults those defines on for a71-knowing builds unless LOADER_CFLAGS names a log partition.` |
| 6 | b401f96 (`b401f961cc05537454c7f3ad3846ee5957c3b83c`) | board: add fail-closed rpmh placeholder for a71 wifi | 3 | NONE | ABSENT (all). Body first line: `Add rpmh{} to a71/soc.dtsi with cmd-db/cmd-db-size 0 (TODO harvest), rsc=0x18220000 tcs-offset=0xd00 stock-proven from apps_rsc, and require rpmh for wifi-wcn3990 in FEATURE_NEEDS. cmd-db=0 keeps fail-closed behavior identical (no map, no vote) until harvest fills BASE/SIZE from the 0x0c3f000c locator, magic-validated.` |
| 7 | 1a4556f (`1a4556f4ae5a67000efa880b0f9551868147dc49`) | board: add blob-first rpmh fallback addresses for a71 wifi | 5 | NONE | ABSENT (all). Body first line: `soc rpmh{} keeps cmd-db/cmd-db-size 0 (no blob base harvested yet). While cmd_db==0, regulator_address answers rfclka1/ldoa9/ldoc1/ldoc2/ldoc10 from the board-data fallback table (this board's TWRP dump addrs, all slave 4) and RSC maps independently, so those five vote via rsc/tcs-offset. A harvested blob base later wins; nonzero base with bad magic still fails closed. Table is a71-only: wrong addrs vote wrong slots, re-harvest after firmware change. a71/soc.dtsi gains paired fallback-names/fallback-addrs in rpmh{}; cmd-db/cmd-db-size stay 0 until BASE is harvested from locator 0x0c3f000c, magic-validated. _template/soc.dtsi explains fallback-names/fallback-addrs (boards_test requires every schema key in the template).` |

## 3. Files touched per commit (verbatim `files[].filename` + status)

- #1 `ec42a8f` (1): `a71/scripts/mk-ramdisk-userdata.py` (modified)
- #2 `8482d62` (1): `a71/docs/bringup.md` (added)
- #3 `5df496b` (8): `Documentation/drivers.md` (modified), `Documentation/features.md` (modified), `a71/board.dts` (modified), `arch/arm64/boot/dts/_template/board.dts` (modified), `drivers/board/board.h` (modified), `tools/boards.py` (modified), `workbench/board_test.c` (modified), `workbench/boards_test.py` (modified)
- #4 `45887cd` (8): `Documentation/drivers.md` (modified), `Documentation/features.md` (modified), `a71/board.dts` (modified), `arch/arm64/boot/dts/README.md` (modified), `arch/arm64/boot/dts/_template/board.dts` (modified), `drivers/board/board.h` (modified), `tools/boards.py` (modified), `workbench/board_test.c` (modified)
- #5 `789276b` (3): `arch/arm64/boot/build.sh` (modified), `arch/arm64/boot/src/logstore.c` (modified), `workbench/loader_log_partition_test.c` (modified)
- #6 `b401f96` (3): `Documentation/features.md` (modified), `a71/soc.dtsi` (modified), `tools/boards.py` (modified)
- #7 `1a4556f` (5): `a71/soc.dtsi` (modified), `arch/arm64/boot/dts/_template/soc.dtsi` (modified), `drivers/board/board.h` (modified), `drivers/board/regulator.c` (modified), `tools/boards.py` (modified)

Full commit messages (subject + body, verbatim first lines): see §2 body-token
column quotes for #1, #2, #3, #5, #6, #7 (complete bodies for #1–#3, #6;
first lines for #5/#7 whose bodies are single long paragraphs, quoted there
in full). #4 has no body.

Note on patch contents (not `files[]` touches, not counted above): fetched
payloads include `patch` text. E.g. #2's added `a71/docs/bringup.md` patch
*mentions* `MemoryMapLib` / `uefi/Platforms/Samsung/a71Pkg/...` in prose, and
#1's patch mentions `DARWIN_JOBS`. Mentions in patch prose are not files
touched; verdict below is scoped to `files[].filename` + `commit.message`.

## 4. Verdict

Scope: 7 fetched payloads only (F1–F7 above): `files[].filename` lists and
`commit.message` subject+body of commits `ec42a8f`, `8482d62`, `5df496b`,
`45887cd`, `789276b`, `b401f96`, `1a4556f`. Not a global claim about hakios.

- `VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-7` — no A71 commit in fetched set
  touches a `MemoryMap`/`memmap`/`Heap`/`DxeCore` file (nor `GCD`, nor any
  `a71Pkg` path) per `files[]` filenames. FOUND filenames: none.
- `VERDICT-BODY-Windows: ABSENT-IN-FETCHED-7-BODIES`
- `VERDICT-BODY-Darwin: FOUND-1-CASE-INSENSITIVE-IN-FETCHED-7` — only
  `DARWIN_JOBS` (uppercase) in #1 `ec42a8f` body; case-sensitive `Darwin`
  ABSENT in all 7 bodies. Other 6 bodies: Darwin ABSENT.
- `VERDICT-BODY-XNU: ABSENT-IN-FETCHED-7-BODIES`
- `VERDICT-BODY-heap: ABSENT-IN-FETCHED-7-BODIES`
- `VERDICT-BODY-GCD: ABSENT-IN-FETCHED-7-BODIES`
- `FETCHED-7-OF-7`

## 5. Harness / seed / logs

- `scripts/test-webhakios3.py` (stdlib only): asserts each of 7 sha prefixes
  present in this audit, plus full shas, 7 subjects verbatim, fetch URLs,
  per-commit file counts/filenames, hunt tokens, and verdict lines.
- Seed `--seed`: copies this audit to `tmp/phase-webhakios3/`, flips one sha
  prefix (`ec42a8f` → `ec42a8X`), seeded verify must FAIL rc1; production
  audit untouched.
- Cleanup: `tmp/phase-webhakios3/` removed and verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-webhakios3-*.log`.
