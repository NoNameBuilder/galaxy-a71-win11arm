# PUSH195 — commit+push since PUSH194

## STEP0
- HEAD (expected, actual): `afac6fd4f94dd2ead073879c58c213d6e3fff67b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH194-AUDIT.md` (4331 B, absent vs HEAD)
  - `scripts/test-push194.py` (10335 B, absent vs HEAD)
  - `STATUS101-AUDIT.md` (45560 B, absent vs HEAD)
  - `scripts/test-status101.py` (15972 B, absent vs HEAD)
  - `RELEASE95-AUDIT.md` (27935 B, absent vs HEAD)
  - `scripts/test-release95.py` (15509 B, absent vs HEAD)
  - `HEALTH121-AUDIT.md` (16072 B, absent vs HEAD)
  - `scripts/test-health121.py` (3082 B, absent vs HEAD)
  - `ASSETS108-AUDIT.md` (20277 B, absent vs HEAD)
  - `scripts/test-assets108.py` (12632 B, absent vs HEAD)
  - `TMPIMAGE96-AUDIT.md` (19676 B, absent vs HEAD)
  - `scripts/test-tmpimage96.py` (4941 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing on disk during probe — `RELEASE102-AUDIT.md` appearing poll2 (28313 B), `scripts/test-status104.py` appearing poll3 (18449 B); polled 5×12s (poll0 2026-12-12T06:03:46+02:00 through poll5 2026-12-12T06:04:46+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll5, 196322 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 196322 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll5), not staged: `STATUS104-AUDIT.md` (50187 B), `scripts/test-status104.py` (18449 B), `RELEASE102-AUDIT.md` (28313 B), `acpi/HANGSYNTH95-AUDIT.md` (63367 B), `scripts/test-hangsynth95.py` (12895 B), `ASSETS120-AUDIT.md` (34031 B), `scripts/test-assets120.py` (21628 B), `PHONEREADY20-AUDIT.md` (10055 B), `scripts/test-phoneready20.py` (11248 B). `scripts/test-release102.py` and TMPIMAGE124 pair absent on disk at freeze. All excluded lane tokens (`STATUS104`, `RELEASE102`, `HANGSYNTH95`, `ASSETS120`, `TMPIMAGE124`, `PHONEREADY20`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 196322 B).
- Commit: `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`
  - Subject: `work: push194 record, status101, release95, health121, assets108, tmpimage96`
  - Parent: `afac6fd4f94dd2ead073879c58c213d6e3fff67b`
  - Diff: exactly 12 files, 196322 B, 2712 insertions, 0 deletions.
- Push: no-force, `afac6fd..2833b38 main -> main`. `git ls-remote origin HEAD` == `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push195.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 196322 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push195.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push195-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push195-run1.log`.
- Scratch `tmp/phase-push195/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push195-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH195-AUDIT.md` (this file)
- `scripts/test-push195.py`
- `logs/phase-push195-probe.log`, `logs/phase-push195-seed.log`, `logs/phase-push195-run1.log`, `logs/phase-push195-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
