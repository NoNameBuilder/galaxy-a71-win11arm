# PUSH206 — commit+push since PUSH205

## STEP0
- HEAD (expected, actual): `455ac0a32fe78e7f2d379f28f5c4575b286f9230` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH205-AUDIT.md` (4112 B, absent vs HEAD)
  - `scripts/test-push205.py` (10547 B, absent vs HEAD)
  - `STATUS112-AUDIT.md` (44443 B, absent vs HEAD)
  - `scripts/test-status112.py` (15826 B, absent vs HEAD)
  - `RELEASE106-AUDIT.md` (27701 B, absent vs HEAD)
  - `scripts/test-release106.py` (15118 B, absent vs HEAD)
  - `HEALTH132-AUDIT.md` (23841 B, absent vs HEAD)
  - `scripts/test-health132.py` (5562 B, absent vs HEAD)
  - `ASSETS119-AUDIT.md` (33056 B, absent vs HEAD)
  - `scripts/test-assets119.py` (21176 B, absent vs HEAD)
  - `TMPIMAGE107-AUDIT.md` (19726 B, absent vs HEAD)
  - `scripts/test-tmpimage107.py` (4540 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:29:09+0200, poll1 2026-12-12T06:30:19+0200, poll2 2026-12-12T06:31:00+0200, poll3 2026-12-12T06:31:13+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll3, 225648 B total; STATUS113 absent at poll0 then present poll1-poll3 stable, HANGSYNTH105 59887 B at poll0 then 59777 B poll1-poll3 stable), so stable freeze poll3 governs. Actual list governs. No ambiguity.
- Total committed blobs 225648 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll3), not staged: `STATUS113-AUDIT.md` (44723 B), `scripts/test-status113.py` (16407 B), `RELEASE113-AUDIT.md` (28009 B), `scripts/test-release113.py` (15645 B), `acpi/HANGSYNTH105-AUDIT.md` (59777 B), `scripts/test-hangsynth105.py` (11021 B), `ASSETS134-AUDIT.md` (42573 B), `scripts/test-assets134.py` (28936 B), `TMPIMAGE137-AUDIT.md` (20034 B), `scripts/test-tmpimage137.py` (4880 B), `PITGATE20-AUDIT.md` (8543 B), `scripts/test-pitgate20.py` (7511 B). Tree-scoped tokens are only these present lanes (`STATUS113`, `RELEASE113`, `HANGSYNTH105`, `ASSETS134`, `TMPIMAGE137`, `PITGATE20`); actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 225648 B).
- Commit: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  - Subject: `work: push205 record, status112, release106, health132, assets119, tmpimage107`
  - Parent: `455ac0a32fe78e7f2d379f28f5c4575b286f9230`
  - Diff: exactly 12 files, 225648 B, 3067 insertions, 0 deletions.
- Push: no-force, `455ac0a..8418d2b main`. `git ls-remote origin HEAD` == `8418d2bc6359b623c503d46559228c1565f6ea1f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push206.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 225648 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push206.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push206-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push206-run1.log`.
- Scratch `tmp/phase-push206/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push206-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH206-AUDIT.md` (this file)
- `scripts/test-push206.py`
- `logs/phase-push206-seed.log`, `logs/phase-push206-run1.log`, `logs/phase-push206-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
