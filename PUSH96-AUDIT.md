# PUSH96-AUDIT — commit+push 16-file bundle since 05e684c9 (push96)

Lane PUSH96 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push96/`, removed at end). This file +
`scripts/test-push96.py` are uncommitted deliverables (next batch);
`logs/phase-push96-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (16 present, 227544B)

STEP0 HEAD actual: `05e684c9c88101872cb9221e7a3dfe5c769779d7`
(expected PUSH95 `05e684c9c88101872cb9221e7a3dfe5c769779d7`;
match, no STOP).
All candidates present on disk and absent-or-modified vs HEAD,
except HEALTH26 pair: present, in HEAD, clean (unmodified) →
not absent-or-modified, excluded from derived whitelist.
WEBPIT1 pair landed during early probes; at STEP0 freeze it was
present and all 16 derived files were hash-stable over 20s
(`logs/phase-push96-stability.log`).
Derived whitelist = present-on-disk AND (absent-or-modified vs HEAD)
= 16. Unambiguous at freeze.
Derived count explicitly: 16.

Derived list (STEP0 actual, embedded in harness):

- `PUSH95-AUDIT.md`, `scripts/test-push95.py`
- `RELEASE14-AUDIT.md`, `scripts/test-release14.py`
- `STATUS18-AUDIT.md`, `scripts/test-status18.py`
- `acpi/HANGSYNTH17-AUDIT.md`, `scripts/test-hangsynth17.py`
- `WEBPIT1-AUDIT.md`, `scripts/test-webpit1.py`
- `DISKGROWTH1-AUDIT.md`, `scripts/test-diskgrowth1.py`
- `RELEASE15-AUDIT.md`, `scripts/test-release15.py`
- `HEALTH27-AUDIT.md`, `scripts/test-health27.py`

Not derived: `HEALTH26-AUDIT.md`, `scripts/test-health26.py`
(clean in HEAD). Non-candidate HEALTH28 lane files left for PUSH97.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push96-step0.log`,
`logs/phase-push96-pre.log`).

All 16 whitelist paths present on disk before staging (227544 B
total ≤1MiB; 16 absent-in-HEAD, sha256 all match STEP0).
Count: 16/16 present / 227544 B. Actual staged/commit diff:
16 files / 227544 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push96-pre.log`).

## Commit / remote proof

- Parent (STEP0): `05e684c9c88101872cb9221e7a3dfe5c769779d7`
- Commit: `c674b55fb20da3011b0b362d5526584d2ff22cdb`
- Subject: `work: release14 gates unchanged, health26 clean, push95 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T01:58:51+02:00
- Stage: `git add --sparse -- <16 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 16 files changed, 3812 insertions(+)
  (`logs/phase-push96-pre.log`, `logs/phase-push96-commit.log`).
- Push (no-force): `05e684c..c674b55 main -> main`, rc0
  (`logs/phase-push96-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `c674b55fb20da3011b0b362d5526584d2ff22cdb HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (16 — actual `git show`, == derived whitelist)

`git show --name-only c674b55fb20da3011b0b362d5526584d2ff22cdb` and
parent diff both list exactly the 16 derived whitelist paths above.
Stat: 16 files, 3812 insertions(+). Mismatch: none.

## Exclusions held

Absent from c674b55f diff: HEALTH28 lane files,
`acpi/ASSERTSCAN-AUDIT.md` + HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
HEALTH26 pair (clean in parent), `config/a71.env`, and
`vendor/**`, `out/**`, `tmp/**`, `logs/**` prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH96):
`config/a71.env`, HEALTH28 lane files, `vendor/**`, `out/**`,
`tmp/**` (`acpi/ASSERTSCAN-AUDIT.md`, HOLDs and legacy `logs/**`
files are tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push96.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 05e684c9/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 16/16 in commit+HEAD tree; show == diff == expected 16
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, HEALTH26 clean NOT in diff, PUSH95/RELEASE14/
  STATUS18/HANGSYNTH17/WEBPIT1/DISKGROWTH1/RELEASE15/HEALTH27
  pairs in diff; exclusions absent (tree + diff); commit blobs
  ≤1MiB (total 227544 B); remote==HEAD via ls-remote → OVERALL
  PASS rc0, 30 PASS (`logs/phase-push96-harness.log`).
- Seed: `python3 scripts/test-push96.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push96-seed.log`).
- Post-cleanup rerun: `logs/phase-push96-harness-postcleanup.log`
  PASS rc0, 30 PASS.

## Cleanup

Scratch `tmp/phase-push96/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push96-cleanup.log`).
Deliverables only: `PUSH96-AUDIT.md`, `scripts/test-push96.py`,
`logs/phase-push96-*.log`.
