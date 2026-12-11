# PUSH74-AUDIT — commit+push since 2e0f16e (push74)

Lane PUSH74 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push74/`, removed at end). This file +
`scripts/test-push74.py` are uncommitted deliverables (next batch);
`logs/phase-push74-*.log` are evidence, never staged.

## Pre-guard + prestage check (24 present, 24 changed)

Pre-guard HEAD == `2e0f16eafe1389e96840382ed7554c31eccbd681` verified
before staging; remote `ls-remote origin HEAD` matched it.
Prestage (`logs/phase-push74-pre.log`): `BISECT-PROTOCOL.md` and
`STOCK-READY.md` show unstaged-modified (` M`) vs HEAD `2e0f16e`; the
other 22 whitelist paths are untracked-present.

All 24 whitelist paths present on disk before staging (175,221 B
total ≤1MiB):

- PUSH73 pair: `PUSH73-AUDIT.md`, `scripts/test-push73.py`
- Protocol/stock-ready: `BISECT-PROTOCOL.md`, `STOCK-READY.md`
- GUIDE27 pair: `GUIDE27-AUDIT.md`, `scripts/test-guide27.py`
- GUIDE30 pair: `GUIDE30-AUDIT.md`, `scripts/test-guide30.py`
- GUIDE31 pair: `GUIDE31-AUDIT.md`, `scripts/test-guide31.py`
- TRIAGE1 pair: `TRIAGE1-AUDIT.md`, `scripts/test-triage1.py`
- TMPRM2 pair: `TMPRM2-AUDIT.md`, `scripts/test-tmprm2.py`
- TMPRM3 pair: `TMPRM3-AUDIT.md`, `scripts/test-tmprm3.py`
- TMPIMAGE3 pair: `TMPIMAGE3-AUDIT.md`, `scripts/test-tmpimage3.py`
- TMPIMAGE4 pair: `TMPIMAGE4-AUDIT.md`, `scripts/test-tmpimage4.py`
- FEEDRESTORE4 pair: `FEEDRESTORE4-AUDIT.md`, `scripts/test-feedrestore4.py`
- FEEDHASH pair: `FEEDHASH-AUDIT.md`, `scripts/test-feedhash.py`

Count: 24/24 present. Actual staged/commit diff: 24 files / 175,221 B
(all 24 changed vs parent `2e0f16e`). No STOP on present-count/size/
excluded-staged (`logs/phase-push74-pre.log`,
`logs/phase-push74-staged.log`).

## Commit / remote proof

- Parent: `2e0f16eafe1389e96840382ed7554c31eccbd681`
- Commit: `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`
- Subject: `work: protocol gate+G lines, stock-ready gates, triage1, tmp cleanups, feedrestore4+feedhash, push73 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:20:46 +0200
- Stage: `git add --sparse -- <24 whitelist paths>` only (never -A);
  staged list verified == 24 whitelist paths, no excluded staged,
  24 files / 175,221 B blob total, 2792 insertions(+), 0 deletions
  (`logs/phase-push74-pre.log`, `logs/phase-push74-staged.log`,
  `logs/phase-push74-commit.log`).
- Push (no-force): `2e0f16e..75489cf HEAD -> main`, rc0
  (`logs/phase-push74-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (24 — actual `git show`, == whitelist)

`git show --name-only 75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c` and
parent diff both list exactly the 24 whitelist paths above. Stat:
24 files, 2792 insertions(+). Mismatch: none.

## Exclusions held

Absent from 75489cf diff: `acpi/ASSERTSCAN-AUDIT.md` (TRIAGE1 HOLD —
no harness PASS), `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (known HOLD), SHAFIX32 pair
(`scripts/test-safety1.py`, `scripts/test-stockready.py` — in-flight
edits), GUIDE32 files, HEALTH8 pair, HEALTH9 lane files, RELEASE4 pair,
FEEDDECIDE pair, HANGSYNTH8 pair (`acpi/`), FEEDRESTORE5 files (heavy
lane), `config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`, SHAFIX32/GUIDE32/
HEALTH8/HEALTH9/RELEASE4/FEEDDECIDE/HANGSYNTH8/FEEDRESTORE5 lane files,
`scripts/test-stockready.py`, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` and `scripts/test-safety1.py` are tracked
in tree, excluded from diff only). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push74.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 2e0f16e/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 24/24 in commit+HEAD tree; show ==
  diff == expected 24 exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`
  NOT in diff; exclusions absent (tree + diff); commit blobs ≤1MiB
  (total 175,221 B); remote==HEAD via ls-remote → OVERALL PASS rc0,
  20 PASS (`logs/phase-push74-harness.log`).
- Seed: `python3 scripts/test-push74.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push74-seed.log`).
- Post-cleanup rerun: `logs/phase-push74-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push74/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push74-cleanup.log`).
Deliverables only: `PUSH74-AUDIT.md`, `scripts/test-push74.py`,
`logs/phase-push74-*.log`.
