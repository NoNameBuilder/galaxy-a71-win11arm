# PUSH71-AUDIT — commit+push recent pairs since 3d7d7c90 (push71)

Lane PUSH71 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push71/`, removed at end). This file +
`scripts/test-push71.py` are uncommitted deliverables (next batch);
`logs/phase-push71-*.log` are evidence, never staged.

## Pre-guard + whitelist (28, recount verified)

Pre-guard HEAD == `3d7d7c902f9992bbad4cda6745ff3f12d6797857` verified
before staging. All 28 whitelist paths present on disk before staging
(273,666 B total ≤1MiB, `logs/phase-push71-pre.log`):

- PUSH70 pair: `PUSH70-AUDIT.md`, `scripts/test-push70.py`
- SHAFIX29 pair: `SHAFIX29-AUDIT.md`, `scripts/test-winpeploy.py`
- PITPARSE5 pair: `PITPARSE5-AUDIT.md`, `scripts/test-pitparse5.py`
- FEEDWEB3 pair: `FEEDWEB3-AUDIT.md`, `scripts/test-feedweb3.py`
- FEEDWEB4 pair: `FEEDWEB4-AUDIT.md`, `scripts/test-feedweb4.py`
- TMPRM1 pair: `TMPRM1-AUDIT.md`, `scripts/test-tmprm1.py`
- FLASHDRY pair: `FLASHDRY-AUDIT.md`, `scripts/test-flashdry.py`
- SAFETY1 pair: `SAFETY1-AUDIT.md`, `scripts/test-safety1.py`
- STATUS1 pair: `STATUS1-AUDIT.md`, `scripts/test-status1.py`
- RELEASE2 pair: `RELEASE2-AUDIT.md`, `scripts/test-release2.py`
- DISKGUARD pair: `DISKGUARD-AUDIT.md`, `scripts/test-diskguard.py`
- TMPIMAGE pair: `TMPIMAGE-AUDIT.md`, `scripts/test-tmpimage.py`
- FEEDTOML pair: `FEEDTOML-AUDIT.md`, `scripts/test-feedtoml.py`
- FEEDTOML2 pair: `FEEDTOML2-AUDIT.md`, `scripts/test-feedtoml2.py`

Count: 28/28 present, no mismatch; total 273,666 B ≤1MiB, no STOP on
count/size.

## Pre-existing-modified note

Per PUSH70-AUDIT, 13 pre-existing modified tracked names remained
before this lane. `scripts/test-winpeploy.py` is now whitelisted here
as the SHAFIX29 pair, so the other 12 stay out of this commit diff
(and out of the PUSH72 triage list): `acpi/ASSERTSCAN-AUDIT.md`,
`scripts/test-amssrecover.py`, `scripts/test-push18.py`,
`scripts/test-push19.py`, `scripts/test-push22.py`,
`scripts/test-push23.py`, `scripts/test-push30.py`,
`scripts/test-push31.py`, `scripts/test-push32.py`,
`scripts/test-push33.py`, `scripts/test-push34.py`,
`scripts/test-push35.py` (`logs/phase-push71-pre.log`). All left
untouched and unstaged by this lane; staged set verified == 28
whitelist exactly (no excluded/unexpected path entered the commit,
`logs/phase-push71-staged.log`).

## Commit / remote proof

- Parent: `3d7d7c902f9992bbad4cda6745ff3f12d6797857`
- Commit: `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f`
- Subject: `work: pitparse5, feedweb3/4, safety1, flashdry, status/release2, diskguard/tmpimage, feedtoml2, push70 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:15:08 +0200
- Stage: `git add --sparse -- <28 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 28 files /
  273,666 B blob total (`logs/phase-push71-pre.log`,
  `logs/phase-push71-staged.log`, `logs/phase-push71-commit.log`).
- Push (no-force): `3d7d7c9..d2aefdd main -> main`, rc0
  (`logs/phase-push71-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (28 — actual `git show`, == expected 28)

`git show --name-only d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f` and
parent diff both list exactly the 28 above. Stat: 28 files,
4446 insertions(+), 2 deletions. Mismatch: none.

## Exclusions held

Absent from d2aefdd9 diff: in-flight lanes GUIDE26/GUIDE27/GUIDE28
files, `TEST-GUIDE.md`/`BISECT-PROTOCOL.md`/`PHONE-READY.md` edits,
FEEDRESTORE3/RELEASE3/HEALTH7/TMPIMAGE2 files, the 12 pre-existing
names above, `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`, `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, GUIDE26/GUIDE27/GUIDE28/FEEDRESTORE3/RELEASE3/
HEALTH7/TMPIMAGE2 lane files, `vendor/**`, `out/**`, `tmp/**`.
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push71.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 3d7d7c90/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 28/28 in commit+HEAD tree; show ==
  diff == expected 28 exactly; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 273,666 B); remote==HEAD via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push71-harness.log`, 19 PASS).
- Seed: `python3 scripts/test-push71.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push71-seed.log`).
- Post-cleanup rerun: `logs/phase-push71-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push71/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push71-cleanup.log`).
Deliverables only: `PUSH71-AUDIT.md`, `scripts/test-push71.py`,
`logs/phase-push71-*.log`.
