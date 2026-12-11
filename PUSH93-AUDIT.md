# PUSH93-AUDIT — commit+push 11-file bundle since f64ad2cf (push93)

Lane PUSH93 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push93/`, removed at end). This file +
`scripts/test-push93.py` are uncommitted deliverables (next batch);
`logs/phase-push93-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (11 present, 107006B)

STEP0 HEAD actual: `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`
(expected `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` PUSH92;
match, no STOP).
All 11 candidates present on disk and absent-or-modified vs HEAD
(9 absent-in-HEAD untracked; `TEST-GUIDE.md` and
`scripts/test-safety1.py` modified tracked).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 11. Unambiguous.
Derived count explicitly: 11.

Derived list (STEP0 actual, embedded in harness):

- `PUSH92-AUDIT.md`, `scripts/test-push92.py`
- `GUIDE38-AUDIT.md`, `scripts/test-guide38.py`, `TEST-GUIDE.md`
- `SHAFIX45-AUDIT.md`, `scripts/test-safety1.py`
- `HEALTH24-AUDIT.md`, `scripts/test-health24.py`
- `ASSETS9-AUDIT.md`, `scripts/test-assets9.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push93-pre.log`).

All 11 whitelist paths present on disk before staging (107006 B
total ≤1MiB; 9 absent-in-HEAD, 2 modified). Count: 11/11 present /
107006 B. Actual staged/commit diff: 11 files / 107006 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push93-pre.log`, `logs/phase-push93-staged.log`).

## Commit / remote proof

- Parent (STEP0): `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`
- Commit: `240ce0004e26efe61e7883767b38ca3c11e7f55e`
- Subject: `work: guide38 PIT gate in TEST-GUIDE, shafix45 census202, health24, assets9, push92 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:51:41+02:00
- Stage: `git add --sparse -- <11 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 11 files changed, 1179 insertions(+),
  16 deletions(-)
  (`logs/phase-push93-pre.log`, `logs/phase-push93-staged.log`,
  `logs/phase-push93-commit.log`).
- Push (no-force): `f64ad2c..240ce00 HEAD -> main`, rc0
  (`logs/phase-push93-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `240ce0004e26efe61e7883767b38ca3c11e7f55e HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == derived whitelist)

`git show --name-only 240ce0004e26efe61e7883767b38ca3c11e7f55e` and
parent diff both list exactly the 11 derived whitelist paths above.
Stat: 11 files, 1179 insertions(+), 16 deletions(-). Mismatch: none.

## Exclusions held

Absent from 240ce00 diff: STATUS15/STATUS16/HANGSYNTH16/RELEASE13/
HEALTH25/TMPIMAGE7 lane files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH93):
`config/a71.env`, STATUS15/STATUS16/HANGSYNTH16/RELEASE13/HEALTH25/
TMPIMAGE7 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push93.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent f64ad2cf/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 11/11 in commit+HEAD tree; show == diff == expected 11
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, GUIDE38 pair + `TEST-GUIDE.md` in diff,
  SHAFIX45-edited `scripts/test-safety1.py` in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  107006 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 24 PASS
  (`logs/phase-push93-harness.log`).
- Seed: `python3 scripts/test-push93.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push93-seed.log`).
- Post-cleanup rerun: `logs/phase-push93-harness-postcleanup.log`
  PASS rc0, 24 PASS.

## Cleanup

Scratch `tmp/phase-push93/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push93-cleanup.log`).
Deliverables only: `PUSH93-AUDIT.md`, `scripts/test-push93.py`,
`logs/phase-push93-*.log`.
