# PUSH56-AUDIT — commit+push since e049a5df (push56)

Lane PUSH56 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push56/`, removed at end). This file +
`scripts/test-push56.py` are uncommitted deliverables (next batch);
`logs/phase-push56-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `e049a5df79390bb454dabfd2b08937689b03ce10` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push56-pre.log`). All 10 whitelist paths present on disk,
total 71,234 B ≤1MiB: PUSH55-AUDIT.md, scripts/test-push55.py,
APVERIFY-AUDIT.md, scripts/test-apverify.py, STOCK-READY.md,
STOCKREADY2-AUDIT.md, scripts/test-stockready2.py, README.md,
README7-AUDIT.md, scripts/test-readme7.py.

## Commit / remote proof

- Parent: `e049a5df79390bb454dabfd2b08937689b03ce10`
- Commit: `a43b0f201d6ba649189affeeb5feccfe6ef5e472`
- Subject: `work: AP+BL stock verify, stock-ready delta, README v7, push55 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 00:29:29 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  71,234 B (`logs/phase-push56-stage.log`).
- Push (no-force): `e049a5d..a43b0f2 main -> main`, rc0
  (`logs/phase-push56-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `a43b0f201d6ba649189affeeb5feccfe6ef5e472 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push56-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only a43b0f20` and parent diff both list exactly:
PUSH55-AUDIT.md, scripts/test-push55.py, APVERIFY-AUDIT.md,
scripts/test-apverify.py, STOCK-READY.md, STOCKREADY2-AUDIT.md,
scripts/test-stockready2.py, README.md, README7-AUDIT.md,
scripts/test-readme7.py.
Stat: 10 files, 995 insertions(+), 5 deletions(-). Mismatch: none.

## Exclusions held

Absent from a43b0f20 diff: `scripts/test-readme6.py` +
`READMEFIX-AUDIT.md` (next batch), `TEST-GUIDE.md` (GUIDE13/14 rows,
next batch), OUTCOME/SHAFIX22/FD12SPEC/R09RESOLVE/PHOTOFORM2/LZ4Q/
OUTCOME3/HEALTH lane files, `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, READMEFIX lane files, OUTCOME/SHAFIX22/FD12SPEC/
R09RESOLVE/PHOTOFORM2/LZ4Q/OUTCOME3/HEALTH lane files, `vendor/**`,
`out/**`, `tmp/**` (`logs/**` diff-only — historical `logs/*.txt` in
tree; TEST-GUIDE.md / scripts/test-readme6.py are pre-existing
tracked paths in HEAD tree, exclusion diff-scoped for this commit).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push56.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent e049a5df/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push56-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push56.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push56-seed.log`).
- Post-cleanup rerun: `logs/phase-push56-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push56/` removed at lane end, verified absent
(`logs/phase-push56-cleanup.log`). Deliverables only:
`PUSH56-AUDIT.md`, `scripts/test-push56.py`,
`logs/phase-push56-*.log`.
