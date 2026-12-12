# PUSH110-AUDIT — commit+push 13-file bundle since cf0de379 (push110)

Lane PUSH110 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push110/`, removed at end). This file +
`scripts/test-push110.py` are uncommitted deliverables (next batch);
`logs/phase-push110-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (13 derived final, 175745B)

STEP0 HEAD actual: `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`
(expected `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`; match, no STOP).
Candidates present on disk: all 13. Candidate filter (present AND
absent-or-modified vs HEAD) = 13 (`logs/phase-push110-step0.log`):
12 untracked new files + `STOCK-READY.md` modified tracked.
Final derived whitelist = 13 (prompt expected ~14; actual 13,
unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH109-AUDIT.md`, `scripts/test-push109.py`
- `GUIDE42-AUDIT.md`, `scripts/test-guide42.py`
- `STOCK-READY.md`
- `RELEASE23-AUDIT.md`, `scripts/test-release23.py`
- `acpi/HANGSYNTH26-AUDIT.md`, `scripts/test-hangsynth26.py`
- `HEALTH44-AUDIT.md`, `scripts/test-health44.py`
- `ASSETS22-AUDIT.md`, `scripts/test-assets22.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): STATUS30 pair (`STATUS30-AUDIT.md`,
`scripts/test-status30.py`); HANGSYNTH27
(`acpi/HANGSYNTH27-AUDIT.md`, no script at STEP0);
HEALTH45 pair (`HEALTH45-AUDIT.md`, `scripts/test-health45.py`);
ASSETS24 pair (`ASSETS24-AUDIT.md`, `scripts/test-assets24.py`);
TMPIMAGE12 (`TMPIMAGE12-AUDIT.md`, no script at STEP0).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only),
and present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push110-step0.log`,
`logs/phase-push110-pre.log`).

All 13 whitelist paths present on disk before staging (175745 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 13/13 present / 175745 B. Actual staged/commit diff:
13 files / 175745 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push110-pre.log`).

## Commit / remote proof

- Parent (STEP0): `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`
- Commit: `d70cea05a5043b663fe39578218da6fc434b43ac`
- Subject: `work: guide42 stock readiness in-place, release23 devsess, hangsynth26 stockzip, health44 clean, assets22`
- Author/date (git show): NoNameBuilder, 2026-12-12 02:32:03 +0200
- Stage: `git add --sparse -- <13 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 13 files changed, 2739 insertions(+),
  1 deletion(-) (`logs/phase-push110-pre.log`,
  `logs/phase-push110-commit.log`).
- Push (no-force): `cf0de37..d70cea0 main -> main`, rc0
  (`logs/phase-push110-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `d70cea05a5043b663fe39578218da6fc434b43ac HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (13 — actual `git show`, == derived whitelist)

`git show --name-only d70cea05a5043b663fe39578218da6fc434b43ac` and
parent diff both list exactly the 13 derived whitelist paths above.
Stat: 13 files, 2739 insertions(+), 1 deletion(-). Mismatch: none.

## Exclusions held

Absent from d70cea05 diff: STATUS30/HANGSYNTH27/HEALTH45/
ASSETS24/TMPIMAGE12 lane files present at STEP0 (actual list above),
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH110):
`config/a71.env`, STATUS30/HANGSYNTH27/HEALTH45/ASSETS24/TMPIMAGE12
lane files, `vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair, HOLDs and legacy `logs/**` files are tracked in
tree, excluded from diff only).
`STOCK-READY.md` is in the diff (modified tracked, in whitelist).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push110.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent cf0de379/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 13/13 in commit+HEAD tree; show == diff == expected 13
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, `STOCK-READY.md` IN diff,
  STATUS30/HANGSYNTH27/HEALTH45/ASSETS24/TMPIMAGE12 NOT in diff and
  present-at-STEP0 lanes NOT in tree,
  PUSH109/GUIDE42/RELEASE23/HANGSYNTH26/HEALTH44/ASSETS22 pairs in
  diff;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 175745 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push110-harness.log`).
- Seed: `python3 scripts/test-push110.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push110-seed.log`).
- Post-cleanup rerun: `logs/phase-push110-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push110/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push110-cleanup.log`).
Deliverables only: `PUSH110-AUDIT.md`, `scripts/test-push110.py`,
`logs/phase-push110-*.log`.
