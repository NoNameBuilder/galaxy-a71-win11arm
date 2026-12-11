# PUSH68-AUDIT — commit+push README v9/hakios+davinci/push67 bundle since fab1f9eb (push68)

Lane PUSH68 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push68/`, removed at end). This file +
`scripts/test-push68.py` are uncommitted deliverables (next batch);
`logs/phase-push68-*.log` are evidence, never staged.

## STEP 0 derived whitelist (15)

Pre-guard HEAD == `fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd` verified
before staging; derived list (15 present only, 114,958 B total ≤1MiB):

- PUSH67 pair: `PUSH67-AUDIT.md`, `scripts/test-push67.py`
- README: `README.md`
- README9 pair: `README9-AUDIT.md`, `scripts/test-readme9.py`
- WEBHAKIOS pair: `WEBHAKIOS-AUDIT.md`, `scripts/test-webhakios.py`
- WEBHAKIOS2 pair: `WEBHAKIOS2-AUDIT.md`, `scripts/test-webhakios2.py`
- WEBHAKIOS3 pair: `WEBHAKIOS3-AUDIT.md`, `scripts/test-webhakios3.py`
- WEBDAVINCI pair: `WEBDAVINCI-AUDIT.md`, `scripts/test-webdavinci.py`
- WEBDAVINCI2 pair: `WEBDAVINCI2-AUDIT.md`, `scripts/test-webdavinci2.py`

Count 15 == expected 15; no brief-name corrections; no missing file.

## Commit / remote proof

- Parent: `fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd`
- Commit: `00db29474a8c2257831dd97934a9c2c3b7bdbad0`
- Subject: `work: README v9, hakios+davinci web records, push67 deferred bundle record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:07:31 +0200
- Stage: `git add --sparse -- <15 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 15 files /
  114,958 B blob total (`logs/phase-push68-pre.log`,
  `logs/phase-push68-commit.log`).
- Push (no-force): `fab1f9e..00db294 main -> main`, rc0
  (`logs/phase-push68-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `00db29474a8c2257831dd97934a9c2c3b7bdbad0 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (15 — actual `git show`, == expected 15)

`git show --name-only 00db29474a8c2257831dd97934a9c2c3b7bdbad0` and
parent diff both list exactly the STEP 0 15 above. Stat: 15 files,
1636 insertions(+), 5 deletions(-). Mismatch: none.

## Exclusions held

Absent from 00db2947 diff: WEBHAKIOS4/WEBHAKIOS5 pairs (PUSH69),
WEBQAZ/WEBQAZ2 pairs, SHAFIX28 trio, OUTCOME3FIX pair, GUIDE22
trio/`BISECT-PROTOCOL.md`, HEALTH4/HEALTH5 pairs, SPECX2 pair,
RUNBOOK5 pair, `TEST-GUIDE.md`,
FEEDRESTORE2/FD12SPEC3/HANGSYNTH7/SHAFIX29/FEEDWEB2/RELEASE2/SAFETY1
lane files, `config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`,
`logs/**` prefixes. Absent from HEAD tree: `config/a71.env`,
WEBHAKIOS4/WEBHAKIOS5/WEBQAZ/SHAFIX28/SHAFIX29/OUTCOME3FIX/GUIDE22/
HEALTH4/HEALTH5/SPECX2/RUNBOOK5/FEEDRESTORE/FD12SPEC3/HANGSYNTH7/
FEEDWEB2/RELEASE2/SAFETY1 lane files, `vendor/**`, `out/**`, `tmp/**`
(`logs/**`, `TEST-GUIDE.md`, `BISECT-PROTOCOL.md` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push68.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent fab1f9eb/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 15/15 in commit+HEAD tree; show == diff ==
  expected 15 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB (total 114,958 B); remote==HEAD recorded
  via ls-remote → OVERALL PASS rc0 (`logs/phase-push68-harness.log`,
  18 PASS).
- Seed: `python3 scripts/test-push68.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push68-seed.log`).
- Post-cleanup rerun: `logs/phase-push68-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push68/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push68-cleanup.log`).
Deliverables only: `PUSH68-AUDIT.md`, `scripts/test-push68.py`,
`logs/phase-push68-*.log`.
