# PUSH275 — commit+push since PUSH274

## STEP0
- HEAD (expected, actual): `303e82028936ecff8c1f0aa0588822cfece1d4ce` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH274-AUDIT.md` (4253 B, absent vs HEAD)
  - `scripts/test-push274.py` (10389 B, absent vs HEAD)
  - `STATUS179-AUDIT.md` (52816 B, absent vs HEAD)
  - `scripts/test-status179.py` (17728 B, absent vs HEAD)
  - `RELEASE175-AUDIT.md` (29648 B, absent vs HEAD)
  - `scripts/test-release175.py` (16170 B, absent vs HEAD)
  - `HEALTH201-AUDIT.md` (22095 B, absent vs HEAD)
  - `scripts/test-health201.py` (4619 B, absent vs HEAD)
  - `ASSETS188-AUDIT.md` (26088 B, absent vs HEAD)
  - `scripts/test-assets188.py` (9425 B, absent vs HEAD)
  - `TMPIMAGE176-AUDIT.md` (22439 B, absent vs HEAD)
  - `scripts/test-tmpimage176.py` (5679 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen (initial probe derived 11: `scripts/test-status179.py` missing and `STATUS179-AUDIT.md` 52267 B; script then appeared and STATUS179 grew to 52816 B. Polls0-5, 12s each, `logs/phase-push275-probe.log`: derived12 hashes/sizes stable, total 221349 B; excluded lanes on disk grew from 8 files at poll0 to 10 files by poll3). Re-derive polls0-5: derived 12 stable. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 221349 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 stagecheck freeze, not staged: `RELEASE200-AUDIT.md`, `scripts/test-release200.py`, `acpi/HANGSYNTH162-AUDIT.md`, `scripts/test-hangsynth162.py`, `ASSETS225-AUDIT.md`, `scripts/test-assets225.py`, `TMPIMAGE237-AUDIT.md`, `scripts/test-tmpimage237.py`, `PHOTOREC39-AUDIT.md`, `scripts/test-photorec39.py` (10 lane files; 5 lanes present at stagecheck; STATUS180 absent at freeze). Present lane tokens tree-scoped (`RELEASE200`, `HANGSYNTH162`, `ASSETS225`, `TMPIMAGE237`, `PHOTOREC39`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == freeze/stagecheck, disk==staged, no excluded, <1 MiB, 221349 B — `logs/phase-push275-stagecheck.log`).
- Commit: `b87a07d649c86db12d5c660d68a6fdccafe02101`
  - Subject: `work: push274 record, status179, release175, health201, assets188, tmpimage176`
  - Parent: `303e82028936ecff8c1f0aa0588822cfece1d4ce`
  - Diff: exactly 12 files, 221349 B, 2541 insertions.
- Push: no-force, `303e820..b87a07d HEAD -> main`. `git ls-remote origin HEAD` == `b87a07d649c86db12d5c660d68a6fdccafe02101` == HEAD — `logs/phase-push275-push.log`.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push275.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 221349 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push275.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push275-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push275-run1.log`.
- Scratch `tmp/phase-push275/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push275-cleanup.log`, `logs/phase-push275-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH275-AUDIT.md` (this file)
- `scripts/test-push275.py`
- `logs/phase-push275-probe.log`, `logs/phase-push275-stagecheck.log`, `logs/phase-push275-push.log`, `logs/phase-push275-seed.log`, `logs/phase-push275-run1.log`, `logs/phase-push275-cleanup.log`, `logs/phase-push275-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
