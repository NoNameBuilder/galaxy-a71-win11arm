# PUSH191 — commit+push since PUSH190

## STEP0
- HEAD (expected, actual): `010b8177d0ba24b3c1a23accaa5e1540a7774f51` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH190-AUDIT.md` (4349 B, absent vs HEAD)
  - `scripts/test-push190.py` (10348 B, absent vs HEAD)
  - `STATUS97-AUDIT.md` (47435 B, absent vs HEAD)
  - `scripts/test-status97.py` (16095 B, absent vs HEAD)
  - `RELEASE91-AUDIT.md` (27941 B, absent vs HEAD)
  - `scripts/test-release91.py` (16141 B, absent vs HEAD)
  - `HEALTH117-AUDIT.md` (15971 B, absent vs HEAD)
  - `scripts/test-health117.py` (3125 B, absent vs HEAD)
  - `ASSETS104-AUDIT.md` (21771 B, absent vs HEAD)
  - `scripts/test-assets104.py` (11440 B, absent vs HEAD)
  - `TMPIMAGE92-AUDIT.md` (19809 B, absent vs HEAD)
  - `scripts/test-tmpimage92.py` (5127 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing/changing on disk during probe — `acpi/HANGSYNTH89-AUDIT.md` present poll0 (73329 B) with `scripts/test-hangsynth89.py` absent poll0 then appearing poll1 (11167 B), HANGSYNTH89 audit 73824 B by poll4; polled 5×12s (poll0 2026-12-12T05:46:07+02:00 through poll5 05:47:12+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll5, 199552 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 199552 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS98-AUDIT.md` (44303 B), `scripts/test-status98.py` (15773 B), `RELEASE95-AUDIT.md` (27935 B), `scripts/test-release95.py` (15509 B), `acpi/HANGSYNTH89-AUDIT.md` (73824 B), `scripts/test-hangsynth89.py` (11167 B), `ASSETS113-AUDIT.md` (25932 B), `scripts/test-assets113.py` (14906 B), `TMPIMAGE115-AUDIT.md` (20364 B), `scripts/test-tmpimage115.py` (5143 B), `STOCKSESS18-AUDIT.md` (13010 B), `scripts/test-stocksess18.py` (10326 B). All excluded lane tokens (`STATUS98`, `RELEASE95`, `HANGSYNTH89`, `ASSETS113`, `TMPIMAGE115`, `STOCKSESS18`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 199552 B).
- Commit: `977939417929662d845c80a97eacc12ce922d913`
  - Subject: `work: push190 record, status97, release91, health117, assets104, tmpimage92`
  - Parent: `010b8177d0ba24b3c1a23accaa5e1540a7774f51`
  - Diff: exactly 12 files, 199552 B, 2710 insertions, 0 deletions.
- Push: no-force, `010b817..9779394 main -> main`. `git ls-remote origin HEAD` == `977939417929662d845c80a97eacc12ce922d913` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push191.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 199552 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push191.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push191-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push191-run1.log`.
- Scratch `tmp/phase-push191/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push191-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH191-AUDIT.md` (this file)
- `scripts/test-push191.py`
- `logs/phase-push191-seed.log`, `logs/phase-push191-run1.log`, `logs/phase-push191-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
