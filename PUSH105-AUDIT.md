# PUSH105-AUDIT — commit+push 10-file bundle since 47a4417d (push105)

Lane PUSH105 (no emulation/QEMU/builds, stdlib harness only
`nice -n 10` ≤60s, git whitelisted only this lane, scratch only
`tmp/phase-push105/`, removed at end). This file +
`scripts/test-push105.py` are uncommitted deliverables (next batch);
`logs/phase-push105-*.log` are evidence, never staged.

## STEP0 recount + pre-guard (10 derived final, 151882B)

STEP0 HEAD actual: `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
(expected `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`; match, no STOP).
Candidates present on disk: all 10. Candidate filter (present AND
absent-or-modified vs HEAD) = 10 (`logs/phase-push105-step0.log`):
10 untracked new files, none modified tracked. Final derived
whitelist = 10 (prompt expected ~10; actual 10, unambiguous).

Derived list (STEP0 actual, embedded in harness):

- `PUSH104-AUDIT.md`, `scripts/test-push104.py`
- `RELEASE20-AUDIT.md`, `scripts/test-release20.py`
- `acpi/HANGSYNTH22-AUDIT.md`, `scripts/test-hangsynth22.py`
- `HEALTH37-AUDIT.md`, `scripts/test-health37.py`
- `ASSETS14-AUDIT.md`, `scripts/test-assets14.py`

Hard-excluded lane files present at STEP0 (actual step0 log,
left uncommitted): RELEASE21 pair (`RELEASE21-AUDIT.md`,
`scripts/test-release21.py`); STATUS27 pair (`STATUS27-AUDIT.md`,
`scripts/test-status27.py`); HANGSYNTH23 pair
(`acpi/HANGSYNTH23-AUDIT.md`, `scripts/test-hangsynth23.py`);
WEBSTOCK1 pair (`WEBSTOCK1-AUDIT.md`, `scripts/test-webstock1.py`);
ASSETS17 pair (`ASSETS17-AUDIT.md`, `scripts/test-assets17.py`);
HEALTH38 pair (`HEALTH38-AUDIT.md`, `scripts/test-health38.py`);
HEALTH39 pair (`HEALTH39-AUDIT.md`, `scripts/test-health39.py`).
Plus `acpi/ASSERTSCAN-AUDIT.md` + `scripts/test-assertscan.py`
(ASSERTSCAN HOLD, diff-only), HOLDs `scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` (modified tracked, diff-only), and
present-but-excluded `config/a71.env`.

Pre-guard HEAD == STEP0 sha verified before staging; remote
`ls-remote origin HEAD` matched it (`logs/phase-push105-step0.log`,
`logs/phase-push105-pre.log`).

All 10 whitelist paths present on disk before staging (151882 B
total ≤1MiB; staged list == derived whitelist, no excluded staged).
Count: 10/10 present / 151882 B. Actual staged/commit diff:
10 files / 151882 B blob total. No STOP on count
mismatch/size/excluded-staged (`logs/phase-push105-pre.log`).

## Commit / remote proof

- Parent (STEP0): `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
- Commit: `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
- Subject: `work: release20, hangsynth22 guide40@HEAD, health37 clean, assets14, push104 record`
- Author/date (git show): NoNameBuilder, 2026-12-12T02:21:50+02:00
- Stage: `git add --sparse -- <10 derived whitelist paths>` only
  (never -A/force); staged list verified == derived whitelist set,
  no excluded staged, 10 files changed, 2404 insertions(+)
  (`logs/phase-push105-pre.log`, `logs/phase-push105-commit.log`).
- Push (no-force): `47a4417..cfaed56 main -> main`, rc0
  (`logs/phase-push105-push.log`).
- Remote verify: `git ls-remote origin HEAD` =
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 HEAD` == `git rev-parse HEAD`.
- Blob pins via `git show <rev>:<path>` | sha256 (HEAD and commit equal):
  - `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  - `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  - `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Committed files (10 — actual `git show`, == derived whitelist)

`git show --name-only cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` and
parent diff both list exactly the 10 derived whitelist paths above.
Stat: 10 files, 2404 insertions(+). Mismatch: none.

## Exclusions held

Absent from cfaed56c diff: RELEASE21/STATUS27/HANGSYNTH23/
WEBSTOCK1/ASSETS17/HEALTH38/HEALTH39 lane files present at STEP0
(actual list above), `acpi/ASSERTSCAN-AUDIT.md` +
`scripts/test-assertscan.py` and HOLDs
(`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`),
`config/a71.env`, and `vendor/**`, `out/**`, `tmp/**`, `logs/**`
prefixes.
Absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH105):
`config/a71.env`, RELEASE21/STATUS27/HANGSYNTH23/WEBSTOCK1/
ASSETS17/HEALTH38/HEALTH39 lane files, `vendor/**`, `out/**`,
`tmp/**` (ASSERTSCAN pair, HOLDs and legacy `logs/**` files are
tracked in tree, excluded from diff only).
All other worktree files left untouched/uncommitted by this lane.

## Harness

- `scripts/test-push105.py` (stdlib; `nice -n 10 timeout 60`):
  commit exists/parent 47a4417d/subject/ancestor-of-HEAD; checker,
  stage (HEAD pin included, stage HEAD blob) and fd-build-windows11
  sha256 via git show == pins above; whitelist (embedded STEP0
  actual) 10/10 in commit+HEAD tree; show == diff == expected 10
  exactly; assertions `acpi/ASSERTSCAN-AUDIT.md` +
  `scripts/test-assertscan.py` and HOLDs
  (`scripts/fd-build-windows9.sh`/`scripts/test-winpe-image.py`)
  NOT in diff, RELEASE21/STATUS27/HANGSYNTH23/WEBSTOCK1/ASSETS17/
  HEALTH38/HEALTH39 NOT in diff and present-at-STEP0 lanes NOT in
  tree, PUSH104/RELEASE20/HANGSYNTH22/HEALTH37/ASSETS14 pairs in
  diff; exclusions absent (tree + diff); commit blobs ≤1MiB
  (total 151882 B); remote==HEAD via ls-remote
  → OVERALL PASS rc0 (`logs/phase-push105-harness.log`).
- Seed: `python3 scripts/test-push105.py --seed config` injects
  `config/a71.env` → FAIL `excluded-absent-tree bad=['config/a71.env']`,
  rc1 (`logs/phase-push105-seed.log`).
- Post-cleanup rerun: `logs/phase-push105-harness-postcleanup.log`
  PASS rc0.

## Cleanup

Scratch `tmp/phase-push105/` removed at lane end, verified absent
before and after post-cleanup rerun (`logs/phase-push105-cleanup.log`).
Deliverables only: `PUSH105-AUDIT.md`, `scripts/test-push105.py`,
`logs/phase-push105-*.log`.
