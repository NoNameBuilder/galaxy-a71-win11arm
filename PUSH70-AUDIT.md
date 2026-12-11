# PUSH70-AUDIT — commit+push docs/protocol bundle since d857df48 (push70)

Lane PUSH70 (no emulation/QEMU/builds, git whitelisted only this lane,
scratch only `tmp/phase-push70/`, removed at end). This file +
`scripts/test-push70.py` are uncommitted deliverables (next batch);
`logs/phase-push70-*.log` are evidence, never staged.

## Pre-guard + whitelist (28, recount verified)

Pre-guard HEAD == `d857df486d82f6c7fa3ccec4c6ffbb844a864b5d` verified
before staging; `PHONE-READY.md` unmodified (empty status) at pre-check
and at end. All 28 whitelist paths present on disk before staging
(240,937 B total ≤1MiB, `logs/phase-push70-pre.log`):

- PUSH69 pair: `PUSH69-AUDIT.md`, `scripts/test-push69.py`
- `BISECT-PROTOCOL.md`, `TEST-GUIDE.md`
- GUIDE22 trio: `GUIDE22-AUDIT.md`, `scripts/test-guide22.py` (+protocol above)
- GUIDE23 pair: `GUIDE23-AUDIT.md`, `scripts/test-guide23.py`
- GUIDE25 pair: `GUIDE25-AUDIT.md`, `scripts/test-guide25.py`
- SPECX2 pair: `SPECX2-AUDIT.md`, `scripts/test-specx2.py`
- RUNBOOK5 pair: `RUNBOOK5-AUDIT.md`, `scripts/test-runbook5.py`
- HEALTH4 pair: `HEALTH4-AUDIT.md`, `scripts/test-health4.py`
- HEALTH5 pair: `HEALTH5-AUDIT.md`, `scripts/test-health5.py`
- FD12SPEC3 pair: `FD12SPEC3-AUDIT.md`, `scripts/test-fd12spec3.py`
- HANGSYNTH7 pair: `acpi/HANGSYNTH7-AUDIT.md`, `scripts/test-hangsynth7.py`
- FEEDRESTORE pair: `FEEDRESTORE-AUDIT.md`, `scripts/test-feedrestore.py`
- FEEDRESTORE2 pair: `FEEDRESTORE2-AUDIT.md`, `scripts/test-feedrestore2.py`
- PITPARSE4 pair: `PITPARSE4-AUDIT.md`, `scripts/test-pitparse4.py`

Count: 28/28 present, no mismatch; total 240,937 B ≤1MiB, no STOP on
count/size.

## Unexpected-modified note

Modified-tracked worktree files beyond the whitelist and the two named
pre-existing files (`scripts/fd-build-windows9.sh` mode-only,
`scripts/test-winpe-image.py`): YES — 13 files remain modified,
pre-existing before this lane (mtimes 2026-12-11 21:51 to 2026-12-12
01:06): `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-amssrecover.py`,
`scripts/test-push18.py`, `scripts/test-push19.py`,
`scripts/test-push22.py`, `scripts/test-push23.py`,
`scripts/test-push30.py`, `scripts/test-push31.py`,
`scripts/test-push32.py`, `scripts/test-push33.py`,
`scripts/test-push34.py`, `scripts/test-push35.py`,
`scripts/test-winpeploy.py` (`logs/phase-push70-pre.log`). All 13 left
untouched and unstaged by this lane; staged set verified == 28
whitelist exactly (no excluded/unexpected path entered the commit,
`logs/phase-push70-staged.log`). They remain for a later bundle.

## Commit / remote proof

- Parent: `d857df486d82f6c7fa3ccec4c6ffbb844a864b5d`
- Commit: `3d7d7c902f9992bbad4cda6745ff3f12d6797857`
- Subject: `work: protocol r09rev pending rows, test-guide r09rev, hangsynth7, feedrestore records, pitparse4, push69 record`
- Author/date (git show): NoNameBuilder, 2026-12-12 01:12:39 +0200
- Stage: `git add --sparse -- <28 whitelist paths>` only (never -A);
  staged list verified == whitelist, no excluded staged, 28 files /
  240,937 B blob total (`logs/phase-push70-pre.log`,
  `logs/phase-push70-staged.log`, `logs/phase-push70-commit.log`).
- Push (no-force): `d857df4..3d7d7c9 main -> main`, rc0
  (`logs/phase-push70-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `3d7d7c902f9992bbad4cda6745ff3f12d6797857 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (28 — actual `git show`, == expected 28)

`git show --name-only 3d7d7c902f9992bbad4cda6745ff3f12d6797857` and
parent diff both list exactly the 28 above. Stat: 28 files,
3383 insertions(+), 0 deletions. Mismatch: none.

## Exclusions held

Absent from 3d7d7c90 diff: in-flight lanes FEEDTOML/FEEDWEB3/RELEASE2/
SAFETY1/DISKGUARD/HEALTH6/PITPARSE5 files, `config/a71.env`,
`PHONE-READY.md`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes. Absent from HEAD tree: `config/a71.env`, FEEDTOML/FEEDWEB3/
RELEASE2/SAFETY1/DISKGUARD/HEALTH6/PITPARSE5 lane files, `vendor/**`,
`out/**`, `tmp/**`. All other worktree files left untouched/
uncommitted by this lane.

## Harness

- `scripts/test-push70.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent d857df48/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included) and fd-build-windows11 sha256 via git
  show == pins above; whitelist 28/28 in commit+HEAD tree; show ==
  diff == expected 28 exactly; exclusions absent (tree + diff);
  commit blobs ≤1MiB (total 240,937 B); remote==HEAD via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push70-harness.log`, 19 PASS).
- Seed: `python3 scripts/test-push70.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push70-seed.log`).
- Post-cleanup rerun: `logs/phase-push70-harness-postcleanup.log` PASS rc0.

## Cleanup

Scratch `tmp/phase-push70/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push70-cleanup.log`).
Deliverables only: `PUSH70-AUDIT.md`, `scripts/test-push70.py`,
`logs/phase-push70-*.log`.
