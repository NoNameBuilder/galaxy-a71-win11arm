# PUSH234 — commit+push since PUSH233

## STEP0
- HEAD (expected, actual): `a2aa749d164da4df6faaab91f65fe6ef3becaf55` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH233-AUDIT.md` (4386 B, absent vs HEAD)
  - `scripts/test-push233.py` (10767 B, absent vs HEAD)
  - `STATUS140-AUDIT.md` (43451 B, absent vs HEAD)
  - `scripts/test-status140.py` (15042 B, absent vs HEAD)
  - `RELEASE134-AUDIT.md` (27160 B, absent vs HEAD)
  - `scripts/test-release134.py` (14684 B, absent vs HEAD)
  - `HEALTH160-AUDIT.md` (20369 B, absent vs HEAD)
  - `scripts/test-health160.py` (5158 B, absent vs HEAD)
  - `ASSETS147-AUDIT.md` (42790 B, absent vs HEAD)
  - `scripts/test-assets147.py` (34642 B, absent vs HEAD)
  - `TMPIMAGE135-AUDIT.md` (19442 B, absent vs HEAD)
  - `scripts/test-tmpimage135.py` (4829 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (initial probe 2026-12-12T07:42:20+02:00 `STATUS141-AUDIT.md`, `HANGSYNTH129` audit+script present (3 files), `RELEASE151`/`ASSETS174`/`TMPIMAGE182`/`STOCKREADY33` absent; poll0 2026-12-12T07:42:29+02:00 +`scripts/test-status141.py`, +`STOCKREADY33-AUDIT.md` (5 files); poll1 2026-12-12T07:42:41+02:00 same present list), so freeze poll1 2026-12-12T07:42:41+02:00 governs (poll0==poll1 stable; all 12 candidate sizes/hashes unchanged poll0-poll1, 242720 B total). Actual list governs. No ambiguity.
- Total committed blobs 242720 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll1 2026-12-12T07:42:41+02:00), not staged: `STATUS141-AUDIT.md`, `scripts/test-status141.py`, `acpi/HANGSYNTH129-AUDIT.md`, `scripts/test-hangsynth129.py`, `STOCKREADY33-AUDIT.md` (5 files; `RELEASE151-AUDIT.md`, `scripts/test-release151.py`, `ASSETS174-AUDIT.md`, `scripts/test-assets174.py`, `TMPIMAGE182-AUDIT.md`, `scripts/test-tmpimage182.py`, `scripts/test-stockready33.py` absent). Present lane tokens tree-scoped (`STATUS141`, `HANGSYNTH129`, `STOCKREADY33`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 242720 B).
- Commit: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  - Subject: `work: push233 record, status140, release134, health160, assets147, tmpimage135`
  - Parent: `a2aa749d164da4df6faaab91f65fe6ef3becaf55`
  - Diff: exactly 12 files, 242720 B, 2685 insertions, 0 deletions.
- Push: no-force, `a2aa749..2e7d736 main`. `git ls-remote origin HEAD` == `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push234.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 242720 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push234.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push234-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push234-run1.log`.
- Scratch `tmp/phase-push234/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push234-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH234-AUDIT.md` (this file)
- `scripts/test-push234.py`
- `logs/phase-push234-seed.log`, `logs/phase-push234-run1.log`, `logs/phase-push234-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
