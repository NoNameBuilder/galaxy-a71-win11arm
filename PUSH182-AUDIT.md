# PUSH182 — commit+push since PUSH181

## STEP0
- HEAD (expected, actual): `de3948362bd730439c2c831342b6714c22606d04` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH181-AUDIT.md` (4026 B, absent vs HEAD)
  - `scripts/test-push181.py` (10197 B, absent vs HEAD)
  - `STATUS88-AUDIT.md` (54635 B, absent vs HEAD)
  - `scripts/test-status88.py` (18503 B, absent vs HEAD)
  - `RELEASE82-AUDIT.md` (28768 B, absent vs HEAD)
  - `scripts/test-release82.py` (15439 B, absent vs HEAD)
  - `HEALTH108-AUDIT.md` (16852 B, absent vs HEAD)
  - `scripts/test-health108.py` (2894 B, absent vs HEAD)
  - `ASSETS95-AUDIT.md` (16802 B, absent vs HEAD)
  - `scripts/test-assets95.py` (10928 B, absent vs HEAD)
  - `TMPIMAGE83-AUDIT.md` (19764 B, absent vs HEAD)
  - `scripts/test-tmpimage83.py` (4926 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: STATUS88 lane files absent on poll0, `STATUS88-AUDIT.md` present at poll1 (54603 B, `scripts/test-status88.py` still absent), both present at poll2 (`STATUS88-AUDIT.md` 54635 B, `scripts/test-status88.py` 18503 B); polled ≤5×12s, stable sizes/hashes unchanged (poll2==poll3), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 203734 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `RELEASE83-AUDIT.md`, `scripts/test-release83.py`, `acpi/HANGSYNTH79-AUDIT.md`, `scripts/test-hangsynth79.py`, `ASSETS102-AUDIT.md`, `scripts/test-assets102.py`, `TMPIMAGE101-AUDIT.md`, `scripts/test-tmpimage101.py`, `PITGATE14-AUDIT.md`, `scripts/test-pitgate14.py`. Absent at STEP0 probe: `STATUS89` lane files. All excluded lane tokens (`STATUS89`, `RELEASE83`, `HANGSYNTH79`, `ASSETS102`, `TMPIMAGE101`, `PITGATE14`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 203734 B).
- Commit: `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`
  - Subject: `work: push181 record, status88, release82, health108, assets95, tmpimage83`
  - Parent: `de3948362bd730439c2c831342b6714c22606d04`
  - Diff: exactly 12 files, 203734 B, 2658 insertions, 0 deletions.
- Push: no-force, `de39483..c10d4bc main -> main`. `git ls-remote origin HEAD` == `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push182.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 203734 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push182.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push182-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push182.log`.
- Scratch `tmp/phase-push182/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push182-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH182-AUDIT.md` (this file)
- `scripts/test-push182.py`
- `logs/phase-push182-seed.log`, `logs/phase-push182.log`, `logs/phase-push182-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
