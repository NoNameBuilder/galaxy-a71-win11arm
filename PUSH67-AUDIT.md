# PUSH67-AUDIT — commit+push readme6/7/SCMDIAG/ASSETS3/FD12SPEC2 bundle since 78a3132d (push67)

Lane PUSH67 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push67/`, removed at end). This file +
`scripts/test-push67.py` are uncommitted deliverables (next batch);
`logs/phase-push67-*.log` are evidence, never staged.

## STEP 0 derived whitelist (13)

Pre-guard HEAD == `78a3132d3d6293d75abafd00be13c21b53386f35` verified
before staging; derived list (13, actuals on disk, 95,369 B total ≤1MiB):

- PUSH66 pair: `PUSH66-AUDIT.md`, `scripts/test-push66.py`
- SHAFIX26 pair: `SHAFIX26-AUDIT.md`, `scripts/test-readme6.py`
- READMEFIX2 pair: `READMEFIX2-AUDIT.md`, `scripts/test-readme7.py`
- READMEFIX4: `READMEFIX4-AUDIT.md`
- SCMDIAG pair: `SCMDIAG-AUDIT.md`, `scripts/test-scmdiag.py`
- ASSETS3 pair: `ASSETS3-AUDIT.md`, `scripts/test-assets3.py`
- FD12SPEC2 pair: `FD12SPEC2-AUDIT.md`, `scripts/test-fd12spec2.py`

Count 13 == expected 13; no brief-name corrections; no missing file.

NOTE: `scripts/test-readme6.py` / `scripts/test-readme7.py` blobs in
this commit are READMEFIX4-final versions superseding
SHAFIX26/READMEFIX2-era edits (READMEFIX4-AUDIT chain) — staged as-is.

## Commit / remote proof

- Parent: `78a3132d3d6293d75abafd00be13c21b53386f35`
- Commit: `fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd`
- Subject: `work: readme6/7 harness fix chain, SCMDIAG GenFds record, ASSETS3, FD12SPEC2 feed modes, push66 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 01:05:01 2026 +0200
- Stage: `git add --sparse -- <13 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 13 files /
  95,369 B blob total (`logs/phase-push67-pre.log`,
  `logs/phase-push67-commit.log`).
- Push (no-force): `78a3132..fab1f9e main -> main`, rc0
  (`logs/phase-push67-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (13 — actual `git show`, == expected 13)

`git show --name-only fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd` and
parent diff both list exactly the STEP 0 13 above. Stat: 13 files,
1485 insertions(+), 12 deletions(-). Mismatch: none.

## Exclusions held

Absent from fab1f9eb diff: README9 trio/`README.md` (PUSH68),
WEBHAKIOS×3/WEBDAVINCI×2/WEBQAZ×2 pairs (PUSH68), SHAFIX28 trio,
OUTCOME3FIX pair, GUIDE22 trio/`BISECT-PROTOCOL.md` (SPECX2 in flight),
HEALTH4 pair,
FEEDRESTORE/FEEDRESTORE2/FD12SPEC3/HANGSYNTH7/WEBHAKIOS4/GUIDE23/SHAFIX29
lane files, `TEST-GUIDE.md`, `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, README9/WEBHAKIOS/WEBDAVINCI/WEBQAZ/SHAFIX28/SHAFIX29/
OUTCOME3FIX/GUIDE22/GUIDE23/FEEDRESTORE/FD12SPEC3/HANGSYNTH7/HEALTH4/
SPECX2 lane files, `vendor/**`, `out/**`, `tmp/**` (`logs/**`,
`README.md`, `TEST-GUIDE.md`, `BISECT-PROTOCOL.md` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push67.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 78a3132d/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 13/13 in commit+HEAD tree; show == diff ==
  expected 13 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB (total 95,369 B); remote==HEAD recorded
  via ls-remote → OVERALL PASS rc0 (`logs/phase-push67-harness.log`,
  18 PASS).
- Seed: `python3 scripts/test-push67.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push67-seed.log`).
- Post-cleanup rerun: `logs/phase-push67-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push67/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push67-cleanup.log`).
Deliverables only: `PUSH67-AUDIT.md`, `scripts/test-push67.py`,
`logs/phase-push67-*.log`.
