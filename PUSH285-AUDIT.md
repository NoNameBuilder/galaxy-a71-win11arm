# PUSH285 — commit+push since PUSH284

## STEP0
- HEAD (expected, actual): `a054e7cbd894af1e6326720647ec171a6dc00c55` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH284-AUDIT.md` (5023 B, absent vs HEAD)
  - `scripts/test-push284.py` (11311 B, absent vs HEAD)
  - `STATUS187-AUDIT.md` (55583 B, absent vs HEAD)
  - `scripts/test-status187.py` (16674 B, absent vs HEAD)
  - `RELEASE185-AUDIT.md` (30459 B, absent vs HEAD)
  - `scripts/test-release185.py` (15930 B, absent vs HEAD)
  - `HEALTH211-AUDIT.md` (19813 B, absent vs HEAD)
  - `scripts/test-health211.py` (4169 B, absent vs HEAD)
  - `ASSETS198-AUDIT.md` (24161 B, absent vs HEAD)
  - `scripts/test-assets198.py` (8946 B, absent vs HEAD)
  - `TMPIMAGE186-AUDIT.md` (20638 B, absent vs HEAD)
  - `scripts/test-tmpimage186.py` (4438 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: `STATUS187-AUDIT.md` absent polls1-3, appeared poll4 (55336 B), `scripts/test-status187.py` absent poll5, appeared after poll5 (16674 B; audit then 55583 B, stable at final-freeze checks); `DEVSESS44` script appeared poll3; `HANGSYNTH173` audit absent polls1-5, appeared by final-freeze (61266 B audit + 17912 B script at freeze2); other 10 candidates stable all polls; polled 5×12s + final-freeze stability checks; re-derived final list governs (`logs/phase-push285-probe.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 217145 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `RELEASE213-AUDIT.md`, `scripts/test-release213.py`, `acpi/HANGSYNTH173-AUDIT.md`, `scripts/test-hangsynth173.py`, `ASSETS240-AUDIT.md`, `scripts/test-assets240.py`, `TMPIMAGE251-AUDIT.md`, `scripts/test-tmpimage251.py`, `DEVSESS44-AUDIT.md`, `scripts/test-devsess44.py` (10 lane files; 5 lanes present at STEP0 final; STATUS188 absent at STEP0 final). Present lane tokens tree-scoped (`RELEASE213`, `HANGSYNTH173`, `ASSETS240`, `TMPIMAGE251`, `DEVSESS44`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 217145 B — `logs/phase-push285-stagecheck.log`).
- Commit: `cf409d2e149c0891a872f258aa3ba640863dab27`
  - Subject: `work: push284 record, status187, release185, health211, assets198, tmpimage186`
  - Parent: `a054e7cbd894af1e6326720647ec171a6dc00c55`
  - Diff: exactly 12 files, 217145 B, 2278 insertions.
- Push: no-force, `a054e7c..cf409d2 main -> main`. `git ls-remote origin HEAD` == `cf409d2e149c0891a872f258aa3ba640863dab27` == HEAD — `logs/phase-push285-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push285.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 217145 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push285.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push285-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push285-run1.log`.
- Scratch `tmp/phase-push285/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push285-cleanup.log`, `logs/phase-push285-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH285-AUDIT.md` (this file)
- `scripts/test-push285.py`
- `logs/phase-push285-probe.log`, `logs/phase-push285-stagecheck.log`, `logs/phase-push285-commit.log`, `logs/phase-push285-push.log`, `logs/phase-push285-seed.log`, `logs/phase-push285-run1.log`, `logs/phase-push285-cleanup.log`, `logs/phase-push285-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
