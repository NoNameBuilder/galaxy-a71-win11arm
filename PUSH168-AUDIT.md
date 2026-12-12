# PUSH168 — commit+push since PUSH167

## STEP0
- HEAD (expected, actual): `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD, 0 modified tracked):
  - `PUSH167-AUDIT.md` (3877 B, absent vs HEAD)
  - `scripts/test-push167.py` (9853 B, absent vs HEAD)
  - `STATUS74-AUDIT.md` (51181 B, absent vs HEAD)
  - `scripts/test-status74.py` (16341 B, absent vs HEAD)
  - `RELEASE65-AUDIT.md` (30186 B, absent vs HEAD)
  - `scripts/test-release65.py` (16441 B, absent vs HEAD)
  - `ASSETS81-AUDIT.md` (18089 B, absent vs HEAD)
  - `scripts/test-assets81.py` (11283 B, absent vs HEAD)
  - `TMPIMAGE69-AUDIT.md` (19665 B, absent vs HEAD)
  - `scripts/test-tmpimage69.py` (4730 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0. `HEALTH92-AUDIT.md` (16901 B) and `scripts/test-health92.py` (2959 B) present but identical to HEAD (`hash-object` == `HEAD:` blob), so excluded from derived whitelist. Derived whitelist = 10. No ambiguity at freeze (HEAD unchanged; staged blobs == STEP0 disk blobs).
- Total committed blobs 181646 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `acpi/HANGSYNTH66-AUDIT.md`, `scripts/test-hangsynth66.py`, `TMPIMAGE78-AUDIT.md`, `scripts/test-tmpimage78.py`, `STOCKSESS11-AUDIT.md`, `scripts/test-stocksess11.py`. `STATUS75`, `RELEASE66` and `ASSETS82` lane audit/script files absent on disk at STEP0. All excluded lane tokens (`STATUS75`, `RELEASE66`, `HANGSYNTH66`, `ASSETS82`, `TMPIMAGE78`, `STOCKSESS11`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `be06d14c86055b5476bb9d2747a003d036633f9b`
  - Subject: `work: push167 record, status74, release65, health92, assets81, tmpimage69`
  - Parent: `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`
  - Diff: exactly 10 files, 181646 B, 2481 insertions, 0 deletions.
- Push: no-force, `833de04..be06d14 main -> main`. `git ls-remote origin HEAD` == `be06d14c86055b5476bb9d2747a003d036633f9b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push168.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), HEALTH92 in tree not in diff, blobs ≤1 MiB total 181646 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push168.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push168-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push168-pass.log`.
- Scratch `tmp/phase-push168/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push168-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH168-AUDIT.md` (this file)
- `scripts/test-push168.py`
- `logs/phase-push168-seed.log`, `logs/phase-push168-pass.log`, `logs/phase-push168-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
