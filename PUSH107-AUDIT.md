# PUSH107-AUDIT — commit+push 13-file bundle since 9fec3005 (push107)

Lane PUSH107 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push107/`, removed at end). This file +
`scripts/test-push107.py` are uncommitted deliverables (next batch);
`logs/phase-push107-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (13 derived final, 193556B)

STEP0 HEAD actual: `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
(expected `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`; match, no STOP).
Candidates present on disk: all 13. Candidate filter (present AND
absent-or-modified vs HEAD) = 13 (`logs/phase-push107-step0.log`):
12 untracked new files + `STOCK-READY.md` modified tracked.
Final derived whitelist = 13 (prompt expected ~12; actual 13,
unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH106-AUDIT.md`, `scripts/test-push106.py`
- `GUIDE41-AUDIT.md`, `scripts/test-guide41.py`
- `STOCK-READY.md`
- `STATUS27-AUDIT.md`, `scripts/test-status27.py`
- `RELEASE22-AUDIT.md`, `scripts/test-release22.py`
- `acpi/HANGSYNTH24-AUDIT.md`, `scripts/test-hangsynth24.py`
- `HEALTH40-AUDIT.md`, `scripts/test-health40.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): STATUS28 pair (`STATUS28-AUDIT.md`,
`scripts/test-status28.py`); HANGSYNTH25 (`acpi/HANGSYNTH25-AUDIT.md`
present at STEP0 scan); ASSETS20 pair (`ASSETS20-AUDIT.md`,
`scripts/test-assets20.py`); ASSETS19 pair (`ASSETS19-AUDIT.md`,
`scripts/test-assets19.py`, not landed: absent from HEAD tree);
DEVSESS1 pair (`DEVSESS1-AUDIT.md`, `scripts/test-devsess1.py`);
HEALTH41 pair (`HEALTH41-AUDIT.md`, `scripts/test-health41.py`).
STOCKZIP1, HEALTH42 absent at STEP0 (both absent, not in token list).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push107-step0.log`,
`logs/phase-push107-pre.log`).

All 13 whitelist paths present on disk before staging (193556 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 13/13 present / 193556 B. Actual staged/commit diff:
13 files / 193556 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push107-pre.log`).

## Commit / remote proof

- Parent (STEP0): `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
- Commit: `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
- Subject: `work: guide41 stock slot map, release22 webstock, hangsynth24, health40/41 clean, push106 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:25:59+02:00
- Stage: `git add --sparse -- <13 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 13 files changed, 3034 insertions(+),
  1 deletion(-) (`logs/phase-push107-pre.log`,
  `logs/phase-push107-commit.log`).
- Push (no-force): `9fec300..049529e main -> main`, rc0
  (`logs/phase-push107-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (13 — actual `git show`, == derived whitelist)

`git show --name-only 049529e9523938a8b7847abbaa2f2c5e4d8ab500` and
parent diff both list exactly the 13 derived whitelist paths above.
Stat: 13 files, 3034 insertions(+), 1 deletion(-). Mismatch: none.

## Exclusions held

Absent from 049529e9 diff: STATUS28/HANGSYNTH25/ASSETS20/ASSETS19/
DEVSESS1/HEALTH41 lane files present at STEP0 (actual list above;
STOCKZIP1/HEALTH42 absent at STEP0), `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH107):
`config/a71.env`, STATUS28/HANGSYNTH25/ASSETS20/ASSETS19/DEVSESS1/
HEALTH41 lane files, `vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair, HOLDs and legacy `logs/**` files are tracked in
tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push107.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 9fec3005/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 13/13 in commit+HEAD tree; show == diff == expected 13
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, STATUS28/HANGSYNTH25/ASSETS20/ASSETS19/DEVSESS1/HEALTH41
  NOT in diff and present-at-STEP0 lanes NOT in tree,
  PUSH106/GUIDE41/STATUS27/RELEASE22/HANGSYNTH24/HEALTH40 pairs +
  `STOCK-READY.md` in diff; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 193556 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push107-harness.log`).
- Seed: `python3 scripts/test-push107.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push107-seed.log`).
- Post-cleanup rerun: `logs/phase-push107-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push107/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push107-cleanup.log`).
Deliverables only: `PUSH107-AUDIT.md`, `scripts/test-push107.py`,
`logs/phase-push107-*.log`.
