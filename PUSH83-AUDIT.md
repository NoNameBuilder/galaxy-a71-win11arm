# PUSH83-AUDIT — commit+push 12-file bundle since 8cd976b6 (push83)

Lane PUSH83 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push83/`, removed at end). This file +
`scripts/test-push83.py` are uncommitted deliverables (next batch);
`logs/phase-push83-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 present, 90227B)

STEP0 HEAD actual: `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`
(expected `8cd976b6…` PUSH82). `git ls-tree HEAD` shows none of the
6 untracked whitelist paths present in HEAD; the 6 tracked whitelist
scripts differ from their HEAD blobs (`git ls-tree` oid vs
`git hash-object`, all unequal — `logs/phase-push83-pre.log`).
Expected = 12.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push83-pre.log`).

All 12 whitelist paths present on disk before staging (90,227 B
total ≤1MiB; 6 untracked-present, 6 modified):

- PUSH82 pair: `PUSH82-AUDIT.md`, `scripts/test-push82.py`
- SHAFIX36 pair (audit + edited script): `SHAFIX36-AUDIT.md`,
  `scripts/test-feedrestore7.py`
- SHAFIX36-edited: `scripts/test-release6.py`, `scripts/test-push78.py`
- SHAFIX37 pair (audit + edited script): `SHAFIX37-AUDIT.md`,
  `scripts/test-push76.py`
- SHAFIX37-edited: `scripts/test-genfw2.py`,
  `scripts/test-feedrestore6.py`
- TMPIMAGE5 pair: `TMPIMAGE5-AUDIT.md`, `scripts/test-tmpimage5.py`

Count: 12/12 present / 90,227 B. Actual staged/commit diff: 12 files /
90,227 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push83-pre.log`, `logs/phase-push83-staged.log`).

## Commit / remote proof

- Parent (STEP0): `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`
- Commit: `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`
- Subject: `work: shafix36/37 harness fixes, tmpimage5 census, push82 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:36:01 +0200
- Stage: `git add --sparse -- <12 whitelist paths>` only (never -A);
  staged list verified == 12 whitelist paths, no excluded staged,
  12 files changed, 945 insertions(+), 16 deletions(-)
  (`logs/phase-push83-pre.log`, `logs/phase-push83-staged.log`,
  `logs/phase-push83-commit.log`).
- Push (no-force): `8cd976b..61f97bd main -> main`, rc0
  (`logs/phase-push83-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `61f97bdb203a8fbcf61cbb2268f463f811d12f4b HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == whitelist)

`git show --name-only 61f97bdb203a8fbcf61cbb2268f463f811d12f4b` and
parent diff both list exactly the 12 whitelist paths above. Stat:
12 files, 945 insertions(+), 16 deletions(-). Mismatch: none.

## Exclusions held

Absent from 61f97bd diff: HEALTH15/HEALTH16/GUIDE34/STATUS8/
HANGSYNTH11/FD12SPEC4/R09FD4 lane files, GUIDE34 living-doc edits
(`BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md` — diff only, tracked in
tree), `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at
PUSH83): `config/a71.env`, HEALTH15/HEALTH16/GUIDE34/STATUS8/
HANGSYNTH11/FD12SPEC4/R09FD4 lane files, `vendor/**`, `out/**`,
`tmp/**` (`acpi/ASSERTSCAN-AUDIT.md`,
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`,
GUIDE34 living docs and legacy `logs/**` files are tracked in tree,
excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push83.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 8cd976b6/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 12/12 in commit+HEAD tree; show ==
  diff == expected 12 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  GUIDE34 living docs NOT in diff; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 90,227 B); remote==HEAD via ls-remote →
  OVERALL PASS rc0, 22 PASS (`logs/phase-push83-harness.log`).
- Seed: `python3 scripts/test-push83.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push83-seed.log`).
- Post-cleanup rerun: `logs/phase-push83-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push83/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push83-cleanup.log`).
Deliverables only: `PUSH83-AUDIT.md`, `scripts/test-push83.py`,
`logs/phase-push83-*.log`.
