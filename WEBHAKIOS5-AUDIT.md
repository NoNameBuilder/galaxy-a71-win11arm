# WEBHAKIOS5-AUDIT — files touched by remaining 5 hakios union commits (complete 20/20)

Scope: web fetch only. No emulation/QEMU, no builds, no binary downloads,
no git ops (no clone/fetch in repo). GitHub API webfetch only (5 fetches, cap ≤5).
Scratch only `tmp/phase-webhakios5/` (seed copy, deleted at end).
Logs `logs/phase-webhakios5-*.log`. Date: 2026-12-12.
Source union: `WEBHAKIOS2-AUDIT.md` §3 — 20 unique subjects matching primary
tokens OR split `fix`/`boot` components (`VERDICT-fix: FOUND-9-SUBSTRING-IN-ENUMERATED-98`,
`VERDICT-boot: FOUND-7-IN-ENUMERATED-98`; literal `fix-boot` ABSENT there).
Prior lanes: A71-7 fetched in `WEBHAKIOS3-AUDIT.md` (none touch memmap);
fetched-8 in `WEBHAKIOS4-AUDIT.md` (none touch memmap); this lane fetches
remaining 5, completing 20/20.
Unfetched in WEBHAKIOS4 §3 verbatim (short 7-char sha prefixes, full shas
not given there): `9e2e6e7`, `e22ae98`, `a0caa28`, `b73a0e7`, `b332bc9`
— confirmed exact forms in WEBHAKIOS4-AUDIT.md §3 lines 73-75 and
WEBHAKIOS2-AUDIT.md §3 rows 14-16, 18, 20 (short prefixes there too).

Union maths: `UNION-20` total = A71-7 (WEBHAKIOS3) + fetched-8 (WEBHAKIOS4)
+ these-5 (this lane). Token: `UNION-TOTAL-20`, `COMPLETE-20-OF-20`.

## 1. Fetch log (in order tried)

HTTP code not shown by fetch tool; status = JSON payload returned OK with
matching `sha` and `files[]` present, unless noted as 404/STOP.

| ID | URL | Status | Result |
|---|---|---|---|
| F1 | https://api.github.com/repos/NoNameBuilder/hakios/commits/9e2e6e7 | OK (payload returned) | `sha: 9e2e6e7ba3ba60aeb557409a43776ded659e33e5`, `files` length 4 |
| F2 | https://api.github.com/repos/NoNameBuilder/hakios/commits/e22ae98 | OK (payload returned) | `sha: e22ae98022ce0354e4b7f10edace698c151648ed`, `files` length 1 |
| F3 | https://api.github.com/repos/NoNameBuilder/hakios/commits/a0caa28 | OK (payload returned) | `sha: a0caa284b67e38088a63a9866a7a24a1dc69a87c`, `files` length 1 |
| F4 | https://api.github.com/repos/NoNameBuilder/hakios/commits/b73a0e7 | OK (payload returned) | `sha: b73a0e7e47d335c7a96cc5005b56e3f49f94a0d1`, `files` length 1 |
| F5 | https://api.github.com/repos/NoNameBuilder/hakios/commits/b332bc9 | OK (payload returned) | `sha: b332bc92d780798186d48c242ce77a57bea05e8a`, `files` length 1 |

Short shas as in WEBHAKIOS2-AUDIT resolved by API; no 404, no STOP.
Fetched count: 5. Token: `FETCHED-5-OF-UNION-20` (this lane); completion
`FETCHED-20-OF-20` across lanes 3–5.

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
| 1 | 9e2e6e7 (`9e2e6e7ba3ba60aeb557409a43776ded659e33e5`) | docs: record cand70/INHERITDIAG state, fix doc links | 4 | NONE (miss: `MemoryMap`/`memmap`/`DxeCore`/`GCD`/`Heap` in no filename) | ABSENT (all: Windows/memmap/Heap/GCD/DxeCore; no body — message is subject only) |
| 2 | e22ae98 (`e22ae98022ce0354e4b7f10edace698c151648ed`) | docs: record cand71 stall, diagmirror, framefix, candidates | 1 | NONE | ABSENT (all; no body) |
| 3 | a0caa28 (`a0caa284b67e38088a63a9866a7a24a1dc69a87c`) | docs: record cand76 boot result and post-firmware audits | 1 | NONE | ABSENT (all; no body) |
| 4 | b73a0e7 (`b73a0e7e47d335c7a96cc5005b56e3f49f94a0d1`) | docs: record cand77 boot result and B2a gate root cause | 1 | NONE | ABSENT (all). Body verbatim: `cand77 heimdall --BOOT exact-sha BOOTED: init PASSED, hello fresh, MIGDIAG copyin/stub3403 -304, ENTERDIAG/INHERITDIAG 0 raw, heartbeat 1, ns7 pre-spawn panic. Root cause B2a size-equality gate ipc_kmsg.c:2944 (kernel 64 vs required 52 at dcnt=1). Next cand78v2 gatefix3403 bounded+normalize. Git-heads snapshot refreshed to 027de8c3/b401f961 at apply per docs77 report.` |
| 5 | b332bc9 (`b332bc92d780798186d48c242ce77a57bea05e8a`) | docs: record cand80v2 boot panic and timerfix-v3 pending | 1 | NONE | ABSENT (all; no body) |

