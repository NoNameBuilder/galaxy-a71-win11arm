# PUSH80-AUDIT — commit+push 12-file bundle since 4d903151 (push80)

Lane PUSH80 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push80/`, removed at end). This file +
`scripts/test-push80.py` are uncommitted deliverables (next batch);
`logs/phase-push80-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (12 present, 121149B)

STEP0 HEAD actual: `4d903151c80664a52c03a27ea4cd289f67d14fad`
(expected `4d90315…` PUSH79). `git ls-tree HEAD` shows none of the
12 whitelist paths present in HEAD. Expected = 12.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push80-pre.log`).

All 12 whitelist paths present on disk before staging (121,149 B
total ≤1MiB; 12 untracked-present):

- PUSH79 pair: `PUSH79-AUDIT.md`, `scripts/test-push79.py`
- GENFW3 pair: `GENFW3-AUDIT.md`, `scripts/test-genfw3.py`
- TMPRM4 pair: `TMPRM4-AUDIT.md`, `scripts/test-tmprm4.py`
- DISKGUARD2 pair: `DISKGUARD2-AUDIT.md`, `scripts/test-diskguard2.py`
- RELEASE6 pair: `RELEASE6-AUDIT.md`, `scripts/test-release6.py`
- RELEASE7 pair: `RELEASE7-AUDIT.md`, `scripts/test-release7.py`

Count: 12/12 present / 121,149 B. Actual staged/commit diff: 12 files /
121,149 B blob total. No STOP on count mismatch/size/excluded-staged
(`logs/phase-push80-pre.log`, `logs/phase-push80-staged.log`).

## Commit / remote proof

- Parent (STEP0): `4d903151c80664a52c03a27ea4cd289f67d14fad`
- Commit: `b968953cc8d13b14f8e41f26eef5221f55cf2819`
- Subject: `work: genfw3 built, tmprm4 feed reclaim, diskguard2, release6/7 chain states, push79 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:31:45 +0200
- Stage: `git add --sparse -- <12 whitelist paths>` only (never -A);
  staged list verified == 12 whitelist paths, no excluded staged,
  12 files changed, 2077 insertions(+)
  (`logs/phase-push80-pre.log`, `logs/phase-push80-staged.log`,
  `logs/phase-push80-commit.log`).
- Push (no-force): `4d90315..b968953 main -> main`, rc0
  (`logs/phase-push80-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `b968953cc8d13b14f8e41f26eef5221f55cf2819 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (12 — actual `git show`, == whitelist)

`git show --name-only b968953cc8d13b14f8e41f26eef5221f55cf2819` and
parent diff both list exactly the 12 whitelist paths above. Stat:
12 files, 2077 insertions(+). Mismatch: none.

## Exclusions held

Absent from b968953c diff: HEALTH13/HEALTH14/STATUS6/HANGSYNTH10/
R09FD4/RELEASE8/ASSETS6 lane files, `acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`,
HEALTH13/HEALTH14/STATUS6/HANGSYNTH10/R09FD4/RELEASE8/ASSETS6 lane files,
`vendor/**`, `out/**`, `tmp/**` (`acpi/ASSERTSCAN-AUDIT.md`,
`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py` and
legacy `logs/**` files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push80.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 4d903151/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 12/12 in commit+HEAD tree; show ==
  diff == expected 12 exactly; assertions
  `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff; exclusions absent (tree + diff); commit
  blobs ≤1MiB (total 121,149 B); remote==HEAD via ls-remote →
  OVERALL PASS rc0, 21 PASS (`logs/phase-push80-harness.log`).
- Seed: `python3 scripts/test-push80.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push80-seed.log`).
- Post-cleanup rerun: `logs/phase-push80-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push80/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push80-cleanup.log`).
Deliverables only: `PUSH80-AUDIT.md`, `scripts/test-push80.py`,
`logs/phase-push80-*.log`.
