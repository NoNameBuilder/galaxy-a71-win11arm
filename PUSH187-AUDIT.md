# PUSH187 — commit+push since PUSH186

## STEP0
- HEAD (expected, actual): `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH186-AUDIT.md` (4135 B, absent vs HEAD)
  - `scripts/test-push186.py` (10122 B, absent vs HEAD)
  - `STATUS93-AUDIT.md` (46690 B, absent vs HEAD)
  - `scripts/test-status93.py` (17946 B, absent vs HEAD)
  - `RELEASE87-AUDIT.md` (28775 B, absent vs HEAD)
  - `scripts/test-release87.py` (15671 B, absent vs HEAD)
  - `HEALTH113-AUDIT.md` (15987 B, absent vs HEAD)
  - `scripts/test-health113.py` (3197 B, absent vs HEAD)
  - `ASSETS100-AUDIT.md` (21273 B, absent vs HEAD)
  - `scripts/test-assets100.py` (15838 B, absent vs HEAD)
  - `TMPIMAGE88-AUDIT.md` (18467 B, absent vs HEAD)
  - `scripts/test-tmpimage88.py` (4523 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: candidate mtimes recent at first probe and excluded-lane files appearing on disk during probe; polled 5×12s (poll0 2026-12-12T05:35:17+02:00 through poll5 05:36:17, all 12 sizes unchanged on re-derive poll0-poll5, 202624 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 202624 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `STATUS94-AUDIT.md` (43510 B), `scripts/test-status94.py` (17853 B), `RELEASE90-AUDIT.md` (27835 B), `scripts/test-release90.py` (16016 B), `acpi/HANGSYNTH84-AUDIT.md` (63801 B), `scripts/test-hangsynth84.py` (7079 B), `ASSETS108-AUDIT.md` (20277 B), `scripts/test-assets108.py` (12632 B), `TMPIMAGE109-AUDIT.md` (19353 B), `scripts/test-tmpimage109.py` (4602 B), `PHONEREADY17-AUDIT.md` (9320 B), `scripts/test-phoneready17.py` (11100 B). All excluded lane tokens (`STATUS94`, `RELEASE90`, `HANGSYNTH84`, `ASSETS108`, `TMPIMAGE109`, `PHONEREADY17`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 202624 B).
- Commit: `d89975f1b3abdb7c7eabf63c33137f122be85991`
  - Subject: `work: push186 record, status93, release87, health113, assets100, tmpimage88`
  - Parent: `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`
  - Diff: exactly 12 files, 202624 B, 2692 insertions, 0 deletions.
- Push: no-force, `6ba012e..d89975f main -> main`. `git ls-remote origin HEAD` == `d89975f1b3abdb7c7eabf63c33137f122be85991` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push187.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 202624 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push187.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push187-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push187-run1.log`.
- Scratch `tmp/phase-push187/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push187-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH187-AUDIT.md` (this file)
- `scripts/test-push187.py`
- `logs/phase-push187-seed.log`, `logs/phase-push187-run1.log`, `logs/phase-push187-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
