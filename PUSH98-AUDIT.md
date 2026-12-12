# PUSH98-AUDIT — commit+push 16-file bundle since 166e9b16 (push98)

Lane PUSH98 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push98/`, removed at end). This file +
`scripts/test-push98.py` are uncommitted deliverables (next batch);
`logs/phase-push98-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (16 derived, 170608B)

STEP0 HEAD actual: `166e9b1681b4465e3e829619feb18c0c58c8a820`
(expected `166e9b1681b4465e3e829619feb18c0c58c8a820`; match, no STOP).
Candidates present on disk: all 16. Of those, 0 already in HEAD
and clean, so none excluded on that ground (unlike PUSH97's 8/14).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 16, absent-in-HEAD, hash-stable over 5s at STEP0 freeze
(`logs/phase-push98-step0.log`). Unambiguous.
Derived count explicitly: 16.

Derived list (STEP0 actual, embedded in harness):

- `PUSH97-AUDIT.md`, `scripts/test-push97.py`
- `RELEASE16-AUDIT.md`, `scripts/test-release16.py`
- `STATUS20-AUDIT.md`, `scripts/test-status20.py`
- `HEALTH29-AUDIT.md`, `scripts/test-health29.py`
- `HEALTH30-AUDIT.md`, `scripts/test-health30.py`
- `TMPRECLAIM1-AUDIT.md`, `scripts/test-tmpreclaim1.py`
- `WEBPIT2-AUDIT.md`, `scripts/test-webpit2.py`
- `TMPIMAGE8-AUDIT.md`, `scripts/test-tmpimage8.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): `scripts/test-guide39.py` (no `GUIDE39-AUDIT.md`
on disk at STEP0) plus modified tracked `TEST-GUIDE.md`
(editing in flight, PUSH99); `STATUS21-AUDIT.md`,
`scripts/test-status21.py`, `RELEASE17-AUDIT.md`,
`scripts/test-release17.py`, `HEALTH31-AUDIT.md`,
`scripts/test-health31.py`, `ASSETS11-AUDIT.md`,
`scripts/test-assets11.py`; `acpi/HANGSYNTH19-AUDIT.md`
only at STEP0 (no `scripts/test-hangsynth19.py` then). Plus
`ASSERTSCANFIX-AUDIT.md`, `scripts/test-assertscan.py`,
`acpi/ASSERTSCAN-AUDIT.md` (ASSERTSCAN HOLD, modified tracked)
and HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked).

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push98-step0.log`,
`logs/phase-push98-pre.log`).

All 16 whitelist paths present on disk before staging (170608 B
total ≤1MiB; 16 absent-in-HEAD, sha256 all match STEP0).
Count: 16/16 present / 170608 B. Actual staged/commit diff:
16 files / 170608 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push98-pre.log`).

## Commit / remote proof

- Parent (STEP0): `166e9b1681b4465e3e829619feb18c0c58c8a820`
- Commit: `6c2731a4b0c413f01c3b792b55fae87614217a1f`
- Subject: `work: release16 webpit1, status20, health29/30 clean, tmpreclaim1 HOLD, webpit2 factor-conflict, tmpimage8`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:03:05+02:00
- Stage: `git add --sparse -- <16 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 16 files changed, 3184 insertions(+)
  (`logs/phase-push98-pre.log`, `logs/phase-push98-commit.log`).
- Push (no-force): `166e9b1..6c2731a main -> main`, rc0
  (`logs/phase-push98-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `6c2731a4b0c413f01c3b792b55fae87614217a1f HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (16 — actual `git show`, == derived whitelist)

`git show --name-only 6c2731a4b0c413f01c3b792b55fae87614217a1f` and
parent diff both list exactly the 16 derived whitelist paths above.
Stat: 16 files, 3184 insertions(+). Mismatch: none.

## Exclusions held

Absent from 6c2731a4 diff: GUIDE39 pair + `TEST-GUIDE.md`,
STATUS21/RELEASE17/HANGSYNTH19/HEALTH31/ASSETS11 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH98):
`config/a71.env`, GUIDE39/STATUS21/RELEASE17/HANGSYNTH19/
HEALTH31/ASSETS11 lane files above, `vendor/**`, `out/**`, `tmp/**`
(`TEST-GUIDE.md`, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push98.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 166e9b16/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 16/16 in commit+HEAD tree; show == diff == expected 16
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, GUIDE39/`TEST-GUIDE.md` NOT in diff and GUIDE39
  NOT in tree, PUSH97/RELEASE16/STATUS20/HEALTH29/HEALTH30/
  TMPRECLAIM1/WEBPIT2/TMPIMAGE8 pairs in diff; exclusions
  absent (tree + diff); commit blobs ≤1MiB (total 170608 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0, 31 PASS
  (`logs/phase-push98-harness.log`).
- Seed: `python3 scripts/test-push98.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push98-seed.log`).
- Post-cleanup rerun: `logs/phase-push98-harness-postcleanup.log`
  PASS rc0, 31 PASS.

## Cleanup

Scratch `tmp/phase-push98/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push98-cleanup.log`).
Deliverables only: `PUSH98-AUDIT.md`, `scripts/test-push98.py`,
`logs/phase-push98-*.log`.
