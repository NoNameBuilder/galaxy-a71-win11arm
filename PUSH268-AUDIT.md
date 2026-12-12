# PUSH268 — commit+push since PUSH267

## STEP0
- HEAD (expected, actual): `5f90a4accbfacb0f80ce26c36d89a0763f912228` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH267-AUDIT.md` (3999 B, absent vs HEAD)
  - `scripts/test-push267.py` (10419 B, absent vs HEAD)
  - `STATUS173-AUDIT.md` (51137 B, absent vs HEAD)
  - `scripts/test-status173.py` (17697 B, absent vs HEAD)
  - `RELEASE168-AUDIT.md` (30748 B, absent vs HEAD)
  - `scripts/test-release168.py` (15914 B, absent vs HEAD)
  - `HEALTH194-AUDIT.md` (21505 B, absent vs HEAD)
  - `scripts/test-health194.py` (4913 B, absent vs HEAD)
  - `ASSETS181-AUDIT.md` (19737 B, absent vs HEAD)
  - `scripts/test-assets181.py` (6412 B, absent vs HEAD)
  - `TMPIMAGE169-AUDIT.md` (21408 B, absent vs HEAD)
  - `scripts/test-tmpimage169.py` (5136 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0. `STATUS173-AUDIT.md` / `scripts/test-status173.py` present at STEP0 (unlike PUSH267), therefore derived. Transient probe seen during 5×12s polls (excluded lanes appeared poll4-5: `scripts/test-release195.py` poll4; `STOCKREADY42-AUDIT.md` and `TMPIMAGE228-AUDIT.md` poll5, with `scripts/test-hangsynth157.py` present poll1); candidates count 12 and total 209025 B stable all polls — 5×12s polls in `logs/phase-push268-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 209025 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze (poll5), not staged: `STOCKREADY42-AUDIT.md`, `TMPIMAGE228-AUDIT.md`, `scripts/test-hangsynth157.py`, `scripts/test-release195.py` (4 lane files; 4 lanes present at freeze; `STATUS174`, `ASSETS217` absent poll5). Present lane tokens tree-scoped (`RELEASE195`, `HANGSYNTH157`, `STOCKREADY42`, `TMPIMAGE228`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 209025 B — `logs/phase-push268-stagecheck.log`).
- Commit: `264f7b626ea32d810e3d61b95503499060a5b7e9`
  - Subject: `work: push267 record, status173, release168, health194, assets181, tmpimage169`
  - Parent: `5f90a4accbfacb0f80ce26c36d89a0763f912228`
  - Diff: exactly 12 files, 209025 B, 2403 insertions, 0 deletions.
- Push: no-force, `5f90a4a..264f7b6 main -> main`. `git ls-remote origin HEAD` == `264f7b626ea32d810e3d61b95503499060a5b7e9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push268.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 209025 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push268.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push268-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push268-run1.log`.
- Scratch `tmp/phase-push268/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push268-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH268-AUDIT.md` (this file)
- `scripts/test-push268.py`
- `logs/phase-push268-probe.log`, `logs/phase-push268-stagecheck.log`, `logs/phase-push268-seed.log`, `logs/phase-push268-run1.log`, `logs/phase-push268-cleanup.log`, `logs/phase-push268-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
