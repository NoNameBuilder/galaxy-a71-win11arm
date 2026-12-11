# PUSH61-AUDIT — commit+push since b7b7a7c9 (push61)

Lane PUSH61 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push61/`, removed at end). This file +
`scripts/test-push61.py` are uncommitted deliverables (next batch);
`logs/phase-push61-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push61-pre.log`). All 10 whitelist paths present on disk,
total 64,014 B ≤1MiB: PUSH60-AUDIT.md, scripts/test-push60.py,
LZ4-AUDIT.md, scripts/test-lz4q.py, LZ4WEB-AUDIT.md,
scripts/test-lz4web.py, STOCK-READY.md, STOCKREADY4-AUDIT.md,
scripts/test-stockready4.py, scripts/pit-parse.py.

## Commit / remote proof

- Parent: `b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89`
- Commit: `6125c0fc69cb499560e1166a4f24194dea12dea8`
- Subject: `work: heimdall lz4 unsupported verdict, pit-parse upstream format fix, stock-ready delta, push60 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 00:48:09 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  64,014 B (`logs/phase-push61-stage.log`).
- Push (no-force): `b7b7a7c..6125c0f main -> main`, rc0
  (`logs/phase-push61-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `6125c0fc69cb499560e1166a4f24194dea12dea8 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push61-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only 6125c0fc69cb499560e1166a4f24194dea12dea8` and parent
diff both list exactly: PUSH60-AUDIT.md, scripts/test-push60.py,
LZ4-AUDIT.md, scripts/test-lz4q.py, LZ4WEB-AUDIT.md,
scripts/test-lz4web.py, STOCK-READY.md, STOCKREADY4-AUDIT.md,
scripts/test-stockready4.py, scripts/pit-parse.py.
Stat: 10 files, 1212 insertions(+), 3 deletions(-). Mismatch: none.

## Exclusions held

Absent from 6125c0fc diff: STOCKREADY3/PITWEB next-batch lane files,
GUIDE18/PITPARSE3/HEALTH2/WEBALOHA/HANGSYNTH5/SHAFIX24/SHAFIX25/
SHAFIX26/WEBDAVINCI/WEBHAKIOS2/HEIM22 lane files, BISECT-PROTOCOL.md,
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
STOCKREADY3/PITWEB/GUIDE18/PITPARSE3/HEALTH2/WEBALOHA/HANGSYNTH5/
SHAFIX24/SHAFIX25/SHAFIX26/WEBDAVINCI/WEBHAKIOS2/HEIM22 lane files,
`vendor/**`, `out/**`, `tmp/**` (`BISECT-PROTOCOL.md` + `logs/**`
diff-only — historical entries in tree). All other worktree files
left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push61.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent b7b7a7c9/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push61-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push61.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push61-seed.log`).
- Post-cleanup rerun: `logs/phase-push61-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push61/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push61-cleanup.log`).
Deliverables only: `PUSH61-AUDIT.md`, `scripts/test-push61.py`,
`logs/phase-push61-*.log`.
