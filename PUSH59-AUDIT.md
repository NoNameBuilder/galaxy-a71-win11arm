# PUSH59-AUDIT — commit+push since fa0bdd5e (push59)

Lane PUSH59 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push59/`, removed at end). This file +
`scripts/test-push59.py` are uncommitted deliverables (next batch);
`logs/phase-push59-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `fa0bdd5e615c6729b820bdfd1f1c2b77f85eda0c` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push59-pre.log`). All 10 whitelist paths present on disk,
total 68,814 B ≤1MiB: PUSH58-AUDIT.md, scripts/test-push58.py,
PHOTOFORM3-AUDIT.md, scripts/test-photoform3.py, RUNBOOK4-AUDIT.md,
scripts/test-runbook4.py, PHONE-READY.md, GUIDE16-AUDIT.md,
scripts/test-guide16.py, TEST-GUIDE.md.

## Commit / remote proof

- Parent: `fa0bdd5e615c6729b820bdfd1f1c2b77f85eda0c`
- Commit: `cdf131e57fe0677df196d11bda4c353bb37bf728`
- Subject: `work: runbook intake pointer, TEST-GUIDE intake pointer, push58 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 00:40:45 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  68,814 B (`logs/phase-push59-stage.log`).
- Push (no-force): `fa0bdd5..cdf131e HEAD -> main`, rc0
  (`logs/phase-push59-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `cdf131e57fe0677df196d11bda4c353bb37bf728 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push59-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only cdf131e57fe0677df196d11bda4c353bb37bf728` and parent
diff both list exactly: PUSH58-AUDIT.md, scripts/test-push58.py,
PHOTOFORM3-AUDIT.md, scripts/test-photoform3.py, RUNBOOK4-AUDIT.md,
scripts/test-runbook4.py, PHONE-READY.md, GUIDE16-AUDIT.md,
scripts/test-guide16.py, TEST-GUIDE.md.
Stat: 10 files, 668 insertions(+). Mismatch: none.

## Exclusions held

Absent from cdf131e5 diff: `README.md` (README8), `STOCK-READY.md`
(STOCKREADY3), `BISECT-PROTOCOL.md` (next batch), R09FD2/SHAFIX24/
LZ4WEB/WEB730/PITWEB lane files, `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, README8/STOCKREADY3/R09FD2/SHAFIX24/LZ4WEB/WEB730/
PITWEB lane files, `vendor/**`, `out/**`, `tmp/**` (`README.md`/
`STOCK-READY.md`/`BISECT-PROTOCOL.md` + `logs/**` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push59.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent fa0bdd5e/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push59-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push59.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push59-seed.log`).
- Post-cleanup rerun: `logs/phase-push59-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push59/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push59-cleanup.log`).
Deliverables only: `PUSH59-AUDIT.md`, `scripts/test-push59.py`,
`logs/phase-push59-*.log`.
