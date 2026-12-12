# PUSH99-AUDIT — commit+push 13-file bundle since 6c2731a4 (push99)

Lane PUSH99 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push99/`, removed at end). This file +
`scripts/test-push99.py` are uncommitted deliverables (next batch);
`logs/phase-push99-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (13 derived, 228985B)

STEP0 HEAD actual: `6c2731a4b0c413f01c3b792b55fae87614217a1f`
(expected `6c2731a4b0c413f01c3b792b55fae87614217a1f`; match, no STOP).
Candidates present on disk: all 13. Of those, 12 absent-in-HEAD and
1 modified tracked (`TEST-GUIDE.md`), so derived whitelist =
present-on-disk AND (absent-or-modified vs HEAD) = 13, hash-stable
over 5s at STEP0 freeze (`logs/phase-push99-step0.log`).
Unambiguous. Derived count explicitly: 13.

Derived list (STEP0 actual, embedded in harness):

- `PUSH98-AUDIT.md`, `scripts/test-push98.py`
- `GUIDE39-AUDIT.md`, `scripts/test-guide39.py`, `TEST-GUIDE.md`
- `STATUS21-AUDIT.md`, `scripts/test-status21.py`
- `RELEASE17-AUDIT.md`, `scripts/test-release17.py`
- `acpi/HANGSYNTH19-AUDIT.md`, `scripts/test-hangsynth19.py`
- `HEALTH31-AUDIT.md`, `scripts/test-health31.py`

Hard-excluded lane files present at STEP0 (actual, left
uncommitted): `SHAFIX46-AUDIT.md` (no `scripts/test-shafix46.py`
at STEP0) plus modified tracked `scripts/test-safety1.py`
(in flight, PUSH100); `ASSETS11-AUDIT.md`,
`scripts/test-assets11.py`; `acpi/HANGSYNTH20-AUDIT.md`,
`scripts/test-hangsynth20.py`; `WEBPIT3-AUDIT.md` only (no
`scripts/test-webpit3.py` at STEP0); `HEALTH32-AUDIT.md`,
`scripts/test-health32.py`; no `RELEASE18-AUDIT.md` at STEP0
(`scripts/test-release18.py` appeared later during lane, left
uncommitted). Plus `acpi/ASSERTSCAN-AUDIT.md` (ASSERTSCAN HOLD,
modified tracked, diff-only) and HOLDs
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`
(modified tracked, diff-only), and present-but-excluded
`config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push99-step0.log`,
`logs/phase-push99-pre.log`).

All 13 whitelist paths present on disk before staging (228985 B
total ≤1MiB; staged blobs == disk sha256 all match STEP0).
Count: 13/13 present / 228985 B. Actual staged/commit diff:
13 files / 228985 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push99-pre.log`).

## Commit / remote proof

- Parent (STEP0): `6c2731a4b0c413f01c3b792b55fae87614217a1f`
- Commit: `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`
- Subject: `work: guide39 webpit arithmetic in TEST-GUIDE, status21, release17, hangsynth19, health31 clean`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:05:03+02:00
- Stage: `git add --sparse -- <13 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 13 files changed, 3071 insertions(+)
  (`logs/phase-push99-pre.log`, `logs/phase-push99-commit.log`).
- Push (no-force): `6c2731a..4a55e37 main -> main`, rc0
  (`logs/phase-push99-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (13 — actual `git show`, == derived whitelist)

`git show --name-only 4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` and
parent diff both list exactly the 13 derived whitelist paths above.
Stat: 13 files, 3071 insertions(+). Mismatch: none.

## Exclusions held

Absent from 4a55e37d diff: SHAFIX46 pair + `scripts/test-safety1.py`
edit, ASSETS11/RELEASE18/HANGSYNTH20/WEBPIT3/HEALTH32 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH99):
`config/a71.env`, SHAFIX46/ASSETS11/RELEASE18/HANGSYNTH20/WEBPIT3/
HEALTH32 lane files above, `vendor/**`, `out/**`, `tmp/**`
(`acpi/ASSERTSCAN-AUDIT.md`, HOLDs, `scripts/test-safety1.py` and
legacy `logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push99.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 6c2731a4/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 13/13 in commit+HEAD tree; show == diff == expected 13
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, SHAFIX46/`scripts/test-safety1.py` NOT in diff and
  SHAFIX46/ASSETS11 NOT in tree, ASSETS11/RELEASE18/HANGSYNTH20/
  WEBPIT3/HEALTH32 NOT in diff, PUSH98/GUIDE39(+`TEST-GUIDE.md`)/
  STATUS21/RELEASE17/HANGSYNTH19/HEALTH31 pairs in diff; exclusions
  absent (tree + diff); commit blobs ≤1MiB (total 228985 B);
  remote==HEAD via ls-remote → OVERALL PASS rc0, 32 PASS
  (`logs/phase-push99-harness.log`).
- Seed: `python3 scripts/test-push99.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push99-seed.log`).
- Post-cleanup rerun: `logs/phase-push99-harness-postcleanup.log`
  PASS rc0, 32 PASS.

## Cleanup

Scratch `tmp/phase-push99/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push99-cleanup.log`).
Deliverables only: `PUSH99-AUDIT.md`, `scripts/test-push99.py`,
`logs/phase-push99-*.log`.
