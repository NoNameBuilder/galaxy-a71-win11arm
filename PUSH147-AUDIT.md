# PUSH147 — commit+push since PUSH146

## STEP0
- HEAD (expected, actual): `8ae011a4b8514125334b00d241b5fa0be702be27` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 198363 B (12 absent vs HEAD):
  - `PUSH146-AUDIT.md` (3718 B, absent vs HEAD)
  - `scripts/test-push146.py` (9632 B, absent vs HEAD)
  - `STATUS57-AUDIT.md` (48149 B, absent vs HEAD)
  - `scripts/test-status57.py` (14024 B, absent vs HEAD)
  - `RELEASE48-AUDIT.md` (36687 B, absent vs HEAD)
  - `scripts/test-release48.py` (19410 B, absent vs HEAD)
  - `HEALTH77-AUDIT.md` (15879 B, absent vs HEAD)
  - `scripts/test-health77.py` (3619 B, absent vs HEAD)
  - `ASSETS60-AUDIT.md` (14947 B, absent vs HEAD)
  - `scripts/test-assets60.py` (9693 B, absent vs HEAD)
  - `TMPIMAGE48-AUDIT.md` (18202 B, absent vs HEAD)
  - `scripts/test-tmpimage48.py` (4403 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 198363 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (8 audit/script lane files): `ASSETS62-AUDIT.md`, `scripts/test-assets62.py`, `STOCKREADY6-AUDIT.md`, `scripts/test-stockready6.py`, `TMPIMAGE55-AUDIT.md`, `scripts/test-tmpimage55.py`, `acpi/HANGSYNTH50-AUDIT.md`, `scripts/test-hangsynth50.py`. STATUS59, RELEASE50 lane files absent at STEP0. All excluded lane tokens (`STATUS59`, `RELEASE50`, `HANGSYNTH50`, `ASSETS62`, `TMPIMAGE55`, `STOCKREADY6`) are also token-checked in tree/diff regardless of post-freeze disk appearances by parallel lanes.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `81c31db69e1547977e41dd4fb9ef935fbd3b32f3`
  - Subject: `work: push146 record, status57, release48, health77, assets60, tmpimage48`
  - Parent: `8ae011a4b8514125334b00d241b5fa0be702be27`
  - Diff: exactly 12 files, 198363 B, 2861 insertions.
- Push: no-force, `8ae011a..81c31db main -> main`. `git ls-remote origin HEAD` == `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push147.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 198363 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push147.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push147-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push147-pass.log`.
- Scratch `tmp/phase-push147/` removed, verified absent — `logs/phase-push147-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push147-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH147-AUDIT.md` (this file)
- `scripts/test-push147.py`
- `logs/phase-push147-pass.log`, `logs/phase-push147-seed.log`, `logs/phase-push147-postclean.log`, `logs/phase-push147-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
