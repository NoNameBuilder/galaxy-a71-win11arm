# PUSH97-AUDIT — commit+push 6-file bundle since c674b55f (push97)

Lane PUSH97 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push97/`, removed at end). This file +
`scripts/test-push97.py` are uncommitted deliverables (next batch);
`logs/phase-push97-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (6 derived, 88357B)

STEP0 HEAD actual: `c674b55fb20da3011b0b362d5526584d2ff22cdb`
(expected PUSH96 `c674b55fb20da3011b0b362d5526584d2ff22cdb`;
match, no STOP).
Candidates present on disk: all 14. Of those, 8 already in HEAD
and clean (unmodified) → not absent-or-modified, excluded from
derived whitelist:
`STATUS18-AUDIT.md`, `scripts/test-status18.py`,
`RELEASE15-AUDIT.md`, `scripts/test-release15.py`,
`DISKGROWTH1-AUDIT.md`, `scripts/test-diskgrowth1.py`,
`WEBPIT1-AUDIT.md`, `scripts/test-webpit1.py`.
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 6, absent-in-HEAD, hash-stable over 5s at STEP0 freeze
(`logs/phase-push97-step0.log`). Unambiguous.
Derived count explicitly: 6.

Derived list (STEP0 actual, embedded in harness):

- `PUSH96-AUDIT.md`, `scripts/test-push96.py`
- `HEALTH28-AUDIT.md`, `scripts/test-health28.py`
- `acpi/HANGSYNTH18-AUDIT.md`, `scripts/test-hangsynth18.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): `STATUS20-AUDIT.md`, `scripts/test-status20.py`,
`RELEASE16-AUDIT.md`, `scripts/test-release16.py`,
`RELEASE17-AUDIT.md`, `scripts/test-release17.py`,
`HEALTH29-AUDIT.md`, `scripts/test-health29.py`,
`HEALTH30-AUDIT.md`, `scripts/test-health30.py`,
`WEBPIT2-AUDIT.md`, `scripts/test-webpit2.py`,
`TMPRECLAIM1-AUDIT.md`, `scripts/test-tmpreclaim1.py`,
`TMPIMAGE8-AUDIT.md`, `scripts/test-tmpimage8.py`;
`HANGSYNTH19` only `tmp/phase-hangsynth19/` + logs at STEP0
(no audit/script on disk). Plus `ASSERTSCANFIX-AUDIT.md`,
`scripts/test-assertscan.py`, `acpi/ASSERTSCAN-AUDIT.md` (HOLD,
modified tracked) and HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked).

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push97-step0.log`,
`logs/phase-push97-pre.log`).

All 6 whitelist paths present on disk before staging (88357 B
total ≤1MiB; 6 absent-in-HEAD, sha256 all match STEP0).
Count: 6/6 present / 88357 B. Actual staged/commit diff:
6 files / 88357 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push97-pre.log`).

## Commit / remote proof

- Parent (STEP0): `c674b55fb20da3011b0b362d5526584d2ff22cdb`
- Commit: `166e9b1681b4465e3e829619feb18c0c58c8a820`
- Subject: `work: status18, health28 clean, release15/16, diskgrowth1 transient, webpit1 16384 blocks, hangsynth18, push96 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:01:06+02:00
- Stage: `git add --sparse -- <6 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 6 files changed, 1453 insertions(+)
  (`logs/phase-push97-pre.log`, `logs/phase-push97-commit.log`).
- Push (no-force): `c674b55..166e9b1 HEAD -> main`, rc0
  (`logs/phase-push97-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `166e9b1681b4465e3e829619feb18c0c58c8a820 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (6 — actual `git show`, == derived whitelist)

`git show --name-only 166e9b1681b4465e3e829619feb18c0c58c8a820` and
parent diff both list exactly the 6 derived whitelist paths above.
Stat: 6 files, 1453 insertions(+). Mismatch: none.

## Exclusions held

Absent from 166e9b16 diff: STATUS20/RELEASE16/RELEASE17/
HANGSYNTH19/HEALTH29/HEALTH30/WEBPIT2/TMPRECLAIM1/TMPIMAGE8 lane
files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
STATUS18/RELEASE15/DISKGROWTH1/WEBPIT1 pairs (clean in parent),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH97):
`config/a71.env`, excluded lane files above,
`vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**`
files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push97.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent c674b55f/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 6/6 in commit+HEAD tree; show == diff == expected 6
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, STATUS18/RELEASE15/DISKGROWTH1/WEBPIT1 clean NOT
  in diff, PUSH96/HEALTH28/HANGSYNTH18 pairs in diff; exclusions
  absent (tree + diff); commit blobs ≤1MiB (total 88357 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0, 28 PASS
  (`logs/phase-push97-harness.log`).
- Seed: `python3 scripts/test-push97.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push97-seed.log`).
- Post-cleanup rerun: `logs/phase-push97-harness-postcleanup.log`
  PASS rc0, 28 PASS.

## Cleanup

Scratch `tmp/phase-push97/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push97-cleanup.log`).
Deliverables only: `PUSH97-AUDIT.md`, `scripts/test-push97.py`,
`logs/phase-push97-*.log`.
