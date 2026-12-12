# PUSH117-AUDIT — commit+push 12-file bundle since d70d53a (push117)

Lane PUSH117 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push117/`, removed at end). This file +
`scripts/test-push117.py` are uncommitted deliverables (next batch);
`logs/phase-push117-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 187818B)

STEP0 HEAD actual: `d70d53af101727418b31ff8ac7774d4b31f17714`
(expected `d70d53af101727418b31ff8ac7774d4b31f17714`; match, no STOP).
Candidates present on disk: all 12 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push117-step0.log`).
All 12 were absent at HEAD, so all 12 are derived; none excluded as
already-at-HEAD-unmodified. Final derived whitelist = 12
(prompt expected ~12; actual 12, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH116-AUDIT.md`, `scripts/test-push116.py`
- `STATUS35-AUDIT.md`, `scripts/test-status35.py`
- `HEALTH51-AUDIT.md`, `scripts/test-health51.py`
- `ASSETS30-AUDIT.md`, `scripts/test-assets30.py`
- `acpi/HANGSYNTH31-AUDIT.md`, `scripts/test-hangsynth31.py`
- `STOCKSESS2-AUDIT.md`, `scripts/test-stocksess2.py`

Hard-excluded lane files present at STEP0 (actual step0 inspection,
left uncommitted): RELEASE28 pair; HANGSYNTH32 pair; ASSETS32 pair;
ASSETS33 pair; HEALTH53 pair; TMPIMAGE20 pair; TMPIMAGE21 pair;
STOCKSESS3 pair; PITGATE2 pair; SHAFIX50 audit.
Absent at STEP0 (not in tree tokens): STATUS37, RELEASE29,
HANGSYNTH33, PHONEREADY2 lane files.
SHAFIX50 candidate `scripts/test-hangsynth30.py`: tracked and
unmodified vs HEAD at STEP0 (working-tree hash ==
`bbca2ea9bd060a8e30c29ba02b4dbc52730fc355` == HEAD blob), so not
derived and excluded. Plus `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` (ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(diff-only), and present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push117-step0.log`,
`logs/phase-push117-pre.log`).

All 12 whitelist paths present on disk before staging (187818 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 187818 B. Actual staged/commit diff:
12 files / 187818 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push117-pre.log`).

## Commit / remote proof

- Parent (STEP0): `d70d53af101727418b31ff8ac7774d4b31f17714`
- Commit: `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`
- Subject: `work: push116 record, status35, health51 clean, assets30 rebound, hangsynth31, stocksess2`
- Author/date (git show): NoNameBuilder, Sat Dec 12 02:49:50 2026 +0200
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 3022 insertions(+)
  (`logs/phase-push117-pre.log`, `logs/phase-push117-commit.log`).
- Push (no-force): `d70d53a..3d2d196 main -> main`, rc0
  (`logs/phase-push117-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 3022 insertions(+). Mismatch: none.

## Exclusions held

Absent from 3d2d196 diff: RELEASE28/HANGSYNTH32/ASSETS32/ASSETS33/
HEALTH53/TMPIMAGE20/TMPIMAGE21/STOCKSESS3/PITGATE2/SHAFIX50 lane files,
`scripts/test-hangsynth30.py`, `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH117):
`config/a71.env`, RELEASE28/HANGSYNTH32/ASSETS32/ASSETS33/HEALTH53/
TMPIMAGE20/TMPIMAGE21/STOCKSESS3/PITGATE2/SHAFIX50 lane files,
`vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair and HOLDs are tracked in tree, excluded from diff
only; legacy `logs/**` files are tracked in tree, excluded from
diff only; `scripts/test-hangsynth30.py` is tracked in tree,
excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push117.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d70d53a/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions PUSH116/STATUS35/HEALTH51/ASSETS30/
  HANGSYNTH31/STOCKSESS2 pairs in diff,
  `scripts/test-hangsynth30.py` NOT in diff and blob unchanged,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, RELEASE28/HANGSYNTH32/ASSETS32/ASSETS33/HEALTH53/
  TMPIMAGE20/TMPIMAGE21/STOCKSESS3/PITGATE2/SHAFIX50 NOT in diff and
  NOT in tree; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 187818 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push117-harness.log`).
- Seed: `python3 scripts/test-push117.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push117-seed.log`).
- Post-cleanup rerun: `logs/phase-push117-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push117/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push117-cleanup.log`).
Deliverables only: `PUSH117-AUDIT.md`, `scripts/test-push117.py`,
`logs/phase-push117-*.log`.
