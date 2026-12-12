# PUSH229 — commit+push since PUSH228

## STEP0
- HEAD (expected, actual): `67187280a58b5349dda8b4e67b6e7c73b024ab10` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH228-AUDIT.md` (4451 B, absent vs HEAD)
  - `scripts/test-push228.py` (10651 B, absent vs HEAD)
  - `STATUS135-AUDIT.md` (42122 B, absent vs HEAD)
  - `scripts/test-status135.py` (15382 B, absent vs HEAD)
  - `RELEASE129-AUDIT.md` (30781 B, absent vs HEAD)
  - `scripts/test-release129.py` (17387 B, absent vs HEAD)
  - `HEALTH155-AUDIT.md` (17074 B, absent vs HEAD)
  - `scripts/test-health155.py` (4106 B, absent vs HEAD)
  - `ASSETS142-AUDIT.md` (31286 B, absent vs HEAD)
  - `scripts/test-assets142.py` (29757 B, absent vs HEAD)
  - `TMPIMAGE130-AUDIT.md` (21382 B, absent vs HEAD)
  - `scripts/test-tmpimage130.py` (6091 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:31:36+02:00 `ASSETS168` script absent, `HANGSYNTH126` 44173 B, `STOCKREADY32` 10498+9900 B; poll1 2026-12-12T07:31:48+02:00 `ASSETS168` script appeared 7008 B, `HANGSYNTH126` 44238 B, `STOCKREADY32` 10624+9959 B; poll2 2026-12-12T07:32:00+02:00 identical to poll1), so freeze poll2 2026-12-12T07:32:00+02:00 governs (all 12 candidate sizes/hashes unchanged across all polls poll0-poll2, 230470 B total). Actual list governs. No ambiguity.
- Total committed blobs 230470 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2 2026-12-12T07:32:00+02:00), not staged: `RELEASE146-AUDIT.md` (26897 B), `scripts/test-release146.py` (14700 B), `acpi/HANGSYNTH126-AUDIT.md` (44238 B), `scripts/test-hangsynth126.py` (10949 B), `ASSETS168-AUDIT.md` (20983 B), `scripts/test-assets168.py` (7008 B), `TMPIMAGE175-AUDIT.md` (21650 B), `scripts/test-tmpimage175.py` (5336 B), `STOCKREADY32-AUDIT.md` (10624 B), `scripts/test-stockready32.py` (9959 B) (10 files). Present lane tokens tree-scoped (`RELEASE146`, `HANGSYNTH126`, `ASSETS168`, `TMPIMAGE175`, `STOCKREADY32`). `STATUS138` lane absent at freeze (diff-scoped only). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 230470 B).
- Commit: `40d57714f1b59f7132a9eba0db8d054095780421`
  - Subject: `work: push228 record, status135, release129, health155, assets142, tmpimage130`
  - Parent: `67187280a58b5349dda8b4e67b6e7c73b024ab10`
  - Diff: exactly 12 files, 230470 B, 2617 insertions, 0 deletions.
- Push: no-force, `6718728..40d5771 main`. `git ls-remote origin HEAD` == `40d57714f1b59f7132a9eba0db8d054095780421` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push229.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 230470 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push229.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push229-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push229-run1.log`.
- Scratch `tmp/phase-push229/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push229-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH229-AUDIT.md` (this file)
- `scripts/test-push229.py`
- `logs/phase-push229-step0.log`, `logs/phase-push229-seed.log`, `logs/phase-push229-run1.log`, `logs/phase-push229-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
