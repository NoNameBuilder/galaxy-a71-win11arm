# PUSH269 — commit+push since PUSH268

## STEP0
- HEAD (expected, actual): `264f7b626ea32d810e3d61b95503499060a5b7e9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH268-AUDIT.md` (4223 B, absent vs HEAD)
  - `scripts/test-push268.py` (10506 B, absent vs HEAD)
  - `STATUS174-AUDIT.md` (52059 B, absent vs HEAD)
  - `scripts/test-status174.py` (18778 B, absent vs HEAD)
  - `RELEASE169-AUDIT.md` (29989 B, absent vs HEAD)
  - `scripts/test-release169.py` (15834 B, absent vs HEAD)
  - `HEALTH195-AUDIT.md` (23080 B, absent vs HEAD)
  - `scripts/test-health195.py` (5456 B, absent vs HEAD)
  - `ASSETS182-AUDIT.md` (20987 B, absent vs HEAD)
  - `scripts/test-assets182.py` (6857 B, absent vs HEAD)
  - `TMPIMAGE170-AUDIT.md` (20721 B, absent vs HEAD)
  - `scripts/test-tmpimage170.py` (4837 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen during polls (polls1-4: derived 10, 142490 B, `STATUS174` pair absent; poll5: `STATUS174-AUDIT.md` appeared, derived 11, 194549 B; re-derive polls6-8: poll7 `scripts/test-status174.py` appeared, derived 12, polls7-8 stable at poll size, then at stagecheck the status174 script finalized at 18778 B). Excluded lanes also appeared transiently (poll3 `scripts/test-hangsynth158.py`; poll4 `STOCKSESS40-AUDIT.md`; poll6 `RELEASE195-AUDIT.md` and `scripts/test-stocksess40.py`) — 5×12s polls plus re-derive polls6-8 in `logs/phase-push269-probe.log`. Actual list governs; `STATUS174` pair present at STEP0 freeze, therefore whitelisted. No ambiguity at freeze/stagecheck.
- Total committed blobs 213327 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll8), not staged: `RELEASE195-AUDIT.md`, `scripts/test-release195.py`, `acpi/HANGSYNTH158-AUDIT.md`, `scripts/test-hangsynth158.py`, `ASSETS217-AUDIT.md`, `scripts/test-assets217.py`, `TMPIMAGE228-AUDIT.md`, `scripts/test-tmpimage228.py`, `STOCKSESS40-AUDIT.md`, `scripts/test-stocksess40.py` (10 lane files; 5 lanes present at freeze; `STATUS175` absent poll8). Present lane tokens tree-scoped (`RELEASE195`, `HANGSYNTH158`, `ASSETS217`, `TMPIMAGE228`, `STOCKSESS40`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 213327 B — `logs/phase-push269-stagecheck.log`).
- Commit: `45a46e7e0153881456d57857bda42b5ddef50dfe`
  - Subject: `work: push268 record, status174, release169, health195, assets182, tmpimage170`
  - Parent: `264f7b626ea32d810e3d61b95503499060a5b7e9`
  - Diff: exactly 12 files, 213327 B, 2428 insertions, 0 deletions.
- Push: no-force, `264f7b6..45a46e7 main -> main`. `git ls-remote origin HEAD` == `45a46e7e0153881456d57857bda42b5ddef50dfe` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push269.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 213327 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push269.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push269-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push269-run1.log`.
- Scratch `tmp/phase-push269/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push269-cleanup.log`, `logs/phase-push269-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH269-AUDIT.md` (this file)
- `scripts/test-push269.py`
- `logs/phase-push269-probe.log`, `logs/phase-push269-stagecheck.log`, `logs/phase-push269-seed.log`, `logs/phase-push269-run1.log`, `logs/phase-push269-cleanup.log`, `logs/phase-push269-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
