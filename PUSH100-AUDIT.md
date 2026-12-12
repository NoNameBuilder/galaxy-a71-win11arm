# PUSH100-AUDIT — commit+push 10-file bundle since 4a55e37d (push100)

Lane PUSH100 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push100/`, removed at end). This file +
`scripts/test-push100.py` are uncommitted deliverables (next batch);
`logs/phase-push100-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (10 derived, 108766B)

STEP0 HEAD actual: `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`
(expected `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`; match, no STOP).
Candidates present on disk: all 10. Of those, 9 absent-in-HEAD and
1 modified tracked (`scripts/test-safety1.py`), so derived whitelist =
present-on-disk AND (absent-or-modified vs HEAD) = 10
(`logs/phase-push100-step0.log`). Unambiguous. Derived count: 10.

Derived list (STEP0 actual, embedded in harness):

- `PUSH99-AUDIT.md`, `scripts/test-push99.py`
- `SHAFIX46-AUDIT.md`, `scripts/test-safety1.py`
- `HEALTH32-AUDIT.md`, `scripts/test-health32.py`
- `RELEASE18-AUDIT.md`, `scripts/test-release18.py`
- `ASSETS11-AUDIT.md`, `scripts/test-assets11.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): `STATUS22-AUDIT.md`, `scripts/test-status22.py`;
`acpi/HANGSYNTH20-AUDIT.md`, `scripts/test-hangsynth20.py`;
`WEBPIT3-AUDIT.md`, `scripts/test-webpit3.py`;
`HEALTH33-AUDIT.md`, `scripts/test-health33.py`;
`HEALTH34-AUDIT.md`, `scripts/test-health34.py`;
`ASSETS12-AUDIT.md`, `scripts/test-assets12.py`; no `RELEASE19-AUDIT.md`
or `scripts/test-release19.py` at STEP0. Plus
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` (ASSERTSCAN
HOLD, diff-only) and HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push100-step0.log`,
`logs/phase-push100-pre.log`).

All 10 whitelist paths present on disk before staging (108766 B
total ≤1MiB; staged list == derived whitelist, no excluded staged).
Count: 10/10 present / 108766 B. Actual staged/commit diff:
10 files / 108766 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push100-pre.log`).

## Commit / remote proof

- Parent (STEP0): `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`
- Commit: `4957a0e296c01e4cf7a63f2428174331b262ce6c`
- Subject: `work: shafix46 census205, health32/33 clean, release18, assets11, push99 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:07:12+02:00
- Stage: `git add --sparse -- <10 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 10 files changed, 1754 insertions(+),
  16 deletions(-) (`logs/phase-push100-pre.log`,
  `logs/phase-push100-commit.log`).
- Push (no-force): `4a55e37..4957a0e main -> main`, rc0
  (`logs/phase-push100-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `4957a0e296c01e4cf7a63f2428174331b262ce6c HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == derived whitelist)

`git show --name-only 4957a0e296c01e4cf7a63f2428174331b262ce6c` and
parent diff both list exactly the 10 derived whitelist paths above.
Stat: 10 files, 1754 insertions(+), 16 deletions(-). Mismatch: none.

## Exclusions held

Absent from 4957a0e2 diff: STATUS22/RELEASE19/HANGSYNTH20/WEBPIT3/
HEALTH33/HEALTH34/ASSETS12 lane files, `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH100):
`config/a71.env`, STATUS22/RELEASE19/HANGSYNTH20/WEBPIT3/HEALTH33/
HEALTH34/ASSETS12 lane files above, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push100.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 4a55e37d/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 10/10 in commit+HEAD tree; show == diff == expected 10
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, STATUS22/RELEASE19/HANGSYNTH20/WEBPIT3/HEALTH33/
  HEALTH34/ASSETS12 NOT in diff and NOT in tree, PUSH99/SHAFIX46
  (+`scripts/test-safety1.py`)/HEALTH32/RELEASE18/ASSETS11 pairs in
  diff; exclusions absent (tree + diff); commit blobs ≤1MiB
  (total 108766 B); remote==HEAD via ls-remote → OVERALL PASS rc0,
  34 PASS (`logs/phase-push100-harness.log`).
- Seed: `python3 scripts/test-push100.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push100-seed.log`).
- Post-cleanup rerun: `logs/phase-push100-harness-postcleanup.log`
  PASS rc0, 34 PASS.

## Cleanup

Scratch `tmp/phase-push100/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push100-cleanup.log`).
Deliverables only: `PUSH100-AUDIT.md`, `scripts/test-push100.py`,
`logs/phase-push100-*.log`.
