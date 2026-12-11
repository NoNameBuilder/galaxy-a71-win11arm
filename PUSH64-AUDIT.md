# PUSH64-AUDIT — commit+push since 18a12456 (push64)

Lane PUSH64 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push64/`, removed at end). This file +
`scripts/test-push64.py` are uncommitted deliverables (next batch);
`logs/phase-push64-*.log` are evidence, never staged.

## Whitelist chosen

Pre-guard HEAD == `18a124567a8a9a280763d909247298d36da66da6` verified
before staging; remote HEAD was the same pre-guard
(`logs/phase-push64-pre.log`). All 11 whitelist paths present on disk,
total 101,925 B ≤1MiB: PUSH63-AUDIT.md, scripts/test-push63.py,
TEST-GUIDE.md, GUIDE20-AUDIT.md, scripts/test-guide20.py,
acpi/HANGSYNTH6-AUDIT.md, scripts/test-hangsynth6.py,
HEIMBIN-AUDIT.md, scripts/test-heimbin.py, WEB730-AUDIT.md,
scripts/test-web730.py.

## Commit / remote proof

- Parent: `18a124567a8a9a280763d909247298d36da66da6`
- Commit: `d37c81d6b0be1e7de5f022f63584bde6cf9806d4`
- Subject: `work: TEST-GUIDE parser lines, HANGSYNTH6 web delta, heimbin PIT binary record, WEB730 sweep, push63 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:58:08 2026 +0200
- Stage: `git add --sparse -- <11 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 11 files /
  101,925 B (`logs/phase-push64-stage.log`).
- Push (no-force): `18a1245..d37c81d main -> main`, rc0
  (`logs/phase-push64-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `d37c81d6b0be1e7de5f022f63584bde6cf9806d4 HEAD` == `git rev-parse HEAD`
  (`logs/phase-push64-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == expected 11)

`git show --name-only d37c81d6b0be1e7de5f022f63584bde6cf9806d4` and parent
diff both list exactly: PUSH63-AUDIT.md, scripts/test-push63.py,
TEST-GUIDE.md, GUIDE20-AUDIT.md, scripts/test-guide20.py,
acpi/HANGSYNTH6-AUDIT.md, scripts/test-hangsynth6.py,
HEIMBIN-AUDIT.md, scripts/test-heimbin.py, WEB730-AUDIT.md,
scripts/test-web730.py.
Stat: 11 files, 1166 insertions(+). Mismatch: none.

## Exclusions held

Absent from d37c81d6 diff: SHAFIX22/SHAFIX23/SHAFIX24/SHAFIX25/
SHAFIX26/SHAFIX27 edited harnesses+audits (next batch),
READMEFIX2 pair/`scripts/test-readme7.py`,
WEBHAKIOS/WEBHAKIOS2/WEBHAKIOS3 pairs,
WEBDAVINCI/WEBDAVINCI2 pairs, SHAFIX28/R09FD3/OUTCOME4/HEALTH3/
FD12SPEC2/WEBQAZ2/README9 lane files, `README.md` (README9 edit in
flight), `config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`,
`logs/**` prefixes. Absent from HEAD tree: `config/a71.env`,
SHAFIX22/SHAFIX23/SHAFIX24/SHAFIX25/SHAFIX26/SHAFIX27/SHAFIX28/
READMEFIX2/WEBHAKIOS/WEBDAVINCI/R09FD3/OUTCOME4/HEALTH3/FD12SPEC2/
WEBQAZ2/README9 lane files, `vendor/**`, `out/**`, `tmp/**`
(`logs/**`, `README.md` and `scripts/test-readme7.py` diff-only —
historical entries in tree). All other worktree files left
untouched/uncommitted by this lane.

## Harness

- `scripts/test-push64.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 18a12456/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 11/11 in commit+HEAD tree; show == diff ==
  expected 11 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push64-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push64.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push64-seed.log`).
- Post-cleanup rerun: `logs/phase-push64-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push64/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push64-cleanup.log`).
Deliverables only: `PUSH64-AUDIT.md`, `scripts/test-push64.py`,
`logs/phase-push64-*.log`.
