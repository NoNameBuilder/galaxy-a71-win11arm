# PUSH86-AUDIT — commit+push 11-file bundle since 26d5306d (push86)

Lane PUSH86 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push86/`, removed at end). This file +
`scripts/test-push86.py` are uncommitted deliverables (next batch);
`logs/phase-push86-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (11 present, 111702B)

STEP0 HEAD actual: `26d5306df357c7a059ed7aec70574463528b26c0`
(expected `26d5306df357c7a059ed7aec70574463528b26c0` PUSH85).
`git ls-tree HEAD` shows 10 whitelist paths absent in HEAD; the 1
tracked whitelist path differs from its HEAD blob (disk blob sha256
vs HEAD blob oid `8d5bbe7b2e63bb366b820a27b204daf7e3bd9d8c`,
`logs/phase-push86-pre.log`).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD
tree blob) = 11. Expected = ~11.
Derived count explicitly: 11.

Derived list (STEP0 actual, embedded in harness):

- `PUSH85-AUDIT.md`, `scripts/test-push85.py`
- `GUIDE36-AUDIT.md`, `scripts/test-guide36.py`
- `PHOTO-INTAKE.md`
- `FD12BUILD-AUDIT.md`, `scripts/test-fd12build.py`
- `STATUS10-AUDIT.md`, `scripts/test-status10.py`
- `acpi/HANGSYNTH12-AUDIT.md`, `scripts/test-hangsynth12.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push86-pre.log`).

All 11 whitelist paths present on disk before staging (111,702 B
total ≤1MiB; 10 absent-in-HEAD, 1 modified). Count: 11/11 present /
111,702 B. Actual staged/commit diff: 11 files / 111,702 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push86-pre.log`, `logs/phase-push86-staged.log`).

## Commit / remote proof

- Parent (STEP0): `26d5306df357c7a059ed7aec70574463528b26c0`
- Commit: `960ecee87b7b72546361a71f92bdba2f47f404a8`
- Subject: `work: guide36 r09rev fold-in, fd12build PASS record, status10, hangsynth12, push85 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:42:18 +0200
- Stage: `git add --sparse -- <11 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 11 files changed, 1890 insertions(+),
  1 deletion(-)
  (`logs/phase-push86-pre.log`, `logs/phase-push86-staged.log`,
  `logs/phase-push86-commit.log`).
- Push (no-force): `26d5306..960ecee main -> main`, rc0
  (`logs/phase-push86-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `960ecee87b7b72546361a71f92bdba2f47f404a8 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == derived whitelist)

`git show --name-only 960ecee87b7b72546361a71f92bdba2f47f404a8` and
parent diff both list exactly the 11 derived whitelist paths above.
Stat: 11 files, 1890 insertions(+), 1 deletion(-). Mismatch: none.

## Exclusions held

Absent from 960ecee diff: GUIDE37 pair and GUIDE37 edited docs
(`TEST-GUIDE.md`, `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md` — PUSH87;
`PHOTO-INTAKE.md` was whitelisted this lane for the guide36 r09rev
fold-in), STATUS11, HANGSYNTH13, RELEASE11, HEALTH19 lane files,
SHAFIX40 pair/edits, FD12BUILD img (`out/**`, gitignored anyway),
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`), `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH86):
`config/a71.env`, GUIDE37/STATUS11/HANGSYNTH13/RELEASE11/HEALTH19/
SHAFIX40 lane files, `vendor/**`, `out/**`, `tmp/**`
(GUIDE37 edited docs, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push86.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 26d5306d/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 11/11 in commit+HEAD tree; show == diff == expected 11
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  GUIDE37 docs (`OUTCOME-AUDIT.md`/`BISECT-PROTOCOL.md`/
  `TEST-GUIDE.md`) NOT in diff; exclusions absent
  (tree + diff); commit blobs ≤1MiB (total 111,702 B); remote==HEAD
  via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push86-harness.log`).
- Seed: `python3 scripts/test-push86.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push86-seed.log`).
- Post-cleanup rerun: `logs/phase-push86-harness-postcleanup.log`
  PASS rc0, 22 PASS.

## Cleanup

Scratch `tmp/phase-push86/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push86-cleanup.log`).
Deliverables only: `PUSH86-AUDIT.md`, `scripts/test-push86.py`,
`logs/phase-push86-*.log`.
