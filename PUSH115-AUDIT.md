# PUSH115-AUDIT — commit+push 12-file bundle since 89853522 (push115)

Lane PUSH115 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push115/`, removed at end). This file +
`scripts/test-push115.py` are uncommitted deliverables (next batch);
`logs/phase-push115-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 186893B)

STEP0 HEAD actual: `89853522153b77d73100e099cfa066f9b43da329`
(expected `89853522153b77d73100e099cfa066f9b43da329`; match, no STOP).
Candidates present on disk: all 12 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push115-step0.log`).
All 12 were absent at HEAD, so all 12 are derived; none excluded as
already-at-HEAD-unmodified. Final derived whitelist = 12
(prompt expected ~12; actual 12, unambiguous). WEBSTOCK2 pair present
on disk but not in STEP0 candidate list/commit subject, so excluded.

Derived list (STEP0 actual, embedded in harness):

- `PUSH114-AUDIT.md`, `scripts/test-push114.py`
- `RELEASE26-AUDIT.md`, `scripts/test-release26.py`
- `STOCKSESS1-AUDIT.md`, `scripts/test-stocksess1.py`
- `acpi/HANGSYNTH29-AUDIT.md`, `scripts/test-hangsynth29.py`
- `ASSETS27-AUDIT.md`, `scripts/test-assets27.py`
- `TMPIMAGE15-AUDIT.md`, `scripts/test-tmpimage15.py`

Hard-excluded lane files present at STEP0 (actual step0 inspection,
left uncommitted): GUIDE43 script (`scripts/test-guide43.py`, audit
absent); `STOCK-READY.md` (tracked, diff-only); STATUS35 pair;
RELEASE27 pair; HANGSYNTH30 pair; HANGSYNTH31 audit
(`acpi/HANGSYNTH31-AUDIT.md`, script absent); ASSETS29 pair;
ASSETS30 pair; HEALTH51 pair; TMPIMAGE18 pair; STOCKSESS2 pair;
WEBSTOCK2 pair. RELEASE28/HEALTH52/TMPIMAGE19 lane files absent at
STEP0, so not embedded as excluded tree tokens (covered by
diff-token check).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push115-step0.log`,
`logs/phase-push115-pre.log`).

All 12 whitelist paths present on disk before staging (186893 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 186893 B. Actual staged/commit diff:
12 files / 186893 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push115-pre.log`).

## Commit / remote proof

- Parent (STEP0): `89853522153b77d73100e099cfa066f9b43da329`
- Commit: `77aab12020539101096e68872dcdd302ceebc2d6`
- Subject: `work: push114 record, release26, stocksess1, hangsynth29 devsess2, assets27, tmpimage15`
- Author/date (git show): NoNameBuilder, 2026-12-12 02:44:06 +0200
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 3001 insertions(+)
  (`logs/phase-push115-pre.log`, `logs/phase-push115-commit.log`).
- Push (no-force): `8985352..77aab12 main -> main`, rc0
  (`logs/phase-push115-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `77aab12020539101096e68872dcdd302ceebc2d6 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only 77aab12020539101096e68872dcdd302ceebc2d6` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 3001 insertions(+). Mismatch: none.

## Exclusions held

Absent from 77aab120 diff: GUIDE43/STOCK-READY/STATUS35/RELEASE27/
RELEASE28/HANGSYNTH30/HANGSYNTH31/ASSETS29/ASSETS30/HEALTH51/
HEALTH52/TMPIMAGE18/TMPIMAGE19/STOCKSESS2/WEBSTOCK2 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH115):
`config/a71.env`, GUIDE43/STATUS35/RELEASE27/HANGSYNTH30/
HANGSYNTH31/ASSETS29/ASSETS30/HEALTH51/TMPIMAGE18/STOCKSESS2/
WEBSTOCK2 lane files, `vendor/**`, `out/**`, `tmp/**` (ASSERTSCAN
pair, HOLDs, `STOCK-READY.md` and legacy `logs/**` files are tracked
in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push115.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 89853522/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions PUSH114/RELEASE26/STOCKSESS1/HANGSYNTH29/
  ASSETS27/TMPIMAGE15 pairs in diff,
  `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`), and
  STOCK-READY/GUIDE43/RELEASE28/HEALTH52/TMPIMAGE19 NOT in diff,
  GUIDE43/STATUS35/RELEASE27/HANGSYNTH30/HANGSYNTH31/ASSETS29/
  ASSETS30/HEALTH51/TMPIMAGE18/STOCKSESS2/WEBSTOCK2 NOT in diff and
  present-at-STEP0 lanes NOT in tree;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 186893 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push115-harness.log`).
- Seed: `python3 scripts/test-push115.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push115-seed.log`).
- Post-cleanup rerun: `logs/phase-push115-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push115/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push115-cleanup.log`).
Deliverables only: `PUSH115-AUDIT.md`, `scripts/test-push115.py`,
`logs/phase-push115-*.log`.
