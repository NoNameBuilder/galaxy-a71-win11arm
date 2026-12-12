# PUSH293 — commit+push since PUSH292

## STEP0
- HEAD (expected, actual): `2651c077c5e64a976ab8f81b47167e13b2d0c94b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH292-AUDIT.md` (4777 B, absent vs HEAD)
  - `scripts/test-push292.py` (10791 B, absent vs HEAD)
  - `STATUS194-AUDIT.md` (61502 B, absent vs HEAD)
  - `scripts/test-status194.py` (17858 B, absent vs HEAD)
  - `RELEASE193-AUDIT.md` (29914 B, absent vs HEAD)
  - `scripts/test-release193.py` (15829 B, absent vs HEAD)
  - `HEALTH219-AUDIT.md` (20202 B, absent vs HEAD)
  - `scripts/test-health219.py` (4069 B, absent vs HEAD)
  - `ASSETS206-AUDIT.md` (28861 B, absent vs HEAD)
  - `scripts/test-assets206.py` (11222 B, absent vs HEAD)
  - `TMPIMAGE194-AUDIT.md` (21541 B, absent vs HEAD)
  - `scripts/test-tmpimage194.py` (5076 B, absent vs HEAD)
- Candidates checked: 12 expected candidates, 12 derived. Transient probe seen: probe0 `scripts/test-status195.py` (17078 B), `acpi/HANGSYNTH180-AUDIT.md`+`scripts/test-hangsynth180.py`, `ASSETS253-AUDIT.md` present (`scripts/test-assets253.py` absent); poll0 `scripts/test-status195.py` size changed 17078→17174; poll1 `STATUS195-AUDIT.md` size changed 60003→60066, `acpi/HANGSYNTH180-AUDIT.md` 79832→79943, `ASSETS253-AUDIT.md` 17767→17979 and `scripts/test-assets253.py` appeared (7207 B); polls1-3 stable; poll4 `STATUS195-AUDIT.md` size changed 60066→60133; 12 candidates stable size+sha probe0+polls0-4+final; polled 5 polls 12s apart (≤5×12s stability); re-derived final list governs (`logs/phase-push293-poll.log`, `logs/phase-push293-probe0.log`); stagecheck disk==staged==probe. Actual list governs; no ambiguity at freeze/stagecheck.
- Total committed blobs 231642 B < 1 MiB.

## Exclusions (STEP0 final actual)
- Present on disk at STEP0 final, not staged: `STATUS195-AUDIT.md`, `scripts/test-status195.py`, `RELEASE226-AUDIT.md`, `scripts/test-release226.py`, `acpi/HANGSYNTH180-AUDIT.md`, `scripts/test-hangsynth180.py`, `ASSETS253-AUDIT.md`, `scripts/test-assets253.py`, `TMPIMAGE264-AUDIT.md`, `scripts/test-tmpimage264.py`, `PHOTOREC45-AUDIT.md`, `scripts/test-photorec45.py` (12 lane files; 6 lanes present at STEP0 final). Present lane tokens tree-scoped (`STATUS195`, `RELEASE226`, `HANGSYNTH180`, `ASSETS253`, `TMPIMAGE264`, `PHOTOREC45`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blob sizes == probe, disk==staged, no excluded, <1 MiB, 231642 B; `logs/phase-push293-stagecheck.log`).
- Commit: `052739acc5e0033be362b0cd9f55ceedf240a307`
  - Subject: `work: push292 record, status194, release193, health219, assets206, tmpimage194`
  - Parent: `2651c077c5e64a976ab8f81b47167e13b2d0c94b`
  - Diff: exactly 12 files, 231642 B, 2381 insertions.
- Push: no-force, `2651c07..052739a main -> main`. `git ls-remote origin HEAD` == `052739acc5e0033be362b0cd9f55ceedf240a307` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push293.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 231642 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push293.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push293-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push293-harness.log`.
- Scratch `tmp/phase-push293/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push293-cleanup.log`, `logs/phase-push293-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH293-AUDIT.md` (this file)
- `scripts/test-push293.py`
- `logs/phase-push293-probe0.log`, `logs/phase-push293-poll.log`, `logs/phase-push293-stagecheck.log`, `logs/phase-push293-seed.log`, `logs/phase-push293-harness.log`, `logs/phase-push293-cleanup.log`, `logs/phase-push293-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
