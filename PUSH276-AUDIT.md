# PUSH276 — commit+push since PUSH275

## STEP0
- HEAD (expected, actual): `b87a07d649c86db12d5c660d68a6fdccafe02101` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH275-AUDIT.md` (4433 B, absent vs HEAD)
  - `scripts/test-push275.py` (10546 B, absent vs HEAD)
  - `STATUS180-AUDIT.md` (55560 B, absent vs HEAD)
  - `scripts/test-status180.py` (18861 B, absent vs HEAD)
  - `RELEASE176-AUDIT.md` (30402 B, absent vs HEAD)
  - `scripts/test-release176.py` (16365 B, absent vs HEAD)
  - `HEALTH202-AUDIT.md` (19881 B, absent vs HEAD)
  - `scripts/test-health202.py` (4404 B, absent vs HEAD)
  - `ASSETS189-AUDIT.md` (19433 B, absent vs HEAD)
  - `scripts/test-assets189.py` (6675 B, absent vs HEAD)
  - `TMPIMAGE177-AUDIT.md` (22352 B, absent vs HEAD)
  - `scripts/test-tmpimage177.py` (5785 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. No transient probe seen (first probe derived 12; stagecheck hashes/sizes stable, total 214697 B — `logs/phase-push276-probe.log`, `logs/phase-push276-stagecheck.log`). Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 214697 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH163-AUDIT.md`, `scripts/test-hangsynth163.py`, `ASSETS227-AUDIT.md`, `scripts/test-assets227.py`, `STOCKREADY44-AUDIT.md`, `scripts/test-stockready44.py` (6 lane files; 3 lanes present at STEP0; STATUS181, RELEASE202, TMPIMAGE239 absent at STEP0). Present lane tokens tree-scoped (`HANGSYNTH163`, `ASSETS227`, `STOCKREADY44`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 214697 B — `logs/phase-push276-stagecheck.log`).
- Commit: `a46b3071d168a57264537c157d3ee805ef354f69`
  - Subject: `work: push275 record, status180, release176, health202, assets189, tmpimage177`
  - Parent: `b87a07d649c86db12d5c660d68a6fdccafe02101`
  - Diff: exactly 12 files, 214697 B, 2463 insertions.
- Push: no-force, `b87a07d..a46b307 main -> main`. `git ls-remote origin HEAD` == `a46b3071d168a57264537c157d3ee805ef354f69` == HEAD — `logs/phase-push276-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push276.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 214697 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push276.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push276-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push276-run1.log`.
- Scratch `tmp/phase-push276/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push276-cleanup.log`, `logs/phase-push276-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH276-AUDIT.md` (this file)
- `scripts/test-push276.py`
- `logs/phase-push276-probe.log`, `logs/phase-push276-stagecheck.log`, `logs/phase-push276-push.log`, `logs/phase-push276-seed.log`, `logs/phase-push276-run1.log`, `logs/phase-push276-cleanup.log`, `logs/phase-push276-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
