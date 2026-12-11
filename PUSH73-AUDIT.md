# PUSH73-AUDIT — commit+push TRIAGE1 candidates since 6e7197f (push73)

Lane PUSH73 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push73/`, removed at end). This file +
`scripts/test-push73.py` are uncommitted deliverables (next batch);
`logs/phase-push73-*.log` are evidence, never staged.

## Pre-guard + prestage check (19 present, 19 changed)

Pre-guard HEAD == `6e7197fe97d22d2fd2017609345b3bae710f7e97` verified
before staging. Prestage (`logs/phase-push73-pre.log`): the 11 TRIAGE1
PUSHABLE-CANDIDATE harness files still show unstaged-modified (` M`)
vs snapshot HEAD `d2aefdd9`; PUSH72 (`6e7197f`) did not touch them.
`scripts/test-safety1.py` also unstaged-modified. The 4 recent pairs
are untracked-present: PUSH72 pair, RELEASE3 pair, STATUS2 pair, and
`SHAFIX30-AUDIT.md`.

All 19 whitelist paths present on disk before staging (153,847 B
total ≤1MiB):

- 11 TRIAGE1 harness fixes: `scripts/test-amssrecover.py`,
  `scripts/test-push18.py`, `scripts/test-push19.py`,
  `scripts/test-push22.py`, `scripts/test-push23.py`,
  `scripts/test-push30.py`, `scripts/test-push31.py`,
  `scripts/test-push32.py`, `scripts/test-push33.py`,
  `scripts/test-push34.py`, `scripts/test-push35.py`
- PUSH72 pair: `PUSH72-AUDIT.md`, `scripts/test-push72.py`
- RELEASE3 pair: `RELEASE3-AUDIT.md`, `scripts/test-release3.py`
- STATUS2 pair: `STATUS2-AUDIT.md`, `scripts/test-status2.py`
- SHAFIX30/safety1: `SHAFIX30-AUDIT.md`, `scripts/test-safety1.py`

Count: 19/19 present. Actual staged/commit diff: 19 files / 153,847 B
(all 19 changed vs parent `6e7197f`). No STOP on present-count/size/
excluded-staged (`logs/phase-push73-pre.log`,
`logs/phase-push73-staged.log`).

## Commit / remote proof

- Parent: `6e7197fe97d22d2fd2017609345b3bae710f7e97`
- Commit: `2e0f16eafe1389e96840382ed7554c31eccbd681`
- Subject: `work: triage1 harness pin fixes bundle, release3/status2/safety1 records, push72 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:19:19 +0200
- Stage: `git add --sparse -- <19 whitelist paths>` only (never -A);
  staged list verified == 19 whitelist paths, no excluded staged,
  19 files / 153,847 B blob total, 1243 insertions(+), 87 deletions
  (`logs/phase-push73-pre.log`, `logs/phase-push73-staged.log`,
  `logs/phase-push73-commit.log`).
- Push (no-force): `6e7197f..2e0f16e HEAD -> main`, rc0
  (`logs/phase-push73-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `2e0f16eafe1389e96840382ed7554c31eccbd681 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (19 — actual `git show`, == whitelist)

`git show --name-only 2e0f16eafe1389e96840382ed7554c31eccbd681` and
parent diff both list exactly the 19 whitelist paths above. Stat:
19 files, 1243 insertions(+), 87 deletions. Mismatch: none.

## Exclusions held

Absent from 2e0f16e diff: `acpi/ASSERTSCAN-AUDIT.md` (TRIAGE1 HOLD —
no harness PASS), `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (known HOLD), `BISECT-PROTOCOL.md`,
GUIDE27/GUIDE30/GUIDE31 files, FEEDRESTORE4/FEEDHASH/HANGSYNTH8/
TMPRM2/TMPRM3/TMPIMAGE3/TRIAGE1/GUIDE31/RELEASE4 lane files (PUSH74),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
GUIDE27/GUIDE30/GUIDE31/FEEDRESTORE4/FEEDHASH/HANGSYNTH8/TMPRM2/
TMPRM3/TMPIMAGE3/TRIAGE1/RELEASE4 lane files, `vendor/**`, `out/**`,
`tmp/**` (`acpi/ASSERTSCAN-AUDIT.md` and `BISECT-PROTOCOL.md` are
tracked in tree, excluded from diff only). All other worktree files
left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push73.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 6e7197f/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 19/19 in commit+HEAD tree; show ==
  diff == expected 19 exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`
  NOT in diff; exclusions absent (tree + diff); commit blobs ≤1MiB
  (total 153,847 B); remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push73-harness.log`, 20 PASS).
- Seed: `python3 scripts/test-push73.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push73-seed.log`).
- Post-cleanup rerun: `logs/phase-push73-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push73/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push73-cleanup.log`).
Deliverables only: `PUSH73-AUDIT.md`, `scripts/test-push73.py`,
`logs/phase-push73-*.log`.
