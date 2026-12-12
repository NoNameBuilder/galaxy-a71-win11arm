# PUSH192 — commit+push since PUSH191

## STEP0
- HEAD (expected, actual): `977939417929662d845c80a97eacc12ce922d913` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH191-AUDIT.md` (4346 B, absent vs HEAD)
  - `scripts/test-push191.py` (10364 B, absent vs HEAD)
  - `STATUS98-AUDIT.md` (44303 B, absent vs HEAD)
  - `scripts/test-status98.py` (15773 B, absent vs HEAD)
  - `RELEASE92-AUDIT.md` (27897 B, absent vs HEAD)
  - `scripts/test-release92.py` (16179 B, absent vs HEAD)
  - `HEALTH118-AUDIT.md` (16210 B, absent vs HEAD)
  - `scripts/test-health118.py` (3094 B, absent vs HEAD)
  - `ASSETS105-AUDIT.md` (22711 B, absent vs HEAD)
  - `scripts/test-assets105.py` (12000 B, absent vs HEAD)
  - `TMPIMAGE93-AUDIT.md` (19754 B, absent vs HEAD)
  - `scripts/test-tmpimage93.py` (5235 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing on disk during probe — `STATUS101-AUDIT.md` and `RELEASE98-AUDIT.md` absent poll0-poll1 then appearing poll2 (45560 B, 28264 B), `scripts/test-release98.py` appearing poll3 (15588 B), `scripts/test-status101.py` absent poll0-poll4 then appearing poll5 (16000 B); polled 5×12s (poll0 2026-12-12T05:54:57+02:00 through poll5 2026-12-12T05:55:57+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll5, 197866 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 197866 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS101-AUDIT.md` (45560 B), `scripts/test-status101.py` (16000 B), `RELEASE98-AUDIT.md` (28264 B), `scripts/test-release98.py` (15588 B), `acpi/HANGSYNTH91-AUDIT.md` (97533 B), `scripts/test-hangsynth91.py` (13609 B), `ASSETS115-AUDIT.md` (27334 B), `scripts/test-assets115.py` (16343 B), `TMPIMAGE118-AUDIT.md` (19018 B), `scripts/test-tmpimage118.py` (4602 B), `PHONEREADY19-AUDIT.md` (9869 B), `scripts/test-phoneready19.py` (10951 B). All excluded lane tokens (`STATUS101`, `RELEASE98`, `HANGSYNTH91`, `ASSETS115`, `TMPIMAGE118`, `PHONEREADY19`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 197866 B).
- Commit: `4eb0bd0302050585f76168a26bdf5b7940336770`
  - Subject: `work: push191 record, status98, release92, health118, assets105, tmpimage93`
  - Parent: `977939417929662d845c80a97eacc12ce922d913`
  - Diff: exactly 12 files, 197866 B, 2675 insertions, 0 deletions.
- Push: no-force, `9779394..4eb0bd0 main -> main`. `git ls-remote origin HEAD` == `4eb0bd0302050585f76168a26bdf5b7940336770` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push192.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 197866 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push192.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push192-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push192-run1.log`.
- Scratch `tmp/phase-push192/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push192-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH192-AUDIT.md` (this file)
- `scripts/test-push192.py`
- `logs/phase-push192-seed.log`, `logs/phase-push192-run1.log`, `logs/phase-push192-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
