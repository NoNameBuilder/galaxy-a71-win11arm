# PUSH116-AUDIT — commit+push 15-file bundle since 77aab12 (push116)

Lane PUSH116 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push116/`, removed at end). This file +
`scripts/test-push116.py` are uncommitted deliverables (next batch);
`logs/phase-push116-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (15 derived final, 203738B)

STEP0 HEAD actual: `77aab12020539101096e68872dcdd302ceebc2d6`
(expected `77aab12020539101096e68872dcdd302ceebc2d6`; match, no STOP).
Candidates present on disk: all 15 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 15 (`logs/phase-push116-step0.log`).
14 were absent at HEAD and `STOCK-READY.md` was modified vs HEAD, so
all 15 are derived; none excluded as already-at-HEAD-unmodified.
Final derived whitelist = 15 (prompt expected ~14; actual 15,
unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH115-AUDIT.md`, `scripts/test-push115.py`
- `GUIDE43-AUDIT.md`, `scripts/test-guide43.py`
- `STOCK-READY.md`
- `WEBSTOCK2-AUDIT.md`, `scripts/test-webstock2.py`
- `RELEASE27-AUDIT.md`, `scripts/test-release27.py`
- `HEALTH50-AUDIT.md`, `scripts/test-health50.py`
- `acpi/HANGSYNTH30-AUDIT.md`, `scripts/test-hangsynth30.py`
- `ASSETS29-AUDIT.md`, `scripts/test-assets29.py`

Hard-excluded lane files present at STEP0 (actual step0 inspection,
left uncommitted): STATUS36 pair; RELEASE28 pair; HANGSYNTH31 pair;
HANGSYNTH32 pair; ASSETS30 pair; ASSETS31 pair; ASSETS32 pair;
HEALTH52 pair; TMPIMAGE19 pair; TMPIMAGE20 pair; STOCKSESS2 pair;
STOCKSESS3 pair. Also present but not candidates: HEALTH51,
STATUS35 and TMPIMAGE18 pairs, left uncommitted and excluded by the
exact diff==whitelist check.
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push116-step0.log`,
`logs/phase-push116-pre.log`).

All 15 whitelist paths present on disk before staging (203738 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 15/15 present / 203738 B. Actual staged/commit diff:
15 files / 203738 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push116-pre.log`).

## Commit / remote proof

- Parent (STEP0): `77aab12020539101096e68872dcdd302ceebc2d6`
- Commit: `d70d53af101727418b31ff8ac7774d4b31f17714`
- Subject: `work: guide43 CP/CSC supply fold, webstock2 supply-found, release27, health50 clean, hangsynth30, push115 record`
- Author/date (git show): NoNameBuilder, Sat Dec 12 02:47:10 2026 +0200
- Stage: `git add --sparse -- <15 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 15 files changed, 3247 insertions(+),
  1 deletion(-) (`logs/phase-push116-pre.log`,
  `logs/phase-push116-commit.log`).
- Push (no-force): `77aab12..d70d53a main -> main`, rc0
  (`logs/phase-push116-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `d70d53af101727418b31ff8ac7774d4b31f17714 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (15 — actual `git show`, == derived whitelist)

`git show --name-only d70d53af101727418b31ff8ac7774d4b31f17714` and
parent diff both list exactly the 15 derived whitelist paths above.
Stat: 15 files, 3247 insertions(+), 1 deletion(-). Mismatch: none.

## Exclusions held

Absent from d70d53a diff: STATUS36/RELEASE28/HANGSYNTH31/
HANGSYNTH32/ASSETS30/ASSETS31/ASSETS32/HEALTH52/TMPIMAGE19/
TMPIMAGE20/STOCKSESS2/STOCKSESS3 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH116):
`config/a71.env`, STATUS36/RELEASE28/HANGSYNTH31/HANGSYNTH32/
ASSETS30/ASSETS31/ASSETS32/HEALTH52/TMPIMAGE19/TMPIMAGE20/
STOCKSESS2/STOCKSESS3 lane files, `vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair and HOLDs are tracked in tree, excluded from diff
only; legacy `logs/**` files are tracked in tree, excluded from
diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push116.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 77aab12/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 15/15 in commit+HEAD tree; show == diff == expected 15
  exactly; assertions PUSH115/GUIDE43/WEBSTOCK2/RELEASE27/HEALTH50/
  HANGSYNTH30/ASSETS29 pairs and STOCK-READY in diff,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, STATUS36/RELEASE28/HANGSYNTH31/HANGSYNTH32/ASSETS30/
  ASSETS31/ASSETS32/HEALTH52/TMPIMAGE19/TMPIMAGE20/STOCKSESS2/
  STOCKSESS3 NOT in diff and NOT in tree;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 203738 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push116-harness.log`).
- Seed: `python3 scripts/test-push116.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push116-seed.log`).
- Post-cleanup rerun: `logs/phase-push116-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push116/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push116-cleanup.log`).
Deliverables only: `PUSH116-AUDIT.md`, `scripts/test-push116.py`,
`logs/phase-push116-*.log`.
