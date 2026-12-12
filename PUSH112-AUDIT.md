# PUSH112-AUDIT — commit+push 10-file bundle since b6042383 (push112)

Lane PUSH112 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push112/`, removed at end). This file +
`scripts/test-push112.py` are uncommitted deliverables (next batch);
`logs/phase-push112-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (10 derived final, 123311B)

STEP0 HEAD actual: `b6042383062a6455b8b85cbc05b0f2b918824f1a`
(expected `b6042383062a6455b8b85cbc05b0f2b918824f1a`; match, no STOP).
Candidates present on disk: all 12 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 10 (`logs/phase-push112-step0.log`).
`RELEASE23-AUDIT.md` + `scripts/test-release23.py` present but already
at HEAD unmodified, so fail the absent-at-HEAD condition and are
excluded. `scripts/test-hangsynth25.py` at HEAD modified (SHAFIX49
GUIDE42 L40 live-guard fix, 4+/4-), so included. Final derived
whitelist = 10 (prompt expected ~12 counting RELEASE23 pair; actual
10, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH111-AUDIT.md`, `scripts/test-push111.py`
- `SHAFIX49-AUDIT.md`, `scripts/test-hangsynth25.py`
- `HEALTH45-AUDIT.md`, `scripts/test-health45.py`
- `HEALTH46-AUDIT.md`, `scripts/test-health46.py`
- `STATUS31-AUDIT.md`, `scripts/test-status31.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): `STATUS32-AUDIT.md`; RELEASE24 pair
(`RELEASE24-AUDIT.md`, `scripts/test-release24.py`);
`acpi/HANGSYNTH28-AUDIT.md`; ASSETS25 pair (`ASSETS25-AUDIT.md`,
`scripts/test-assets25.py`); ASSETS26 pair (`ASSETS26-AUDIT.md`,
`scripts/test-assets26.py`); HEALTH47 pair (`HEALTH47-AUDIT.md`,
`scripts/test-health47.py`); TMPIMAGE13 pair (`TMPIMAGE13-AUDIT.md`,
`scripts/test-tmpimage13.py`); TMPIMAGE14 pair (`TMPIMAGE14-AUDIT.md`,
`scripts/test-tmpimage14.py`). DEVSESS2 lane files absent at STEP0,
so not embedded as excluded tree token (covered by exact-diff check).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`. RELEASE23 pair already at HEAD unmodified
(push111-era file), not in this diff.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push112-step0.log`,
`logs/phase-push112-pre.log`).

All 10 whitelist paths present on disk before staging (123311 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 10/10 present / 123311 B. Actual staged/commit diff:
10 files / 123311 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push112-pre.log`).

## Commit / remote proof

- Parent (STEP0): `b6042383062a6455b8b85cbc05b0f2b918824f1a`
- Commit: `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`
- Subject: `work: shafix49 hangsynth25 L40 fix, health46 clean, status31, push111 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 02:36:49 +0200
- Stage: `git add --sparse -- <10 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 10 files changed, 1924 insertions(+),
  4 deletions(-) (`logs/phase-push112-pre.log`,
  `logs/phase-push112-commit.log`).
- Push (no-force): `b604238..2bc972c main -> main`, rc0
  (`logs/phase-push112-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `2bc972ca1fc2d0df02424020ba29d56ebafee0e0 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == derived whitelist)

`git show --name-only 2bc972ca1fc2d0df02424020ba29d56ebafee0e0` and
parent diff both list exactly the 10 derived whitelist paths above.
Stat: 10 files, 1924 insertions(+), 4 deletions(-). Mismatch: none.

## Exclusions held

Absent from 2bc972ca diff: STATUS32/RELEASE24/HANGSYNTH28/ASSETS25/
ASSETS26/HEALTH47/TMPIMAGE13/TMPIMAGE14 lane files present at STEP0
(actual list above), DEVSESS2 lane files, `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
RELEASE23 pair, `config/a71.env`, and `vendor/**`, `out/**`,
`tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH112):
`config/a71.env`, STATUS32/RELEASE24/HANGSYNTH28/ASSETS25/ASSETS26/
HEALTH47/TMPIMAGE13/TMPIMAGE14 lane files, `vendor/**`, `out/**`,
`tmp/**` (ASSERTSCAN pair, HOLDs, RELEASE23 pair and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push112.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent b6042383/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 10/10 in commit+HEAD tree; show == diff == expected 10
  exactly; assertions PUSH111/SHAFIX49+`scripts/test-hangsynth25.py`/
  HEALTH45/HEALTH46/STATUS31 pairs in diff,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, RELEASE23 pair NOT in diff, DEVSESS2 NOT in diff,
  STATUS32/RELEASE24/HANGSYNTH28/ASSETS25/ASSETS26/HEALTH47/
  TMPIMAGE13/TMPIMAGE14 NOT in diff and present-at-STEP0 lanes
  NOT in tree;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 123311 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push112-harness.log`).
- Seed: `python3 scripts/test-push112.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push112-seed.log`).
- Post-cleanup rerun: `logs/phase-push112-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push112/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push112-cleanup.log`).
Deliverables only: `PUSH112-AUDIT.md`, `scripts/test-push112.py`,
`logs/phase-push112-*.log`.
