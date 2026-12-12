# PUSH106-AUDIT — commit+push 12-file bundle since cfaed56c (push106)

Lane PUSH106 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push106/`, removed at end). This file +
`scripts/test-push106.py` are uncommitted deliverables (next batch);
`logs/phase-push106-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 128983B)

STEP0 HEAD actual: `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
(expected `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`; match, no STOP).
Candidates present on disk: all 12. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push106-step0.log`):
12 untracked new files, none modified tracked. Final derived
whitelist = 12 (prompt expected ~12; actual 12, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH105-AUDIT.md`, `scripts/test-push105.py`
- `WEBSTOCK1-AUDIT.md`, `scripts/test-webstock1.py`
- `STATUS26-AUDIT.md`, `scripts/test-status26.py`
- `HEALTH38-AUDIT.md`, `scripts/test-health38.py`
- `ASSETS15-AUDIT.md`, `scripts/test-assets15.py`
- `ASSETS16-AUDIT.md`, `scripts/test-assets16.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): GUIDE41 pair (`GUIDE41-AUDIT.md`,
`scripts/test-guide41.py`) + `STOCK-READY.md` (modified tracked,
PUSH107); STATUS27 pair (`STATUS27-AUDIT.md`,
`scripts/test-status27.py`, present but not a PUSH106 candidate);
HANGSYNTH24 pair (`acpi/HANGSYNTH24-AUDIT.md`,
`scripts/test-hangsynth24.py`); RELEASE22 pair
(`RELEASE22-AUDIT.md`, `scripts/test-release22.py`); HEALTH40
pair (`HEALTH40-AUDIT.md`, `scripts/test-health40.py`); HEALTH39
pair (`HEALTH39-AUDIT.md`, `scripts/test-health39.py`, not landed:
untracked, absent from HEAD tree); ASSETS17 pair
(`ASSETS17-AUDIT.md`, `scripts/test-assets17.py`); ASSETS18 pair
(`ASSETS18-AUDIT.md`, `scripts/test-assets18.py`); ASSETS19 pair
(`ASSETS19-AUDIT.md`, `scripts/test-assets19.py`).
STATUS28 pair absent at STEP0 (both files absent, not in token list).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push106-step0.log`,
`logs/phase-push106-pre.log`).

All 12 whitelist paths present on disk before staging (128983 B
total ≤1MiB; staged list == derived whitelist, no excluded staged).
Count: 12/12 present / 128983 B. Actual staged/commit diff:
12 files / 128983 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push106-pre.log`).

## Commit / remote proof

- Parent (STEP0): `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
- Commit: `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
- Subject: `work: webstock1 slot-order proven, status26/27, health38 clean, assets15/16, push105 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:24:12+02:00
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 12 files changed, 2398 insertions(+)
  (`logs/phase-push106-pre.log`, `logs/phase-push106-commit.log`).
- Push (no-force): `cfaed56..9fec300 main -> main`, rc0
  (`logs/phase-push106-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 9fec3005707ef52f2b2e74ff91ef5d7262f15b67` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 2398 insertions(+). Mismatch: none.

## Exclusions held

Absent from 9fec3005 diff: GUIDE41 pair + `STOCK-READY.md`,
STATUS27/HANGSYNTH24/RELEASE22/HEALTH40/HEALTH39/ASSETS17/
ASSETS18/ASSETS19 lane files present at STEP0 (actual list above;
STATUS28 absent at STEP0), `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH106):
`config/a71.env`, GUIDE41/STATUS27/HANGSYNTH24/RELEASE22/
HEALTH40/HEALTH39/ASSETS17/ASSETS18/ASSETS19 lane files,
`vendor/**`, `out/**`, `tmp/**` (`STOCK-READY.md`, ASSERTSCAN pair,
HOLDs and legacy `logs/**` files are tracked in tree, excluded
from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push106.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent cfaed56c/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py`, HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) and
  `STOCK-READY.md` NOT in diff, GUIDE41/STATUS27/HANGSYNTH24/
  RELEASE22/HEALTH40/HEALTH39/ASSETS17/ASSETS18/ASSETS19 NOT in diff
  and present-at-STEP0 lanes NOT in tree, PUSH105/WEBSTOCK1/
  STATUS26/HEALTH38/ASSETS15/ASSETS16 pairs in diff; exclusions
  absent (tree + diff); commit blobs ≤1MiB (total 128983 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push106-harness.log`).
- Seed: `python3 scripts/test-push106.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push106-seed.log`).
- Post-cleanup rerun: `logs/phase-push106-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push106/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push106-cleanup.log`).
Deliverables only: `PUSH106-AUDIT.md`, `scripts/test-push106.py`,
`logs/phase-push106-*.log`.
