# PUSH62-AUDIT — commit+push since 6125c0fc (push62)

Lane PUSH62 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push62/`, removed at end). This file +
`scripts/test-push62.py` are uncommitted deliverables (next batch);
`logs/phase-push62-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `6125c0fc69cb499560e1166a4f24194dea12dea8` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push62-pre.log`). All 11 whitelist paths present on disk,
total 82,285 B ≤1MiB: PUSH61-AUDIT.md, scripts/test-push61.py,
PITWEB-AUDIT.md, scripts/test-pitweb.py, STOCKREADY3-AUDIT.md,
scripts/test-stockready3.py, GUIDE18-AUDIT.md, scripts/test-guide18.py,
BISECT-PROTOCOL.md, PITPARSE3-AUDIT.md, scripts/test-pitparse3.py.

## Commit / remote proof

- Parent: `6125c0fc69cb499560e1166a4f24194dea12dea8`
- Commit: `160bfcc865c3c85c14a55ebf688e5e352a8e9616`
- Subject: `work: pitweb upstream format record, protocol Stage-1 PIT note, stock-ready entries delta, push61 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 00:50:07 +0200
- Stage: `git add --sparse -- <11 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 11 files /
  82,285 B (`logs/phase-push62-stage.log`).
- Push (no-force): `6125c0f..160bfcc main -> main`, rc0
  (`logs/phase-push62-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `160bfcc865c3c85c14a55ebf688e5e352a8e9616 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push62-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == expected 11)

`git show --name-only 160bfcc865c3c85c14a55ebf688e5e352a8e9616` and parent
diff both list exactly: PUSH61-AUDIT.md, scripts/test-push61.py,
PITWEB-AUDIT.md, scripts/test-pitweb.py, STOCKREADY3-AUDIT.md,
scripts/test-stockready3.py, GUIDE18-AUDIT.md, scripts/test-guide18.py,
BISECT-PROTOCOL.md, PITPARSE3-AUDIT.md, scripts/test-pitparse3.py.
Stat: 11 files, 1170 insertions(+). Mismatch: none.

## Exclusions held

Absent from 160bfcc8 diff: HEALTH2/WEBALOHA/HANGSYNTH5/SHAFIX23/
SHAFIX24 lane files, SHAFIX25/SHAFIX27/SHAFIX26-edited
`scripts/test-readme6.py`, GUIDE19/WEBDAVINCI2/R09FD3/HEIMBIN/
WEBHAKIOS3 lane files, `config/a71.env`, and `vendor/**`, `out/**`,
`tmp/**`, `logs/**` prefixes. Absent from HEAD tree: `config/a71.env`,
HEALTH2/WEBALOHA/HANGSYNTH5/SHAFIX23/SHAFIX24/SHAFIX25/SHAFIX26/
SHAFIX27/GUIDE19/WEBDAVINCI2/R09FD3/HEIMBIN/WEBHAKIOS3 lane files,
`vendor/**`, `out/**`, `tmp/**` (`logs/**` diff-only — historical
entries in tree). All other worktree files left untouched/uncommitted
by this lane.

## Harness

- `scripts/test-push62.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 6125c0fc/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 11/11 in commit+HEAD tree; show == diff ==
  expected 11 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push62-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push62.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push62-seed.log`).
- Post-cleanup rerun: `logs/phase-push62-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push62/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push62-cleanup.log`).
Deliverables only: `PUSH62-AUDIT.md`, `scripts/test-push62.py`,
`logs/phase-push62-*.log`.
