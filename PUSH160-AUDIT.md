# PUSH160 — commit+push since PUSH159

## STEP0
- HEAD (expected, actual): `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD):
  - `PUSH159-AUDIT.md` (3842 B, absent vs HEAD)
  - `scripts/test-push159.py` (10182 B, absent vs HEAD)
  - `STATUS67-AUDIT.md` (45178 B, absent vs HEAD)
  - `scripts/test-status67.py` (14240 B, absent vs HEAD)
  - `RELEASE59-AUDIT.md` (28413 B, absent vs HEAD)
  - `scripts/test-release59.py` (15695 B, absent vs HEAD)
  - `HEALTH87-AUDIT.md` (16087 B, absent vs HEAD)
  - `scripts/test-health87.py` (3461 B, absent vs HEAD)
  - `ASSETS73-AUDIT.md` (17448 B, absent vs HEAD)
  - `scripts/test-assets73.py` (10982 B, absent vs HEAD)
  - `TMPIMAGE61-AUDIT.md` (18753 B, absent vs HEAD)
  - `scripts/test-tmpimage61.py` (4300 B, absent vs HEAD)
- Candidates checked: 12 expected; all 12 present on disk, so derived whitelist = 12. No ambiguity.
- Total committed blobs 188581 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (4 audit/script lane files): `ASSETS74-AUDIT.md`, `scripts/test-assets74.py`, `STOCKSESS9-AUDIT.md`, `scripts/test-stocksess9.py`. STATUS68, RELEASE60, HANGSYNTH59, TMPIMAGE68 lane audit/script files absent at STEP0 freeze. All excluded lane tokens (`STATUS68`, `RELEASE60`, `HANGSYNTH59`, `ASSETS74`, `TMPIMAGE68`, `STOCKSESS9`) are token-checked in tree/diff as scoped. `STATUSRC1-AUDIT.md` and `scripts/test-statusrc1.py` present modified tracked in HEAD tree, diff-scoped only.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `cfdbd53255a7923924e467483b7e52ccb9d1950f`
  - Subject: `work: push159 record, status67, release59, health87, assets73, tmpimage61`
  - Parent: `88539c51d96bc075d0d8d3593b4fab2a32d5b63c`
  - Diff: exactly 12 files, 188581 B, 2746 insertions.
- Push: no-force, `88539c5..cfdbd53 main -> main`. `git ls-remote origin HEAD` == `cfdbd53255a7923924e467483b7e52ccb9d1950f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push160.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs/STATUSRC1 in diff), blobs ≤1 MiB total 188581 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push160.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push160-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push160-pass.log`.
- Scratch `tmp/phase-push160/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push160-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH160-AUDIT.md` (this file)
- `scripts/test-push160.py`
- `logs/phase-push160-seed.log`, `logs/phase-push160-pass.log`, `logs/phase-push160-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
