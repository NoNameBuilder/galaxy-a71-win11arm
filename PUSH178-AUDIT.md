# PUSH178 — commit+push since PUSH177

## STEP0
- HEAD (expected, actual): `a98e535f2469e7af21b3d5e37414e3c68392b586` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH177-AUDIT.md` (4027 B, absent vs HEAD)
  - `scripts/test-push177.py` (10138 B, absent vs HEAD)
  - `STATUS84-AUDIT.md` (45781 B, absent vs HEAD)
  - `scripts/test-status84.py` (15996 B, absent vs HEAD)
  - `RELEASE78-AUDIT.md` (28631 B, absent vs HEAD)
  - `scripts/test-release78.py` (15385 B, absent vs HEAD)
  - `HEALTH104-AUDIT.md` (16768 B, absent vs HEAD)
  - `scripts/test-health104.py` (2945 B, absent vs HEAD)
  - `ASSETS91-AUDIT.md` (17277 B, absent vs HEAD)
  - `scripts/test-assets91.py` (11620 B, absent vs HEAD)
  - `TMPIMAGE79-AUDIT.md` (19193 B, absent vs HEAD)
  - `scripts/test-tmpimage79.py` (4287 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen (`scripts/test-release78.py` absent at first probe, then appeared 15545->15385 B during ≤5×12s polls); ≤5×12s poll stability re-derive showed all 12 sizes/hashes unchanged (3×12s, total 192048 B) before staging, so re-derived stable list governs. Actual list governs. No remaining ambiguity.
- Total committed blobs 192048 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `STATUS85-AUDIT.md`, `scripts/test-status85.py`, `RELEASE79-AUDIT.md`, `scripts/test-release79.py`, `acpi/HANGSYNTH75-AUDIT.md`, `scripts/test-hangsynth75.py`, `ASSETS96-AUDIT.md`, `scripts/test-assets96.py`, `TMPIMAGE95-AUDIT.md`, `scripts/test-tmpimage95.py`, `STOCKREADY13-AUDIT.md`, `scripts/test-stockready13.py`. At first STEP0 probe `STATUS85`/`RELEASE79`/`TMPIMAGE95` lane files were absent; they appeared during polls and were present at freeze — all excluded regardless. All excluded lane tokens (`STATUS85`, `RELEASE79`, `HANGSYNTH75`, `ASSETS96`, `TMPIMAGE95`, `STOCKREADY13`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at freeze).
- Commit: `edfd92234d65c254de5f243a84cb297ac6d8d1f9`
  - Subject: `work: push177 record, status84, release78, health104, assets91, tmpimage79`
  - Parent: `a98e535f2469e7af21b3d5e37414e3c68392b586`
  - Diff: exactly 12 files, 192048 B, 2553 insertions, 0 deletions.
- Push: no-force, `a98e535..edfd922 main -> main`. `git ls-remote origin HEAD` == `edfd92234d65c254de5f243a84cb297ac6d8d1f9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push178.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 192048 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push178.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push178-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push178.log`.
- Scratch `tmp/phase-push178/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push178-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH178-AUDIT.md` (this file)
- `scripts/test-push178.py`
- `logs/phase-push178-seed.log`, `logs/phase-push178.log`, `logs/phase-push178-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
