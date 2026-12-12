# PUSH108-AUDIT — commit+push 12-file bundle since 049529e9 (push108)

Lane PUSH108 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push108/`, removed at end). This file +
`scripts/test-push108.py` are uncommitted deliverables (next batch);
`logs/phase-push108-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 derived final, 132945B)

STEP0 HEAD actual: `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
(expected `049529e9523938a8b7847abbaa2f2c5e4d8ab500`; match, no STOP).
Candidates present on disk: all 12. Candidate filter (present AND
absent-or-modified vs HEAD) = 12 (`logs/phase-push108-step0.log`):
all 12 untracked new files. Final derived whitelist = 12
(prompt expected ~12; actual 12, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH107-AUDIT.md`, `scripts/test-push107.py`
- `STATUS28-AUDIT.md`, `scripts/test-status28.py`
- `HEALTH41-AUDIT.md`, `scripts/test-health41.py`
- `HEALTH42-AUDIT.md`, `scripts/test-health42.py`
- `DEVSESS1-AUDIT.md`, `scripts/test-devsess1.py`
- `ASSETS17-AUDIT.md`, `scripts/test-assets17.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): RELEASE23 (`RELEASE23-AUDIT.md` present at
STEP0 scan); HANGSYNTH25 pair (`acpi/HANGSYNTH25-AUDIT.md`,
`scripts/test-hangsynth25.py`); HANGSYNTH26 (`acpi/HANGSYNTH26-AUDIT.md`
present at STEP0 scan); STOCKZIP1 pair (`STOCKZIP1-AUDIT.md`,
`scripts/test-stockzip1.py`); ASSETS20 pair (`ASSETS20-AUDIT.md`,
`scripts/test-assets20.py`); ASSETS21 pair (`ASSETS21-AUDIT.md`,
`scripts/test-assets21.py`); HEALTH43 pair (`HEALTH43-AUDIT.md`,
`scripts/test-health43.py`). STATUS29 absent at STEP0 (no
audit/script on disk, not in token list).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push108-step0.log`,
`logs/phase-push108-pre.log`).

All 12 whitelist paths present on disk before staging (132945 B
total ≤1MiB; staged list == derived whitelist set, no excluded staged).
Count: 12/12 present / 132945 B. Actual staged/commit diff:
12 files / 132945 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push108-pre.log`).

## Commit / remote proof

- Parent (STEP0): `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
- Commit: `a44c0df1e006649f9793c61c4b75dedd2299fe07`
- Subject: `work: status28, health41/42 clean, devsess1 sequence spec, assets17, push107 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:28:10+02:00
- Stage: `git add --sparse -- <12 derived whitelist paths>` only
  (never -A/force); staged set verified == derived whitelist set,
  no excluded staged, 12 files changed, 2499 insertions(+)
  (`logs/phase-push108-pre.log`, `logs/phase-push108-commit.log`).
- Push (no-force): `049529e..a44c0df main -> main`, rc0
  (`logs/phase-push108-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `a44c0df1e006649f9793c61c4b75dedd2299fe07 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == derived whitelist)

`git show --name-only a44c0df1e006649f9793c61c4b75dedd2299fe07` and
parent diff both list exactly the 12 derived whitelist paths above.
Stat: 12 files, 2499 insertions(+). Mismatch: none.

## Exclusions held

Absent from a44c0df1 diff: RELEASE23/HANGSYNTH25/HANGSYNTH26/
STOCKZIP1/ASSETS20/ASSETS21/HEALTH43 lane files present at STEP0
(actual list above; STATUS29 absent at STEP0),
`acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH108):
`config/a71.env`, RELEASE23/HANGSYNTH25/HANGSYNTH26/STOCKZIP1/
ASSETS20/ASSETS21/HEALTH43 lane files, `vendor/**`, `out/**`, `tmp/**`
(ASSERTSCAN pair, HOLDs and legacy `logs/**` files are tracked in
tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push108.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 049529e9/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 12/12 in commit+HEAD tree; show == diff == expected 12
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`) NOT
  in diff, RELEASE23/HANGSYNTH25/HANGSYNTH26/STOCKZIP1/ASSETS20/
  ASSETS21/HEALTH43 NOT in diff and present-at-STEP0 lanes NOT in tree,
  PUSH107/STATUS28/HEALTH41/HEALTH42/DEVSESS1/ASSETS17 pairs in diff;
  exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 132945 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0
  (`logs/phase-push108-harness.log`).
- Seed: `python3 scripts/test-push108.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push108-seed.log`).
- Post-cleanup rerun: `logs/phase-push108-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push108/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push108-cleanup.log`).
Deliverables only: `PUSH108-AUDIT.md`, `scripts/test-push108.py`,
`logs/phase-push108-*.log`.
