# WEBHAKIOS4-AUDIT — files touched by hakios fix/boot-token union commits (WEBHAKIOS2), A71-7 excluded

Scope: web fetch only. No emulation/QEMU, no builds, no binary downloads,
no git ops (no clone/fetch in repo). GitHub API webfetch only (8 fetches, cap ≤8).
Scratch only `tmp/phase-webhakios4/` (seed copy, deleted at end).
Logs `logs/phase-webhakios4-*.log`. Date: 2026-12-12.
Source union: `WEBHAKIOS2-AUDIT.md` §3 — 20 unique subjects matching primary
tokens OR split `fix`/`boot` components (`VERDICT-fix: FOUND-9-SUBSTRING-IN-ENUMERATED-98`,
`VERDICT-boot: FOUND-7-IN-ENUMERATED-98`; literal `fix-boot` ABSENT there).
Exclusion: A71-7 already fetched in `WEBHAKIOS3-AUDIT.md` (§2/§4 there:
none touch memmap) — short shas verbatim `ec42a8f`, `8482d62`, `5df496b`,
`45887cd`, `789276b`, `b401f96`, `1a4556f`; full shas verbatim
`ec42a8faaf563170256cc8602b7c45c55a732b9f`, `8482d627a4440f62afd2683d365fb0667399f5b2`,
`5df496bc1f4fadaf14f849c4452e3e63a375b216`, `45887cd2ed35516d122629a42cff92d28a9bf417`,
`789276b1bf0cea41d823e98d786b792c00e1ea42`, `b401f961cc05537454c7f3ad3846ee5957c3b83c`,
`1a4556f4ae5a67000efa880b0f9551868147dc49`. Not re-fetched here.

Union maths: `UNION-20` total; minus A71-7 excluded = 13 remaining subjects.
Remaining >8, so per cap only FIRST 8 in WEBHAKIOS2 audit-table order fetched
here. Unfetched remainder (5) listed verbatim in §3 — verdict scoped to fetched set.

## 1. Fetch log (in order tried)

HTTP code not shown by fetch tool; status = JSON payload returned OK with
matching `sha` and `files[]` present, unless noted as 404/STOP.

| ID | URL | Status | Result |
|---|---|---|---|
| F1 | https://api.github.com/repos/NoNameBuilder/hakios/commits/d6da981 | OK (payload returned) | `sha: d6da981450dccea1a622bbfcd61530d196c70ab4`, `files` length 2 |
| F2 | https://api.github.com/repos/NoNameBuilder/hakios/commits/a7d3482 | OK (payload returned) | `sha: a7d3482324604184b83beaeb44cd604567712c79`, `files` length 1 |
| F3 | https://api.github.com/repos/NoNameBuilder/hakios/commits/cc2e937 | OK (payload returned) | `sha: cc2e937a0766aa1b39fedf7c8de55c7a2f836b30`, `files` length 1 |
| F4 | https://api.github.com/repos/NoNameBuilder/hakios/commits/2b7068f | OK (payload returned) | `sha: 2b7068fedf553101f04252dc958198ae0808d2c9`, `files` length 3 |
| F5 | https://api.github.com/repos/NoNameBuilder/hakios/commits/e430aa8 | OK (payload returned) | `sha: e430aa8f6a6c9b62fb7c6e2f6b5b586be0ebbbb7`, `files` length 3 |
| F6 | https://api.github.com/repos/NoNameBuilder/hakios/commits/5daff9f | OK (payload returned) | `sha: 5daff9fc88eeff45b5f646d041982bbfbff2bd76`, `files` length 3 |
| F7 | https://api.github.com/repos/NoNameBuilder/hakios/commits/12557df | OK (payload returned) | `sha: 12557dfc8452c71511c4ac1e10b51acfd905e60e`, `files` length 1 |
| F8 | https://api.github.com/repos/NoNameBuilder/hakios/commits/939ab6b | OK (payload returned) | `sha: 939ab6b167166c473c7f20f3d116c0105db339d1`, `files` length 1 |

Short shas as in WEBHAKIOS2-AUDIT resolved by API; no 404, no STOP.
Fetched count: 8. Token: `FETCHED-8-OF-UNION-20`.

## 2. Per-commit table

Filename hunt tokens (case-insensitive substring in `files[].filename`):
`MemoryMap` / `memmap` / `DxeCore` / `GCD` / `Heap`. Hit = verbatim filename
listed; miss = `NONE`.
Body hunt tokens (case-insensitive substring in `commit.message` body, i.e.
lines after subject line; subject itself excluded):
`Windows` / `memmap` / `Heap` / `GCD` / `DxeCore`. Hit = line quoted; miss = `ABSENT`.
Subject verbatim from WEBHAKIOS2-AUDIT.md §3 (also first line of fetched message).

