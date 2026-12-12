# PUSH256 — commit+push since PUSH255

## STEP0
- HEAD (expected, actual): `627871049c702d252f444767e810e6df7c1eb1ca` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH255-AUDIT.md` (4037 B, absent vs HEAD)
  - `scripts/test-push255.py` (10320 B, absent vs HEAD)
  - `STATUS162-AUDIT.md` (42825 B, absent vs HEAD)
  - `scripts/test-status162.py` (14927 B, absent vs HEAD)
  - `RELEASE156-AUDIT.md` (29261 B, absent vs HEAD)
  - `scripts/test-release156.py` (15464 B, absent vs HEAD)
  - `HEALTH182-AUDIT.md` (20012 B, absent vs HEAD)
  - `scripts/test-health182.py` (4259 B, absent vs HEAD)
  - `ASSETS169-AUDIT.md` (21478 B, absent vs HEAD)
  - `scripts/test-assets169.py` (7353 B, absent vs HEAD)
  - `TMPIMAGE157-AUDIT.md` (22285 B, absent vs HEAD)
  - `scripts/test-tmpimage157.py` (6150 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: `scripts/test-status162.py` absent at polls 0-2 (count 11), appeared poll3, polls 3-5 count 12 stable — 5×12s polls in `logs/phase-push256-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 198371 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged: `RELEASE180-AUDIT.md`, `acpi/HANGSYNTH148-AUDIT.md`, `ASSETS203-AUDIT.md`, `scripts/test-assets203.py`, `TMPIMAGE210-AUDIT.md`, `scripts/test-tmpimage210.py`, `PHOTOREC34-AUDIT.md`, `scripts/test-photorec34.py` (8 lane files). Present lane tokens tree-scoped (`RELEASE180`, `HANGSYNTH148`, `ASSETS203`, `TMPIMAGE210`, `PHOTOREC34`). `STATUS163` audit+script absent at STEP0. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 198371 B).
- Commit: `602e99cc7348bc19f929ecffda51e51e50c3ee0b`
  - Subject: `work: push255 record, status162, release156, health182, assets169, tmpimage157`
  - Parent: `627871049c702d252f444767e810e6df7c1eb1ca`
  - Diff: exactly 12 files, 198371 B, 2360 insertions, 0 deletions.
- Push: no-force, `6278710..602e99c main -> main`. `git ls-remote origin HEAD` == `602e99cc7348bc19f929ecffda51e51e50c3ee0b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push256.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 198371 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push256.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push256-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push256-run1.log`.
- Scratch `tmp/phase-push256/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push256-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH256-AUDIT.md` (this file)
- `scripts/test-push256.py`
- `logs/phase-push256-probe0.log`, `logs/phase-push256-probe.log`, `logs/phase-push256-probe-final.log`, `logs/phase-push256-stagecheck.log`, `logs/phase-push256-seed.log`, `logs/phase-push256-run1.log`, `logs/phase-push256-cleanup.log`, `logs/phase-push256-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
