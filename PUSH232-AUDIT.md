# PUSH232 — commit+push since PUSH231

## STEP0
- HEAD (expected, actual): `0c07af97866a1133a8acaa23a5c8ae37c56579ac` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH231-AUDIT.md` (4179 B, absent vs HEAD)
  - `scripts/test-push231.py` (10530 B, absent vs HEAD)
  - `STATUS138-AUDIT.md` (44682 B, absent vs HEAD)
  - `scripts/test-status138.py` (14884 B, absent vs HEAD)
  - `RELEASE132-AUDIT.md` (29451 B, absent vs HEAD)
  - `scripts/test-release132.py` (15889 B, absent vs HEAD)
  - `HEALTH158-AUDIT.md` (19438 B, absent vs HEAD)
  - `scripts/test-health158.py` (4415 B, absent vs HEAD)
  - `ASSETS145-AUDIT.md` (40496 B, absent vs HEAD)
  - `scripts/test-assets145.py` (32418 B, absent vs HEAD)
  - `TMPIMAGE133-AUDIT.md` (19600 B, absent vs HEAD)
  - `scripts/test-tmpimage133.py` (4809 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (initial probe 2026-12-12T07:37:11+02:00 `RELEASE148` audit+script, `HANGSYNTH128` script present, `STATUS140`/`ASSETS171` absent; poll0 2026-12-12T07:37:19+02:00 `RELEASE148` audit+script, `HANGSYNTH128` script, `ASSETS171-AUDIT.md` present; poll1 2026-12-12T07:37:31+02:00 `STATUS140-AUDIT.md`, `RELEASE148` audit+script, `HANGSYNTH128` script, `ASSETS171` audit+script present (6 files); poll2 2026-12-12T07:37:43+02:00 same present list), so freeze poll2 2026-12-12T07:37:43+02:00 governs (all 12 candidate sizes/hashes unchanged across initial probe + all polls poll0-poll2, 240791 B total). Actual list governs. No ambiguity.
- Total committed blobs 240791 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2 2026-12-12T07:37:43+02:00), not staged: `STATUS140-AUDIT.md`, `RELEASE148-AUDIT.md`, `scripts/test-release148.py`, `scripts/test-hangsynth128.py`, `ASSETS171-AUDIT.md`, `scripts/test-assets171.py` (6 files). Present lane tokens tree-scoped (`STATUS140`, `RELEASE148`, `HANGSYNTH128`, `ASSETS171`). `TMPIMAGE179`, `DEVSESS30` lanes absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 240791 B).
- Commit: `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`
  - Subject: `work: push231 record, status138, release132, health158, assets145, tmpimage133`
  - Parent: `0c07af97866a1133a8acaa23a5c8ae37c56579ac`
  - Diff: exactly 12 files, 240791 B, 2649 insertions, 0 deletions.
- Push: no-force, `0c07af9..abaa5ed main`. `git ls-remote origin HEAD` == `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push232.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 240791 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push232.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push232-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push232-run1.log`.
- Scratch `tmp/phase-push232/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push232-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH232-AUDIT.md` (this file)
- `scripts/test-push232.py`
- `logs/phase-push232-seed.log`, `logs/phase-push232-run1.log`, `logs/phase-push232-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
