# PUSH65-AUDIT — commit+push SHAFIX22-25+27 bundle since d37c81d6 (push65)

Lane PUSH65 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push65/`, removed at end). This file +
`scripts/test-push65.py` are uncommitted deliverables (next batch);
`logs/phase-push65-*.log` are evidence, never staged.

## STEP 0 derived whitelist (17)

Pre-guard HEAD == `d37c81d6b0be1e7de5f022f63584bde6cf9806d4` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push65-pre.log`). Before staging, read
`SHAFIX22-AUDIT.md` + `SHAFIX24-AUDIT.md` deliverables/edited lines and
the SHAFIX23/25/27 audits; brief trios for 23/25/27 confirmed exact.
Derived list (17, actuals on disk, 124,493 B total ≤1MiB):

- PUSH64 pair: `PUSH64-AUDIT.md`, `scripts/test-push64.py`
- SHAFIX22 trio: `SHAFIX22-AUDIT.md`, `scripts/test-scriptdiff.py`
  (edited per SHAFIX22-AUDIT lines 69-79,114-116),
  `scripts/test-taswimfix.py`
- SHAFIX23 trio: `SHAFIX23-AUDIT.md`, `scripts/test-taswimint.py`,
  `scripts/test-touchhunt.py`
- SHAFIX24 trio: `SHAFIX24-AUDIT.md`, `scripts/test-touchint.py`
  (edited per SHAFIX24-AUDIT lines 67-76,105-107),
  `scripts/test-ukeint.py`
- SHAFIX25 trio: `SHAFIX25-AUDIT.md`, `scripts/test-val6035.py`,
  `scripts/test-vendorpop.py`
- SHAFIX27 trio: `SHAFIX27-AUDIT.md`, `scripts/test-verify3.py`,
  `scripts/test-verifydrv.py`

Count 17 == expected 17; no brief-name corrections; no missing file.

## Commit / remote proof

- Parent: `d37c81d6b0be1e7de5f022f63584bde6cf9806d4`
- Commit: `f01afbd31759e542d3233267e3cdce2837a1d552`
- Subject: `work: SHAFIX22-25+27 stale harness fixes bundle, push64 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 01:01:50 2026 +0200
- Stage: `git add --sparse -- <17 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 17 files /
  124,493 B blob total (`logs/phase-push65-pre.log`,
  `logs/phase-push65-commit.log`).
- Push (no-force): `d37c81d..f01afbd main -> main`, rc0
  (`logs/phase-push65-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `f01afbd31759e542d3233267e3cdce2837a1d552 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (17 — actual `git show`, == expected 17)

`git show --name-only f01afbd31759e542d3233267e3cdce2837a1d552` and
parent diff both list exactly the STEP 0 17 above. Stat: 17 files,
1124 insertions(+), 43 deletions(-). Mismatch: none.

## Exclusions held

Absent from f01afbd3 diff: `SHAFIX26-AUDIT.md` +
`scripts/test-readme6.py` (READMEFIX4 in flight), `scripts/test-readme7.py`
+ `test-readme8.py` + READMEFIX2/3 audits, SHAFIX28/SCMDIAG/FEEDRESTORE/
OUTCOME3FIX/GUIDE22/GUIDE23/READMEFIX4 lane files, `OUTCOME-AUDIT.md`,
`BISECT-PROTOCOL.md`, `TEST-GUIDE.md`, `README.md`, `config/a71.env`,
and `vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes. Absent from
HEAD tree: `config/a71.env`, SHAFIX26/SHAFIX28 and the other
never-tracked lane files above, `vendor/**`, `out/**`, `tmp/**`
(`logs/**`, `README.md`, `TEST-GUIDE.md`, `BISECT-PROTOCOL.md`,
`OUTCOME-AUDIT.md`, `scripts/test-readme6/7/8.py` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push65.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d37c81d6/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 17/17 in commit+HEAD tree; show == diff ==
  expected 17 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB (total 124,493 B); remote==HEAD recorded
  via ls-remote → OVERALL PASS rc0 (`logs/phase-push65-harness.log`,
  18 PASS).
- Seed: `python3 scripts/test-push65.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push65-seed.log`).
- Post-cleanup rerun: `logs/phase-push65-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push65/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push65-cleanup.log`).
Deliverables only: `PUSH65-AUDIT.md`, `scripts/test-push65.py`,
`logs/phase-push65-*.log`.
