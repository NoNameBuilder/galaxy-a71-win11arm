# PUSH103-AUDIT — commit+push 8-file bundle since a26d8dfe (push103)

Lane PUSH103 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push103/`, removed at end). This file +
`scripts/test-push103.py` are uncommitted deliverables (next batch);
`logs/phase-push103-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (8 derived final, 96242B)

STEP0 HEAD actual: `a26d8dfe18f47f12c175bfd148b911990c722da1`
(expected `a26d8dfe18f47f12c175bfd148b911990c722da1`; match, no STOP).
Candidates present on disk: all 10. Candidate filter (present AND
absent-or-modified vs HEAD) = 9 (`logs/phase-push103-step0.log`):
8 untracked pairs below plus `scripts/test-safety1.py` (modified
tracked). `SHAFIX46-AUDIT.md` is tracked clean in HEAD (not
derived). Final derived whitelist = 9 minus hard-excluded
`scripts/test-safety1.py`: its on-disk diff is the SHAFIX47
census204 edit (SHAFIX47-AUDIT in flight, PUSH104), so it is
hard-excluded despite passing the candidate filter. Final count: 8.
Unambiguous (subject names exactly these 4 lanes).

Derived list (STEP0 actual, embedded in harness):

- `PUSH102-AUDIT.md`, `scripts/test-push102.py`
- `STATUS24-AUDIT.md`, `scripts/test-status24.py`
- `HEALTH36-AUDIT.md`, `scripts/test-health36.py`
- `ASSETS13-AUDIT.md`, `scripts/test-assets13.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): STATUS25 pair; RELEASE20 pair;
`acpi/HANGSYNTH21-AUDIT.md`, `scripts/test-hangsynth21.py`;
`acpi/HANGSYNTH22-AUDIT.md`, `scripts/test-hangsynth22.py`;
SHAFIX47 pair (`SHAFIX47-AUDIT.md` present, its edited
`scripts/test-safety1.py` modified tracked) and
`scripts/test-guide39.py` (modified tracked, SHAFIX47 refresh;
PUSH104); SHAFIX48 pair absent on disk at STEP0. Plus
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only),
other modified tracked (`scripts/test-hangsynth20.py`,
`scripts/test-status22.py`, left untouched), and present-but-
excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push103-step0.log`,
`logs/phase-push103-pre.log`).

All 8 whitelist paths present on disk before staging (96242 B
total ≤1MiB; sha256 re-verified vs STEP0; staged list == derived
whitelist, no excluded staged).
Count: 8/8 present / 96242 B. Actual staged/commit diff:
8 files / 96242 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push103-pre.log`).

## Commit / remote proof

- Parent (STEP0): `a26d8dfe18f47f12c175bfd148b911990c722da1`
- Commit: `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
- Subject: `work: status24, health36 guide40 edges, assets13, push102 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:15:06+02:00
- Stage: `git add --sparse -- <8 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 8 files changed, 1727 insertions(+)
  (`logs/phase-push103-pre.log`,
  `logs/phase-push103-commit.log`).
- Push (no-force): `a26d8df..bf52108 main -> main`, rc0
  (`logs/phase-push103-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (8 — actual `git show`, == derived whitelist)

`git show --name-only bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` and
parent diff both list exactly the 8 derived whitelist paths above.
Stat: 8 files, 1727 insertions(+). Mismatch: none.

## Exclusions held

Absent from bf52108b diff: SHAFIX47/48 audits and edited scripts
(`scripts/test-safety1.py`, `scripts/test-guide39.py`),
STATUS25/RELEASE20/HANGSYNTH21/HANGSYNTH22 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH103):
`config/a71.env`, STATUS25/RELEASE20/HANGSYNTH21/HANGSYNTH22/
SHAFIX47 lane files above, `vendor/**`, `out/**`, `tmp/**`
(GUIDE39/SAFETY1 pairs, `acpi/ASSERTSCAN-AUDIT.md`, HOLDs and
legacy `logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push103.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent a26d8dfe/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 8/8 in commit+HEAD tree; show == diff == expected 8
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py`, SHAFIX47/48/safety1/guide39 and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, STATUS25/RELEASE20/HANGSYNTH21/HANGSYNTH22/SHAFIX47
  NOT in diff and NOT in tree, PUSH102/STATUS24/HEALTH36/ASSETS13
  pairs in diff; exclusions absent (tree + diff); commit blobs
  ≤1MiB (total 96242 B); remote==HEAD via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push103-harness.log`).
- Seed: `python3 scripts/test-push103.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push103-seed.log`).
- Post-cleanup rerun: `logs/phase-push103-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push103/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push103-cleanup.log`).
Deliverables only: `PUSH103-AUDIT.md`, `scripts/test-push103.py`,
`logs/phase-push103-*.log`.
