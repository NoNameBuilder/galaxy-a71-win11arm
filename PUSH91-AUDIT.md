# PUSH91-AUDIT — commit+push 8-file bundle since 84870d99 (push91)

Lane PUSH91 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push91/`, removed at end). This file +
`scripts/test-push91.py` are uncommitted deliverables (next batch);
`logs/phase-push91-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (8 present, 74436B)

STEP0 HEAD actual: `84870d99ac404bcda847639cff7d57cdd74061c6`
(expected `84870d99ac404bcda847639cff7d57cdd74061c6` PUSH90).
`git ls-tree HEAD` shows 7 whitelist paths absent in HEAD; the 1
tracked whitelist path (`scripts/test-safety1.py`) differs from
HEAD (modified) — 7 absent + 1 modified.
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 8. Unambiguous.
Derived count explicitly: 8.

Derived list (STEP0 actual, embedded in harness):

- `PUSH90-AUDIT.md`, `scripts/test-push90.py`
- `SHAFIX43-AUDIT.md`, `scripts/test-safety1.py`
- `HEALTH22-AUDIT.md`, `scripts/test-health22.py`
- `STATUS13-AUDIT.md`, `scripts/test-status13.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push91-pre.log`).

All 8 whitelist paths present on disk before staging (74436 B
total ≤1MiB; 7 absent-in-HEAD, 1 modified). Count: 8/8 present /
74436 B. Actual staged/commit diff: 8 files / 74436 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push91-pre.log`, `logs/phase-push91-staged.log`).

## Commit / remote proof

- Parent (STEP0): `84870d99ac404bcda847639cff7d57cdd74061c6`
- Commit: `0953a546e20ed4baebbedf989f2e6b5441884bfb`
- Subject: `work: shafix43 safety1 census 200, health22, status13, push90 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:49:08+02:00
- Stage: `git add --sparse -- <8 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 8 files changed, 1212 insertions(+),
  16 deletions(-)
  (`logs/phase-push91-pre.log`, `logs/phase-push91-staged.log`,
  `logs/phase-push91-commit.log`).
- Push (no-force): `84870d9..0953a54 HEAD -> main`, rc0
  (`logs/phase-push91-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `0953a546e20ed4baebbedf989f2e6b5441884bfb HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (8 — actual `git show`, == derived whitelist)

`git show --name-only 0953a546e20ed4baebbedf989f2e6b5441884bfb` and
parent diff both list exactly the 8 derived whitelist paths above.
Stat: 8 files, 1212 insertions(+), 16 deletions(-). Mismatch: none.

## Exclusions held

Absent from 0953a546 diff: STATUS14/PITGATE1/HANGSYNTH15/TMPIMAGE6/
SHAFIX44/HEALTH23 lane files + SHAFIX44-edited
`scripts/test-status12.py` (PUSH92), `acpi/ASSERTSCAN-AUDIT.md` +
HOLDs (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH91):
`config/a71.env`, `scripts/test-status12.py`, STATUS14/PITGATE1/
HANGSYNTH15/TMPIMAGE6/SHAFIX44/HEALTH23 lane files, `vendor/**`,
`out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push91.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 84870d99/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 8/8 in commit+HEAD tree; show == diff == expected 8
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, SHAFIX44-edited `scripts/test-status12.py` NOT in diff,
  SHAFIX43-edited `scripts/test-safety1.py` in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  74436 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 23 PASS
  (`logs/phase-push91-harness.log`).
- Seed: `python3 scripts/test-push91.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push91-seed.log`).
- Post-cleanup rerun: `logs/phase-push91-harness-postcleanup.log`
  PASS rc0, 23 PASS.

## Cleanup

Scratch `tmp/phase-push91/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push91-cleanup.log`).
Deliverables only: `PUSH91-AUDIT.md`, `scripts/test-push91.py`,
`logs/phase-push91-*.log`.
