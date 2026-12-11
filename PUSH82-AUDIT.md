# PUSH82-AUDIT — commit+push 8-file bundle since d3881cfd (push82)

Lane PUSH82 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push82/`, removed at end). This file +
`scripts/test-push82.py` are uncommitted deliverables (next batch);
`logs/phase-push82-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (8 present, 71542B)

STEP0 HEAD actual: `d3881cfd61eace21e6a2bb939c3215f6222a7639`
(expected `d3881cfd…` PUSH81). `git ls-tree HEAD` shows none of the
8 whitelist paths present in HEAD. Expected = 8.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push82-pre.log`).

All 8 whitelist paths present on disk before staging (71,542 B
total ≤1MiB; 8 untracked-present):

- PUSH81 pair: `PUSH81-AUDIT.md`, `scripts/test-push81.py`
- ASSETS6 pair: `ASSETS6-AUDIT.md`, `scripts/test-assets6.py`
- RELEASE8 pair: `RELEASE8-AUDIT.md`, `scripts/test-release8.py`
- HEALTH14 pair: `HEALTH14-AUDIT.md`, `scripts/test-health14.py`

Count: 8/8 present / 71,542 B. Actual staged/commit diff: 8 files /
71,542 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push82-pre.log`, `logs/phase-push82-staged.log`).

## Commit / remote proof

- Parent (STEP0): `d3881cfd61eace21e6a2bb939c3215f6222a7639`
- Commit: `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`
- Subject: `work: assets6 disk snapshot, release8 blocked-L4, health14 snapshot, push81 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:34:09 +0200
- Stage: `git add --sparse -- <8 whitelist paths>` only (never -A);
  staged list verified == 8 whitelist paths, no excluded staged,
  8 files changed, 1333 insertions(+)
  (`logs/phase-push82-pre.log`, `logs/phase-push82-staged.log`,
  `logs/phase-push82-commit.log`).
- Push (no-force): `d3881cf..8cd976b main -> main`, rc0
  (`logs/phase-push82-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `8cd976b6dcdb02047c42cb3d1fbf5422646d4262 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (8 — actual `git show`, == whitelist)

`git show --name-only 8cd976b6dcdb02047c42cb3d1fbf5422646d4262` and
parent diff both list exactly the 8 whitelist paths above. Stat:
8 files, 1333 insertions(+). Mismatch: none.

## Exclusions held

Absent from 8cd976b6 diff: R09FD4/GUIDE33/STATUS7/TMPIMAGE5/FD12SPEC4/
SHAFIX36/SHAFIX37 lane files, SHAFIX-edited scripts
(`scripts/test-feedrestore7.py`, `scripts/test-release6.py`,
`scripts/test-push78.py` — PUSH83), `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
R09FD4/GUIDE33/STATUS7/TMPIMAGE5/FD12SPEC4/SHAFIX36/SHAFIX37 lane files,
`vendor/**`, `out/**`, `tmp/**` (`acpi/ASSERTSCAN-AUDIT.md`,
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`,
SHAFIX-edited scripts and legacy `logs/**` files are tracked in
tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push82.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d3881cfd/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 8/8 in commit+HEAD tree; show ==
  diff == expected 8 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  SHAFIX-edited scripts NOT in diff; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 71,542 B); remote==HEAD via ls-remote →
  OVERALL PASS rc0, 22 PASS (`logs/phase-push82-harness.log`).
- Seed: `python3 scripts/test-push82.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push82-seed.log`).
- Post-cleanup rerun: `logs/phase-push82-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push82/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push82-cleanup.log`).
Deliverables only: `PUSH82-AUDIT.md`, `scripts/test-push82.py`,
`logs/phase-push82-*.log`.