## 3. Files touched per commit (verbatim `files[].filename` + status)

- #1 `9e2e6e7` (4): `a71/README.md` (modified), `a71/docs/bringup.md` (modified), `a71/docs/darwin-root.md` (modified), `a71/docs/hardware-baseline.md` (modified)
- #2 `e22ae98` (1): `a71/docs/bringup.md` (modified)
- #3 `a0caa28` (1): `a71/docs/bringup.md` (modified)
- #4 `b73a0e7` (1): `a71/docs/bringup.md` (modified)
- #5 `b332bc9` (1): `a71/docs/bringup.md` (modified)

Note on patch contents (not `files[]` touches, not counted above): fetched
payloads include `patch` text. Mentions inside patch prose are not files
touched; verdict below is scoped to `files[].filename` + `commit.message` body.

## 4. Completion table — union 20 = A71-7 + fetched-8 + these-5

| group | lane | count | memmap-touch verdict verbatim from audit |
|---|---|---|---|
| A71-7 | WEBHAKIOS3-AUDIT.md §4 | 7 | `VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-7` |
| fetched-8 | WEBHAKIOS4-AUDIT.md §4 | 8 | `VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-8` |
| these-5 | this lane (WEBHAKIOS5) §5 | 5 | `VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-5` |
| union | lanes 3–5 | 20 | `VERDICT-UNION-MEMMAP-TOUCH: NONE-ACROSS-20` |

A71-7 short shas (WEBHAKIOS3): `ec42a8f`, `8482d62`, `5df496b`, `45887cd`,
`789276b`, `b401f96`, `1a4556f`.
Fetched-8 short shas (WEBHAKIOS4): `d6da981`, `a7d3482`, `cc2e937`, `2b7068f`,
`e430aa8`, `5daff9f`, `12557df`, `939ab6b`.
These-5 short shas (this lane): `9e2e6e7`, `e22ae98`, `a0caa28`, `b73a0e7`,
`b332bc9`.

## 5. Verdict

Scope: 5 fetched payloads this lane (F1–F5 above): `files[].filename` lists and
`commit.message` subject+body of commits `9e2e6e7`, `e22ae98`, `a0caa28`,
`b73a0e7`, `b332bc9`. Scoped to fetched 5 of union 20 (`FETCHED-5-OF-UNION-20`);
completion across lanes 3–5 scoped below. Not a global claim about hakios.

- `VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-5` — no fetched commit touches
  a `MemoryMap`/`memmap`/`Heap`/`DxeCore` file (nor `GCD`) per `files[]`
  filenames. FOUND filenames: none.
- `VERDICT-BODY-Windows: ABSENT-IN-FETCHED-5-BODIES`
- `VERDICT-BODY-memmap: ABSENT-IN-FETCHED-5-BODIES`
- `VERDICT-BODY-Heap: ABSENT-IN-FETCHED-5-BODIES`
- `VERDICT-BODY-GCD: ABSENT-IN-FETCHED-5-BODIES`
- `VERDICT-BODY-DxeCore: ABSENT-IN-FETCHED-5-BODIES`
- `FETCHED-5-OF-UNION-20`
- `FETCHED-20-OF-20`
- `COMPLETE-20-OF-20`
- `UNION-TOTAL-20`
- `VERDICT-UNION-MEMMAP-TOUCH: NONE-ACROSS-20` — union-wide memmap-touch
  NONE across 20 (scoped to API payloads fetched in lanes 3–5: WEBHAKIOS3
  A71-7 + WEBHAKIOS4 fetched-8 + this lane these-5). FOUND filenames: none.

## 6. Harness / seed / logs

- `scripts/test-webhakios5.py` (stdlib only): asserts each of 5 fetched sha
  prefixes present in this audit, plus full shas, 5 subjects verbatim, fetch
  URLs, per-commit files (verbatim filenames + status), hunt tokens,
  completion-table verdict lines quoted from WEBHAKIOS3/WEBHAKIOS4, union
  verdict, and tokens `FETCHED-5-OF-UNION-20` / `FETCHED-20-OF-20` /
  `COMPLETE-20-OF-20` / `UNION-TOTAL-20` (completion token 20).
- Seed `--seed`: copies this audit to `tmp/phase-webhakios5/`, flips one sha
  prefix (`9e2e6e7` → `9e2e6eX`), seeded verify must FAIL rc1; production
  audit untouched.
- Cleanup: `tmp/phase-webhakios5/` removed and verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-webhakios5-*.log`.
