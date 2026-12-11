# PUSH77-AUDIT — commit+push 9-file bundle since d5e45c14 (push77)

Lane PUSH77 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push77/`, removed at end). This file +
`scripts/test-push77.py` are uncommitted deliverables (next batch);
`logs/phase-push77-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (9 present, 70281B)

Pre-guard HEAD == `d5e45c14620f6ece996fe91a160fe3c172698473` verified
before staging; remote `ls-remote origin HEAD` matched it
(`logs/phase-push77-pre.log`).

All 9 whitelist paths present on disk before staging (70,281 B
total ≤1MiB; `scripts/test-push72.py`, `scripts/test-push73.py`
modified vs HEAD, other 7 untracked-present):

- PUSH76 pair: `PUSH76-AUDIT.md`, `scripts/test-push76.py`
- SHAFIX33: `SHAFIX33-AUDIT.md`, `scripts/test-push72.py`,
  `scripts/test-push73.py`
- RELEASE5 pair: `RELEASE5-AUDIT.md`, `scripts/test-release5.py`
- ASSETS5 pair: `ASSETS5-AUDIT.md`, `scripts/test-assets5.py`

Count: 9/9 present / 70,281 B. Actual staged/commit diff: 9 files /
70,281 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push77-pre.log`, `logs/phase-push77-staged.log`).

## Commit / remote proof

- Parent: `d5e45c14620f6ece996fe91a160fe3c172698473`
- Commit: `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`
- Subject: `work: push72/73 snapshot-scope harness fixes, release5 chain states, assets5 disk snapshot, push76 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:26:44 +0200
- Stage: `git add --sparse -- <9 whitelist paths>` only (never -A);
  staged list verified == 9 whitelist paths, no excluded staged,
  9 files changed, 1000 insertions(+), 4 deletions
  (`logs/phase-push77-pre.log`, `logs/phase-push77-staged.log`,
  `logs/phase-push77-commit.log`).
- Push (no-force): `d5e45c1..165af4d main -> main`, rc0
  (`logs/phase-push77-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (9 — actual `git show`, == whitelist)

`git show --name-only 165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec` and
parent diff both list exactly the 9 whitelist paths above. Stat:
9 files, 1000 insertions(+), 4 deletions(-). Mismatch: none.

## Exclusions held

Absent from 165af4d diff: FEEDRESTORE6/GENFW2/HANGSYNTH9/DISKGUARD2/
STATUS4/HEALTH10/HEALTH11 lane files, `acpi/ASSERTSCAN-AUDIT.md` +
HOLDs (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
FEEDRESTORE6/GENFW2/HANGSYNTH9/DISKGUARD2/STATUS4/HEALTH10/HEALTH11
lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` and legacy `logs/**` files are tracked
in tree, excluded from diff only). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push77.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d5e45c14/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 9/9 in commit+HEAD tree; show ==
  diff == expected 9 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff; exclusions absent (tree + diff); commit blobs ≤1MiB
  (total 70,281 B); remote==HEAD via ls-remote → OVERALL PASS rc0,
  21 PASS (`logs/phase-push77-harness.log`).
- Seed: `python3 scripts/test-push77.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push77-seed.log`).
- Post-cleanup rerun: `logs/phase-push77-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push77/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push77-cleanup.log`).
Deliverables only: `PUSH77-AUDIT.md`, `scripts/test-push77.py`,
`logs/phase-push77-*.log`.
