# PUSH60-AUDIT — commit+push since cdf131e5 (push60)

Lane PUSH60 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push60/`, removed at end). This file +
`scripts/test-push60.py` are uncommitted deliverables (next batch);
`logs/phase-push60-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `cdf131e57fe0677df196d11bda4c353bb37bf728` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push60-pre.log`). All 10 whitelist paths present on disk,
total 101,980 B ≤1MiB: PUSH59-AUDIT.md, scripts/test-push59.py,
GUIDE17-AUDIT.md, scripts/test-guide17.py, BISECT-PROTOCOL.md,
README.md, README8-AUDIT.md, scripts/test-readme8.py,
APENTRIES-AUDIT.md, scripts/test-apentries.py.

## Commit / remote proof

- Parent: `cdf131e57fe0677df196d11bda4c353bb37bf728`
- Commit: `b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89`
- Subject: `work: protocol r08/r11/boot12 rows, README v8, AP tar entry census, push59 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 00:43:07 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  101,980 B (`logs/phase-push60-stage.log`).
- Push (no-force): `cdf131e..b7b7a7c HEAD -> main`, rc0
  (`logs/phase-push60-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push60-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89` and parent
diff both list exactly: PUSH59-AUDIT.md, scripts/test-push59.py,
GUIDE17-AUDIT.md, scripts/test-guide17.py, BISECT-PROTOCOL.md,
README.md, README8-AUDIT.md, scripts/test-readme8.py,
APENTRIES-AUDIT.md, scripts/test-apentries.py.
Stat: 10 files, 1090 insertions(+), 12 deletions(-). Mismatch: none.

## Exclusions held

Absent from b7b7a7c9 diff: `STOCK-READY.md` (STOCKREADY4),
`scripts/test-readme7.py` (READMEFIX2), R09FD2/SHAFIX24/PITWEB/
WEBHAKIOS/WEBALOHA lane files, `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, R09FD2/SHAFIX24/PITWEB/WEBHAKIOS/WEBALOHA lane
files, `vendor/**`, `out/**`, `tmp/**` (`STOCK-READY.md`/
`scripts/test-readme7.py` + `logs/**` diff-only — historical entries
in tree). All other worktree files left untouched/uncommitted by
this lane.

## Harness

- `scripts/test-push60.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent cdf131e5/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push60-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push60.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push60-seed.log`).
- Post-cleanup rerun: `logs/phase-push60-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push60/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push60-cleanup.log`).
Deliverables only: `PUSH60-AUDIT.md`, `scripts/test-push60.py`,
`logs/phase-push60-*.log`.
