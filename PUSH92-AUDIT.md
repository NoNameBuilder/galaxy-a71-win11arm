# PUSH92-AUDIT — commit+push 12-file bundle since 0953a546 (push92)

Lane PUSH92 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push92/`, removed at end). This file +
`scripts/test-push92.py` are uncommitted deliverables (next batch);
`logs/phase-push92-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 present, 104270B)

STEP0 HEAD actual: `0953a546e20ed4baebbedf989f2e6b5441884bfb`
(expected `0953a546e20ed4baebbedf989f2e6b5441884bfb` PUSH91).
All 12 candidates present on disk and absent vs HEAD
(`git ls-files` empty for all 12; untracked).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 12. Unambiguous.
Derived count explicitly: 12.

Derived list (STEP0 actual, embedded in harness):

- `PUSH91-AUDIT.md`, `scripts/test-push91.py`
- `SHAFIX44-AUDIT.md`, `scripts/test-status12.py`
- `PITGATE1-AUDIT.md`, `scripts/test-pitgate1.py`
- `TMPIMAGE6-AUDIT.md`, `scripts/test-tmpimage6.py`
- `HEALTH23-AUDIT.md`, `scripts/test-health23.py`
- `STATUS14-AUDIT.md`, `scripts/test-status14.py`

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push92-pre.log`).

All 12 whitelist paths present on disk before staging (104270 B
total ≤1MiB; 12 absent-in-HEAD). Count: 12/12 present /
104270 B. Actual staged/commit diff: 12 files / 104270 B blob
total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push92-pre.log`, `logs/phase-push92-staged.log`).

## Commit / remote proof

- Parent (STEP0): `0953a546e20ed4baebbedf989f2e6b5441884bfb`
- Commit: `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`
- Subject: `work: shafix44 status12 fix, pitgate1 spec, tmpimage6, health23, status14, push91 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:50:34+02:00
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 12 files changed, 2066 insertions(+)
  (`logs/phase-push92-pre.log`, `logs/phase-push92-staged.log`,
  `logs/phase-push92-commit.log`).
- Push (no-force): `0953a54..f64ad2c HEAD -> main`, rc0
  (`logs/phase-push92-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 2066 insertions(+). Mismatch: none.

## Exclusions held

Absent from f64ad2c diff: GUIDE38 pair (`GUIDE38-AUDIT.md`,
`scripts/test-guide38.py`) + `TEST-GUIDE.md` (editing in flight —
PUSH93), STATUS15/HANGSYNTH16/ASSETS9/RELEASE13/HEALTH24 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`), `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH92):
`config/a71.env`, GUIDE38/STATUS15/HANGSYNTH16/ASSETS9/RELEASE13/
HEALTH24 lane files, `vendor/**`, `out/**`, `tmp/**`
(`TEST-GUIDE.md`, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push92.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 0953a546/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, GUIDE38 pair + `TEST-GUIDE.md` NOT in diff,
  SHAFIX44-edited `scripts/test-status12.py` in diff;
  exclusions absent (tree + diff); commit blobs ≤1MiB (total
  104270 B); remote==HEAD via ls-remote → OVERALL PASS rc0, 23 PASS
  (`logs/phase-push92-harness.log`).
- Seed: `python3 scripts/test-push92.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push92-seed.log`).
- Post-cleanup rerun: `logs/phase-push92-harness-postcleanup.log`
  PASS rc0, 23 PASS.

## Cleanup

Scratch `tmp/phase-push92/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push92-cleanup.log`).
Deliverables only: `PUSH92-AUDIT.md`, `scripts/test-push92.py`,
`logs/phase-push92-*.log`.
