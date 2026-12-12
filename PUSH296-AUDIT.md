# PUSH296 — commit+push since PUSH295

## STEP0
- HEAD (expected, actual): `1c025a60d27608f4427fccb4072dd4f9fe483401` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH295-AUDIT.md` (4506 B, absent vs HEAD)
  - `scripts/test-push295.py` (10663 B, absent vs HEAD)
  - `STATUS197-AUDIT.md` (60298 B, absent vs HEAD)
  - `scripts/test-status197.py` (18377 B, absent vs HEAD)
  - `RELEASE196-AUDIT.md` (29762 B, absent vs HEAD)
  - `scripts/test-release196.py` (15730 B, absent vs HEAD)
  - `HEALTH222-AUDIT.md` (21725 B, absent vs HEAD)
  - `scripts/test-health222.py` (3983 B, absent vs HEAD)
  - `ASSETS209-AUDIT.md` (33145 B, absent vs HEAD)
  - `scripts/test-assets209.py` (15631 B, absent vs HEAD)
  - `TMPIMAGE197-AUDIT.md` (22126 B, absent vs HEAD)
  - `scripts/test-tmpimage197.py` (5269 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. 12 candidates stable size+sha across probe passes and stagecheck (disk==staged==probe; `logs/phase-push296-probe.log`, `logs/phase-push296-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: `scripts/test-release232.py` and `ASSETS258-AUDIT.md` appeared by harness-write time; STEP0 actual governs tree scoping.
- Total committed blobs 241215 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `STATUS198-AUDIT.md`, `scripts/test-status198.py`, `RELEASE232-AUDIT.md`, `acpi/HANGSYNTH183-AUDIT.md`, `scripts/test-hangsynth183.py`, `TMPIMAGE270-AUDIT.md`, `scripts/test-tmpimage270.py`, `PHOTOREC46-AUDIT.md`, `scripts/test-photorec46.py` (9 lane files; 5 lanes present at STEP0). Present lane tokens tree-scoped (`STATUS198`, `RELEASE232`, `HANGSYNTH183`, `TMPIMAGE270`, `PHOTOREC46`). `ASSETS258-AUDIT.md` and `scripts/test-assets258.py` absent at STEP0, diff-scoped only (`ASSETS258` in all hard lanes). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 241215 B; `logs/phase-push296-stagecheck.log`).
- Commit: `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`
  - Subject: `work: push295 record, status197, release196, health222, assets209, tmpimage197`
  - Parent: `1c025a60d27608f4427fccb4072dd4f9fe483401`
  - Diff: exactly 12 files, 241215 B, 2380 insertions.
- Push: no-force, `1c025a6..e28abd0 main -> main`. `git ls-remote origin HEAD` == `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push296.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 241215 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push296.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push296-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push296-harness.log`.
- Scratch `tmp/phase-push296/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push296-cleanup.log`, `logs/phase-push296-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH296-AUDIT.md` (this file)
- `scripts/test-push296.py`
- `logs/phase-push296-probe.log`, `logs/phase-push296-stagecheck.log`, `logs/phase-push296-seed.log`, `logs/phase-push296-harness.log`, `logs/phase-push296-cleanup.log`, `logs/phase-push296-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
