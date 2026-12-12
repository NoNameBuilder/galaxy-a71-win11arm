# WEBHAKIOS6-AUDIT — hakios commits past e16149a: memory-map/heap/DxeCore/GCD/Sec or SM7150 a71Pkg?

Scope: LIGHT web/API only. No emulation/QEMU, no builds, no clone
(`git ls-remote` attempted once, failed SSL EOF, not retried as clone).
GitHub API via `gh` only (see §1 count, cap ≤40). Python stdlib harness
only, `nice -n 10`. Scratch only `tmp/phase-webhakios6/` (deleted at end,
verified absent). Logs `logs/phase-webhakios6-*.log`. Date: 2026-12-12.

## 0. Prior state (quoted from on-disk audits)

Latest prior lane `WEBHAKIOS5-AUDIT.md` completed the WEBHAKIOS2 union of
20 fetched commits (A71-7 in WEBHAKIOS3 + fetched-8 in WEBHAKIOS4 + these-5
in WEBHAKIOS5), verdict verbatim:
`VERDICT-UNION-MEMMAP-TOUCH: NONE-ACROSS-20`, `COMPLETE-20-OF-20`.

WEBHAKIOS2 method verbatim (F1): `status: ahead`, `ahead_by: 98`,
`total_commits: 98`, `commits` array length 98 via
`https://api.github.com/repos/NoNameBuilder/hakios/compare/7f8ded7...HEAD`;
base exclusive `7f8ded7158576897706146550454d9d08b5d2837`, head inclusive
`e16149a92b6a666df0356ed06bb10ea2e389a557` (2026-12-11T21:53:15Z),
`ENUM-FOUND-98`. WEBHAKIOS5 method: per-commit API `files[].filename`
hunt tokens `MemoryMap`/`memmap`/`DxeCore`/`GCD`/`Heap` plus
`commit.message` body hunt `Windows`/`memmap`/`Heap`/`GCD`/`DxeCore`.

This lane repeats that method past `e16149a`: compare endpoint for the
count, then per-commit `files[]` for every new commit (only 3, under the
≤40 cap, so no keyword-priority sampling was needed).

Transform token: pinned `7f8ded7` → `e16149a` = 98 commits (WEBHAKIOS2);
now `e16149a` → HEAD = 3 commits (this lane). Cumulative token:
`PAST-7f8ded7-TOTAL-101` (98 + 3, arithmetic only).

## 1. Method + API-call count

Successful logical `gh api` calls this lane: **7**
(1 probe `commits/e16149a…`, 1 `commits?per_page=5` HEAD list,
1 `compare/e16149a…<HEAD>`, 3 per-commit `commits/<sha>`,
1 Silicium `commits?per_page=30`). Attempted: 8 (one initial compare
attempt failed `write: broken pipe` via local proxy, retried OK).
Plus 1 failed non-API `git ls-remote … HEAD` (SSL EOF, see log).
Total attempted API ≤40 satisfied: `API-CALLS-7-OK-8-ATTEMPTED`.

No per-commit diff fetch was needed: §3 classifies all 3 new commits
non-LEAD on `files[]` alone, so the ≤200KB diff allowance was unused.

## 2. Heads + counts

| repo | base (exclusive) | HEAD (inclusive) | new commits |
|---|---|---|---|
| `NoNameBuilder/hakios` | `e16149a92b6a666df0356ed06bb10ea2e389a557` (2026-12-11T21:53:15Z) | `85f10e23b8185adf854df78f63a721a0012b6240` prefix `85f10e2` (2026-12-12T08:40:51Z) | 3 (`ahead_by: 3`, `total_commits: 3`, array length 3; compare `files[]` union length 1: `a71/docs/bringup.md`) |
| `Project-Silicium/Mu-Silicium` | — (no prior HEAD baseline in WEBHAKIOS audits; WEBHAKIOS2 fetched only `main/Status.md`) | `08427148f2f344615b0106922aefdfaea6f1269c` prefix `0842714` (2026-12-11T17:50:08Z, `nabu: Increase Initial Memory Size`) | recent-30 listed, message-grep only (§5) |

Tokens: `HAKIOS-HEAD-85f10e2`, `HAKIOS-HEAD-FULL-85f10e23b8185adf854df78f63a721a0012b6240`,
`NEW-COMMITS-3`, `SILICIUM-HEAD-0842714`.

New hakios commits (compare array order, oldest first):

| # | sha (full) | committer date UTC | subject verbatim |
|---|---|---|---|
| 1 | `dbdce752edacfe72dd6304ac68dd23f1bab3d696` | 2026-12-11T23:26:37Z | `[DOC] bringup status panel/wifi/DSI/cand88` |
| 2 | `98866ceb1a42034d4f0aaa2bd1dcbdae3fd48eee` | 2026-12-11T23:27:31Z | `[DOC] bringup cand88 landed update` |
| 3 | `85f10e23b8185adf854df78f63a721a0012b6240` | 2026-12-12T08:40:51Z | `[DOC] bringup queue-closed cand89 gates-ready update` |

## 3. Per-commit files evidence (all 3 fetched, files-only)

LEAD file-class (task definition): `MemoryMapLib*`, `*Heap*`, `DxeMain*`,
`Gcd*`, `Sec.c`, a71Pkg memmap descriptor tables.

