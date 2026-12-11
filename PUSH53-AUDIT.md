# PUSH53-AUDIT — commit+push since 4f6ddfae (push53)

Lane PUSH53 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push53/`, removed at end). This file +
`scripts/test-push53.py` are uncommitted deliverables (next batch);
`logs/phase-push53-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `4f6ddfae39710200061daa04dc6ef0f4a76c800b` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push53-pre.log`). All 10 whitelist paths present on disk,
total 63,445 B ≤1MiB: PUSH52-AUDIT.md, scripts/test-push52.py,
GUIDE12-AUDIT.md, scripts/test-guide12.py, SHAFIX14-AUDIT.md,
scripts/test-push36.py, scripts/test-push37.py, SHAFIX15-AUDIT.md,
scripts/test-push38.py, scripts/test-push39.py.

## Commit / remote proof

- Parent: `4f6ddfae39710200061daa04dc6ef0f4a76c800b`
- Commit: `99327f32d3b22ee8fb933e1d7406d0814140bbd0`
- Subject: `work: guide12 assets verify, push36-39 harness scoping, push52 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:19:13 2026 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  63,445 B (`logs/phase-push53-stage.log`).
- Push (no-force): `4f6ddfa..99327f3 main -> main`, rc0
  (`logs/phase-push53-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `99327f32d3b22ee8fb933e1d7406d0814140bbd0 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push53-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only 99327f32` and parent diff both list exactly:
PUSH52-AUDIT.md, scripts/test-push52.py, GUIDE12-AUDIT.md,
scripts/test-guide12.py, SHAFIX14-AUDIT.md, scripts/test-push36.py,
scripts/test-push37.py, SHAFIX15-AUDIT.md, scripts/test-push38.py,
scripts/test-push39.py.
Stat: 10 files, 613 insertions(+), 16 deletions. Mismatch: none.

## Exclusions held

Absent from 99327f32 diff: `TEST-GUIDE.md`, `PHOTO-INTAKE.md`,
`config/a71.env`, HEIMHELP/OUTCOME/PHOTOFORM/STOCK-READY lane files
(HEIMHELP-AUDIT.md, OUTCOME-AUDIT.md, PHOTOFORM-AUDIT.md,
STOCK-READY.md, STOCKREADY-AUDIT.md etc.),
`scripts/test-push40.py`..`scripts/test-push49.py`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, `PHOTO-INTAKE.md`, HEIMHELP/OUTCOME/PHOTOFORM/
STOCK-READY lane audit files, `vendor/**`, `out/**`, `tmp/**`
(`logs/**` diff-only — historical `logs/*.txt` in tree; TEST-GUIDE.md /
test-push40-49.py are pre-existing tracked paths in HEAD tree,
exclusion diff-scoped for this commit).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push53.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 4f6ddfae/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push53-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push53.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push53-seed.log`).
- Post-cleanup rerun: `logs/phase-push53-harness-postcleanup.log`.

## Cleanup

Scratch `tmp/phase-push53/` removed at lane end, verified absent
(`logs/phase-push53-cleanup.log`). Deliverables only:
`PUSH53-AUDIT.md`, `scripts/test-push53.py`,
`logs/phase-push53-*.log`.
