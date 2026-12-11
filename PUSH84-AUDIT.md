# PUSH84-AUDIT — commit+push 17-file bundle since 61f97bdb (push84)

Lane PUSH84 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push84/`, removed at end). This file +
`scripts/test-push84.py` are uncommitted deliverables (next batch);
`logs/phase-push84-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (17 present, 223459B)

STEP0 HEAD actual: `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`
(expected `61f97bdb…` PUSH83). `git ls-tree HEAD` shows 13 whitelist
paths absent in HEAD; the 4 tracked whitelist paths differ from their
HEAD blobs (`git ls-tree` oid vs `git hash-object`, all unequal —
`logs/phase-push84-pre.log`). Derived whitelist = present-on-disk AND
(absent-or-modified vs HEAD) = 17. Expected = ~17.
Derived count explicitly: 17.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push84-pre.log`).

All 17 whitelist paths present on disk before staging (223,459 B
total ≤1MiB; 13 absent-in-HEAD, 4 modified):

- PUSH83 pair: `PUSH83-AUDIT.md`, `scripts/test-push83.py`
- SHAFIX38: `SHAFIX38-AUDIT.md`, `scripts/test-push79.py`,
  `scripts/test-push80.py`
- GUIDE34: `GUIDE34-AUDIT.md`, `scripts/test-guide34.py`,
  `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md`
- GUIDE33 pair: `GUIDE33-AUDIT.md`, `scripts/test-guide33.py`
- FD12SPEC4 pair: `FD12SPEC4-AUDIT.md`, `scripts/test-fd12spec4.py`
- RELEASE9 pair: `RELEASE9-AUDIT.md`, `scripts/test-release9.py`
- STATUS9 pair: `STATUS9-AUDIT.md`, `scripts/test-status9.py`

Count: 17/17 present / 223,459 B. Actual staged/commit diff: 17 files /
223,459 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push84-pre.log`, `logs/phase-push84-staged.log`).

## Commit / remote proof

- Parent (STEP0): `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`
- Commit: `e0712727e63d37a92d0b02495f60bb5413ca32ac`
- Subject: `work: shafix38 push79/80 fixes, guide34 order fix, guide33 census, fd12spec4, release9 L5, status9 L4-closed, push83 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:38:42 +0200
- Stage: `git add --sparse -- <17 whitelist paths>` only (never -A);
  staged list verified == 17 whitelist paths, no excluded staged,
  17 files changed, 2330 insertions(+), 9 deletions(-)
  (`logs/phase-push84-pre.log`, `logs/phase-push84-staged.log`,
  `logs/phase-push84-commit.log`).
- Push (no-force): `61f97bd..e071272 main -> main`, rc0
  (`logs/phase-push84-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `e0712727e63d37a92d0b02495f60bb5413ca32ac HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (17 — actual `git show`, == whitelist)

`git show --name-only e0712727e63d37a92d0b02495f60bb5413ca32ac` and
parent diff both list exactly the 17 whitelist paths above. Stat:
17 files, 2330 insertions(+), 9 deletions(-). Mismatch: none.

## Exclusions held

Absent from e071272 diff: FD12BUILD/GUIDE35/RELEASE10/SHAFIX39/
HANGSYNTH12 lane files, edited scripts under SHAFIX39
(`scripts/test-push81.py`, `scripts/test-release8.py`),
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at
PUSH84): `config/a71.env`, FD12BUILD/GUIDE35/RELEASE10/SHAFIX39/
HANGSYNTH12 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, SHAFIX39-edited scripts, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push84.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 61f97bdb/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 17/17 in commit+HEAD tree; show ==
  diff == expected 17 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  SHAFIX39-edited scripts (`scripts/test-push81.py`/
  `scripts/test-release8.py`) NOT in diff; exclusions absent
  (tree + diff); commit blobs ≤1MiB (total 223,459 B); remote==HEAD
  via ls-remote → OVERALL PASS rc0, 22 PASS
  (`logs/phase-push84-harness.log`).
- Seed: `python3 scripts/test-push84.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push84-seed.log`).
- Post-cleanup rerun: `logs/phase-push84-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push84/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push84-cleanup.log`).
Deliverables only: `PUSH84-AUDIT.md`, `scripts/test-push84.py`,
`logs/phase-push84-*.log`.
