# PUSH104-AUDIT — commit+push 12-file bundle since bf52108b (push104)

Lane PUSH104 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push104/`, removed at end). This file +
`scripts/test-push104.py` are uncommitted deliverables (next batch);
`logs/phase-push104-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 161230B)

STEP0 HEAD actual: `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
(expected `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`; match, no STOP).
Candidates present on disk: all 12. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push104-step0.log`):
8 untracked new files plus 4 modified tracked scripts
(`scripts/test-safety1.py`, `scripts/test-guide39.py`,
`scripts/test-status22.py`, `scripts/test-hangsynth20.py`).
Final derived whitelist = 12 (prompt expected ~11; actual 12,
unambiguous: subject names exactly these lanes — shafix47
census204/guide39, shafix48/status22/hangsynth20, hangsynth21,
status25, push103 record).

Derived list (STEP0 actual, embedded in harness):

- `PUSH103-AUDIT.md`, `scripts/test-push103.py`
- `SHAFIX47-AUDIT.md`, `scripts/test-safety1.py`, `scripts/test-guide39.py`
- `SHAFIX48-AUDIT.md`, `scripts/test-status22.py`, `scripts/test-hangsynth20.py`
- `acpi/HANGSYNTH21-AUDIT.md`, `scripts/test-hangsynth21.py`
- `STATUS25-AUDIT.md`, `scripts/test-status25.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): STATUS26 pair (`STATUS26-AUDIT.md`,
`scripts/test-status26.py`); RELEASE20 pair; HANGSYNTH22 pair;
`acpi/HANGSYNTH23-AUDIT.md` (no `scripts/test-hangsynth23.py` on
disk at STEP0); HEALTH37 pair; ASSETS14 pair; ASSETS15 pair;
TMPIMAGE10 pair (`TMPIMAGE10-AUDIT.md`, `scripts/test-tmpimage10.py`).
RELEASE21 absent on disk at STEP0 (diff-only token in harness).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push104-step0.log`,
`logs/phase-push104-pre.log`).

All 12 whitelist paths present on disk before staging (161230 B
total ≤1MiB; staged list == derived whitelist, no excluded staged).
Count: 12/12 present / 161230 B. Actual staged/commit diff:
12 files / 161230 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push104-pre.log`).

## Commit / remote proof

- Parent (STEP0): `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
- Commit: `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
- Subject: `work: shafix47 census204 guide39 fix, shafix48 status22 hangsynth20 fixes, hangsynth21, status25, push103 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:18:51+02:00
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 12 files changed, 1968 insertions(+),
  43 deletions(-) (`logs/phase-push104-pre.log`,
  `logs/phase-push104-commit.log`).
- Push (no-force): `bf52108..47a4417 main -> main`, rc0
  (`logs/phase-push104-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 1968 insertions(+), 43 deletions(-). Mismatch: none.

## Exclusions held

Absent from 47a4417d diff: STATUS26/RELEASE20/RELEASE21/
HANGSYNTH22/HANGSYNTH23/HEALTH37/ASSETS14/ASSETS15/TMPIMAGE10 lane
files present at STEP0 (actual list above),
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH104):
`config/a71.env`, STATUS26/RELEASE20/HANGSYNTH22/HANGSYNTH23/
HEALTH37/ASSETS14/ASSETS15/TMPIMAGE10 lane files, `vendor/**`,
`out/**`, `tmp/**` (ASSERTSCAN pair, HOLDs and legacy `logs/**`
files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push104.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent bf52108b/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, STATUS26/RELEASE20/RELEASE21/HANGSYNTH22/HANGSYNTH23/
  HEALTH37/ASSETS14/ASSETS15/TMPIMAGE10 NOT in diff and present-at-
  STEP0 lanes NOT in tree, PUSH103/HANGSYNTH21/STATUS25 pairs and
  SHAFIX47 (safety1+guide39) / SHAFIX48 (status22+hangsynth20) in
  diff; exclusions absent (tree + diff); commit blobs
  ≤1MiB (total 161230 B); remote==HEAD via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push104-harness.log`).
- Seed: `python3 scripts/test-push104.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push104-seed.log`).
- Post-cleanup rerun: `logs/phase-push104-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push104/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push104-cleanup.log`).
Deliverables only: `PUSH104-AUDIT.md`, `scripts/test-push104.py`,
`logs/phase-push104-*.log`.
