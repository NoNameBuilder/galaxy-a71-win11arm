# PUSH148 — commit+push since PUSH147

## STEP0
- HEAD (expected, actual): `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 198603 B (12 absent vs HEAD):
  - `PUSH147-AUDIT.md` (3831 B, absent vs HEAD)
  - `scripts/test-push147.py` (9735 B, absent vs HEAD)
  - `STATUS58-AUDIT.md` (50418 B, absent vs HEAD)
  - `scripts/test-status58.py` (14615 B, absent vs HEAD)
  - `RELEASE49-AUDIT.md` (35232 B, absent vs HEAD)
  - `scripts/test-release49.py` (17750 B, absent vs HEAD)
  - `HEALTH78-AUDIT.md` (16137 B, absent vs HEAD)
  - `scripts/test-health78.py` (3642 B, absent vs HEAD)
  - `ASSETS61-AUDIT.md` (14675 B, absent vs HEAD)
  - `scripts/test-assets61.py` (9661 B, absent vs HEAD)
  - `TMPIMAGE49-AUDIT.md` (18350 B, absent vs HEAD)
  - `scripts/test-tmpimage49.py` (4557 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- `SHAFIX56-AUDIT.md` present at STEP0 freeze, so `scripts/test-release49.py` included per lane rule.
- Total 198603 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (12 audit/script lane files): `STATUS59-AUDIT.md`, `scripts/test-status59.py`, `RELEASE50-AUDIT.md`, `scripts/test-release50.py`, `acpi/HANGSYNTH50-AUDIT.md`, `scripts/test-hangsynth50.py`, `ASSETS63-AUDIT.md`, `scripts/test-assets63.py`, `TMPIMAGE56-AUDIT.md`, `scripts/test-tmpimage56.py`, `STOCKSESS7-AUDIT.md`, `scripts/test-stocksess7.py`. All excluded lane tokens (`STATUS59`, `RELEASE50`, `HANGSYNTH50`, `ASSETS63`, `TMPIMAGE56`, `STOCKSESS7`) are also token-checked in tree/diff regardless of post-freeze disk appearances by parallel lanes.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, candidate hashes stable vs STEP0 snapshot).
- Commit: `f729b9ca40d202533dd0dbd9f7f6de445833b8fd`
  - Subject: `work: push147 record, status58, release49, health78 release49fail noted, assets61, tmpimage49`
  - Parent: `81c31db69e1547977e41dd4fb9ef935fbd3b32f3`
  - Diff: exactly 12 files, 198603 B, 2871 insertions.
- Push: no-force, `81c31db..f729b9c main -> main`. `git ls-remote origin HEAD` == `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push148.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 198603 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push148.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push148-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push148-pass.log`.
- Scratch `tmp/phase-push148/` removed, verified absent — `logs/phase-push148-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push148-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH148-AUDIT.md` (this file)
- `scripts/test-push148.py`
- `logs/phase-push148-pass.log`, `logs/phase-push148-seed.log`, `logs/phase-push148-postclean.log`, `logs/phase-push148-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
