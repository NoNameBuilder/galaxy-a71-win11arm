# PUSH72-AUDIT — commit+push since d2aefdd9 (push72)

Lane PUSH72 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push72/`, removed at end). This file +
`scripts/test-push72.py` are uncommitted deliverables (next batch);
`logs/phase-push72-*.log` are evidence, never staged.

## Pre-guard + whitelist (20 present, 18 changed)

Pre-guard HEAD == `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f` verified
before staging. All 20 whitelist paths present on disk before staging
(132,806 B total ≤1MiB, `logs/phase-push72-pre.log`):

- PUSH71 pair: `PUSH71-AUDIT.md`, `scripts/test-push71.py`
- HEALTH7 pair: `HEALTH7-AUDIT.md`, `scripts/test-health7.py`
- GUIDE26 pair: `GUIDE26-AUDIT.md`, `scripts/test-guide26.py`
- GUIDE28 pair: `GUIDE28-AUDIT.md`, `scripts/test-guide28.py`
- `PHONE-READY.md`
- GUIDE29 pair: `GUIDE29-AUDIT.md`, `scripts/test-guide29.py`
- `TEST-GUIDE.md`
- SHAFIX31 pair: `SHAFIX31-AUDIT.md`, `scripts/test-tmpimage.py`
- TMPRM1 pair: `TMPRM1-AUDIT.md`, `scripts/test-tmprm1.py`
- TMPIMAGE2 pair: `TMPIMAGE2-AUDIT.md`, `scripts/test-tmpimage2.py`
- FEEDRESTORE3 pair: `FEEDRESTORE3-AUDIT.md`, `scripts/test-feedrestore3.py`

Count: 20/20 present. Actual staged/commit diff: 18 files / 127,034 B,
because the TMPRM1 pair is unchanged vs parent `d2aefdd9` (already
committed by PUSH71; blob hashes identical), so `git add --sparse`
stages nothing for those two and they remain in the HEAD tree via the
parent. No STOP on present-count/size/excluded-staged.

## Pre-existing-modified / in-flight note

PUSH70's 13 pre-existing modified tracked names stay out of this
commit diff (TRIAGE1 in flight): `acpi/ASSERTSCAN-AUDIT.md`,
`scripts/test-amssrecover.py`, `scripts/test-push18.py`,
`scripts/test-push19.py`, `scripts/test-push22.py`,
`scripts/test-push23.py`, `scripts/test-push30.py`,
`scripts/test-push31.py`, `scripts/test-push32.py`,
`scripts/test-push33.py`, `scripts/test-push34.py`,
`scripts/test-push35.py`, `scripts/test-winpeploy.py`
(`logs/phase-push72-pre.log`). All left untouched and unstaged by
this lane; staged set verified == 18 changed whitelist paths exactly
(no excluded/unexpected path entered the commit,
`logs/phase-push72-staged.log`).

## Commit / remote proof

- Parent: `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f`
- Commit: `6e7197fe97d22d2fd2017609345b3bae710f7e97`
- Subject: `work: guide26/28/29 doc gaps closed, health7, tmpimage cleanup records, feedrestore3, push71 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:17:48 +0200
- Stage: `git add --sparse -- <20 whitelist paths>` only (never -A);
  staged list verified == 18 changed whitelist paths, no excluded
  staged, 18 files / 127,034 B blob total
  (`logs/phase-push72-pre.log`, `logs/phase-push72-staged.log`,
  `logs/phase-push72-commit.log`).
- Push (no-force): `d2aefdd..6e7197f main -> main`, rc0
  (`logs/phase-push72-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `6e7197fe97d22d2fd2017609345b3bae710f7e97 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (18 — actual `git show`, == expected 18 changed)

`git show --name-only 6e7197fe97d22d2fd2017609345b3bae710f7e97` and
parent diff both list exactly the 18 changed whitelist paths above
(20 whitelist paths in tree; TMPRM1 pair unchanged). Stat: 18 files,
1822 insertions(+), 33 deletions. Mismatch: none.

## Exclusions held

Absent from 6e7197f diff: `BISECT-PROTOCOL.md` (PUSH73, GUIDE30 in
flight), GUIDE27 pair, GUIDE30 files, SHAFIX30 pair (in flight),
STATUS2 pair + RELEASE3 pair (PUSH73), FEEDRESTORE4 files (heavy
lane), TMPRM2/TMPIMAGE3/TRIAGE1 lane files, the 13 pre-existing
names above, `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`, `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, GUIDE27/GUIDE30/SHAFIX30/STATUS2/RELEASE3/
FEEDRESTORE4/TMPRM2/TMPIMAGE3/TRIAGE1 lane files, `vendor/**`,
`out/**`, `tmp/**` (`BISECT-PROTOCOL.md` is tracked in tree, excluded
from diff only). All other worktree files left untouched/uncommitted
by this lane.

## Harness

- `scripts/test-push72.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d2aefdd9/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 20/20 in commit+HEAD tree; show ==
  diff == expected 18 changed exactly; exclusions absent (tree +
  diff); commit blobs ≤1MiB (total 127,034 B); remote==HEAD via
  ls-remote → OVERALL PASS rc0 (`logs/phase-push72-harness.log`, 19 PASS).
- Seed: `python3 scripts/test-push72.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push72-seed.log`).
- Post-cleanup rerun: `logs/phase-push72-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push72/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push72-cleanup.log`).
Deliverables only: `PUSH72-AUDIT.md`, `scripts/test-push72.py`,
`logs/phase-push72-*.log`.
