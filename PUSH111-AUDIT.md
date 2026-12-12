# PUSH111-AUDIT — commit+push 12-file bundle since d70cea05 (push111)

Lane PUSH111 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push111/`, removed at end). This file +
`scripts/test-push111.py` are uncommitted deliverables (next batch);
`logs/phase-push111-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 183507B)

STEP0 HEAD actual: `d70cea05a5043b663fe39578218da6fc434b43ac`
(expected `d70cea05a5043b663fe39578218da6fc434b43ac`; match, no STOP).
Candidates present on disk: all 13 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push111-step0.log`):
12 untracked new files. `DEVSESS1-AUDIT.md` present but already at
HEAD unmodified, so fails the absent-at-HEAD condition and is excluded.
Final derived whitelist = 12 (prompt expected ~12-14; actual 12,
unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH110-AUDIT.md`, `scripts/test-push110.py`
- `STATUS30-AUDIT.md`, `scripts/test-status30.py`
- `ASSETS23-AUDIT.md`, `scripts/test-assets23.py`
- `ASSETS24-AUDIT.md`, `scripts/test-assets24.py`
- `TMPIMAGE12-AUDIT.md`, `scripts/test-tmpimage12.py`
- `acpi/HANGSYNTH27-AUDIT.md`, `scripts/test-hangsynth27.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): STATUS31 pair (`STATUS31-AUDIT.md`,
`scripts/test-status31.py`); ASSETS25 pair (`ASSETS25-AUDIT.md`,
`scripts/test-assets25.py`); HEALTH46 pair (`HEALTH46-AUDIT.md`,
`scripts/test-health46.py`). RELEASE24/HANGSYNTH28/TMPIMAGE13 lane
files absent at STEP0, so not embedded as excluded tree tokens
(covered by exact-diff check). SHAFIX49 pair absent on disk and at
HEAD at STEP0; `scripts/test-hangsynth25.py` modified tracked,
diff-only exclusion (PUSH112). Plus `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` (ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`. `GUIDE42-AUDIT.md` + `scripts/test-guide42.py`
already at HEAD unmodified (PUSH110 file), not in this diff.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push111-step0.log`,
`logs/phase-push111-pre.log`).

All 12 whitelist paths present on disk before staging (183507 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 183507 B. Actual staged/commit diff:
12 files / 183507 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push111-pre.log`).

## Commit / remote proof

- Parent (STEP0): `d70cea05a5043b663fe39578218da6fc434b43ac`
- Commit: `b6042383062a6455b8b85cbc05b0f2b918824f1a`
- Subject: `work: push110 record, status30, assets23/24, tmpimage12, hangsynth27 guide42`
- Author/date (git show): NoNameBuilder, 2026-12-12 02:33:58 +0200
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 3040 insertions(+),
  0 deletions(-) (`logs/phase-push111-pre.log`,
  `logs/phase-push111-commit.log`).
- Push (no-force): `d70cea0..b604238 main -> main`, rc0
  (`logs/phase-push111-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `b6042383062a6455b8b85cbc05b0f2b918824f1a HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only b6042383062a6455b8b85cbc05b0f2b918824f1a` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 3040 insertions(+), 0 deletions(-). Mismatch: none.

## Exclusions held

Absent from b6042383 diff: STATUS31/ASSETS25/HEALTH46 lane files
present at STEP0 (actual list above), SHAFIX49 pair +
`scripts/test-hangsynth25.py`, `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`DEVSESS1-AUDIT.md`, `config/a71.env`, and `vendor/**`, `out/**`,
`tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH111):
`config/a71.env`, SHAFIX49 pair, STATUS31/ASSETS25/HEALTH46
lane files, `vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair, HOLDs, `scripts/test-hangsynth25.py` and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push111.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d70cea05/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions SHAFIX49 + `scripts/test-hangsynth25.py`,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, `DEVSESS1-AUDIT.md` and GUIDE42 pair NOT in diff,
  STATUS31/ASSETS25/HEALTH46 NOT in diff and present-at-STEP0 lanes
  NOT in tree,
  PUSH110/STATUS30/ASSETS23/ASSETS24/TMPIMAGE12/HANGSYNTH27 pairs in
  diff;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 183507 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push111-harness.log`).
- Seed: `python3 scripts/test-push111.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push111-seed.log`).
- Post-cleanup rerun: `logs/phase-push111-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push111/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push111-cleanup.log`).
Deliverables only: `PUSH111-AUDIT.md`, `scripts/test-push111.py`,
`logs/phase-push111-*.log`.
