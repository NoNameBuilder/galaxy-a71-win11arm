# PUSH190 — commit+push since PUSH189

## STEP0
- HEAD (expected, actual): `734e6ab1271e2e0bb0a49171027612666fdbaa8d` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH189-AUDIT.md` (4190 B, absent vs HEAD)
  - `scripts/test-push189.py` (10233 B, absent vs HEAD)
  - `STATUS96-AUDIT.md` (44685 B, absent vs HEAD)
  - `scripts/test-status96.py` (15471 B, absent vs HEAD)
  - `RELEASE90-AUDIT.md` (27835 B, absent vs HEAD)
  - `scripts/test-release90.py` (16016 B, absent vs HEAD)
  - `HEALTH116-AUDIT.md` (16387 B, absent vs HEAD)
  - `scripts/test-health116.py` (3020 B, absent vs HEAD)
  - `ASSETS103-AUDIT.md` (20588 B, absent vs HEAD)
  - `scripts/test-assets103.py` (10715 B, absent vs HEAD)
  - `TMPIMAGE91-AUDIT.md` (19521 B, absent vs HEAD)
  - `scripts/test-tmpimage91.py` (4983 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing on disk during probe — `scripts/test-assets112.py` and `scripts/test-phoneready18.py` by poll0, `acpi/HANGSYNTH88-AUDIT.md` appearing poll1, `scripts/test-hangsynth88.py` poll2, `RELEASE95-AUDIT.md` poll3; polled 5×12s (poll0 2026-12-12T05:43:48+02:00 through poll5 05:44:48, all 12 candidate sizes unchanged on re-derive poll0-poll5, 193644 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 193644 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS97-AUDIT.md` (47435 B), `scripts/test-status97.py` (16095 B), `RELEASE95-AUDIT.md` (27934 B; `scripts/test-release95.py` absent at freeze), `acpi/HANGSYNTH88-AUDIT.md` (109007 B), `scripts/test-hangsynth88.py` (10907 B), `ASSETS112-AUDIT.md` (24997 B), `scripts/test-assets112.py` (14085 B), `TMPIMAGE114-AUDIT.md` (19865 B), `scripts/test-tmpimage114.py` (5010 B), `PHONEREADY18-AUDIT.md` (9529 B), `scripts/test-phoneready18.py` (10998 B). All excluded lane tokens (`STATUS97`, `RELEASE95`, `HANGSYNTH88`, `ASSETS112`, `TMPIMAGE114`, `PHONEREADY18`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 193644 B).
- Commit: `010b8177d0ba24b3c1a23accaa5e1540a7774f51`
  - Subject: `work: push189 record, status96, release90, health116, assets103, tmpimage91`
  - Parent: `734e6ab1271e2e0bb0a49171027612666fdbaa8d`
  - Diff: exactly 12 files, 193644 B, 2635 insertions, 0 deletions.
- Push: no-force, `734e6ab..010b817 main -> main`. `git ls-remote origin HEAD` == `010b8177d0ba24b3c1a23accaa5e1540a7774f51` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push190.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 193644 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push190.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push190-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push190-run1.log`.
- Scratch `tmp/phase-push190/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push190-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH190-AUDIT.md` (this file)
- `scripts/test-push190.py`
- `logs/phase-push190-seed.log`, `logs/phase-push190-run1.log`, `logs/phase-push190-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
