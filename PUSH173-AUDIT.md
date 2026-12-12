# PUSH173 — commit+push since PUSH172

## STEP0
- HEAD (expected, actual): `d658c63bb6397e1021b272e12fea61d62c19354b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked):
  - `PUSH172-AUDIT.md` (3845 B, absent vs HEAD)
  - `scripts/test-push172.py` (9841 B, absent vs HEAD)
  - `STATUS79-AUDIT.md` (47997 B, absent vs HEAD)
  - `scripts/test-status79.py` (15366 B, absent vs HEAD)
  - `RELEASE72-AUDIT.md` (27845 B, absent vs HEAD)
  - `scripts/test-release72.py` (15601 B, absent vs HEAD)
  - `HEALTH99-AUDIT.md` (16171 B, absent vs HEAD)
  - `scripts/test-health99.py` (2817 B, absent vs HEAD)
  - `ASSETS86-AUDIT.md` (19994 B, absent vs HEAD)
  - `scripts/test-assets86.py` (12428 B, absent vs HEAD)
  - `TMPIMAGE74-AUDIT.md` (20409 B, absent vs HEAD)
  - `scripts/test-tmpimage74.py` (4895 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0. Derived whitelist = 12. Actual list governs. No ambiguity.
- Total committed blobs 197209 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `DEVSESS13-AUDIT.md` (19317 B), `scripts/test-devsess13.py` (5048 B), `acpi/HANGSYNTH71-AUDIT.md` (61454 B). `STATUS80`, `RELEASE73`, `ASSETS90`, `TMPIMAGE87` lane files absent on disk at STEP0 (checked audit/script patterns). All excluded lane tokens (`STATUS80`, `RELEASE73`, `HANGSYNTH71`, `ASSETS90`, `TMPIMAGE87`, `DEVSESS13`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `43107844183c2db253e5dc80dbba13461bbedc7f`
  - Subject: `work: push172 record, status79, release72, health99, assets86, tmpimage74`
  - Parent: `d658c63bb6397e1021b272e12fea61d62c19354b`
  - Diff: exactly 12 files, 197209 B, 2667 insertions, 0 deletions.
- Push: no-force, `d658c63..4310784 main -> main`. `git ls-remote origin HEAD` == `43107844183c2db253e5dc80dbba13461bbedc7f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push173.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 197209 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push173.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push173-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push173.log`.
- Scratch `tmp/phase-push173/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push173-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH173-AUDIT.md` (this file)
- `scripts/test-push173.py`
- `logs/phase-push173-seed.log`, `logs/phase-push173.log`, `logs/phase-push173-rerun.log`, `logs/phase-push173-step0.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
