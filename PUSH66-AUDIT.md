# PUSH66-AUDIT — commit+push OUTCOME/intake/readme8/FEEDWEB bundle since f01afbd3 (push66)

Lane PUSH66 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push66/`, removed at end). This file +
`scripts/test-push66.py` are uncommitted deliverables (next batch);
`logs/phase-push66-*.log` are evidence, never staged.

## STEP 0 derived whitelist (12)

Pre-guard HEAD == `f01afbd31759e542d3233267e3cdce2837a1d552` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push66-pre.log`). Derived list (12, actuals on disk,
85,059 B total ≤1MiB):

- PUSH65 pair: `PUSH65-AUDIT.md`, `scripts/test-push65.py`
- READMEFIX3 pair: `READMEFIX3-AUDIT.md`, `scripts/test-readme8.py`
- OUTCOME: `OUTCOME-AUDIT.md`
- OUTCOME4 pair: `OUTCOME4-AUDIT.md`, `scripts/test-outcome4.py`
- Intake: `PHOTO-INTAKE.md`
- PHOTOFORM4 pair: `PHOTOFORM4-AUDIT.md`, `scripts/test-photoform4.py`
- FEEDWEB pair: `FEEDWEB-AUDIT.md`, `scripts/test-feedweb.py`

Count 12 == expected 12; no brief-name corrections; no missing file.

## Commit / remote proof

- Parent: `f01afbd31759e542d3233267e3cdce2837a1d552`
- Commit: `78a3132d3d6293d75abafd00be13c21b53386f35`
- Subject: `work: OUTCOME R26 pending row, intake R09 pointer, readme8 harness fix, FEEDWEB restore source, push65 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 01:03:06 2026 +0200
- Stage: `git add --sparse -- <12 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 12 files /
  85,059 B blob total (`logs/phase-push66-pre.log`,
  `logs/phase-push66-commit.log`).
- Push (no-force): `f01afbd..78a3132 main -> main`, rc0
  (`logs/phase-push66-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `78a3132d3d6293d75abafd00be13c21b53386f35 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == expected 12)

`git show --name-only 78a3132d3d6293d75abafd00be13c21b53386f35` and
parent diff both list exactly the STEP 0 12 above. Stat: 12 files,
955 insertions(+), 11 deletions(-). Mismatch: none.

## Exclusions held

Absent from 78a3132 diff: SHAFIX26 pair + `scripts/test-readme6.py`
(READMEFIX4 in flight — PUSH67), `scripts/test-readme7.py`,
SCMDIAG/ASSETS3/FD12SPEC2/README9/WEBHAKIOS×3/WEBDAVINCI×2/WEBQAZ×2/
SHAFIX28/OUTCOME3FIX/GUIDE22 lane files (PUSH67),
`BISECT-PROTOCOL.md`, `TEST-GUIDE.md` (GUIDE23 in flight),
`README.md`, SHAFIX29/FEEDRESTORE/HEALTH4/SPECX2/RUNBOOK5 lane files,
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`, SHAFIX26/SHAFIX28/
SHAFIX29 and the other never-tracked lane files above, `vendor/**`,
`out/**`, `tmp/**` (`logs/**`, `README.md`, `TEST-GUIDE.md`,
`BISECT-PROTOCOL.md`, `scripts/test-readme6/7.py` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push66.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent f01afbd3/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 12/12 in commit+HEAD tree; show == diff ==
  expected 12 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB (total 85,059 B); remote==HEAD recorded
  via ls-remote → OVERALL PASS rc0 (`logs/phase-push66-harness.log`,
  18 PASS).
- Seed: `python3 scripts/test-push66.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push66-seed.log`).
- Post-cleanup rerun: `logs/phase-push66-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push66/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push66-cleanup.log`).
Deliverables only: `PUSH66-AUDIT.md`, `scripts/test-push66.py`,
`logs/phase-push66-*.log`.
