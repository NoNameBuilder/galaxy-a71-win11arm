# PUSH186 — commit+push since PUSH185

## STEP0
- HEAD (expected, actual): `fd10e1ea54a120cda0bdddc00d653707e3d911b4` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH185-AUDIT.md` (4280 B, absent vs HEAD)
  - `scripts/test-push185.py` (10186 B, absent vs HEAD)
  - `STATUS92-AUDIT.md` (45064 B, absent vs HEAD)
  - `scripts/test-status92.py` (17510 B, absent vs HEAD)
  - `RELEASE86-AUDIT.md` (29186 B, absent vs HEAD)
  - `scripts/test-release86.py` (15650 B, absent vs HEAD)
  - `HEALTH112-AUDIT.md` (16129 B, absent vs HEAD)
  - `scripts/test-health112.py` (3196 B, absent vs HEAD)
  - `ASSETS99-AUDIT.md` (20271 B, absent vs HEAD)
  - `scripts/test-assets99.py` (14681 B, absent vs HEAD)
  - `TMPIMAGE87-AUDIT.md` (19204 B, absent vs HEAD)
  - `scripts/test-tmpimage87.py` (5307 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: initial probe `scripts/test-status92.py` 17014 B, 17510 B at staging; polled 5×12s (poll0 2026-12-12T05:32:51+02:00 through poll5 05:33:51, all 12 sizes unchanged on re-derive poll0-poll5, 200664 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 200664 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `RELEASE88-AUDIT.md` (26886 B), `scripts/test-release88.py` (15809 B), `acpi/HANGSYNTH83-AUDIT.md` (55470 B), `scripts/test-hangsynth83.py` (7165 B), `ASSETS106-AUDIT.md` (19514 B), `scripts/test-assets106.py` (12207 B), `TMPIMAGE107-AUDIT.md` (19726 B), `scripts/test-tmpimage107.py` (4540 B), `PITGATE15-AUDIT.md` (8795 B), `scripts/test-pitgate15.py` (7412 B). Absent at STEP0 freeze: `STATUS93-AUDIT.md`, `scripts/test-status93.py`. All excluded lane tokens (`STATUS93`, `RELEASE88`, `HANGSYNTH83`, `ASSETS106`, `TMPIMAGE107`, `PITGATE15`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 200664 B).
- Commit: `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`
  - Subject: `work: push185 record, status92, release86, health112, assets99, tmpimage87`
  - Parent: `fd10e1ea54a120cda0bdddc00d653707e3d911b4`
  - Diff: exactly 12 files, 200664 B, 2687 insertions, 0 deletions.
- Push: no-force, `fd10e1e..6ba012e main -> main`. `git ls-remote origin HEAD` == `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push186.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 200664 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push186.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push186-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push186.log`.
- Scratch `tmp/phase-push186/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push186-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH186-AUDIT.md` (this file)
- `scripts/test-push186.py`
- `logs/phase-push186-seed.log`, `logs/phase-push186.log`, `logs/phase-push186-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
