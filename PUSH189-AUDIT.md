# PUSH189 — commit+push since PUSH188

## STEP0
- HEAD (expected, actual): `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH188-AUDIT.md` (4179 B, absent vs HEAD)
  - `scripts/test-push188.py` (10121 B, absent vs HEAD)
  - `STATUS95-AUDIT.md` (44567 B, absent vs HEAD)
  - `scripts/test-status95.py` (18895 B, absent vs HEAD)
  - `RELEASE89-AUDIT.md` (28834 B, absent vs HEAD)
  - `scripts/test-release89.py` (16287 B, absent vs HEAD)
  - `HEALTH115-AUDIT.md` (15725 B, absent vs HEAD)
  - `scripts/test-health115.py` (2996 B, absent vs HEAD)
  - `ASSETS102-AUDIT.md` (23110 B, absent vs HEAD)
  - `scripts/test-assets102.py` (17489 B, absent vs HEAD)
  - `TMPIMAGE90-AUDIT.md` (18328 B, absent vs HEAD)
  - `scripts/test-tmpimage90.py` (4760 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane `ASSETS111-AUDIT.md` appearing poll1, `scripts/test-assets111.py` appearing poll5; polled 5×12s (poll0 2026-12-12T05:41:09+02:00 through poll5 05:42:09, all 12 candidate sizes unchanged on re-derive poll0-poll5, 205291 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 205291 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS96-AUDIT.md` (44685 B), `scripts/test-status96.py` (15471 B), `RELEASE93-AUDIT.md` (27626 B), `scripts/test-release93.py` (15287 B), `acpi/HANGSYNTH87-AUDIT.md` (95427 B), `scripts/test-hangsynth87.py` (9520 B), `ASSETS111-AUDIT.md` (22948 B), `scripts/test-assets111.py` (16085 B), `TMPIMAGE113-AUDIT.md` (19977 B), `scripts/test-tmpimage113.py` (4898 B), `DEVSESS18-AUDIT.md` (16930 B), `scripts/test-devsess18.py` (3949 B). All excluded lane tokens (`STATUS96`, `RELEASE93`, `HANGSYNTH87`, `ASSETS111`, `TMPIMAGE113`, `DEVSESS18`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 205291 B).
- Commit: `734e6ab1271e2e0bb0a49171027612666fdbaa8d`
  - Subject: `work: push188 record, status95, release89, health115, assets102, tmpimage90`
  - Parent: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`
  - Diff: exactly 12 files, 205291 B, 2734 insertions, 0 deletions.
- Push: no-force, `bab4323..734e6ab main -> main`. `git ls-remote origin HEAD` == `734e6ab1271e2e0bb0a49171027612666fdbaa8d` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push189.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 205291 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push189.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push189-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push189-run1.log`.
- Scratch `tmp/phase-push189/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push189-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH189-AUDIT.md` (this file)
- `scripts/test-push189.py`
- `logs/phase-push189-seed.log`, `logs/phase-push189-run1.log`, `logs/phase-push189-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
