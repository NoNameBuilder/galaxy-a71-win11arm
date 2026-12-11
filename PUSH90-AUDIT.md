# PUSH90-AUDIT — commit+push 10-file bundle since 3e27fd58 (push90)

Lane PUSH90 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push90/`, removed at end). This file +
`scripts/test-push90.py` are uncommitted deliverables (next batch);
`logs/phase-push90-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (10 present, 61523B)

STEP0 HEAD actual: `3e27fd582091cb146f951722faacf58194908477`
(expected `3e27fd582091cb146f951722faacf58194908477` PUSH89).
`git ls-tree HEAD` shows 7 whitelist paths absent in HEAD; the 3
tracked whitelist paths (`scripts/test-guide36.py`,
`scripts/test-guide34.py`, `scripts/test-photoform4.py`) differ
from HEAD (modified) — 7 absent + 3 modified.
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 10. Unambiguous.
Derived count explicitly: 10.

Derived list (STEP0 actual, embedded in harness):

- `PUSH89-AUDIT.md`, `scripts/test-push89.py`
- `TRIAGE2-AUDIT.md`, `scripts/test-guide36.py`
- `scripts/test-guide34.py`, `scripts/test-photoform4.py`
- `HEALTH21-AUDIT.md`, `scripts/test-health21.py`
- `ASSETS8-AUDIT.md`, `scripts/test-assets8.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push90-pre.log`).

All 10 whitelist paths present on disk before staging (61523 B
total ≤1MiB; 7 absent-in-HEAD, 3 modified). Count: 10/10 present /
61523 B. Actual staged/commit diff: 10 files / 61523 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push90-pre.log`, `logs/phase-push90-staged.log`).

## Commit / remote proof

- Parent (STEP0): `3e27fd582091cb146f951722faacf58194908477`
- Commit: `84870d99ac404bcda847639cff7d57cdd74061c6`
- Subject: `work: triage2 harness dispositions, health21, assets8 chain-pass snapshot, push89 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:47:51+02:00
- Stage: `git add --sparse -- <10 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 10 files changed, 947 insertions(+),
  8 deletions(-)
  (`logs/phase-push90-pre.log`, `logs/phase-push90-staged.log`,
  `logs/phase-push90-commit.log`).
- Push (no-force): `3e27fd5..84870d9 HEAD -> main`, rc0
  (`logs/phase-push90-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `84870d99ac404bcda847639cff7d57cdd74061c6 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == derived whitelist)

`git show --name-only 84870d99ac404bcda847639cff7d57cdd74061c6` and
parent diff both list exactly the 10 derived whitelist paths above.
Stat: 10 files, 947 insertions(+), 8 deletions(-). Mismatch: none.

## Exclusions held

Absent from 84870d99 diff: STATUS13/PITGATE1/HANGSYNTH15/HEALTH22/
TMPIMAGE6/SHAFIX43 lane files + SHAFIX43-edited
`scripts/test-safety1.py` (PUSH91), `acpi/ASSERTSCAN-AUDIT.md` +
HOLDs (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH90):
`config/a71.env`, STATUS13/PITGATE1/HANGSYNTH15/HEALTH22/TMPIMAGE6/
SHAFIX43 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs, `scripts/test-safety1.py` and
legacy `logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push90.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 3e27fd58/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 10/10 in commit+HEAD tree; show == diff == expected 10
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, SHAFIX43-edited `scripts/test-safety1.py` NOT in diff,
  TRIAGE2-edited `scripts/test-guide36.py` in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  61523 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 23 PASS
  (`logs/phase-push90-harness.log`).
- Seed: `python3 scripts/test-push90.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push90-seed.log`).
- Post-cleanup rerun: `logs/phase-push90-harness-postcleanup.log`
  PASS rc0, 23 PASS.

## Cleanup

Scratch `tmp/phase-push90/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push90-cleanup.log`).
Deliverables only: `PUSH90-AUDIT.md`, `scripts/test-push90.py`,
`logs/phase-push90-*.log`.
