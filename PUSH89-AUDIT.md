# PUSH89-AUDIT — commit+push 8-file bundle since f50df086 (push89)

Lane PUSH89 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push89/`, removed at end). This file +
`scripts/test-push89.py` are uncommitted deliverables (next batch);
`logs/phase-push89-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (8 present, 69661B)

STEP0 HEAD actual: `f50df086f2993c50c8ab26fca62e0d833c62973a`
(expected `f50df086f2993c50c8ab26fca62e0d833c62973a` PUSH88).
`git ls-tree HEAD` shows 7 whitelist paths absent in HEAD; the 1
tracked whitelist path (`scripts/test-outcome3.py`) differs from
HEAD (modified) — 7 absent + 1 modified.
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 8. Unambiguous.
Derived count explicitly: 8.

Derived list (STEP0 actual, embedded in harness):

- `PUSH88-AUDIT.md`, `scripts/test-push88.py`
- `SHAFIX42-AUDIT.md`, `scripts/test-outcome3.py`
- `HEALTH19-AUDIT.md`, `scripts/test-health19.py`
- `RELEASE12-AUDIT.md`, `scripts/test-release12.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push89-pre.log`).

All 8 whitelist paths present on disk before staging (69661 B
total ≤1MiB; 7 absent-in-HEAD, 1 modified). Count: 8/8 present /
69661 B. Actual staged/commit diff: 8 files / 69661 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push89-pre.log`, `logs/phase-push89-staged.log`).

## Commit / remote proof

- Parent (STEP0): `f50df086f2993c50c8ab26fca62e0d833c62973a`
- Commit: `3e27fd582091cb146f951722faacf58194908477`
- Subject: `work: shafix42 outcome3 fix, health19, release12 chain-present, push88 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:46:34+02:00
- Stage: `git add --sparse -- <8 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 8 files changed, 1204 insertions(+),
  7 deletions(-)
  (`logs/phase-push89-pre.log`, `logs/phase-push89-staged.log`,
  `logs/phase-push89-commit.log`).
- Push (no-force): `f50df08..3e27fd5 main -> main`, rc0
  (`logs/phase-push89-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `3e27fd582091cb146f951722faacf58194908477 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (8 — actual `git show`, == derived whitelist)

`git show --name-only 3e27fd582091cb146f951722faacf58194908477` and
parent diff both list exactly the 8 derived whitelist paths above.
Stat: 8 files, 1204 insertions(+), 7 deletions(-). Mismatch: none.

## Exclusions held

Absent from 3e27fd58 diff: TRIAGE2/STATUS13/HANGSYNTH14/HEALTH21/
PITGATE1/ASSETS8 lane files + TRIAGE2-edited scripts,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`), `config/a71.env`, and
`vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH89):
`config/a71.env`, TRIAGE2/STATUS13/HANGSYNTH14/HEALTH21/PITGATE1/
ASSETS8 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push89.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent f50df086/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 8/8 in commit+HEAD tree; show == diff == expected 8
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, SHAFIX42-edited `scripts/test-outcome3.py` in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  69661 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push89-harness.log`).
- Seed: `python3 scripts/test-push89.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push89-seed.log`).
- Post-cleanup rerun: `logs/phase-push89-harness-postcleanup.log`
  PASS rc0, 22 PASS.

## Cleanup

Scratch `tmp/phase-push89/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push89-cleanup.log`).
Deliverables only: `PUSH89-AUDIT.md`, `scripts/test-push89.py`,
`logs/phase-push89-*.log`.
