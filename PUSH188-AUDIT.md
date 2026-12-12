# PUSH188 — commit+push since PUSH187

## STEP0
- HEAD (expected, actual): `d89975f1b3abdb7c7eabf63c33137f122be85991` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH187-AUDIT.md` (4179 B, absent vs HEAD)
  - `scripts/test-push187.py` (10102 B, absent vs HEAD)
  - `STATUS94-AUDIT.md` (43510 B, absent vs HEAD)
  - `scripts/test-status94.py` (17853 B, absent vs HEAD)
  - `RELEASE88-AUDIT.md` (26886 B, absent vs HEAD)
  - `scripts/test-release88.py` (15809 B, absent vs HEAD)
  - `HEALTH114-AUDIT.md` (16058 B, absent vs HEAD)
  - `scripts/test-health114.py` (3132 B, absent vs HEAD)
  - `ASSETS101-AUDIT.md` (21936 B, absent vs HEAD)
  - `scripts/test-assets101.py` (16345 B, absent vs HEAD)
  - `TMPIMAGE89-AUDIT.md` (18923 B, absent vs HEAD)
  - `scripts/test-tmpimage89.py` (4718 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen: excluded-lane files appearing on disk during probe, partner scripts appearing/growing; polled 5×12s (poll0 2026-12-12T05:38:44+02:00 through poll5 05:39:44, all 12 candidate sizes unchanged on re-derive poll0-poll5, 199451 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 199451 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze, not staged: `STATUS95-AUDIT.md` (44567 B), `scripts/test-status95.py` (18895 B), `RELEASE92-AUDIT.md` (27897 B), `scripts/test-release92.py` (16179 B), `acpi/HANGSYNTH86-AUDIT.md` (82166 B), `scripts/test-hangsynth86.py` (8138 B), `ASSETS110-AUDIT.md` (21894 B), `scripts/test-assets110.py` (13467 B), `TMPIMAGE112-AUDIT.md` (19555 B), `scripts/test-tmpimage112.py` (4895 B), `STOCKSESS17-AUDIT.md` (12782 B), `scripts/test-stocksess17.py` (10192 B). All excluded lane tokens (`STATUS95`, `RELEASE92`, `HANGSYNTH86`, `ASSETS110`, `TMPIMAGE112`, `STOCKSESS17`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 199451 B).
- Commit: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`
  - Subject: `work: push187 record, status94, release88, health114, assets101, tmpimage89`
  - Parent: `d89975f1b3abdb7c7eabf63c33137f122be85991`
  - Diff: exactly 12 files, 199451 B, 2687 insertions, 0 deletions.
- Push: no-force, `d89975f..bab4323 main -> main`. `git ls-remote origin HEAD` == `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push188.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 199451 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push188.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push188-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push188-run1.log`.
- Scratch `tmp/phase-push188/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push188-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH188-AUDIT.md` (this file)
- `scripts/test-push188.py`
- `logs/phase-push188-seed.log`, `logs/phase-push188-run1.log`, `logs/phase-push188-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
