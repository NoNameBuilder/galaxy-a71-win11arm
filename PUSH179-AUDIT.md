# PUSH179 — commit+push since PUSH178

## STEP0
- HEAD (expected, actual): `edfd92234d65c254de5f243a84cb297ac6d8d1f9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH178-AUDIT.md` (4176 B, absent vs HEAD)
  - `scripts/test-push178.py` (10172 B, absent vs HEAD)
  - `STATUS85-AUDIT.md` (47711 B, absent vs HEAD)
  - `scripts/test-status85.py` (16762 B, absent vs HEAD)
  - `RELEASE79-AUDIT.md` (28373 B, absent vs HEAD)
  - `scripts/test-release79.py` (15388 B, absent vs HEAD)
  - `HEALTH105-AUDIT.md` (16369 B, absent vs HEAD)
  - `scripts/test-health105.py` (3102 B, absent vs HEAD)
  - `ASSETS92-AUDIT.md` (17905 B, absent vs HEAD)
  - `scripts/test-assets92.py` (12259 B, absent vs HEAD)
  - `TMPIMAGE80-AUDIT.md` (18303 B, absent vs HEAD)
  - `scripts/test-tmpimage80.py` (4452 B, absent vs HEAD)
- Candidates checked: 12 expected. No transient probe seen (all 12 present at first probe); re-derive before staging showed all 12 sizes/hashes unchanged (total 194972 B), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 194972 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `ASSETS98-AUDIT.md`, `scripts/test-assets98.py`, `TMPIMAGE97-AUDIT.md`, `scripts/test-tmpimage97.py`, `PITGATE13-AUDIT.md`, `scripts/test-pitgate13.py`. Absent at STEP0 probe: `STATUS86`, `RELEASE80`, `HANGSYNTH77` lane files. All excluded lane tokens (`STATUS86`, `RELEASE80`, `HANGSYNTH77`, `ASSETS98`, `TMPIMAGE97`, `PITGATE13`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at freeze).
- Commit: `8f8701d67909d456afa73c868cc72b939420fab1`
  - Subject: `work: push178 record, status85, release79, health105, assets92, tmpimage80`
  - Parent: `edfd92234d65c254de5f243a84cb297ac6d8d1f9`
  - Diff: exactly 12 files, 194972 B, 2578 insertions, 0 deletions.
- Push: no-force, `edfd922..8f8701d main -> main`. `git ls-remote origin HEAD` == `8f8701d67909d456afa73c868cc72b939420fab1` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push179.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 194972 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push179.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push179-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push179.log`.
- Scratch `tmp/phase-push179/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push179-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH179-AUDIT.md` (this file)
- `scripts/test-push179.py`
- `logs/phase-push179-seed.log`, `logs/phase-push179.log`, `logs/phase-push179-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
