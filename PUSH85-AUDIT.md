# PUSH85-AUDIT — commit+push 15-file bundle since e0712727 (push85)

Lane PUSH85 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push85/`, removed at end). This file +
`scripts/test-push85.py` are uncommitted deliverables (next batch);
`logs/phase-push85-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (15 present, 156862B)

STEP0 HEAD actual: `e0712727e63d37a92d0b02495f60bb5413ca32ac`
(expected `e0712727e63d37a92d0b02495f60bb5413ca32ac` PUSH84).
`git ls-tree HEAD` shows 13 whitelist paths absent in HEAD; the 2
tracked whitelist paths differ from their HEAD blobs (disk blob sha1
vs HEAD blob oid, all unequal — `logs/phase-push85-pre.log`).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD
tree blob) = 15. Expected = ~15.
Derived count explicitly: 15.

Derived list (STEP0 actual, embedded in harness):

- `PUSH84-AUDIT.md`, `scripts/test-push84.py`
- `SHAFIX39-AUDIT.md`, `scripts/test-push81.py`,
  `scripts/test-release8.py`
- `acpi/HANGSYNTH11-AUDIT.md`, `scripts/test-hangsynth11.py`
- `GUIDE35-AUDIT.md`, `scripts/test-guide35.py`
- `RELEASE10-AUDIT.md`, `scripts/test-release10.py`
- `HEALTH18-AUDIT.md`, `scripts/test-health18.py`
- `ASSETS7-AUDIT.md`, `scripts/test-assets7.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push85-pre.log`).

All 15 whitelist paths present on disk before staging (156,862 B
total ≤1MiB; 13 absent-in-HEAD, 2 modified). Count: 15/15 present /
156,862 B. Actual staged/commit diff: 15 files / 156,862 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push85-pre.log`, `logs/phase-push85-staged.log`).

## Commit / remote proof

- Parent (STEP0): `e0712727e63d37a92d0b02495f60bb5413ca32ac`
- Commit: `26d5306df357c7a059ed7aec70574463528b26c0`
- Subject: `work: shafix39 fixes, hangsynth11, guide35 spec, release10, health18, assets7, push84 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:40:21 +0200
- Stage: `git add --sparse -- <15 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 15 files changed, 2316 insertions(+),
  7 deletions(-)
  (`logs/phase-push85-pre.log`, `logs/phase-push85-staged.log`,
  `logs/phase-push85-commit.log`).
- Push (no-force): `e071272..26d5306 main -> main`, rc0
  (`logs/phase-push85-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `26d5306df357c7a059ed7aec70574463528b26c0 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (15 — actual `git show`, == derived whitelist)

`git show --name-only 26d5306df357c7a059ed7aec70574463528b26c0` and
parent diff both list exactly the 15 derived whitelist paths above.
Stat: 15 files, 2316 insertions(+), 7 deletions(-). Mismatch: none.

## Exclusions held

Absent from 26d5306 diff: FD12BUILD audit/scripts (and out/** img,
gitignored anyway), GUIDE36 lane files and GUIDE36 edited docs
(`OUTCOME-AUDIT.md`, `BISECT-PROTOCOL.md`, `TEST-GUIDE.md`,
`PHOTO-INTAKE.md` — PUSH86 after GUIDE36 audit), STATUS10,
HANGSYNTH12, RELEASE11, HEALTH19 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`), `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH85):
`config/a71.env`, FD12BUILD/GUIDE36/STATUS10/HANGSYNTH12/RELEASE11/
HEALTH19 lane files, `vendor/**`, `out/**`, `tmp/**`
(GUIDE36 edited docs, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push85.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent e0712727/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 15/15 in commit+HEAD tree; show == diff == expected 15
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  GUIDE36 docs (`OUTCOME-AUDIT.md`/`BISECT-PROTOCOL.md`/
  `TEST-GUIDE.md`/`PHOTO-INTAKE.md`) NOT in diff; exclusions absent
  (tree + diff); commit blobs ≤1MiB (total 156,862 B); remote==HEAD
  via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push85-harness.log`).
- Seed: `python3 scripts/test-push85.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push85-seed.log`).
- Post-cleanup rerun: `logs/phase-push85-harness-postcleanup.log`
  PASS rc0, 22 PASS.

## Cleanup

Scratch `tmp/phase-push85/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push85-cleanup.log`).
Deliverables only: `PUSH85-AUDIT.md`, `scripts/test-push85.py`,
`logs/phase-push85-*.log`.
