# PUSH55-AUDIT — commit+push since 3efd81bd (push55)

Lane PUSH55 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push55/`, removed at end). This file +
`scripts/test-push55.py` are uncommitted deliverables (next batch);
`logs/phase-push55-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `3efd81bdaa6a535caa9ba4949799ca22d7145b7e` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push55-pre.log`). All 10 whitelist paths present on disk,
total 62,808 B ≤1MiB: PUSH54-AUDIT.md, scripts/test-push54.py,
SHAFIX19-AUDIT.md, scripts/test-push46.py, scripts/test-push47.py,
SHAFIX20-AUDIT.md, scripts/test-push48.py, scripts/test-push49.py,
scripts/test-push45.py, SHAFIX21-AUDIT.md.

## Commit / remote proof

- Parent: `3efd81bdaa6a535caa9ba4949799ca22d7145b7e`
- Commit: `e049a5df79390bb454dabfd2b08937689b03ce10`
- Subject: `work: push45-49 harness scoping SHAFIX19-20, push51 fix record, push54 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:24:54 2026 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  62,808 B (`logs/phase-push55-stage.log`).
- Push (no-force): `3efd81b..e049a5d main -> main`, rc0
  (`logs/phase-push55-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `e049a5df79390bb454dabfd2b08937689b03ce10 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push55-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only e049a5df` and parent diff both list exactly:
PUSH54-AUDIT.md, scripts/test-push54.py, SHAFIX19-AUDIT.md,
scripts/test-push46.py, scripts/test-push47.py, SHAFIX20-AUDIT.md,
scripts/test-push48.py, scripts/test-push49.py, scripts/test-push45.py,
SHAFIX21-AUDIT.md.
Stat: 10 files, 520 insertions(+), 5 deletions(-). Mismatch: none.

## Exclusions held

Absent from e049a5df diff: `scripts/test-push51.py` (next batch),
`README.md` (README7), `TEST-GUIDE.md` (GUIDE14), `STOCK-READY.md`
(STOCKREADY2), FLASHCMD/R09SPEC/ASSETS2/SHAFIX22 lane files,
APVERIFY-AUDIT.md/scripts/test-apverify.py (next batch),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
APVERIFY-AUDIT.md/scripts/test-apverify.py, STOCK-READY.md,
FLASHCMD/R09SPEC/ASSETS2/ASSETS/SHAFIX22 lane files, README7 lane
files, `vendor/**`, `out/**`, `tmp/**` (`logs/**` diff-only —
historical `logs/*.txt` in tree; README.md / TEST-GUIDE.md /
test-push51.py are pre-existing tracked paths in HEAD tree,
exclusion diff-scoped for this commit).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push55.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 3efd81bd/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push55-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push55.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push55-seed.log`).
- Post-cleanup rerun: `logs/phase-push55-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push55/` removed at lane end, verified absent
(`logs/phase-push55-cleanup.log`). Deliverables only:
`PUSH55-AUDIT.md`, `scripts/test-push55.py`,
`logs/phase-push55-*.log`.
