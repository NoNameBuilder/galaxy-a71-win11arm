# PUSH54-AUDIT — commit+push since 99327f32 (push54)

Lane PUSH54 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push54/`, removed at end). This file +
`scripts/test-push54.py` are uncommitted deliverables (next batch);
`logs/phase-push54-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `99327f32d3b22ee8fb933e1d7406d0814140bbd0` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push54-pre.log`). All 10 whitelist paths present on disk,
total 68,260 B ≤1MiB: PUSH53-AUDIT.md, scripts/test-push53.py,
SHAFIX16-AUDIT.md, scripts/test-push40.py, scripts/test-push41.py,
SHAFIX17-AUDIT.md, scripts/test-push42.py, scripts/test-push43.py,
SHAFIX18-AUDIT.md, scripts/test-push44.py.

## Commit / remote proof

- Parent: `99327f32d3b22ee8fb933e1d7406d0814140bbd0`
- Commit: `3efd81bdaa6a535caa9ba4949799ca22d7145b7e`
- Subject: `work: push40-44 harness scoping SHAFIX16-18, push53 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:21:48 2026 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  68,260 B (`logs/phase-push54-stage.log`).
- Push (no-force): `99327f3..3efd81b main -> main`, rc0
  (`logs/phase-push54-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `3efd81bdaa6a535caa9ba4949799ca22d7145b7e HEAD` == `git rev-parse HEAD`
  (`logs/phase-push54-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only 3efd81bd` and parent diff both list exactly:
PUSH53-AUDIT.md, scripts/test-push53.py, SHAFIX16-AUDIT.md,
scripts/test-push40.py, scripts/test-push41.py, SHAFIX17-AUDIT.md,
scripts/test-push42.py, scripts/test-push43.py, SHAFIX18-AUDIT.md,
scripts/test-push44.py.
Stat: 10 files, 541 insertions(+), 17 deletions. Mismatch: none.

## Exclusions held

Absent from 3efd81bd diff: `TEST-GUIDE.md` (GUIDE13), `config/a71.env`,
OUTCOME-AUDIT.md/scripts/test-outcome.py, STOCK-READY.md,
HEIMHELP/APVERIFY lane files, `scripts/test-push45.py` onward
(SHAFIX19/20/21 batches next push; whitelisted test-push53.py excepted),
and `vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes. Absent from
HEAD tree: `config/a71.env`, PHOTO-INTAKE.md, HEIMHELP/OUTCOME/
PHOTOFORM/STOCK-READY lane audit files, `vendor/**`, `out/**`, `tmp/**`
(`logs/**` diff-only — historical `logs/*.txt` in tree; TEST-GUIDE.md /
test-push45-49.py are pre-existing tracked paths in HEAD tree,
exclusion diff-scoped for this commit).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push54.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 99327f32/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push54-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push54.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push54-seed.log`).
- Post-cleanup rerun: `logs/phase-push54-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push54/` removed at lane end, verified absent
(`logs/phase-push54-cleanup.log`). Deliverables only:
`PUSH54-AUDIT.md`, `scripts/test-push54.py`,
`logs/phase-push54-*.log`.
