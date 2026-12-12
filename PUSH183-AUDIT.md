# PUSH183 — commit+push since PUSH182

## STEP0
- HEAD (expected, actual): `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH182-AUDIT.md` (4084 B, absent vs HEAD)
  - `scripts/test-push182.py` (10169 B, absent vs HEAD)
  - `STATUS89-AUDIT.md` (39335 B, absent vs HEAD)
  - `scripts/test-status89.py` (14732 B, absent vs HEAD)
  - `RELEASE83-AUDIT.md` (29088 B, absent vs HEAD)
  - `scripts/test-release83.py` (15557 B, absent vs HEAD)
  - `HEALTH109-AUDIT.md` (15386 B, absent vs HEAD)
  - `scripts/test-health109.py` (2772 B, absent vs HEAD)
  - `ASSETS96-AUDIT.md` (17756 B, absent vs HEAD)
  - `scripts/test-assets96.py` (11876 B, absent vs HEAD)
  - `TMPIMAGE84-AUDIT.md` (20120 B, absent vs HEAD)
  - `scripts/test-tmpimage84.py` (5013 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: STATUS89 lane files absent on poll0-poll2, `STATUS89-AUDIT.md` present at poll3 (39293 B, `scripts/test-status89.py` still absent), both present at poll4 (`STATUS89-AUDIT.md` 39335 B, `scripts/test-status89.py` 14732 B); polled ≤5×12s, stable sizes unchanged on re-derive (39335/14732 B, all 12 sizes unchanged over 12s), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 185888 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `RELEASE85-AUDIT.md`, `scripts/test-release85.py`, `acpi/HANGSYNTH80-AUDIT.md`, `scripts/test-hangsynth80.py`, `ASSETS103-AUDIT.md`, `scripts/test-assets103.py`, `TMPIMAGE102-AUDIT.md`, `scripts/test-tmpimage102.py`, `DEVSESS16-AUDIT.md`, `scripts/test-devsess16.py`. Absent at STEP0 probe: `STATUS90` lane files. All excluded lane tokens (`STATUS90`, `RELEASE85`, `HANGSYNTH80`, `ASSETS103`, `TMPIMAGE102`, `DEVSESS16`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 185888 B).
- Commit: `81a61ef697866bde912abf4cabe3df993bfe2d26`
  - Subject: `work: push182 record, status89, release83, health109, assets96, tmpimage84`
  - Parent: `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`
  - Diff: exactly 12 files, 185888 B, 2535 insertions, 0 deletions.
- Push: no-force, `c10d4bc..81a61ef main -> main`. `git ls-remote origin HEAD` == `81a61ef697866bde912abf4cabe3df993bfe2d26` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push183.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 185888 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push183.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push183-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push183.log`.
- Scratch `tmp/phase-push183/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push183-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH183-AUDIT.md` (this file)
- `scripts/test-push183.py`
- `logs/phase-push183-seed.log`, `logs/phase-push183.log`, `logs/phase-push183-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
