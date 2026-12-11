# PUSH79-AUDIT — commit+push 11-file bundle since c8772353 (push79)

Lane PUSH79 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push79/`, removed at end). This file +
`scripts/test-push79.py` are uncommitted deliverables (next batch);
`logs/phase-push79-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (11 present, 80537B)

STEP0 HEAD actual: `c8772353a42a45680e0e2192825bd9189b33508e`
(expected `c877235…` PUSH78). `git ls-tree HEAD` shows GENFW2 pair
present in HEAD (`GENFW2-AUDIT.md`, `scripts/test-genfw2.py`, already
pushed PUSH78) → excluded from whitelist. Expected = 11.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push79-pre.log`).

All 11 whitelist paths present on disk before staging (80,537 B
total ≤1MiB; 8 untracked-present, 3 modified tracked):

- PUSH78 pair: `PUSH78-AUDIT.md`, `scripts/test-push78.py`
- SHAFIX34 pair: `SHAFIX34-AUDIT.md`, `scripts/test-safety1.py`
- SHAFIX35 trio: `SHAFIX35-AUDIT.md`, `scripts/test-push74.py`,
  `scripts/test-push75b.py`
- FEEDRESTORE7 pair: `FEEDRESTORE7-AUDIT.md`,
  `scripts/test-feedrestore7.py`
- STATUS5 pair: `STATUS5-AUDIT.md`, `scripts/test-status5.py`

Count: 11/11 present / 80,537 B. Actual staged/commit diff: 11 files /
80,537 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push79-pre.log`, `logs/phase-push79-staged.log`).

## Commit / remote proof

- Parent (STEP0): `c8772353a42a45680e0e2192825bd9189b33508e`
- Commit: `4d903151c80664a52c03a27ea4cd289f67d14fad`
- Subject: `work: shafix34/35 harness fixes, feedrestore7 symlink, status5, push78 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:29:53 +0200
- Stage: `git add --sparse -- <11 whitelist paths>` only (never -A);
  staged list verified == 11 whitelist paths, no excluded staged,
  11 files changed, 1104 insertions(+), 20 deletions(-)
  (`logs/phase-push79-pre.log`, `logs/phase-push79-staged.log`,
  `logs/phase-push79-commit.log`).
- Push (no-force): `c877235..4d90315 main -> main`, rc0
  (`logs/phase-push79-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `4d903151c80664a52c03a27ea4cd289f67d14fad HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == whitelist)

`git show --name-only 4d903151c80664a52c03a27ea4cd289f67d14fad` and
parent diff both list exactly the 11 whitelist paths above. Stat:
11 files, 1104 insertions(+), 20 deletions(-). Mismatch: none.

## Exclusions held

Absent from 4d903151 diff: GENFW3/TMPRM4/DISKGUARD2/RELEASE7/
HANGSYNTH10/HEALTH12 lane files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
GENFW3/TMPRM4/DISKGUARD2/RELEASE7/HANGSYNTH10/HEALTH12 lane files,
`vendor/**`, `out/**`, `tmp/**` (`acpi/ASSERTSCAN-AUDIT.md`,
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py` and
legacy `logs/**` files are tracked in tree, excluded from diff only).
GENFW2 pair present in STEP0 HEAD, not in this diff. All other
worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push79.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent c8772353/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 11/11 in commit+HEAD tree; show ==
  diff == expected 11 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  GENFW2 pair NOT in diff; exclusions absent (tree + diff); commit
  blobs ≤1MiB (total 80,537 B); remote==HEAD via ls-remote →
  OVERALL PASS rc0, 22 PASS (`logs/phase-push79-harness.log`).
- Seed: `python3 scripts/test-push79.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push79-seed.log`).
- Post-cleanup rerun: `logs/phase-push79-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push79/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push79-cleanup.log`).
Deliverables only: `PUSH79-AUDIT.md`, `scripts/test-push79.py`,
`logs/phase-push79-*.log`.
