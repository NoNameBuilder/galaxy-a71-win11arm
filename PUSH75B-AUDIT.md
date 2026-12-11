# PUSH75B-AUDIT — commit+push 13-file bundle since 75489cfd (push75b)

Lane PUSH75B (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push75b/`, removed at end). This file +
`scripts/test-push75b.py` are uncommitted deliverables (next batch);
`logs/phase-push75b-*.log` are evidence, never staged. Successor to
stopped PUSH75.

## STEP0 recount + pre-guard (13 present, 96512B)

Pre-guard HEAD == `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c` verified
before staging; remote `ls-remote origin HEAD` matched it
(`logs/phase-push75b-pre.log`).

PUSH75 sibling STOP artifacts on disk: none. `PUSH75-AUDIT.md`,
`scripts/test-push75.py` and `logs/phase-push75-*.log` all absent
(`find -iname '*push75*'` empty apart from this lane's own files).
Prestage quote "13/15 96512B" therefore resolves unambiguously to the
13-file base whitelist (the optional PUSH75-STOP pair is not on disk,
so max-15 is not reached). Recount is not ambiguous: 13/13 present.

All 13 whitelist paths present on disk before staging (96,512 B
total ≤1MiB; `scripts/test-safety1.py` unstaged-modified vs HEAD,
other 12 untracked-present):

- PUSH74 pair: `PUSH74-AUDIT.md`, `scripts/test-push74.py`
- FEEDDECIDE pair: `FEEDDECIDE-AUDIT.md`, `scripts/test-feeddecide.py`
- HANGSYNTH8 pair: `acpi/HANGSYNTH8-AUDIT.md`, `scripts/test-hangsynth8.py`
- RELEASE4 pair: `RELEASE4-AUDIT.md`, `scripts/test-release4.py`
- SHAFIX32 record + safety/stockready: `SHAFIX32-AUDIT.md`,
  `scripts/test-safety1.py`, `scripts/test-stockready.py`
- HEALTH8 pair: `HEALTH8-AUDIT.md`, `scripts/test-health8.py`

Count: 13/13 present / 96,512 B. Actual staged/commit diff: 13 files /
96,512 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push75b-pre.log`, `logs/phase-push75b-staged.log`).

## Commit / remote proof

- Parent: `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`
- Commit: `60420237502ef9c4d2612994a6a9f87a0f6368fd`
- Subject: `work: feeddecide, hangsynth8, release4, safety1/stockready fixes, health8, push74 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:22:28 +0200
- Stage: `git add --sparse -- <13 whitelist paths>` only (never -A);
  staged list verified == 13 whitelist paths, no excluded staged,
  13 files changed, 1700 insertions(+), 24 deletions
  (`logs/phase-push75b-pre.log`, `logs/phase-push75b-staged.log`,
  `logs/phase-push75b-commit.log`).
- Push (no-force): `75489cf..6042023 main -> main`, rc0
  (`logs/phase-push75b-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `60420237502ef9c4d2612994a6a9f87a0f6368fd HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (13 — actual `git show`, == whitelist)

`git show --name-only 60420237502ef9c4d2612994a6a9f87a0f6368fd` and
parent diff both list exactly the 13 whitelist paths above. Stat:
13 files, 1700 insertions(+), 24 deletions(-). Mismatch: none.

## Exclusions held

Absent from 6042023 diff: GUIDE32 pair + `PHONE-READY.md` (PUSH76),
FEEDRESTORE5/GENFW2/STATUS3/RELEASE5/HEALTH9/ASSETS5 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py`), `config/a71.env`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, GUIDE32/FEEDRESTORE5/GENFW2/STATUS3/RELEASE5/
HEALTH9/ASSETS5 lane files, `vendor/**`, `out/**`, `tmp/**`
(`PHONE-READY.md`, `acpi/ASSERTSCAN-AUDIT.md`,
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py` and
legacy `logs/**` files are tracked in tree, excluded from diff only;
`scripts/test-safety1.py` was tracked and is in the whitelist).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push75b.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 75489cf/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 13/13 in commit+HEAD tree; show ==
  diff == expected 13 exactly; assertions `PHONE-READY.md` and
  `acpi/ASSERTSCAN-AUDIT.md` NOT in diff; exclusions absent (tree +
  diff); commit blobs ≤1MiB (total 96,512 B); remote==HEAD via
  ls-remote → OVERALL PASS rc0, 21 PASS (`logs/phase-push75b-harness.log`).
- Seed: `python3 scripts/test-push75b.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push75b-seed.log`).
- Post-cleanup rerun: `logs/phase-push75b-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push75b/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push75b-cleanup.log`).
Deliverables only: `PUSH75B-AUDIT.md`, `scripts/test-push75b.py`,
`logs/phase-push75b-*.log`.
