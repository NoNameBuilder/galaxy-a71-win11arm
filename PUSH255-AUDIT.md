# PUSH255 — commit+push since PUSH254

## STEP0
- HEAD (expected, actual): `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH254-AUDIT.md` (3678 B, absent vs HEAD)
  - `scripts/test-push254.py` (9895 B, absent vs HEAD)
  - `STATUS161-AUDIT.md` (47375 B, absent vs HEAD)
  - `scripts/test-status161.py` (14991 B, absent vs HEAD)
  - `RELEASE155-AUDIT.md` (29316 B, absent vs HEAD)
  - `scripts/test-release155.py` (15343 B, absent vs HEAD)
  - `HEALTH181-AUDIT.md` (19854 B, absent vs HEAD)
  - `scripts/test-health181.py` (4320 B, absent vs HEAD)
  - `ASSETS168-AUDIT.md` (20983 B, absent vs HEAD)
  - `scripts/test-assets168.py` (7008 B, absent vs HEAD)
  - `TMPIMAGE156-AUDIT.md` (22628 B, absent vs HEAD)
  - `scripts/test-tmpimage156.py` (6092 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: `STATUS161` audit+script absent at polls 0-1 (count 10), audit appeared poll2, script poll4, poll5 count 12 stable — 5×12s polls in `logs/phase-push255-probe.log`. Actual list governs. No ambiguity.
- Total committed blobs 201483 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE178-AUDIT.md`, `scripts/test-release178.py`, `acpi/HANGSYNTH147-AUDIT.md`, `scripts/test-hangsynth147.py`, `ASSETS202-AUDIT.md`, `scripts/test-assets202.py`, `TMPIMAGE208-AUDIT.md`, `scripts/test-tmpimage208.py`, `DEVSESS36-AUDIT.md`, `scripts/test-devsess36.py` (10 lane files). Present lane tokens tree-scoped (`RELEASE178`, `HANGSYNTH147`, `ASSETS202`, `TMPIMAGE208`, `DEVSESS36`). `STATUS162` audit+script absent at STEP0. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze; no excluded, <1 MiB, 201483 B).
- Commit: `627871049c702d252f444767e810e6df7c1eb1ca`
  - Subject: `work: push254 record, status161, release155, health181, assets168, tmpimage156`
  - Parent: `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`
  - Diff: exactly 12 files, 201483 B, 2363 insertions, 0 deletions.
- Push: no-force, `f5e76ef..6278710 main -> main`. `git ls-remote origin HEAD` == `627871049c702d252f444767e810e6df7c1eb1ca` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push255.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 201483 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push255.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push255-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push255-run1.log`.
- Scratch `tmp/phase-push255/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push255-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH255-AUDIT.md` (this file)
- `scripts/test-push255.py`
- `logs/phase-push255-probe.log`, `logs/phase-push255-stagecheck.log`, `logs/phase-push255-seed.log`, `logs/phase-push255-run1.log`, `logs/phase-push255-cleanup.log`, `logs/phase-push255-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
