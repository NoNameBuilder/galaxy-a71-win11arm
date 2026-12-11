# PUSH58-AUDIT — commit+push since cfb1c885 (push58)

Lane PUSH58 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push58/`, removed at end). This file +
`scripts/test-push58.py` are uncommitted deliverables (next batch);
`logs/phase-push58-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `cfb1c885ba6c5656ffa72f89949d4736fdfb9f8b` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push58-pre.log`). All 10 whitelist paths present on disk,
total 73,752 B ≤1MiB: PUSH57-AUDIT.md, scripts/test-push57.py,
HEALTH-AUDIT.md, scripts/test-health.py, FD12SPEC-AUDIT.md,
scripts/test-fd12spec.py, OUTCOME-AUDIT.md, OUTCOME3-AUDIT.md,
scripts/test-outcome3.py, PHOTO-INTAKE.md.

## Commit / remote proof

- Parent: `cfb1c885ba6c5656ffa72f89949d4736fdfb9f8b`
- Commit: `fa0bdd5e615c6729b820bdfd1f1c2b77f85eda0c`
- Subject: `work: health sweep 13/13, FD12 spec, OUTCOME R25 r11rev row, photo intake sub-branches, push57 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 00:33:55 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  73,752 B (`logs/phase-push58-stage.log`).
- Push (no-force): `cfb1c88..fa0bdd5 main -> main`, rc0
  (`logs/phase-push58-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `fa0bdd5e615c6729b820bdfd1f1c2b77f85eda0c HEAD` == `git rev-parse HEAD`
  (`logs/phase-push58-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only fa0bdd5e` and parent diff both list exactly:
PUSH57-AUDIT.md, scripts/test-push57.py, HEALTH-AUDIT.md,
scripts/test-health.py, FD12SPEC-AUDIT.md, scripts/test-fd12spec.py,
OUTCOME-AUDIT.md, OUTCOME3-AUDIT.md, scripts/test-outcome3.py,
PHOTO-INTAKE.md.
Stat: 10 files, 1153 insertions(+). Mismatch: none.

## Exclusions held

Absent from fa0bdd5e diff: `PHONE-READY.md` (RUNBOOK4), `README.md`
(README8), SPECX/R09FD2/SHAFIX23/HANGSYNTH5/APENTRIES lane files
(incl. on-disk R09SPEC/R09RESOLVE files), `PHOTOFORM3-AUDIT.md` /
`scripts/test-photoform3.py` (next batch), `config/a71.env`, and
`vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD
tree: `config/a71.env`, PHOTOFORM3/SPECX/R09FD2/R09SPEC/R09RESOLVE/
SHAFIX23/HANGSYNTH5/APENTRIES lane files, `vendor/**`, `out/**`,
`tmp/**` (`PHONE-READY.md`/`README.md` + `logs/**` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push58.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent cfb1c885/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push58-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push58.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push58-seed.log`).
- Post-cleanup rerun: `logs/phase-push58-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push58/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push58-cleanup.log`).
Deliverables only: `PUSH58-AUDIT.md`, `scripts/test-push58.py`,
`logs/phase-push58-*.log`.
