# PUSH109-AUDIT — commit+push 12-file bundle since a44c0df1 (push109)

Lane PUSH109 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push109/`, removed at end). This file +
`scripts/test-push109.py` are uncommitted deliverables (next batch);
`logs/phase-push109-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 180915B)

STEP0 HEAD actual: `a44c0df1e006649f9793c61c4b75dedd2299fe07`
(expected `a44c0df1e006649f9793c61c4b75dedd2299fe07`; match, no STOP).
Candidates present on disk: all 12. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push109-step0.log`):
all 12 untracked new files. Final derived whitelist = 12
(prompt expected ~12; actual 12, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH108-AUDIT.md`, `scripts/test-push108.py`
- `STATUS29-AUDIT.md`, `scripts/test-status29.py`
- `HEALTH43-AUDIT.md`, `scripts/test-health43.py`
- `ASSETS21-AUDIT.md`, `scripts/test-assets21.py`
- `STOCKZIP1-AUDIT.md`, `scripts/test-stockzip1.py`
- `acpi/HANGSYNTH25-AUDIT.md`, `scripts/test-hangsynth25.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): GUIDE42 pair (`GUIDE42-AUDIT.md`,
`scripts/test-guide42.py`); RELEASE23 pair (`RELEASE23-AUDIT.md`,
`scripts/test-release23.py`); HANGSYNTH26 pair
(`acpi/HANGSYNTH26-AUDIT.md`, `scripts/test-hangsynth26.py`);
ASSETS22 pair (`ASSETS22-AUDIT.md`, `scripts/test-assets22.py`);
HEALTH44 pair (`HEALTH44-AUDIT.md`, `scripts/test-health44.py`).
STATUS30 absent at STEP0 (no audit/script on disk); ASSETS23
absent at STEP0 (no audit/script on disk).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only),
`STOCK-READY.md` (modified tracked, GUIDE42 in flight, diff-only),
and present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push109-step0.log`,
`logs/phase-push109-pre.log`).

All 12 whitelist paths present on disk before staging (180915 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 180915 B. Actual staged/commit diff:
12 files / 180915 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push109-pre.log`).

## Commit / remote proof

- Parent (STEP0): `a44c0df1e006649f9793c61c4b75dedd2299fe07`
- Commit: `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`
- Subject: `work: status29, health43 clean, assets21, stockzip1 CP/CSC absent, hangsynth25, push108 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:30:04+02:00
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 3058 insertions(+)
  (`logs/phase-push109-pre.log`, `logs/phase-push109-commit.log`).
- Push (no-force): `a44c0df..cf0de37 main -> main`, rc0
  (`logs/phase-push109-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 3058 insertions(+). Mismatch: none.

## Exclusions held

Absent from cf0de379 diff: GUIDE42/RELEASE23/HANGSYNTH26/
ASSETS22/HEALTH44 lane files present at STEP0 (actual list above;
STATUS30/ASSETS23 absent at STEP0),
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`STOCK-READY.md`, `config/a71.env`, and `vendor/**`, `out/**`,
`tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH109):
`config/a71.env`, GUIDE42/RELEASE23/HANGSYNTH26/ASSETS22/HEALTH44
lane files, `vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair, HOLDs, `STOCK-READY.md` and legacy `logs/**`
files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push109.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent a44c0df1/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, `STOCK-READY.md` NOT in diff,
  GUIDE42/RELEASE23/HANGSYNTH26/ASSETS22/HEALTH44 NOT in diff and
  present-at-STEP0 lanes NOT in tree,
  PUSH108/STATUS29/HEALTH43/ASSETS21/STOCKZIP1/HANGSYNTH25 pairs in diff;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 180915 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push109-harness.log`).
- Seed: `python3 scripts/test-push109.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push109-seed.log`).
- Post-cleanup rerun: `logs/phase-push109-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push109/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push109-cleanup.log`).
Deliverables only: `PUSH109-AUDIT.md`, `scripts/test-push109.py`,
`logs/phase-push109-*.log`.
