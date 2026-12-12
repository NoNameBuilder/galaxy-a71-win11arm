# PUSH118-AUDIT — commit+push 11-file bundle since 3d2d196 (push118)

Lane PUSH118 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push118/`, removed at end). This file +
`scripts/test-push118.py` are uncommitted deliverables (next batch);
`logs/phase-push118-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (11 derived final, 149421B)

STEP0 HEAD actual: `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`
(expected same; match, no STOP).
Candidates present on disk: all 12 named. Candidate filter (present AND
absent-or-modified vs HEAD) = 11 (`logs/phase-push118-step0.log`).
11 were absent at HEAD, so derived; `scripts/test-hangsynth30.py`
tracked unmodified vs HEAD, excluded. Prompt expected ~12; actual 11,
unambiguous.

Derived list (STEP0 actual, embedded in harness):

- `PUSH117-AUDIT.md`, `scripts/test-push117.py`
- `STATUS36-AUDIT.md`, `scripts/test-status36.py`
- `SHAFIX50-AUDIT.md`
- `HEALTH52-AUDIT.md`, `scripts/test-health52.py`
- `ASSETS31-AUDIT.md`, `scripts/test-assets31.py`
- `TMPIMAGE19-AUDIT.md`, `scripts/test-tmpimage19.py`

Hard-excluded lane files present at STEP0 (actual, left uncommitted):
RELEASE29 pair; HANGSYNTH32 pair; HANGSYNTH33 pair; ASSETS33 pair;
ASSETS34 pair; HEALTH54 pair; TMPIMAGE21 pair; TMPIMAGE22 pair;
PITGATE2 pair; PHONEREADY2 pair.
Absent at STEP0 (not in tree tokens): STATUS38 lane files.
SHAFIX50 candidate `scripts/test-hangsynth30.py`: tracked, working
hash `8be7b1e034c3bd0ef4ebf1f4423ba1605f03846b747e5011edf6d5696371c892`
== HEAD blob, unmodified, so not derived and excluded (audit only in).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (diff-only), and present-but-excluded
`config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push118-step0.log`,
`logs/phase-push118-pre.log`).

All 11 whitelist paths present before staging (149421 B total ≤1MiB;
staged list == derived, no excluded staged). Count: 11/11 present /
149421 B. Actual staged/commit diff: 11 files / 149421 B blob total.
No STOP on size/excluded-staged (`logs/phase-push118-pre.log`).

## Commit / remote proof

- Parent (STEP0): `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`
- Commit: `6623a28dc3429570888c9027a68548c1d25acddb`
- Subject: `work: push117 record, status36, shafix50 hangsynth30 fix, health52 race noted, assets31, tmpimage19`
- Author/date (git show): NoNameBuilder, Sat Dec 12 02:51:44 2026 +0200
- Stage: `git add --sparse -- <11 derived whitelist paths>` only
  (never -A/force); staged set verified == derived, no excluded
  staged, 11 files changed, 2688 insertions(+)
  (`logs/phase-push118-pre.log`, `logs/phase-push118-commit.log`).
- Push (no-force): `3d2d196..6623a28 main -> main`, rc0
  (`logs/phase-push118-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `6623a28dc3429570888c9027a68548c1d25acddb HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (11 — actual `git show`, == derived whitelist)

`git show --name-only 6623a28dc3429570888c9027a68548c1d25acddb` and
parent diff both list exactly the 11 derived whitelist paths above.
Stat: 11 files, 2688 insertions(+). Mismatch: none.

## Exclusions held

Absent from 6623a28 diff: RELEASE29/HANGSYNTH32/HANGSYNTH33/ASSETS33/
ASSETS34/HEALTH54/TMPIMAGE21/TMPIMAGE22/PITGATE2/PHONEREADY2/
STATUS38 lane files, `scripts/test-hangsynth30.py`,
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH118):
`config/a71.env`, RELEASE29/HANGSYNTH32/HANGSYNTH33/ASSETS33/ASSETS34/
HEALTH54/TMPIMAGE21/TMPIMAGE22/PITGATE2/PHONEREADY2 lane files,
`vendor/**`, `out/**`, `tmp/**` (ASSERTSCAN pair/HOLDs/hangsynth30
tracked in tree, diff-only; legacy `logs/**` tracked, diff-only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push118.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 3d2d196/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist (embedded STEP0 actual) 11/11 in
  commit+HEAD tree; show == diff == expected 11 exactly; assertions
  PUSH117/STATUS36/HEALTH52/ASSETS31/TMPIMAGE19 pairs in diff,
  SHAFIX50 audit in diff only, `scripts/test-hangsynth30.py` NOT in
  diff and blob unchanged, ASSERTSCAN+HOLDs NOT in diff,
  RELEASE29/HANGSYNTH32/HANGSYNTH33/ASSETS33/ASSETS34/HEALTH54/
  TMPIMAGE21/TMPIMAGE22/PITGATE2/PHONEREADY2 NOT in diff and NOT in
  tree; exclusions absent (tree+diff); commit blobs ≤1MiB (149421 B);
  remote==HEAD → OVERALL PASS rc0 (`logs/phase-push118-harness.log`).
- Seed: `python3 scripts/test-push118.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push118-seed.log`).
- Post-cleanup rerun: `logs/phase-push118-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push118/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push118-cleanup.log`).
Deliverables only: `PUSH118-AUDIT.md`, `scripts/test-push118.py`,
`logs/phase-push118-*.log`.
