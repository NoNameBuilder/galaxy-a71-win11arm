# PUSH155 — commit+push since PUSH154

## STEP0
- HEAD (expected, actual): `5efe6ea39e8687e0f57edc74187e46877770c1e6` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 10 files (10 absent vs HEAD):
  - `PUSH154-AUDIT.md` (3734 B, absent vs HEAD)
  - `scripts/test-push154.py` (9922 B, absent vs HEAD)
  - `RELEASE55-AUDIT.md` (32187 B, absent vs HEAD)
  - `scripts/test-release55.py` (21316 B, absent vs HEAD)
  - `HEALTH83-AUDIT.md` (15196 B, absent vs HEAD)
  - `scripts/test-health83.py` (3402 B, absent vs HEAD)
  - `ASSETS68-AUDIT.md` (14387 B, absent vs HEAD)
  - `scripts/test-assets68.py` (9408 B, absent vs HEAD)
  - `TMPIMAGE56-AUDIT.md` (18795 B, absent vs HEAD)
  - `scripts/test-tmpimage56.py` (4471 B, absent vs HEAD)
- Candidates checked: 12 expected; `STATUS64-AUDIT.md` and `scripts/test-status64.py` absent on disk, so derived whitelist = 10. No ambiguity.
- Total committed blobs 132818 B < 1 MiB.
- `scripts/test-status63.py` HARD EXCLUDED (actual): present in HEAD and unmodified vs HEAD (`git status` clean, diff vs HEAD empty), so not STEP0-derived. `SHAFIX57-AUDIT.md` was present at STEP0, but the include condition requires derived AND SHAFIX57 present; derived fails, so excluded.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (4 audit/script lane files): `ASSETS70-AUDIT.md`, `scripts/test-assets70.py`, `PITGATE7-AUDIT.md`, `scripts/test-pitgate7.py`. STATUS65, RELEASE56, HANGSYNTH55, TMPIMAGE63 lane audit/script files absent at STEP0 freeze (TMPIMAGE63 token present only in `logs/phase-tmpimage63-census.log`). All excluded lane tokens (`STATUS64`, `STATUS65`, `RELEASE56`, `HANGSYNTH55`, `ASSETS70`, `TMPIMAGE63`, `PITGATE7`) are token-checked in tree/diff regardless.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked); plus `scripts/test-status63.py` (clean tracked, see above).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <10 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `9c16c7472f13bdea40eab67cb9bec95db2085b72`
  - Subject: `work: push154 record, status64, release55, health83, assets68, tmpimage56`
  - Parent: `5efe6ea39e8687e0f57edc74187e46877770c1e6`
  - Diff: exactly 10 files, 132818 B, 2039 insertions.
- Push: no-force, `5efe6ea..9c16c74 main -> main`. `git ls-remote origin HEAD` == `9c16c7472f13bdea40eab67cb9bec95db2085b72` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push155.py` (stdlib only): whitelist in commit/HEAD tree 10/10, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs/test-status63 in diff), blobs ≤1 MiB total 132818 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push155.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push155-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push155-pass.log`.
- Scratch `tmp/phase-push155/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push155-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH155-AUDIT.md` (this file)
- `scripts/test-push155.py`
- `logs/phase-push155-seed.log`, `logs/phase-push155-pass.log`, `logs/phase-push155-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
