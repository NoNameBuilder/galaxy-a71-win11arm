# PUSH184 — commit+push since PUSH183

## STEP0
- HEAD (expected, actual): `81a61ef697866bde912abf4cabe3df993bfe2d26` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH183-AUDIT.md` (4130 B, absent vs HEAD)
  - `scripts/test-push183.py` (10208 B, absent vs HEAD)
  - `STATUS90-AUDIT.md` (37748 B, absent vs HEAD)
  - `scripts/test-status90.py` (14960 B, absent vs HEAD)
  - `RELEASE84-AUDIT.md` (29567 B, absent vs HEAD)
  - `scripts/test-release84.py` (15711 B, absent vs HEAD)
  - `HEALTH110-AUDIT.md` (14921 B, absent vs HEAD)
  - `scripts/test-health110.py` (2833 B, absent vs HEAD)
  - `ASSETS97-AUDIT.md` (18202 B, absent vs HEAD)
  - `scripts/test-assets97.py` (12399 B, absent vs HEAD)
  - `TMPIMAGE85-AUDIT.md` (20609 B, absent vs HEAD)
  - `scripts/test-tmpimage85.py` (5192 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: 11 present at poll0 (`scripts/test-status90.py` absent, `STATUS90-AUDIT.md` 37541 B), `scripts/test-status90.py` present at poll1 (14960 B, `STATUS90-AUDIT.md` still 37541 B), `STATUS90-AUDIT.md` 37748 B at poll2; polled ≤5×12s, stable sizes unchanged on re-derive (poll2-poll5 all 12 sizes unchanged, 186480 B), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 186480 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `RELEASE86-AUDIT.md`, `scripts/test-release86.py`, `acpi/HANGSYNTH81-AUDIT.md`, `scripts/test-hangsynth81.py`, `ASSETS104-AUDIT.md`, `scripts/test-assets104.py`, `TMPIMAGE104-AUDIT.md`, `scripts/test-tmpimage104.py`, `STOCKREADY15-AUDIT.md`, `scripts/test-stockready15.py`. Absent at STEP0 freeze: `STATUS91` lane files. All excluded lane tokens (`STATUS91`, `RELEASE86`, `HANGSYNTH81`, `ASSETS104`, `TMPIMAGE104`, `STOCKREADY15`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 186480 B).
- Commit: `f126b665e9719c4106ae0d35727b0cf772b92724`
  - Subject: `work: push183 record, status90, release84, health110, assets97, tmpimage85`
  - Parent: `81a61ef697866bde912abf4cabe3df993bfe2d26`
  - Diff: exactly 12 files, 186480 B, 2566 insertions, 0 deletions.
- Push: no-force, `81a61ef..f126b66 main -> main`. `git ls-remote origin HEAD` == `f126b665e9719c4106ae0d35727b0cf772b92724` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push184.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 186480 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push184.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push184-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push184.log`.
- Scratch `tmp/phase-push184/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push184-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH184-AUDIT.md` (this file)
- `scripts/test-push184.py`
- `logs/phase-push184-seed.log`, `logs/phase-push184.log`, `logs/phase-push184-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
