# PUSH161 — commit+push since PUSH160

## STEP0
- HEAD (expected, actual): `cfdbd53255a7923924e467483b7e52ccb9d1950f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH160-AUDIT.md` (3790 B, absent vs HEAD)
  - `scripts/test-push160.py` (10133 B, absent vs HEAD)
  - `STATUS68-AUDIT.md` (44216 B, absent vs HEAD)
  - `scripts/test-status68.py` (14553 B, absent vs HEAD)
  - `RELEASE60-AUDIT.md` (28800 B, absent vs HEAD)
  - `scripts/test-release60.py` (15927 B, absent vs HEAD)
  - `HEALTH88-AUDIT.md` (14975 B, absent vs HEAD)
  - `scripts/test-health88.py` (3462 B, absent vs HEAD)
  - `ASSETS74-AUDIT.md` (19517 B, absent vs HEAD)
  - `scripts/test-assets74.py` (12525 B, absent vs HEAD)
  - `TMPIMAGE62-AUDIT.md` (18909 B, absent vs HEAD)
  - `scripts/test-tmpimage62.py` (4339 B, absent vs HEAD)
- Candidates checked: 12 expected; all 12 present on disk at final STEP0 freeze (hash-stable over 5 s), so derived whitelist = 12. No ambiguity at freeze.
- Total committed blobs 191146 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (9 audit/script lane files): `acpi/HANGSYNTH60-AUDIT.md`, `ASSETS75-AUDIT.md`, `scripts/test-assets75.py`, `TMPIMAGE69-AUDIT.md`, `scripts/test-tmpimage69.py`, `DEVSESS10-AUDIT.md`, `scripts/test-devsess10.py`, `PITGATE8-AUDIT.md`, `scripts/test-pitgate8.py`. STATUS69, RELEASE61 lane audit/script files absent at STEP0 freeze. All excluded lane tokens (`STATUS69`, `RELEASE61`, `HANGSYNTH60`, `ASSETS75`, `TMPIMAGE69`, `DEVSESS10`, `PITGATE8`) are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `d8f87e528cec20dd158bd5cbac672e2c0bd57567`
  - Subject: `work: push160 record, status68, release60, health88, assets74, tmpimage62`
  - Parent: `cfdbd53255a7923924e467483b7e52ccb9d1950f`
  - Diff: exactly 12 files, 191146 B, 2770 insertions.
- Push: no-force, `cfdbd53..d8f87e5 main -> main`. `git ls-remote origin HEAD` == `d8f87e528cec20dd158bd5cbac672e2c0bd57567` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push161.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 191146 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push161.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push161-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push161-pass.log`.
- Scratch `tmp/phase-push161/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push161-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH161-AUDIT.md` (this file)
- `scripts/test-push161.py`
- `logs/phase-push161-seed.log`, `logs/phase-push161-pass.log`, `logs/phase-push161-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
