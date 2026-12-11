# PUSH51-AUDIT — first batch since cfeacfc8 (push51)

Lane PUSH51 (no QEMU/builds, git whitelisted only this lane, scratch
only `tmp/phase-push51/`, removed at end). This file +
`scripts/test-push51.py` are uncommitted deliverables (next batch);
`logs/phase-push51-*.log` are evidence, never staged.

## Group chosen (adjusted from PUSH51PREP2 plan 51A-51I, stated honestly)

Pre-guard HEAD == `cfeacfc83f6a43bb1a49687581e8466df8a38c45` verified
before staging. No single 51A-51I batch was fully safe under this
lane's hard exclusions/active lanes: 51A contains
`scripts/test-push30.py`..`test-push33.py` (SHAFIX, hard-excluded),
51B contains `PHONE-READY.md` + `TEST-GUIDE.md` (hard-excluded).
Chosen group = expected safe subset (10 files, all present on disk,
all named in PUSH51PREP2-AUDIT.md plan, total 49,619 B ≤1MiB):
51A subset PUSH50 pair, 51B subset BOOTMGR pair + `GUIDE11-AUDIT.md`
(no TEST-GUIDE.md), 51C subset aborted `R08FD/R09FD/R11FD-AUDIT.md`,
51H subset PUSH51PREP2 pair. Disjoint from active lanes R08FD2,
SHAFIX14/15, RUNBOOK2, README6, GUIDE12, PITPARSE2 and from every
hard exclusion below.

## Commit / remote proof

- Parent: `cfeacfc83f6a43bb1a49687581e8466df8a38c45`
- Commit: `132016bfa5b0817cb228c2609276178027286b3a`
- Subject: `work: push50 retro record, bootmgr audit, aborted R08/R09/R11 variant records`
- Author/date (git show): NoNameBuilder, Sat Dec 12 00:12:47 2026 +0200
- Stage: `git add --sparse -- <10 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 10 files /
  49,619 B (`logs/phase-push51-stage.log`).
- Push (no-force): `cfeacfc..132016b HEAD -> main`, rc0
  (`logs/phase-push51-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `132016bfa5b0817cb228c2609276178027286b3a HEAD` == `git rev-parse HEAD`
  (`logs/phase-push51-lsremote.log`).
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == expected 10)

`git show --name-only 132016bf` and parent diff both list exactly:
GUIDE11-AUDIT.md, PUSH50-AUDIT.md, PUSH51PREP2-AUDIT.md,
R08FD-AUDIT.md, R09FD-AUDIT.md, R11FD-AUDIT.md,
acpi/BOOTMGR-AUDIT.md, scripts/test-bootmgr.py,
scripts/test-push50.py, scripts/test-push51prep2.py.
Stat: 10 files, 978 insertions(+), 0 deletions. Mismatch: none.

## Exclusions held

Absent from 132016bf diff: `PHONE-READY.md`, `README.md`,
`TEST-GUIDE.md`, `scripts/pit-parse.py`, `config/a71.env`,
`scripts/test-push30.py`..`scripts/test-push37.py`, and `vendor/**`,
`out/**`, `tmp/**`, `logs/**` prefixes. Absent from HEAD tree:
`config/a71.env`, `PHONE-READY.md`, `vendor/**`, `out/**`, `tmp/**`
(`logs/**` diff-only — historical `logs/*.txt` in tree; README.md /
TEST-GUIDE.md / pit-parse.py / test-push30-37.py are pre-existing
tracked paths in HEAD tree, exclusion diff-scoped for this commit).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push51.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent cfeacfc8/ancestor-of-HEAD; checker, stage
  (HEAD pin included) and fd-build-windows11 sha256 via git show ==
  pins above; whitelist 10/10 in commit+HEAD tree; show == diff ==
  expected 10 exactly; exclusions absent (tree + diff as scoped
  above); commit blobs ≤1MiB; remote==HEAD recorded via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push51-harness.log`, 18 PASS).
- Seed: `python3 scripts/test-push51.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push51-seed.log`).
- Post-cleanup rerun: `logs/phase-push51-harness-postcleanup.log`.

## Cleanup

Scratch `tmp/phase-push51/` removed at lane end, verified absent
(`logs/phase-push51-cleanup.log`). Deliverables only:
`PUSH51-AUDIT.md`, `scripts/test-push51.py`,
`logs/phase-push51-*.log`.
