# PUSH194 — commit+push since PUSH193

## STEP0
- HEAD (expected, actual): `67566c6d297be3c4ddb700d1294692d533bcf411` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH193-AUDIT.md` (4402 B, absent vs HEAD)
  - `scripts/test-push193.py` (10370 B, absent vs HEAD)
  - `STATUS100-AUDIT.md` (43872 B, absent vs HEAD)
  - `scripts/test-status100.py` (16500 B, absent vs HEAD)
  - `RELEASE94-AUDIT.md` (27691 B, absent vs HEAD)
  - `scripts/test-release94.py` (15357 B, absent vs HEAD)
  - `HEALTH120-AUDIT.md` (15443 B, absent vs HEAD)
  - `scripts/test-health120.py` (2859 B, absent vs HEAD)
  - `ASSETS107-AUDIT.md` (20482 B, absent vs HEAD)
  - `scripts/test-assets107.py` (15411 B, absent vs HEAD)
  - `TMPIMAGE95-AUDIT.md` (18291 B, absent vs HEAD)
  - `scripts/test-tmpimage95.py` (4781 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing on disk during probe — `RELEASE101-AUDIT.md` appearing poll1 (28232 B), `scripts/test-release101.py`, `ASSETS119-AUDIT.md` and `scripts/test-assets119.py` appearing poll3 (33056 B, 21176 B); polled 5×12s (poll0 2026-12-12T06:00:57+02:00 through poll5 2026-12-12T06:01:57+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll5, 195459 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 195459 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS103-AUDIT.md` (47490 B), `scripts/test-status103.py` (17937 B), `RELEASE101-AUDIT.md` (28232 B), `scripts/test-release101.py` (16274 B), `acpi/HANGSYNTH94-AUDIT.md` (55283 B), `scripts/test-hangsynth94.py` (11927 B), `ASSETS119-AUDIT.md` (33056 B), `scripts/test-assets119.py` (21176 B), `TMPIMAGE121-AUDIT.md` (19884 B), `scripts/test-tmpimage121.py` (4888 B), `DEVSESS20-AUDIT.md` (17498 B), `scripts/test-devsess20.py` (3894 B). All excluded lane tokens (`STATUS103`, `RELEASE101`, `HANGSYNTH94`, `ASSETS119`, `TMPIMAGE121`, `DEVSESS20`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 195459 B).
- Commit: `afac6fd4f94dd2ead073879c58c213d6e3fff67b`
  - Subject: `work: push193 record, status100, release94, health120, assets107, tmpimage95`
  - Parent: `67566c6d297be3c4ddb700d1294692d533bcf411`
  - Diff: exactly 12 files, 195459 B, 2741 insertions, 0 deletions.
- Push: no-force, `67566c6..afac6fd main -> main`. `git ls-remote origin HEAD` == `afac6fd4f94dd2ead073879c58c213d6e3fff67b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push194.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 195459 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push194.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push194-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push194-run1.log`.
- Scratch `tmp/phase-push194/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push194-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH194-AUDIT.md` (this file)
- `scripts/test-push194.py`
- `logs/phase-push194-seed.log`, `logs/phase-push194-run1.log`, `logs/phase-push194-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
