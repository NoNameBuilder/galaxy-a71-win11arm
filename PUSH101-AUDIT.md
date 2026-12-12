# PUSH101-AUDIT — commit+push 8-file bundle since 4957a0e2 (push101)

Lane PUSH101 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push101/`, removed at end). This file +
`scripts/test-push101.py` are uncommitted deliverables (next batch);
`logs/phase-push101-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (8 derived, 113738B)

STEP0 HEAD actual: `4957a0e296c01e4cf7a63f2428174331b262ce6c`
(expected `4957a0e296c01e4cf7a63f2428174331b262ce6c`; match, no STOP).
Candidates present on disk: all 10. Of those, 8 absent-in-HEAD and
2 tracked-unmodified (`WEBPIT1-AUDIT.md`, `scripts/test-webpit1.py`,
already in HEAD), so derived whitelist =
present-on-disk AND (absent-or-modified vs HEAD) = 8
(`logs/phase-push101-step0.log`). Unambiguous. Derived count: 8.

Derived list (STEP0 actual, embedded in harness):

- `PUSH100-AUDIT.md`, `scripts/test-push100.py`
- `acpi/HANGSYNTH20-AUDIT.md`, `scripts/test-hangsynth20.py`
- `STATUS22-AUDIT.md`, `scripts/test-status22.py`
- `HEALTH34-AUDIT.md`, `scripts/test-health34.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): `GUIDE40-AUDIT.md`, `scripts/test-guide40.py` +
modified tracked `TEST-GUIDE.md` (editing in flight, PUSH102);
`STATUS23-AUDIT.md`, `scripts/test-status23.py`;
`RELEASE19-AUDIT.md`, `scripts/test-release19.py`;
`acpi/HANGSYNTH21-AUDIT.md`, `scripts/test-hangsynth21.py`;
`HEALTH35-AUDIT.md`, `scripts/test-health35.py`;
`TMPIMAGE9-AUDIT.md`, `scripts/test-tmpimage9.py`;
`ASSETS12-AUDIT.md`, `scripts/test-assets12.py`. Plus
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` (ASSERTSCAN
HOLD, diff-only) and HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push101-step0.log`,
`logs/phase-push101-pre.log`).

All 8 whitelist paths present on disk before staging (113738 B
total ≤1MiB; sha256 re-verified vs STEP0; staged list == derived
whitelist, no excluded staged).
Count: 8/8 present / 113738 B. Actual staged/commit diff:
8 files / 113738 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push101-pre.log`).

## Commit / remote proof

- Parent (STEP0): `4957a0e296c01e4cf7a63f2428174331b262ce6c`
- Commit: `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`
- Subject: `work: webpit1 exact PIT, hangsynth20, status22, health34 clean, push100 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:09:28+02:00
- Stage: `git add --sparse -- <8 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 8 files changed, 1904 insertions(+)
  (`logs/phase-push101-pre.log`, `logs/phase-push101-commit.log`).
- Push (no-force): `4957a0e..c33cb63 main -> main`, rc0
  (`logs/phase-push101-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (8 — actual `git show`, == derived whitelist)

`git show --name-only c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` and
parent diff both list exactly the 8 derived whitelist paths above.
Stat: 8 files, 1904 insertions(+). Mismatch: none. WEBPIT1 pair
already in parent HEAD tree, absent from this diff (not derived).

## Exclusions held

Absent from c33cb634 diff: GUIDE40 pair + `TEST-GUIDE.md`,
STATUS23/RELEASE19/HANGSYNTH21/HEALTH35/TMPIMAGE9/ASSETS12 lane
files, `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and
HOLDs (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH101):
`config/a71.env`, GUIDE40/STATUS23/RELEASE19/HANGSYNTH21/HEALTH35/
TMPIMAGE9/ASSETS12 lane files above, `vendor/**`, `out/**`, `tmp/**`
(`TEST-GUIDE.md`, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy
`logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push101.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 4957a0e2/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 8/8 in commit+HEAD tree; show == diff == expected 8
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md`,
  `TEST-GUIDE.md`+GUIDE40 and HOLDs (`scripts/fd-build-windows9.sh`/
  `scripts/test-winpe-image.py`) NOT in diff, STATUS23/RELEASE19/
  HANGSYNTH21/HEALTH35/TMPIMAGE9/ASSETS12/GUIDE40 NOT in diff and
  NOT in tree, PUSH100/HANGSYNTH20/STATUS22/HEALTH34 pairs in diff,
  WEBPIT1 pair in tree not in diff; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 113738 B); remote==HEAD via ls-remote
  → OVERALL PASS rc0, 36 PASS (`logs/phase-push101-harness.log`).
- Seed: `python3 scripts/test-push101.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push101-seed.log`).
- Post-cleanup rerun: `logs/phase-push101-harness-postcleanup.log`
  PASS rc0, 36 PASS.

## Cleanup

Scratch `tmp/phase-push101/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push101-cleanup.log`).
Deliverables only: `PUSH101-AUDIT.md`, `scripts/test-push101.py`,
`logs/phase-push101-*.log`.
