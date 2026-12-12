# PUSH297 — commit+push since PUSH296

## STEP0
- HEAD (expected, actual): `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH296-AUDIT.md` (4340 B, absent vs HEAD)
  - `scripts/test-push296.py` (10385 B, absent vs HEAD)
  - `STATUS198-AUDIT.md` (64631 B, absent vs HEAD)
  - `scripts/test-status198.py` (19707 B, absent vs HEAD)
  - `RELEASE197-AUDIT.md` (29105 B, absent vs HEAD)
  - `scripts/test-release197.py` (15662 B, absent vs HEAD)
  - `HEALTH223-AUDIT.md` (20697 B, absent vs HEAD)
  - `scripts/test-health223.py` (4076 B, absent vs HEAD)
  - `ASSETS210-AUDIT.md` (34146 B, absent vs HEAD)
  - `scripts/test-assets210.py` (15869 B, absent vs HEAD)
  - `TMPIMAGE198-AUDIT.md` (22487 B, absent vs HEAD)
  - `scripts/test-tmpimage198.py` (5408 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. 12 candidates stable size+sha across probe passes and stagecheck (disk==staged==probe; `logs/phase-push297-probe.log`, `logs/phase-push297-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck. Post-STEP0 transient in excluded lanes only: `scripts/test-hangsynth184.py` appeared by harness-write time (absent at STEP0); STEP0 actual governs tree scoping.
- Total committed blobs 246513 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE233-AUDIT.md`, `scripts/test-release233.py`, `acpi/HANGSYNTH184-AUDIT.md`, `ASSETS258-AUDIT.md`, `scripts/test-assets258.py`, `PHONEREADY48-AUDIT.md`, `scripts/test-phoneready48.py` (7 lane files; 4 lanes present at STEP0). Present lane tokens tree-scoped (`RELEASE233`, `HANGSYNTH184`, `ASSETS258`, `PHONEREADY48`). `STATUS199-AUDIT.md`, `scripts/test-status199.py`, `TMPIMAGE272-AUDIT.md`, `scripts/test-tmpimage272.py` absent at STEP0, diff-scoped only (`STATUS199`, `TMPIMAGE272` in all hard lanes); `scripts/test-hangsynth184.py` absent at STEP0. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 246513 B; `logs/phase-push297-stagecheck.log`).
- Commit: `1da7ca692e6807399931b205906b8fea4625cb73`
  - Subject: `work: push296 record, status198, release197, health223, assets210, tmpimage198`
  - Parent: `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`
  - Diff: exactly 12 files, 246513 B, 2713 insertions.
- Push: no-force, `e28abd0..1da7ca6 main -> main`. `git ls-remote origin HEAD` == `1da7ca692e6807399931b205906b8fea4625cb73` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push297.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 246513 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push297.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push297-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push297-harness.log`.
- Scratch `tmp/phase-push297/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push297-cleanup.log`, `logs/phase-push297-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH297-AUDIT.md` (this file)
- `scripts/test-push297.py`
- `logs/phase-push297-probe.log`, `logs/phase-push297-stagecheck.log`, `logs/phase-push297-seed.log`, `logs/phase-push297-harness.log`, `logs/phase-push297-cleanup.log`, `logs/phase-push297-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
