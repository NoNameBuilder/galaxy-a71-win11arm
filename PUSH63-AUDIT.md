# PUSH63-AUDIT — commit+push since 160bfcc8 (push63)

Lane PUSH63 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push63/`, removed at end). This file +
`scripts/test-push63.py` are uncommitted deliverables (next batch);
`logs/phase-push63-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `160bfcc865c3c85c14a55ebf688e5e352a8e9616` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push63-pre.log`). All 12 whitelist paths present on disk,
total 85,945 B ≤1MiB: PUSH62-AUDIT.md, scripts/test-push62.py,
HEALTH2-AUDIT.md, scripts/test-health2.py, WEBALOHA-AUDIT.md,
scripts/test-webaloha.py, acpi/HANGSYNTH5-AUDIT.md,
scripts/test-hangsynth5.py, GUIDE19-AUDIT.md, scripts/test-guide19.py,
GENFWDIAG-AUDIT.md, scripts/test-genfwdiag.py.

## Commit / remote proof

- Parent: `160bfcc865c3c85c14a55ebf688e5e352a8e9616`
- Commit: `18a124567a8a9a280763d909247298d36da66da6`
- Subject: `work: health2 snapshot, Aloha surya memmap record, HANGSYNTH5, guide19 pit check, GenFw feed diagnosis, push62 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:53:01 2026 +0200
- Stage: `git add --sparse -- <12 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 12 files /
  85,945 B (`logs/phase-push63-stage.log`).
- Push (no-force): `160bfcc..18a1245 main -> main`, rc0
  (`logs/phase-push63-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `18a124567a8a9a280763d909247298d36da66da6 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push63-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == expected 12)

`git show --name-only 18a124567a8a9a280763d909247298d36da66da6` and parent
diff both list exactly: PUSH62-AUDIT.md, scripts/test-push62.py,
HEALTH2-AUDIT.md, scripts/test-health2.py, WEBALOHA-AUDIT.md,
scripts/test-webaloha.py, acpi/HANGSYNTH5-AUDIT.md,
scripts/test-hangsynth5.py, GUIDE19-AUDIT.md, scripts/test-guide19.py,
GENFWDIAG-AUDIT.md, scripts/test-genfwdiag.py.
Stat: 12 files, 1485 insertions(+). Mismatch: none.

## Exclusions held

Absent from 18a12456 diff: SHAFIX22/SHAFIX23/SHAFIX24 lane files
(next batch), READMEFIX2 pair/`scripts/test-readme7.py`,
WEBHAKIOS/WEBHAKIOS2/WEBHAKIOS3 pairs, WEB730 pair,
WEBDAVINCI/WEBDAVINCI2 pairs, SHAFIX25/SHAFIX27/GUIDE20/HEIMBIN/
R09FD3/HANGSYNTH6/FD12SPEC2 lane files, `config/a71.env`, and
`vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD
tree: `config/a71.env`, SHAFIX22/SHAFIX23/SHAFIX24/SHAFIX25/SHAFIX27/
READMEFIX2/WEBHAKIOS/WEB730/WEBDAVINCI/GUIDE20/HEIMBIN/R09FD3/
HANGSYNTH6/FD12SPEC2 lane files, `vendor/**`, `out/**`, `tmp/**`
(`logs/**` and `scripts/test-readme7.py` diff-only — historical
entries in tree). All other worktree files left untouched/uncommitted
by this lane.

## Harness

- `scripts/test-push63.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 160bfcc8/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 12/12 in commit+HEAD tree; show == diff ==
  expected 12 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push63-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push63.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push63-seed.log`).
- Post-cleanup rerun: `logs/phase-push63-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push63/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push63-cleanup.log`).
Deliverables only: `PUSH63-AUDIT.md`, `scripts/test-push63.py`,
`logs/phase-push63-*.log`.
