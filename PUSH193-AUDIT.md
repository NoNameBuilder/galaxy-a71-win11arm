# PUSH193 — commit+push since PUSH192

## STEP0
- HEAD (expected, actual): `4eb0bd0302050585f76168a26bdf5b7940336770` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH192-AUDIT.md` (4425 B, absent vs HEAD)
  - `scripts/test-push192.py` (10389 B, absent vs HEAD)
  - `STATUS99-AUDIT.md` (42598 B, absent vs HEAD)
  - `scripts/test-status99.py` (15988 B, absent vs HEAD)
  - `RELEASE93-AUDIT.md` (27626 B, absent vs HEAD)
  - `scripts/test-release93.py` (15287 B, absent vs HEAD)
  - `HEALTH119-AUDIT.md` (15904 B, absent vs HEAD)
  - `scripts/test-health119.py` (2976 B, absent vs HEAD)
  - `ASSETS106-AUDIT.md` (19514 B, absent vs HEAD)
  - `scripts/test-assets106.py` (12207 B, absent vs HEAD)
  - `TMPIMAGE94-AUDIT.md` (19882 B, absent vs HEAD)
  - `scripts/test-tmpimage94.py` (5468 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing on disk during probe — `STATUS102-AUDIT.md` and `acpi/HANGSYNTH93-AUDIT.md` absent poll0 then appearing poll1 (46064 B, 48824 B), `scripts/test-hangsynth93.py` appearing poll2 (10202 B), `scripts/test-status102.py` appearing poll3 (16676 B); polled 5×12s (poll0 2026-12-12T05:58:00+02:00 through poll5 2026-12-12T05:59:00+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll5, 192264 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 192264 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS102-AUDIT.md` (46064 B), `scripts/test-status102.py` (16676 B), `RELEASE99-AUDIT.md` (28418 B), `scripts/test-release99.py` (16038 B), `acpi/HANGSYNTH93-AUDIT.md` (48824 B), `scripts/test-hangsynth93.py` (10202 B), `ASSETS117-AUDIT.md` (29795 B), `scripts/test-assets117.py` (17699 B), `TMPIMAGE119-AUDIT.md` (18398 B), `scripts/test-tmpimage119.py` (4609 B), `STOCKSESS19-AUDIT.md` (13238 B), `scripts/test-stocksess19.py` (10460 B). All excluded lane tokens (`STATUS102`, `RELEASE99`, `HANGSYNTH93`, `ASSETS117`, `TMPIMAGE119`, `STOCKSESS19`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 192264 B).
- Commit: `67566c6d297be3c4ddb700d1294692d533bcf411`
  - Subject: `work: push192 record, status99, release93, health119, assets106, tmpimage94`
  - Parent: `4eb0bd0302050585f76168a26bdf5b7940336770`
  - Diff: exactly 12 files, 192264 B, 2625 insertions, 0 deletions.
- Push: no-force, `4eb0bd0..67566c6 main -> main`. `git ls-remote origin HEAD` == `67566c6d297be3c4ddb700d1294692d533bcf411` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push193.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 192264 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push193.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push193-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push193-run1.log`.
- Scratch `tmp/phase-push193/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push193-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH193-AUDIT.md` (this file)
- `scripts/test-push193.py`
- `logs/phase-push193-seed.log`, `logs/phase-push193-run1.log`, `logs/phase-push193-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
