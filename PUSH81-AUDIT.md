# PUSH81-AUDIT — commit+push 8-file bundle since b968953c (push81)

Lane PUSH81 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push81/`, removed at end). This file +
`scripts/test-push81.py` are uncommitted deliverables (next batch);
`logs/phase-push81-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (8 present, 77755B)

STEP0 HEAD actual: `b968953cc8d13b14f8e41f26eef5221f55cf2819`
(expected `b968953…` PUSH80). `git ls-tree HEAD` shows none of the
8 whitelist paths present in HEAD. Expected = 8.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push81-pre.log`).

All 8 whitelist paths present on disk before staging (77,755 B
total ≤1MiB; 8 untracked-present):

- PUSH80 pair: `PUSH80-AUDIT.md`, `scripts/test-push80.py`
- STATUS6 pair: `STATUS6-AUDIT.md`, `scripts/test-status6.py`
- HANGSYNTH10 pair: `acpi/HANGSYNTH10-AUDIT.md`, `scripts/test-hangsynth10.py`
- HEALTH13 pair: `HEALTH13-AUDIT.md`, `scripts/test-health13.py`

Count: 8/8 present / 77,755 B. Actual staged/commit diff: 8 files /
77,755 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push81-pre.log`, `logs/phase-push81-staged.log`).

## Commit / remote proof

- Parent (STEP0): `b968953cc8d13b14f8e41f26eef5221f55cf2819`
- Commit: `d3881cfd61eace21e6a2bb939c3215f6222a7639`
- Subject: `work: status6, hangsynth10 blocked-L4, health13 snapshot, push80 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:32:50 +0200
- Stage: `git add --sparse -- <8 whitelist paths>` only (never -A);
  staged list verified == 8 whitelist paths, no excluded staged,
  8 files changed, 1390 insertions(+)
  (`logs/phase-push81-pre.log`, `logs/phase-push81-staged.log`,
  `logs/phase-push81-commit.log`).
- Push (no-force): `b968953..d3881cf main -> main`, rc0
  (`logs/phase-push81-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `d3881cfd61eace21e6a2bb939c3215f6222a7639 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (8 — actual `git show`, == whitelist)

`git show --name-only d3881cfd61eace21e6a2bb939c3215f6222a7639` and
parent diff both list exactly the 8 whitelist paths above. Stat:
8 files, 1390 insertions(+). Mismatch: none.

## Exclusions held

Absent from d3881cfd diff: HEALTH14/RELEASE8/ASSETS6/R09FD4/GUIDE33/
STATUS7/SHAFIX36 lane files, SHAFIX36-edited scripts
(`scripts/test-feedrestore7.py`, `scripts/test-release6.py`,
`scripts/test-push78.py` — PUSH82), `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
HEALTH14/RELEASE8/ASSETS6/R09FD4/GUIDE33/STATUS7/SHAFIX36 lane files,
`vendor/**`, `out/**`, `tmp/**` (`acpi/ASSERTSCAN-AUDIT.md`,
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`,
SHAFIX36-edited scripts and legacy `logs/**` files are tracked in
tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push81.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent b968953c/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 8/8 in commit+HEAD tree; show ==
  diff == expected 8 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  SHAFIX36-edited scripts NOT in diff; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 77,755 B); remote==HEAD via ls-remote →
  OVERALL PASS rc0, 22 PASS (`logs/phase-push81-harness.log`).
- Seed: `python3 scripts/test-push81.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push81-seed.log`).
- Post-cleanup rerun: `logs/phase-push81-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push81/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push81-cleanup.log`).
Deliverables only: `PUSH81-AUDIT.md`, `scripts/test-push81.py`,
`logs/phase-push81-*.log`.
