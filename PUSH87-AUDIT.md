# PUSH87-AUDIT — commit+push 9-file bundle since 960ecee8 (push87)

Lane PUSH87 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push87/`, removed at end). This file +
`scripts/test-push87.py` are uncommitted deliverables (next batch);
`logs/phase-push87-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (9 present, 94528B)

STEP0 HEAD actual: `960ecee87b7b72546361a71f92bdba2f47f404a8`
(expected `960ecee87b7b72546361a71f92bdba2f47f404a8` PUSH86).
GUIDE37 sibling check: `GUIDE37-AUDIT.md` absent on disk (in
flight), so GUIDE37 pair (`GUIDE37-AUDIT.md`,
`scripts/test-guide37.py`) and `TEST-GUIDE.md` /
`BISECT-PROTOCOL.md` / `OUTCOME-AUDIT.md` EXCLUDED this push
(deferred PUSH88) (`logs/phase-push87-pre.log`).
`git ls-tree HEAD` shows 7 whitelist paths absent in HEAD; the 2
tracked whitelist paths (`scripts/test-guide22.py`,
`scripts/test-guide23.py`) differ from HEAD (modified).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 9. Unambiguous.
Derived count explicitly: 9.

Derived list (STEP0 actual, embedded in harness):

- `PUSH86-AUDIT.md`, `scripts/test-push86.py`
- `SHAFIX40-AUDIT.md`, `scripts/test-guide22.py`,
  `scripts/test-guide23.py`
- `RELEASE11-AUDIT.md`, `scripts/test-release11.py`
- `STATUS11-AUDIT.md`, `scripts/test-status11.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push87-pre.log`).

All 9 whitelist paths present on disk before staging (94528 B
total ≤1MiB; 7 absent-in-HEAD, 2 modified). Count: 9/9 present /
94528 B. Actual staged/commit diff: 9 files / 94528 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push87-pre.log`, `logs/phase-push87-staged.log`).

## Commit / remote proof

- Parent (STEP0): `960ecee87b7b72546361a71f92bdba2f47f404a8`
- Commit: `400e40c29dd01aea86f4e4f0d278031dfb25dc23`
- Subject: `work: shafix40 guide22/23 fixes, release11 L5-present, status11, push86 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:44:05 +0200
- Stage: `git add --sparse -- <9 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 9 files changed, 1491 insertions(+),
  51 deletions(-)
  (`logs/phase-push87-pre.log`, `logs/phase-push87-staged.log`,
  `logs/phase-push87-commit.log`).
- Push (no-force): `960ecee..400e40c main -> main`, rc0
  (`logs/phase-push87-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `400e40c29dd01aea86f4e4f0d278031dfb25dc23 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (9 — actual `git show`, == derived whitelist)

`git show --name-only 400e40c29dd01aea86f4e4f0d278031dfb25dc23` and
parent diff both list exactly the 9 derived whitelist paths above.
Stat: 9 files, 1491 insertions(+), 51 deletions(-). Mismatch: none.

## Exclusions held

Absent from 400ecee8 diff: GUIDE37 pair and GUIDE37 edited docs
(`TEST-GUIDE.md`, `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md` —
PUSH88), SHAFIX41 files, STATUS12, HANGSYNTH14, RELEASE12,
HEALTH20 lane files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH87):
`config/a71.env`, GUIDE37/SHAFIX41/STATUS12/HANGSYNTH14/RELEASE12/
HEALTH20 lane files, `vendor/**`, `out/**`, `tmp/**`
(GUIDE37 edited docs, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push87.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 960ecee8/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 9/9 in commit+HEAD tree; show == diff == expected 9
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  GUIDE37 pair+docs (`GUIDE37-AUDIT.md`/`scripts/test-guide37.py`/
  `OUTCOME-AUDIT.md`/`BISECT-PROTOCOL.md`/`TEST-GUIDE.md`) NOT in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  94528 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push87-harness.log`).
- Seed: `python3 scripts/test-push87.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push87-seed.log`).
- Post-cleanup rerun: `logs/phase-push87-harness-postcleanup.log`
  PASS rc0, 22 PASS.

## Cleanup

Scratch `tmp/phase-push87/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push87-cleanup.log`).
Deliverables only: `PUSH87-AUDIT.md`, `scripts/test-push87.py`,
`logs/phase-push87-*.log`.
