# PUSH57-AUDIT — commit+push since a43b0f20 (push57)

Lane PUSH57 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push57/`, removed at end). This file +
`scripts/test-push57.py` are uncommitted deliverables (next batch);
`logs/phase-push57-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `a43b0f201d6ba649189affeeb5feccfe6ef5e472` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push57-pre.log`). All 10 whitelist paths present on disk,
total 82,984 B ≤1MiB: PUSH56-AUDIT.md, scripts/test-push56.py,
READMEFIX-AUDIT.md, scripts/test-readme6.py, GUIDE13-AUDIT.md,
scripts/test-guide13.py, GUIDE14-AUDIT.md, scripts/test-guide14.py,
TEST-GUIDE.md, scripts/test-push51.py.

## Commit / remote proof

- Parent: `a43b0f201d6ba649189affeeb5feccfe6ef5e472`
- Commit: `cfb1c885ba6c5656ffa72f89949d4736fdfb9f8b`
- Subject: `work: TEST-GUIDE r08rev+r11rev asset rows, readme6 harness fix, push51 scoping, push56 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:31:17 2026 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  82,984 B (`logs/phase-push57-stage.log`).
- Push (no-force): `a43b0f2..cfb1c88 main -> main`, rc0
  (`logs/phase-push57-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `cfb1c885ba6c5656ffa72f89949d4736fdfb9f8b HEAD` == `git rev-parse HEAD`
  (`logs/phase-push57-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only cfb1c885` and parent diff both list exactly:
PUSH56-AUDIT.md, scripts/test-push56.py, READMEFIX-AUDIT.md,
scripts/test-readme6.py, GUIDE13-AUDIT.md, scripts/test-guide13.py,
GUIDE14-AUDIT.md, scripts/test-guide14.py, TEST-GUIDE.md,
scripts/test-push51.py.
Stat: 10 files, 705 insertions(+), 3 deletions(-). Mismatch: none.

## Exclusions held

Absent from cfb1c885 diff: SHAFIX22/R09RESOLVE/LZ4Q/OUTCOME3/HEALTH/
SPECX/RUNBOOK3 lane files, `PHOTO-INTAKE.md` (PHOTOFORM2 edit unpushed —
next batch), `OUTCOME-AUDIT.md`, `FD12SPEC-AUDIT.md` /
`scripts/test-fd12spec.py` (next batch), `config/a71.env`, and
`vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD
tree: `config/a71.env`, PHOTO-INTAKE/OUTCOME/FD12SPEC/SHAFIX22/
R09RESOLVE/LZ4Q/OUTCOME3/HEALTH/SPECX/RUNBOOK3 lane files, `vendor/**`,
`out/**`, `tmp/**` (`logs/**` diff-only — historical `logs/*.txt` in
tree). All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push57.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent a43b0f20/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push57-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push57.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push57-seed.log`).
- Post-cleanup rerun: `logs/phase-push57-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push57/` removed at lane end, verified absent
(`logs/phase-push57-cleanup.log`). Deliverables only:
`PUSH57-AUDIT.md`, `scripts/test-push57.py`,
`logs/phase-push57-*.log`.