| # | sha prefix (full sha) | subject verbatim (WEBHAKIOS2) | files count | file hunt hits (verbatim filenames) | body-token hits |
|---|---|---|---|---|---|
| 1 | d6da981 (`d6da981450dccea1a622bbfcd61530d196c70ab4`) | workbench: sync stale loader test fixes (tz sign, %u) | 2 | NONE (miss: `MemoryMap`/`memmap`/`DxeCore`/`GCD`/`Heap` in no filename) | ABSENT (all: Windows/memmap/Heap/GCD/DxeCore; no body — message is subject only) |
| 2 | a7d3482 (`a7d3482324604184b83beaeb44cd604567712c79`) | docs mirror: sync boot-args.md (322 args) | 1 | NONE | ABSENT (all; no body) |
| 3 | cc2e937 (`cc2e937a0766aa1b39fedf7c8de55c7a2f836b30`) | docs: bringup.md second refresh (WiFi schema live, DCS/clocks-off, test fixes) | 1 | NONE | ABSENT (all; no body) |
| 4 | 2b7068f (`2b7068fedf553101f04252dc958198ae0808d2c9`) | test mirror: fixture refresh (sec_ts stub, mkboot, porting) | 3 | NONE | ABSENT (all; no body) |
| 5 | e430aa8 (`e430aa8f6a6c9b62fb7c6e2f6b5b586be0ebbbb7`) | sec_ts mirror: touch_irq bootarg route select | 3 | NONE | ABSENT (all). Body verbatim: `Devices touch test 28 PASS.` |
| 6 | 5daff9f (`5daff9fc88eeff45b5f646d041982bbfbff2bd76`) | wifi3990 hyp mirror: SMC extra-buffer layout fix | 3 | NONE | ABSENT (all; no body) |
| 7 | 12557df (`12557dfc8452c71511c4ac1e10b51acfd905e60e`) | sec_ts mirror: irq_initialized publish-last race fix | 1 | NONE | ABSENT (all; no body) |
| 8 | 939ab6b (`939ab6b167166c473c7f20f3d116c0105db339d1`) | docs: bringup.md fifth refresh (panel/touch-irq/wifi3990, race fix) | 1 | NONE | ABSENT (all; no body) |

## 3. Files touched per commit (verbatim `files[].filename` + status)

- #1 `d6da981` (2): `workbench/loader_test.c` (modified), `workbench/loader_window_test.c` (modified)
- #2 `a7d3482` (1): `Documentation/boot-args.md` (modified)
- #3 `cc2e937` (1): `a71/docs/bringup.md` (modified)
- #4 `2b7068f` (3): `workbench/drivers_list_test.c` (modified), `workbench/mkboot_test.py` (modified), `workbench/porting_test.sh` (modified)
- #5 `e430aa8` (3): `Documentation/boot-args.md` (modified), `drivers/board/sec_ts.c` (modified), `workbench/touch_sec_ts_test.c` (modified)
- #6 `5daff9f` (3): `drivers/board/scm.h` (modified), `drivers/board/wifi3990_platform.c` (modified), `workbench/wifi3990_platform_test.c` (modified)
- #7 `12557df` (1): `drivers/board/sec_ts.c` (modified)
- #8 `939ab6b` (1): `a71/docs/bringup.md` (modified)

Unfetched remainder (cap-scoped; short shas verbatim from WEBHAKIOS2-AUDIT.md §3,
in audit-table order; full shas not fetched here): `9e2e6e7`, `e22ae98`,
`a0caa28`, `b73a0e7`, `b332bc9`. Token: `UNFETCHED-5-OF-UNION-20`.
Subjects for remainder, verbatim from WEBHAKIOS2-AUDIT.md §3 (not fetched here):
`docs: record cand70/INHERITDIAG state, fix doc links` (`9e2e6e7`);
`docs: record cand71 stall, diagmirror, framefix, candidates` (`e22ae98`);
`docs: record cand76 boot result and post-firmware audits` (`a0caa28`);
`docs: record cand77 boot result and B2a gate root cause` (`b73a0e7`);
`docs: record cand80v2 boot panic and timerfix-v3 pending` (`b332bc9`).

Note on patch contents (not `files[]` touches, not counted above): fetched
payloads include `patch` text. Mentions inside patch prose are not files
touched; verdict below is scoped to `files[].filename` + `commit.message` body.

## 4. Verdict

Scope: 8 fetched payloads only (F1–F8 above): `files[].filename` lists and
`commit.message` subject+body of commits `d6da981`, `a7d3482`, `cc2e937`,
`2b7068f`, `e430aa8`, `5daff9f`, `12557df`, `939ab6b`. Scoped to fetched
8 of union 20 (`FETCHED-8-OF-UNION-20`); A71-7 excluded per WEBHAKIOS3,
unfetched remainder 5 not covered here. Not a global claim about hakios.

- `VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-8` — no fetched union commit touches
  a `MemoryMap`/`memmap`/`Heap`/`DxeCore` file (nor `GCD`) per `files[]`
  filenames. FOUND filenames: none.
- `VERDICT-BODY-Windows: ABSENT-IN-FETCHED-8-BODIES`
- `VERDICT-BODY-memmap: ABSENT-IN-FETCHED-8-BODIES`
- `VERDICT-BODY-Heap: ABSENT-IN-FETCHED-8-BODIES`
- `VERDICT-BODY-GCD: ABSENT-IN-FETCHED-8-BODIES`
- `VERDICT-BODY-DxeCore: ABSENT-IN-FETCHED-8-BODIES`
- `FETCHED-8-OF-UNION-20`
- `UNION-TOTAL-20`

## 5. Harness / seed / logs

- `scripts/test-webhakios4.py` (stdlib only): asserts each of 8 fetched sha
  prefixes present in this audit, plus full shas, 8 subjects verbatim, fetch
  URLs, per-commit files (verbatim filenames + status), hunt tokens,
  excluded A71-7 shas, unfetched remainder shas, verdict lines, and tokens
  `FETCHED-8-OF-UNION-20` / `UNION-TOTAL-20`.
- Seed `--seed`: copies this audit to `tmp/phase-webhakios4/`, flips
  `FETCHED-8-OF-UNION-20` → `FETCHED-9-OF-UNION-20`, seeded verify must
  FAIL rc1; production audit untouched.
- Cleanup: `tmp/phase-webhakios4/` removed and verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-webhakios4-*.log`.
