# PUSH95-AUDIT — commit+push 12-file bundle since 5e6dd263 (push95)

Lane PUSH95 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push95/`, removed at end). This file +
`scripts/test-push95.py` are uncommitted deliverables (next batch);
`logs/phase-push95-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 present, 162594B)

STEP0 HEAD actual: `5e6dd2632961290f9612cbd513736c1de51dea1e`
(expected `5e6dd2632961290f9612cbd513736c1de51dea1e` PUSH94;
match, no STOP).
All 12 candidates present on disk and absent-or-modified vs HEAD
(12 absent-in-HEAD untracked).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 12. Unambiguous.
Derived count explicitly: 12.

Derived list (STEP0 actual, embedded in harness):

- `PUSH94-AUDIT.md`, `scripts/test-push94.py`
- `acpi/HANGSYNTH16-AUDIT.md`, `scripts/test-hangsynth16.py`
- `STATUS16-AUDIT.md`, `scripts/test-status16.py`
- `ASSETS10-AUDIT.md`, `scripts/test-assets10.py`
- `STATUS17-AUDIT.md`, `scripts/test-status17.py`
- `HEALTH26-AUDIT.md`, `scripts/test-health26.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push95-pre.log`).

All 12 whitelist paths present on disk before staging (162594 B
total ≤1MiB; 12 absent-in-HEAD). Count: 12/12 present /
162594 B. Actual staged/commit diff: 12 files / 162594 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push95-pre.log`, `logs/phase-push95-staged.log`).

## Commit / remote proof

- Parent (STEP0): `5e6dd2632961290f9612cbd513736c1de51dea1e`
- Commit: `05e684c9c88101872cb9221e7a3dfe5c769779d7`
- Subject: `work: hangsynth16 pitgate, status16/17, assets10, health26, push94 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:54:48+02:00
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 12 files changed, 2738 insertions(+)
  (`logs/phase-push95-pre.log`, `logs/phase-push95-staged.log`,
  `logs/phase-push95-commit.log`).
- Push (no-force): `5e6dd26..05e684c HEAD -> main`, rc0
  (`logs/phase-push95-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `05e684c9c88101872cb9221e7a3dfe5c769779d7 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 05e684c9c88101872cb9221e7a3dfe5c769779d7` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 2738 insertions(+). Mismatch: none.

## Exclusions held

Absent from 05e684c diff: RELEASE14/STATUS18/HANGSYNTH17/WEBPIT1/
DISKGROWTH1 lane files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH95):
`config/a71.env`, RELEASE14/STATUS18/HANGSYNTH17/WEBPIT1/
DISKGROWTH1 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push95.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 5e6dd263/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, HANGSYNTH16/STATUS16/ASSETS10/STATUS17/HEALTH26/
  PUSH94 pairs in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  162594 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 27 PASS
  (`logs/phase-push95-harness.log`).
- Seed: `python3 scripts/test-push95.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push95-seed.log`).
- Post-cleanup rerun: `logs/phase-push95-harness-postcleanup.log`
  PASS rc0, 27 PASS.

## Cleanup

Scratch `tmp/phase-push95/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push95-cleanup.log`).
Deliverables only: `PUSH95-AUDIT.md`, `scripts/test-push95.py`,
`logs/phase-push95-*.log`.
