# PUSH292 — commit+push since PUSH291

## STEP0
- HEAD (expected, actual): `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH291-AUDIT.md` (4389 B, absent vs HEAD)
  - `scripts/test-push291.py` (10642 B, absent vs HEAD)
  - `STATUS193-AUDIT.md` (59005 B, absent vs HEAD)
  - `scripts/test-status193.py` (17038 B, absent vs HEAD)
  - `RELEASE192-AUDIT.md` (29569 B, absent vs HEAD)
  - `scripts/test-release192.py` (15737 B, absent vs HEAD)
  - `HEALTH218-AUDIT.md` (20170 B, absent vs HEAD)
  - `scripts/test-health218.py` (4224 B, absent vs HEAD)
  - `ASSETS205-AUDIT.md` (27893 B, absent vs HEAD)
  - `scripts/test-assets205.py` (10691 B, absent vs HEAD)
  - `TMPIMAGE193-AUDIT.md` (21579 B, absent vs HEAD)
  - `scripts/test-tmpimage193.py` (5001 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: probe0 `TMPIMAGE263-AUDIT.md`+`scripts/test-tmpimage263.py`+`PITGATE44-AUDIT.md` present (`scripts/test-pitgate44.py` absent), `STATUS194`/`RELEASE225`/`ASSETS252`/`HANGSYNTH180` absent; poll0 `STATUS194-AUDIT.md`, `RELEASE225-AUDIT.md`+`scripts/test-release225.py`, `ASSETS252-AUDIT.md`, `scripts/test-pitgate44.py` appeared; poll1 `scripts/test-status194.py`+`scripts/test-assets252.py` appeared; poll2 `scripts/test-status194.py` size changed 17908→17858, stable polls2-4; `acpi/HANGSYNTH180-AUDIT.md`+`scripts/test-hangsynth180.py` absent all polls; 12 candidates stable size+sha probe0+polls0-4; polled 5×12s stability; re-derived final list governs (`logs/phase-push292-poll.log`, `logs/phase-push292-probe0.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 225938 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `STATUS194-AUDIT.md`, `scripts/test-status194.py`, `RELEASE225-AUDIT.md`, `scripts/test-release225.py`, `ASSETS252-AUDIT.md`, `scripts/test-assets252.py`, `TMPIMAGE263-AUDIT.md`, `scripts/test-tmpimage263.py`, `PITGATE44-AUDIT.md`, `scripts/test-pitgate44.py` (10 lane files; 5 lanes present at STEP0 final; `HANGSYNTH180` absent at STEP0 final). Present lane tokens tree-scoped (`STATUS194`, `RELEASE225`, `ASSETS252`, `TMPIMAGE263`, `PITGATE44`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 225938 B; `logs/phase-push292-stagecheck.log`).
- Commit: `2651c077c5e64a976ab8f81b47167e13b2d0c94b`
  - Subject: `work: push291 record, status193, release192, health218, assets205, tmpimage193`
  - Parent: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  - Diff: exactly 12 files, 225938 B, 2346 insertions.
- Push: no-force, `1e2bc1a..2651c07 main -> main`. `git ls-remote origin HEAD` == `2651c077c5e64a976ab8f81b47167e13b2d0c94b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push292.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 225938 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push292.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push292-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push292-harness.log`.
- Scratch `tmp/phase-push292/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push292-cleanup.log`, `logs/phase-push292-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH292-AUDIT.md` (this file)
- `scripts/test-push292.py`
- `logs/phase-push292-probe0.log`, `logs/phase-push292-poll.log`, `logs/phase-push292-stagecheck.log`, `logs/phase-push292-seed.log`, `logs/phase-push292-harness.log`, `logs/phase-push292-cleanup.log`, `logs/phase-push292-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
