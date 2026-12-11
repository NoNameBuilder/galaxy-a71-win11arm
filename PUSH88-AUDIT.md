# PUSH88-AUDIT — commit+push 13-file bundle since 400e40c2 (push88)

Lane PUSH88 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push88/`, removed at end). This file +
`scripts/test-push88.py` are uncommitted deliverables (next batch);
`logs/phase-push88-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (13 present, 206438B)

STEP0 HEAD actual: `400e40c29dd01aea86f4e4f0d278031dfb25dc23`
(expected `400e40c29dd01aea86f4e4f0d278031dfb25dc23` PUSH87).
`git ls-tree HEAD` shows 9 whitelist paths absent in HEAD; the 4
tracked whitelist paths (`TEST-GUIDE.md`, `BISECT-PROTOCOL.md`,
`OUTCOME-AUDIT.md`, `scripts/test-release10.py`)
differ from HEAD (modified) — 9 absent + 4 modified.
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 13. Unambiguous.
Derived count explicitly: 13.

Derived list (STEP0 actual, embedded in harness):

- `PUSH87-AUDIT.md`, `scripts/test-push87.py`
- `GUIDE37-AUDIT.md`, `scripts/test-guide37.py`
- `TEST-GUIDE.md`, `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md`
- `SHAFIX41-AUDIT.md`, `scripts/test-release10.py`
- `acpi/HANGSYNTH13-AUDIT.md`, `scripts/test-hangsynth13.py`
- `HEALTH20-AUDIT.md`, `scripts/test-health20.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push88-pre.log`).

All 13 whitelist paths present on disk before staging (206438 B
total ≤1MiB; 9 absent-in-HEAD, 4 modified). Count: 13/13 present /
206438 B. Actual staged/commit diff: 13 files / 206438 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push88-pre.log`, `logs/phase-push88-staged.log`).

## Commit / remote proof

- Parent (STEP0): `400e40c29dd01aea86f4e4f0d278031dfb25dc23`
- Commit: `f50df086f2993c50c8ab26fca62e0d833c62973a`
- Subject: `work: guide37 FD12 fold-in R27, shafix41 release10 fix, hangsynth13 PASS-L5, health20, push87 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:45:26 +0200
- Stage: `git add --sparse -- <13 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 13 files changed, 1425 insertions(+),
  12 deletions(-)
  (`logs/phase-push88-pre.log`, `logs/phase-push88-staged.log`,
  `logs/phase-push88-commit.log`).
- Push (no-force): `400e40c..f50df08 main -> main`, rc0
  (`logs/phase-push88-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `f50df086f2993c50c8ab26fca62e0d833c62973a HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (13 — actual `git show`, == derived whitelist)

`git show --name-only f50df086f2993c50c8ab26fca62e0d833c62973a` and
parent diff both list exactly the 13 derived whitelist paths above.
Stat: 13 files, 1425 insertions(+), 12 deletions(-). Mismatch: none.

## Exclusions held

Absent from f50df086 diff: TRIAGE2/SHAFIX42/STATUS12/HANGSYNTH14/
RELEASE12/ASSETS8 lane files, SHAFIX42-edited
`scripts/test-outcome3.py` (PUSH89), `acpi/ASSERTSCAN-AUDIT.md` +
HOLDs (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH88):
`config/a71.env`, TRIAGE2/SHAFIX42/STATUS12/HANGSYNTH14/RELEASE12/
ASSETS8 lane files, `vendor/**`, `out/**`, `tmp/**`
(`scripts/test-outcome3.py`, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and
legacy `logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push88.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 400e40c2/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 13/13 in commit+HEAD tree; show == diff == expected 13
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  SHAFIX42-edited `scripts/test-outcome3.py` (PUSH89) NOT in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  206438 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push88-harness.log`).
- Seed: `python3 scripts/test-push88.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push88-seed.log`).
- Post-cleanup rerun: `logs/phase-push88-harness-postcleanup.log`
  PASS rc0, 22 PASS.

## Cleanup

Scratch `tmp/phase-push88/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push88-cleanup.log`).
Deliverables only: `PUSH88-AUDIT.md`, `scripts/test-push88.py`,
`logs/phase-push88-*.log`.