| # | sha prefix | files count | files verbatim (`filename` + status) | LEAD-class hit |
|---|---|---|---|---|
| 1 | `dbdce75` | 1 | `a71/docs/bringup.md` (modified) | NONE |
| 2 | `98866ce` | 1 | `a71/docs/bringup.md` (modified) | NONE |
| 3 | `85f10e2` | 1 | `a71/docs/bringup.md` (modified) | NONE |

Evidence summary: compare-union `files[]` = [`a71/docs/bringup.md`] only;
per-commit `files[]` identical (1 file each, all docs). No `MemoryMapLib*`,
`*Heap*`, `DxeMain*`, `Gcd*`, `Sec.c`, or a71Pkg memmap descriptor table
appears in any of the 3. No heap-naming, descriptor-count, or GCD-limit
change exists in this set to summarise for FD10/FD16 hang candidates —
there is no code change at all, docs prose only.

## 4. Keyword hits (message grep, case-insensitive substring)

Keywords: `memmap|heap|gcd|dxecore|sec|memory|a71|sm7150`.

| # | sha prefix | subject hits | full-message hits (false-positive anatomy) |
|---|---|---|---|
| 1 | `dbdce75` | NONE | `sec` (body: `section`, `Sources`, `sec_ts(+pdc)` queue prose), `a71` (body: `a71/docs/bringup.md` path in prose). No `memmap/heap/gcd/dxecore/memory/sm7150`. |
| 2 | `98866ce` | NONE | `sec` (body: `section`, `Sources`). No other keyword. |
| 3 | `85f10e2` | NONE | NONE (subject-only message) |

Classification: `sec` hits are substring artefacts (`section`/`Sources`/
`sec_ts` touchscreen queue mention), not `Sec.c`; files (§3) confirm
docs-only. `a71` hit is the docs path, not an a71Pkg code change.

## 5. Silicium upstream (Project-Silicium/Mu-Silicium, recent-30, message-grep only)

Slug used: `Project-Silicium/Mu-Silicium` (same slug as WEBHAKIOS F4 /
WEBHAKIOS2 F2 `main/Status.md`). HEAD:
`08427148f2f344615b0106922aefdfaea6f1269c` (`0842714`,
2026-12-11T17:50:08Z, `nabu: Increase Initial Memory Size`).
Recent-30 message-grep hits for the same keywords (no per-commit files
fetched, per lane spec):

| sha prefix | date UTC | subject verbatim | keyword(s) | device |
|---|---|---|---|---|
| `0842714` | 2026-12-11T17:50:08Z | `nabu: Increase Initial Memory Size` | `memory` | nabu (not SM7150/a71) |
| `0e31d75` | 2026-12-03T14:05:01Z | Bump Mu_Basecore from `c96049e` to `b4c49a7` (#2209) | `sec` (in `Basecore`) | submodule bump |
| `cc64daf` | 2026-11-21T17:13:05Z | Add USB support for Galaxy A10 (#2196) | `memory` (body only) | A10 |
| `d31c2b8` | 2026-11-20T09:46:40Z | peridot: actually clean up MemoryMap (#2197) | `memory` | peridot |
| `ad4e4cd` | 2026-11-19T21:14:31Z | nabu: Update Memory Map | `memory` | nabu |
| `433e5ba` | 2026-11-19T13:41:20Z | peridot: fix softbrick by adding os version and patch level and fix mmap (#2195) | `memory` (body only) | peridot |

No recent-30 subject mentions `a71` or `sm7150`. Silicium memory-map
subjects are other devices (nabu/peridot); message-grep level only, no
file-class determination made and none claimed.

## 6. Verdict

`NO-NEW-LEAD` — proven for the scoped set: all 3 hakios commits past
`e16149a` (`dbdce75`, `98866ce`, `85f10e2`) touch only
`a71/docs/bringup.md`; zero LEAD-class files
(`MemoryMapLib*`/`*Heap*`/`DxeMain*`/`Gcd*`/`Sec.c`/a71Pkg memmap
descriptor tables) in compare-union or per-commit `files[]`; zero
subject keyword hits. Counts: `NEW-COMMITS-3`, `ENUM-PAST-e16149a-3`.
Tokens: `VERDICT: NO-NEW-LEAD`, `LEAD-COMMITS-0`.

## 7. Harness / seed / logs

- `scripts/test-webhakios6.py` (stdlib only, `nice -n 10`): asserts this
  audit's HEAD token (`85f10e23b8185adf854df78f63a721a0012b6240` /
  `85f10e2`), count token `NEW-COMMITS-3`, base
  `e16149a92b6a666df0356ed06bb10ea2e389a557`, all 3 new subjects/full
  shas, per-commit files, keyword table, Silicium HEAD
  `08427148f2f344615b0106922aefdfaea6f1269c`, and `NO-NEW-LEAD` verdict.
- Live-recheck semantics (chosen, stated): harness re-fetches live HEAD
  via `gh api repos/NoNameBuilder/hakios/commits?per_page=1`
  (≤30s timeout). Live HEAD ≠ audit HEAD token → FAIL rc1. Network/gh
  error → live assert skipped, token printed `UNVERIFIED`, harness
  asserts audit-internal consistency only (rc0 iff internal checks pass).
- Seed `--seed`: copies this audit to `tmp/phase-webhakios6/`, flips
  HEAD prefix `85f10e2` → `85f10eX`, seeded verify must FAIL rc1;
  production audit untouched.
- Cleanup: `tmp/phase-webhakios6/` removed and verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-webhakios6-*.log`.
