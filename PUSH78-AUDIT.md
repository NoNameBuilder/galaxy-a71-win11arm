# PUSH78-AUDIT — commit+push 12-file bundle since 165af4d2 (push78)

Lane PUSH78 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push78/`, removed at end). This file +
`scripts/test-push78.py` are uncommitted deliverables (next batch);
`logs/phase-push78-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 present, 90848B)

Pre-guard HEAD == `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec` verified
before staging; remote `ls-remote origin HEAD` matched it
(`logs/phase-push78-pre.log`).

Base whitelist expected 10; GENFW2 pair already completed before this
lane and both present, so recount = 12. Present-count unambiguous
(no partial pair). All 12 whitelist paths present on disk before
staging (90,848 B total ≤1MiB; all 12 untracked-present):

- PUSH77 pair: `PUSH77-AUDIT.md`, `scripts/test-push77.py`
- HEALTH10 pair: `HEALTH10-AUDIT.md`, `scripts/test-health10.py`
- HEALTH11 pair: `HEALTH11-AUDIT.md`, `scripts/test-health11.py`
- STATUS4 pair: `STATUS4-AUDIT.md`, `scripts/test-status4.py`
- FEEDRESTORE6 pair: `FEEDRESTORE6-AUDIT.md`, `scripts/test-feedrestore6.py`
- GENFW2 pair (recount add): `GENFW2-AUDIT.md`, `scripts/test-genfw2.py`

Count: base 10/10 + GENFW2 2/2 = 12/12 present / 90,848 B. Actual
staged/commit diff: 12 files / 90,848 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push78-pre.log`,
`logs/phase-push78-staged.log`).

## Commit / remote proof

- Parent: `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`
- Commit: `c8772353a42a45680e0e2192825bd9189b33508e`
- Subject: `work: health10/11 snapshots, status4, feedrestore6 stop, genfw2 spec, push77 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:28:09 +0200
- Stage: `git add --sparse -- <12 whitelist paths>` only (never -A);
  staged list verified == 12 whitelist paths, no excluded staged,
  12 files changed, 1804 insertions(+)
  (`logs/phase-push78-pre.log`, `logs/phase-push78-staged.log`,
  `logs/phase-push78-commit.log`).
- Push (no-force): `165af4d..c877235 main -> main`, rc0
  (`logs/phase-push78-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `c8772353a42a45680e0e2192825bd9189b33508e HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == whitelist)

`git show --name-only c8772353a42a45680e0e2192825bd9189b33508e` and
parent diff both list exactly the 12 whitelist paths above. Stat:
12 files, 1804 insertions(+). Mismatch: none.

## Exclusions held

Absent from c877235 diff: SHAFIX34 pair (`SHAFIX34-AUDIT.md`,
`scripts/test-safety1.py` edit in flight), SHAFIX35 trio,
FEEDRESTORE7/DISKGUARD2/RELEASE6/STATUS5/HEALTH12 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`), `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, SHAFIX34/SHAFIX35/FEEDRESTORE7/DISKGUARD2/RELEASE6/
STATUS5/HEALTH12 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`, `scripts/test-safety1.py` and legacy
`logs/**` files are tracked in tree, excluded from diff only).
GENFW2 files are whitelisted inclusions in this lane, not exclusions.
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push78.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 165af4d2/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 12/12 in commit+HEAD tree; show ==
  diff == expected 12 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  SHAFIX34 `scripts/test-safety1.py` NOT in diff; exclusions absent
  (tree + diff); commit blobs ≤1MiB (total 90,848 B); remote==HEAD
  via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push78-harness.log`).
- Seed: `python3 scripts/test-push78.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push78-seed.log`).
- Post-cleanup rerun: `logs/phase-push78-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push78/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push78-cleanup.log`).
Deliverables only: `PUSH78-AUDIT.md`, `scripts/test-push78.py`,
`logs/phase-push78-*.log`.
