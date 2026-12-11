# PUSH52-AUDIT — commit+push since 132016bf (push52)

Lane PUSH52 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push52/`, removed at end). This file +
`scripts/test-push52.py` are uncommitted deliverables (next batch);
`logs/phase-push52-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `132016bfa5b0817cb228c2609276178027286b3a` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push52-pre.log`). All 10 whitelist paths present on disk,
total 67,503 B ≤1MiB: PUSH51-AUDIT.md, scripts/test-push51.py,
PHONE-READY.md, RUNBOOK-AUDIT.md, RUNBOOK2-AUDIT.md,
scripts/test-runbook.py, README6-AUDIT.md, scripts/test-readme6.py,
README.md, PITPARSE2-AUDIT.md.

## Commit / remote proof

- Parent: `132016bfa5b0817cb228c2609276178027286b3a`
- Commit: `4f6ddfae39710200061daa04dc6ef0f4a76c800b`
- Subject: `work: phone runbook finalized, README v6, push51 record, pitparse2 variants`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:14:42 2026 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  67,503 B (`logs/phase-push52-stage.log`).
- Push (no-force): `132016b..4f6ddfa HEAD -> main`, rc0
  (`logs/phase-push52-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `4f6ddfae39710200061daa04dc6ef0f4a76c800b HEAD` == `git rev-parse HEAD`
  (`logs/phase-push52-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only 4f6ddfae` and parent diff both list exactly:
PUSH51-AUDIT.md, scripts/test-push51.py, PHONE-READY.md,
RUNBOOK-AUDIT.md, RUNBOOK2-AUDIT.md, scripts/test-runbook.py,
README6-AUDIT.md, scripts/test-readme6.py, README.md,
PITPARSE2-AUDIT.md.
Stat: 10 files, 900 insertions(+), 7 deletions. Mismatch: none.

## Exclusions held

Absent from 4f6ddfae diff: `TEST-GUIDE.md`, `scripts/pit-parse.py`,
`PHOTO-INTAKE.md`, `config/a71.env`,
`scripts/test-push40.py`..`scripts/test-push43.py`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, `PHOTO-INTAKE.md`, `vendor/**`, `out/**`, `tmp/**`
(`logs/**` diff-only — historical `logs/*.txt` in tree; TEST-GUIDE.md /
pit-parse.py / test-push40-43.py are pre-existing tracked paths in HEAD
tree, exclusion diff-scoped for this commit).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push52.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 132016bf/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push52-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push52.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push52-seed.log`).
- Post-cleanup rerun: `logs/phase-push52-harness-postcleanup.log`.

## Cleanup

Scratch `tmp/phase-push52/` removed at lane end, verified absent
(`logs/phase-push52-cleanup.log`). Deliverables only:
`PUSH52-AUDIT.md`, `scripts/test-push52.py`,
`logs/phase-push52-*.log`.
