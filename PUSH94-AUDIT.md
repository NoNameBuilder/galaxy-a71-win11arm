# PUSH94-AUDIT — commit+push 10-file bundle since 240ce000 (push94)

Lane PUSH94 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push94/`, removed at end). This file +
`scripts/test-push94.py` are uncommitted deliverables (next batch);
`logs/phase-push94-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (10 present, 114952B)

STEP0 HEAD actual: `240ce0004e26efe61e7883767b38ca3c11e7f55e`
(expected `240ce0004e26efe61e7883767b38ca3c11e7f55e` PUSH93;
match, no STOP).
All 10 candidates present on disk and absent-or-modified vs HEAD
(10 absent-in-HEAD untracked).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 10. Unambiguous.
Derived count explicitly: 10.

Derived list (STEP0 actual, embedded in harness):

- `PUSH93-AUDIT.md`, `scripts/test-push93.py`
- `STATUS15-AUDIT.md`, `scripts/test-status15.py`
- `HEALTH25-AUDIT.md`, `scripts/test-health25.py`
- `RELEASE13-AUDIT.md`, `scripts/test-release13.py`
- `TMPIMAGE7-AUDIT.md`, `scripts/test-tmpimage7.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push94-pre.log`).

All 10 whitelist paths present on disk before staging (114952 B
total ≤1MiB; 10 absent-in-HEAD). Count: 10/10 present /
114952 B. Actual staged/commit diff: 10 files / 114952 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push94-pre.log`, `logs/phase-push94-staged.log`).

## Commit / remote proof

- Parent (STEP0): `240ce0004e26efe61e7883767b38ca3c11e7f55e`
- Commit: `5e6dd2632961290f9612cbd513736c1de51dea1e`
- Subject: `work: status15, health25 clean, release13 pitgate-refined, tmpimage7 stale-0, push93 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:53:32+02:00
- Stage: `git add --sparse -- <10 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 10 files changed, 2026 insertions(+)
  (`logs/phase-push94-pre.log`, `logs/phase-push94-staged.log`,
  `logs/phase-push94-commit.log`).
- Push (no-force): `240ce00..5e6dd26 HEAD -> main`, rc0
  (`logs/phase-push94-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `5e6dd2632961290f9612cbd513736c1de51dea1e HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == derived whitelist)

`git show --name-only 5e6dd2632961290f9612cbd513736c1de51dea1e` and
parent diff both list exactly the 10 derived whitelist paths above.
Stat: 10 files, 2026 insertions(+). Mismatch: none.

## Exclusions held

Absent from 5e6dd26 diff: STATUS16/STATUS17/HANGSYNTH16/ASSETS10/
RELEASE14/HEALTH26 lane files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH94):
`config/a71.env`, STATUS16/STATUS17/HANGSYNTH16/ASSETS10/RELEASE14/
HEALTH26 lane files, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push94.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 240ce000/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 10/10 in commit+HEAD tree; show == diff == expected 10
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, STATUS15/HEALTH25/RELEASE13/TMPIMAGE7/PUSH93 pairs
  in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  114952 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 26 PASS
  (`logs/phase-push94-harness.log`).
- Seed: `python3 scripts/test-push94.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push94-seed.log`).
- Post-cleanup rerun: `logs/phase-push94-harness-postcleanup.log`
  PASS rc0, 26 PASS.

## Cleanup

Scratch `tmp/phase-push94/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push94-cleanup.log`).
Deliverables only: `PUSH94-AUDIT.md`, `scripts/test-push94.py`,
`logs/phase-push94-*.log`.
