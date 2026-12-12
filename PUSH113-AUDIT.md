# PUSH113-AUDIT — commit+push 12-file bundle since 2bc972ca (push113)

Lane PUSH113 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push113/`, removed at end). This file +
`scripts/test-push113.py` are uncommitted deliverables (next batch);
`logs/phase-push113-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 184356B)

STEP0 HEAD actual: `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`
(expected `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`; match, no STOP).
Candidates present on disk: all 12 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push113-step0.log`).
All 12 were absent at HEAD, so all 12 are derived; none excluded as
already-at-HEAD-unmodified. Final derived whitelist = 12
(prompt expected ~12; actual 12, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH112-AUDIT.md`, `scripts/test-push112.py`
- `RELEASE24-AUDIT.md`, `scripts/test-release24.py`
- `STATUS32-AUDIT.md`, `scripts/test-status32.py`
- `HEALTH47-AUDIT.md`, `scripts/test-health47.py`
- `ASSETS25-AUDIT.md`, `scripts/test-assets25.py`
- `TMPIMAGE13-AUDIT.md`, `scripts/test-tmpimage13.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): STATUS33 pair (`STATUS33-AUDIT.md`,
`scripts/test-status33.py`); RELEASE25 pair (`RELEASE25-AUDIT.md`,
`scripts/test-release25.py`); HANGSYNTH28 pair
(`acpi/HANGSYNTH28-AUDIT.md`, `scripts/test-hangsynth28.py`);
HANGSYNTH29 pair (`acpi/HANGSYNTH29-AUDIT.md`,
`scripts/test-hangsynth29.py`); ASSETS27 pair (`ASSETS27-AUDIT.md`,
`scripts/test-assets27.py`); ASSETS28 pair (`ASSETS28-AUDIT.md`,
`scripts/test-assets28.py`); HEALTH48 pair (`HEALTH48-AUDIT.md`,
`scripts/test-health48.py`); TMPIMAGE15 pair (`TMPIMAGE15-AUDIT.md`,
`scripts/test-tmpimage15.py`); TMPIMAGE16 pair (`TMPIMAGE16-AUDIT.md`,
`scripts/test-tmpimage16.py`); DEVSESS2 pair (`DEVSESS2-AUDIT.md`,
`scripts/test-devsess2.py`); STOCKSESS1 pair (`STOCKSESS1-AUDIT.md`,
`scripts/test-stocksess1.py`). RELEASE26 and HEALTH49 lane audit/script
files absent at STEP0, so not embedded as excluded tree tokens
(covered by diff-token check).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push113-step0.log`,
`logs/phase-push113-pre.log`).

All 12 whitelist paths present on disk before staging (184356 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 184356 B. Actual staged/commit diff:
12 files / 184356 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push113-pre.log`).

## Commit / remote proof

- Parent (STEP0): `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`
- Commit: `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
- Subject: `work: push112 record, release24, status32, health47 clean, assets25, tmpimage13`
- Author/date (git show): NoNameBuilder, 2026-12-12 02:38:53 +0200
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 3115 insertions(+)
  (`logs/phase-push113-pre.log`, `logs/phase-push113-commit.log`).
- Push (no-force): `2bc972c..379080f main -> main`, rc0
  (`logs/phase-push113-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 3115 insertions(+). Mismatch: none.

## Exclusions held

Absent from 379080ff diff: STATUS33/RELEASE25/HANGSYNTH28/
HANGSYNTH29/ASSETS27/ASSETS28/HEALTH48/TMPIMAGE15/TMPIMAGE16/
DEVSESS2/STOCKSESS1 lane files present at STEP0 (actual list above),
RELEASE26/HEALTH49 lane files, `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH113):
`config/a71.env`, STATUS33/RELEASE25/HANGSYNTH28/HANGSYNTH29/
ASSETS27/ASSETS28/HEALTH48/TMPIMAGE15/TMPIMAGE16/DEVSESS2/
STOCKSESS1 lane files, `vendor/**`, `out/**`, `tmp/**` (ASSERTSCAN
pair, HOLDs and legacy `logs/**` files are tracked in tree,
excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push113.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 2bc972ca/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions PUSH112/RELEASE24/STATUS32/HEALTH47/ASSETS25/
  TMPIMAGE13 pairs in diff,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, RELEASE26/HEALTH49 NOT in diff,
  STATUS33/RELEASE25/HANGSYNTH28/HANGSYNTH29/ASSETS27/ASSETS28/
  HEALTH48/TMPIMAGE15/TMPIMAGE16/DEVSESS2/STOCKSESS1 NOT in diff and
  present-at-STEP0 lanes NOT in tree;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 184356 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push113-harness.log`).
- Seed: `python3 scripts/test-push113.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push113-seed.log`).
- Post-cleanup rerun: `logs/phase-push113-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push113/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push113-cleanup.log`).
Deliverables only: `PUSH113-AUDIT.md`, `scripts/test-push113.py`,
`logs/phase-push113-*.log`.
