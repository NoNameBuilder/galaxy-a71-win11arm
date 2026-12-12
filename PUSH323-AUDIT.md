# PUSH323 — commit+push since PUSH322

## STEP0
- HEAD (expected, actual): `6c13e0a8b84fbf0df949b245a05cc0a40f798135` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH322-AUDIT.md` (4075 B, absent vs HEAD)
  - `scripts/test-push322.py` (10200 B, absent vs HEAD)
  - `STATUS222-AUDIT.md` (59181 B, absent vs HEAD)
  - `scripts/test-status222.py` (16682 B, absent vs HEAD)
  - `RELEASE223-AUDIT.md` (29296 B, absent vs HEAD)
  - `scripts/test-release223.py` (14355 B, absent vs HEAD)
  - `HEALTH249-AUDIT.md` (16001 B, absent vs HEAD)
  - `scripts/test-health249.py` (4756 B, absent vs HEAD)
  - `ASSETS236-AUDIT.md` (40733 B, absent vs HEAD)
  - `scripts/test-assets236.py` (25887 B, absent vs HEAD)
  - `TMPIMAGE224-AUDIT.md` (21027 B, absent vs HEAD)
  - `scripts/test-tmpimage224.py` (4259 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. Transient probe seen: `ASSETS299-AUDIT.md`/`scripts/test-assets299.py` absent at first probe, present at re-probe; polled ≤5×12 s (stable across 2 consecutive polls 12 s apart: HEAD, candidate hashes/sizes, excluded-lane hashes unchanged), then re-derived. Candidates stable after poll; disk==staged sha256 all 12 at freeze (`logs/phase-push323-stagecheck.log`). Actual list governs; no ambiguity.
- Total committed blobs 246452 B < 1 MiB.

## Exclusions (re-derived STEP0 actual)
- Present on disk at re-derived STEP0, not staged: `RELEASE277-AUDIT.md`, `scripts/test-release277.py`, `acpi/HANGSYNTH210-AUDIT.md`, `scripts/test-hangsynth210.py`, `ASSETS299-AUDIT.md`, `scripts/test-assets299.py`, `TMPIMAGE315-AUDIT.md`, `scripts/test-tmpimage315.py`, `PHOTOREC55-AUDIT.md`, `scripts/test-photorec55.py` (10 lane files; 5 lanes present at re-derived STEP0). Present lane tokens tree-scoped (`RELEASE277`, `HANGSYNTH210`, `ASSETS299`, `TMPIMAGE315`, `PHOTOREC55`). All 5 hard lanes diff-scoped. `STATUS222` pair is a whitelist candidate in this commit (actual list governs), not an excluded lane. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; staged blob sizes+sha256 == disk, no excluded, <1 MiB, 246452 B; `logs/phase-push323-stagecheck.log`).
- Commit: `7e180a82417c24bff539a6f5d1c60d70e83d09c8`
  - Subject: `work: push322 record, status222, release223, health249, assets236, tmpimage224`
  - Parent: `6c13e0a8b84fbf0df949b245a05cc0a40f798135`
  - Diff: exactly 12 files, 246452 B, 2289 insertions, 0 deletions.
- Push: no-force, `6c13e0a..7e180a8 main -> main`. `git ls-remote origin HEAD` == `7e180a82417c24bff539a6f5d1c60d70e83d09c8` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push323.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 246452 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push323.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push323-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push323-harness.log`.
- Scratch `tmp/phase-push323/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push323-cleanup.log`, `logs/phase-push323-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH323-AUDIT.md` (this file)
- `scripts/test-push323.py`
- `logs/phase-push323-stagecheck.log`, `logs/phase-push323-commit.log`, `logs/phase-push323-push.log`, `logs/phase-push323-seed.log`, `logs/phase-push323-harness.log`, `logs/phase-push323-cleanup.log`, `logs/phase-push323-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
