# PUSH114-AUDIT — commit+push 12-file bundle since 379080ff (push114)

Lane PUSH114 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push114/`, removed at end). This file +
`scripts/test-push114.py` are uncommitted deliverables (next batch);
`logs/phase-push114-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 152407B)

STEP0 HEAD actual: `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
(expected `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`; match, no STOP).
Candidates present on disk: all 12 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push114-step0.log`).
All 12 were absent at HEAD, so all 12 are derived; none excluded as
already-at-HEAD-unmodified. Final derived whitelist = 12
(prompt expected ~12; actual 12, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH113-AUDIT.md`, `scripts/test-push113.py`
- `RELEASE25-AUDIT.md`, `scripts/test-release25.py`
- `HEALTH48-AUDIT.md`, `scripts/test-health48.py`
- `HEALTH49-AUDIT.md`, `scripts/test-health49.py`
- `DEVSESS2-AUDIT.md`, `scripts/test-devsess2.py`
- `ASSETS26-AUDIT.md`, `scripts/test-assets26.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): STATUS34 pair (`STATUS34-AUDIT.md`,
`scripts/test-status34.py`); RELEASE26 pair (`RELEASE26-AUDIT.md`,
`scripts/test-release26.py`); HANGSYNTH29 pair
(`acpi/HANGSYNTH29-AUDIT.md`, `scripts/test-hangsynth29.py`);
HANGSYNTH30 pair (`acpi/HANGSYNTH30-AUDIT.md`,
`scripts/test-hangsynth30.py`); ASSETS28 pair (`ASSETS28-AUDIT.md`,
`scripts/test-assets28.py`); ASSETS29 pair (`ASSETS29-AUDIT.md`,
`scripts/test-assets29.py`); TMPIMAGE16 pair (`TMPIMAGE16-AUDIT.md`,
`scripts/test-tmpimage16.py`); TMPIMAGE17 pair (`TMPIMAGE17-AUDIT.md`,
`scripts/test-tmpimage17.py`); STOCKSESS1 pair (`STOCKSESS1-AUDIT.md`,
`scripts/test-stocksess1.py`); STOCKSESS2 pair (`STOCKSESS2-AUDIT.md`,
`scripts/test-stocksess2.py`); HEALTH50 pair (`HEALTH50-AUDIT.md`,
`scripts/test-health50.py`). RELEASE27 lane audit/script files absent
at STEP0, so not embedded as excluded tree tokens (covered by
diff-token check).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push114-step0.log`,
`logs/phase-push114-pre.log`).

All 12 whitelist paths present on disk before staging (152407 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 152407 B. Actual staged/commit diff:
12 files / 152407 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push114-pre.log`).

## Commit / remote proof

- Parent (STEP0): `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
- Commit: `89853522153b77d73100e099cfa066f9b43da329`
- Subject: `work: push113 record, release25 shafix49 g5, health48/49 clean, devsess2 spec-current, assets26`
- Author/date (git show): NoNameBuilder, 2026-12-12 02:41:03 +0200
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 2488 insertions(+)
  (`logs/phase-push114-pre.log`, `logs/phase-push114-commit.log`).
- Push (no-force): `379080f..8985352 main -> main`, rc0
  (`logs/phase-push114-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `89853522153b77d73100e099cfa066f9b43da329 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 89853522153b77d73100e099cfa066f9b43da329` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 2488 insertions(+). Mismatch: none.

## Exclusions held

Absent from 89853522 diff: STATUS34/RELEASE26/HANGSYNTH29/
HANGSYNTH30/ASSETS28/ASSETS29/TMPIMAGE16/TMPIMAGE17/STOCKSESS1/
STOCKSESS2/HEALTH50 lane files present at STEP0 (actual list above),
RELEASE27 lane files, `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH114):
`config/a71.env`, STATUS34/RELEASE26/HANGSYNTH29/HANGSYNTH30/
ASSETS28/ASSETS29/TMPIMAGE16/TMPIMAGE17/STOCKSESS1/STOCKSESS2/
HEALTH50 lane files, `vendor/**`, `out/**`, `tmp/**` (ASSERTSCAN
pair, HOLDs and legacy `logs/**` files are tracked in tree,
excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push114.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 379080ff/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions PUSH113/RELEASE25/HEALTH48/HEALTH49/DEVSESS2/
  ASSETS26 pairs in diff,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, RELEASE27 NOT in diff,
  STATUS34/RELEASE26/HANGSYNTH29/HANGSYNTH30/ASSETS28/ASSETS29/
  TMPIMAGE16/TMPIMAGE17/STOCKSESS1/STOCKSESS2/HEALTH50 NOT in diff and
  present-at-STEP0 lanes NOT in tree;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 152407 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push114-harness.log`).
- Seed: `python3 scripts/test-push114.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push114-seed.log`).
- Post-cleanup rerun: `logs/phase-push114-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push114/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push114-cleanup.log`).
Deliverables only: `PUSH114-AUDIT.md`, `scripts/test-push114.py`,
`logs/phase-push114-*.log`.
