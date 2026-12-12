# PUSH185 — commit+push since PUSH184

## STEP0
- HEAD (expected, actual): `f126b665e9719c4106ae0d35727b0cf772b92724` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH184-AUDIT.md` (4131 B, absent vs HEAD)
  - `scripts/test-push184.py` (10135 B, absent vs HEAD)
  - `STATUS91-AUDIT.md` (41457 B, absent vs HEAD)
  - `scripts/test-status91.py` (15895 B, absent vs HEAD)
  - `RELEASE85-AUDIT.md` (29693 B, absent vs HEAD)
  - `scripts/test-release85.py` (15730 B, absent vs HEAD)
  - `HEALTH111-AUDIT.md` (16569 B, absent vs HEAD)
  - `scripts/test-health111.py` (3066 B, absent vs HEAD)
  - `ASSETS98-AUDIT.md` (18977 B, absent vs HEAD)
  - `scripts/test-assets98.py` (13084 B, absent vs HEAD)
  - `TMPIMAGE86-AUDIT.md` (20348 B, absent vs HEAD)
  - `scripts/test-tmpimage86.py` (5395 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: initial probe `scripts/test-status91.py` absent (`STATUS91-AUDIT.md` 41457 B, `tmp/phase-status91` present), present 15895 B before poll0; polled 5×12s (poll0 2026-12-12T05:30:11+02:00 through poll5 05:31:11, `tmp/phase-status91` absent from poll1), stable sizes unchanged on re-derive (poll0-poll5 all 12 sizes unchanged, 194480 B), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 194480 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `RELEASE87-AUDIT.md` (28775 B), `scripts/test-release87.py` (15671 B), `acpi/HANGSYNTH82-AUDIT.md` (100644 B; `scripts/test-hangsynth82.py` absent at freeze), `ASSETS105-AUDIT.md` (22711 B), `scripts/test-assets105.py` (12000 B), `TMPIMAGE106-AUDIT.md` (20309 B), `scripts/test-tmpimage106.py` (5262 B), `STOCKSESS16-AUDIT.md` (12951 B), `scripts/test-stocksess16.py` (10676 B). Absent at STEP0 freeze: `STATUS92-AUDIT.md`, `scripts/test-status92.py`. All excluded lane tokens (`STATUS92`, `RELEASE87`, `HANGSYNTH82`, `ASSETS105`, `TMPIMAGE106`, `STOCKSESS16`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 194480 B).
- Commit: `fd10e1ea54a120cda0bdddc00d653707e3d911b4`
  - Subject: `work: push184 record, status91, release85, health111, assets98, tmpimage86`
  - Parent: `f126b665e9719c4106ae0d35727b0cf772b92724`
  - Diff: exactly 12 files, 194480 B, 2657 insertions, 0 deletions.
- Push: no-force, `f126b66..fd10e1e main -> main`. `git ls-remote origin HEAD` == `fd10e1ea54a120cda0bdddc00d653707e3d911b4` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push185.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 194480 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push185.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push185-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push185.log`.
- Scratch `tmp/phase-push185/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push185-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH185-AUDIT.md` (this file)
- `scripts/test-push185.py`
- `logs/phase-push185-seed.log`, `logs/phase-push185.log`, `logs/phase-push185-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
