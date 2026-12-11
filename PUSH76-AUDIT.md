# PUSH76-AUDIT — commit+push 11-file bundle since 60420237 (push76)

Lane PUSH76 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push76/`, removed at end). This file +
`scripts/test-push76.py` are uncommitted deliverables (next batch);
`logs/phase-push76-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (11 present, 80162B)

Pre-guard HEAD == `60420237502ef9c4d2612994a6a9f87a0f6368fd` verified
before staging; remote `ls-remote origin HEAD` matched it
(`logs/phase-push76-pre.log`).

All 11 whitelist paths present on disk before staging (80,162 B
total ≤1MiB; `PHONE-READY.md` modified vs HEAD, other 10
untracked-present):

- PUSH75B pair: `PUSH75B-AUDIT.md`, `scripts/test-push75b.py`
- GUIDE32 pair: `GUIDE32-AUDIT.md`, `scripts/test-guide32.py`
- `PHONE-READY.md`
- FEEDRESTORE5 pair: `FEEDRESTORE5-AUDIT.md`,
  `scripts/test-feedrestore5.py`
- STATUS3 pair: `STATUS3-AUDIT.md`, `scripts/test-status3.py`
- HEALTH9 pair: `HEALTH9-AUDIT.md`, `scripts/test-health9.py`

Count: 11/11 present / 80,162 B. Actual staged/commit diff: 11 files /
80,162 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push76-pre.log`, `logs/phase-push76-staged.log`).

## Commit / remote proof

- Parent: `60420237502ef9c4d2612994a6a9f87a0f6368fd`
- Commit: `d5e45c14620f6ece996fe91a160fe3c172698473`
- Subject: `work: phone-ready G lines, feedrestore5 schema2 attempt, status3, health9, push75b record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:25:15 +0200
- Stage: `git add --sparse -- <11 whitelist paths>` only (never -A);
  staged list verified == 11 whitelist paths, no excluded staged,
  11 files changed, 1633 insertions(+), 6 deletions
  (`logs/phase-push76-pre.log`, `logs/phase-push76-staged.log`,
  `logs/phase-push76-commit.log`).
- Push (no-force): `6042023..d5e45c1 main -> main`, rc0
  (`logs/phase-push76-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `d5e45c14620f6ece996fe91a160fe3c172698473 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == whitelist)

`git show --name-only d5e45c14620f6ece996fe91a160fe3c172698473` and
parent diff both list exactly the 11 whitelist paths above. Stat:
11 files, 1633 insertions(+), 6 deletions(-). Mismatch: none.

## Exclusions held

Absent from d5e45c1 diff: SHAFIX33 pair (`scripts/test-push72.py`,
`scripts/test-push73.py`), FEEDRESTORE6/GENFW2/HANGSYNTH9/RELEASE5/
ASSETS5/DISKGUARD2/HEALTH10 lane files, `acpi/ASSERTSCAN-AUDIT.md` +
HOLDs (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
FEEDRESTORE6/GENFW2/HANGSYNTH9/RELEASE5/ASSETS5/DISKGUARD2/HEALTH10
lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` and legacy `logs/**` files are tracked
in tree, excluded from diff only; `PHONE-READY.md` was tracked and
is in the whitelist). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push76.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 60420237/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 11/11 in commit+HEAD tree; show ==
  diff == expected 11 exactly; assertions SHAFIX33 pair
  (`scripts/test-push72.py`/`scripts/test-push73.py`) and
  `acpi/ASSERTSCAN-AUDIT.md` NOT in diff; exclusions absent (tree +
  diff); commit blobs ≤1MiB (total 80,162 B); remote==HEAD via
  ls-remote → OVERALL PASS rc0, 21 PASS (`logs/phase-push76-harness.log`).
- Seed: `python3 scripts/test-push76.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push76-seed.log`).
- Post-cleanup rerun: `logs/phase-push76-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push76/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push76-cleanup.log`).
Deliverables only: `PUSH76-AUDIT.md`, `scripts/test-push76.py`,
`logs/phase-push76-*.log`.
