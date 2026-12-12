# PUSH328 — commit+push since PUSH327

## STEP0
- HEAD (expected, actual): `ad03f8f35512296ef8025c33f94076ca59ab743a` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH327-AUDIT.md` (4810 B, absent vs HEAD)
  - `scripts/test-push327.py` (10742 B, absent vs HEAD)
  - `STATUS227-AUDIT.md` (61213 B, absent vs HEAD)
  - `scripts/test-status227.py` (16709 B, absent vs HEAD)
  - `RELEASE228-AUDIT.md` (29523 B, absent vs HEAD)
  - `scripts/test-release228.py` (14411 B, absent vs HEAD)
  - `HEALTH254-AUDIT.md` (15546 B, absent vs HEAD)
  - `scripts/test-health254.py` (4760 B, absent vs HEAD)
  - `ASSETS241-AUDIT.md` (37721 B, absent vs HEAD)
  - `scripts/test-assets241.py` (26133 B, absent vs HEAD)
  - `TMPIMAGE229-AUDIT.md` (20958 B, absent vs HEAD)
  - `scripts/test-tmpimage229.py` (4050 B, absent vs HEAD)
- Candidates checked: 12 expected, 12 derived. No transient probe seen; no polling needed. Actual list governs; no ambiguity.
- Total committed blobs 246576 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `STATUS228-AUDIT.md`, `scripts/test-status228.py`, `RELEASE285-AUDIT.md`, `scripts/test-release285.py`, `acpi/HANGSYNTH215-AUDIT.md`, `scripts/test-hangsynth215.py`, `ASSETS306-AUDIT.md`, `scripts/test-assets306.py`, `TMPIMAGE325-AUDIT.md`, `scripts/test-tmpimage325.py` (`FUZZ2-AUDIT.md` and `scripts/test-fuzz2.py` absent at STEP0) (10 lane files; 5 lanes present at STEP0). Present lane tokens tree-scoped (`STATUS228`, `RELEASE285`, `HANGSYNTH215`, `ASSETS306`, `TMPIMAGE325`). All 6 hard lanes diff-scoped (incl. `FUZZ2`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (set verified before commit; no excluded, <1 MiB, 246576 B).
- Commit: `5f56509ad26b4b964b2c033275e7c6a5131a844e`
  - Subject: `work: push327 record, status227, release228, health254, assets241, tmpimage229`
  - Parent: `ad03f8f35512296ef8025c33f94076ca59ab743a`
  - Diff: exactly 12 files, 246576 B, 2301 insertions.
- Push: no-force, `ad03f8f..5f56509 main -> main`. `git ls-remote origin HEAD` == `5f56509ad26b4b964b2c033275e7c6a5131a844e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push328.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 246576 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push328.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push328-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push328-pass.log`.
- Scratch `tmp/phase-push328/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push328-cleanup.log`, `logs/phase-push328-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH328-AUDIT.md` (this file)
- `scripts/test-push328.py`
- `logs/phase-push328-seed.log`, `logs/phase-push328-pass.log`, `logs/phase-push328-cleanup.log`, `logs/phase-push328-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
