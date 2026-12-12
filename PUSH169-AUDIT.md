# PUSH169 — commit+push since PUSH168

## STEP0
- HEAD (expected, actual): `be06d14c86055b5476bb9d2747a003d036633f9b` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked):
  - `PUSH168-AUDIT.md` (3938 B, absent vs HEAD)
  - `scripts/test-push168.py` (10083 B, absent vs HEAD)
  - `STATUS75-AUDIT.md` (49778 B, absent vs HEAD)
  - `scripts/test-status75.py` (14970 B, absent vs HEAD)
  - `RELEASE66-AUDIT.md` (30199 B, absent vs HEAD)
  - `scripts/test-release66.py` (16560 B, absent vs HEAD)
  - `HEALTH93-AUDIT.md` (17543 B, absent vs HEAD)
  - `scripts/test-health93.py` (3312 B, absent vs HEAD)
  - `ASSETS82-AUDIT.md` (16996 B, absent vs HEAD)
  - `scripts/test-assets82.py` (10637 B, absent vs HEAD)
  - `TMPIMAGE70-AUDIT.md` (19149 B, absent vs HEAD)
  - `scripts/test-tmpimage70.py` (4879 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0 freeze. Derived whitelist = 12. No ambiguity at freeze (HEAD unchanged; staged blobs == STEP0 disk blobs).
- Total committed blobs 198044 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE67-AUDIT.md` (`scripts/test-release67.py` absent), `acpi/HANGSYNTH66-AUDIT.md`, `scripts/test-hangsynth66.py`, `ASSETS83-AUDIT.md`, `scripts/test-assets83.py`, `TMPIMAGE79-AUDIT.md`, `scripts/test-tmpimage79.py`, `HANGRC2-AUDIT.md`, `scripts/test-hangrc2.py`. `STATUS76` pair absent on disk at STEP0. All excluded lane tokens (`STATUS76`, `RELEASE67`, `HANGSYNTH66`, `ASSETS83`, `TMPIMAGE79`, `HANGRC2`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `093a3aec29c966d0f660da13fcca2df228e27078`
  - Subject: `work: push168 record, status75, release66, health93, assets82, tmpimage70`
  - Parent: `be06d14c86055b5476bb9d2747a003d036633f9b`
  - Diff: exactly 12 files, 198044 B, 2791 insertions, 0 deletions.
- Push: no-force, `be06d14..093a3ae main -> main`. `git ls-remote origin HEAD` == `093a3aec29c966d0f660da13fcca2df228e27078` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push169.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 198044 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push169.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push169-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push169-pass.log`.
- Scratch `tmp/phase-push169/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push169-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH169-AUDIT.md` (this file)
- `scripts/test-push169.py`
- `logs/phase-push169-seed.log`, `logs/phase-push169-pass.log`, `logs/phase-push169-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
