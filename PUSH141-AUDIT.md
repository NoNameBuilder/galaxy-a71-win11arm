# PUSH141 — commit+push since PUSH140

## STEP0
- HEAD (expected, actual): `e3180cbcbdeb660c7423fb1886c77937876f5751` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 198390 B (12 absent vs HEAD):
  - `PUSH140-AUDIT.md` (3617 B, absent vs HEAD)
  - `scripts/test-push140.py` (9690 B, absent vs HEAD)
  - `STATUS51-AUDIT.md` (45293 B, absent vs HEAD)
  - `scripts/test-status51.py` (16410 B, absent vs HEAD)
  - `RELEASE42-AUDIT.md` (35180 B, absent vs HEAD)
  - `scripts/test-release42.py` (18162 B, absent vs HEAD)
  - `HEALTH71-AUDIT.md` (16252 B, absent vs HEAD)
  - `scripts/test-health71.py` (3301 B, absent vs HEAD)
  - `ASSETS53-AUDIT.md` (17735 B, absent vs HEAD)
  - `scripts/test-assets53.py` (11273 B, absent vs HEAD)
  - `TMPIMAGE44-AUDIT.md` (17300 B, absent vs HEAD)
  - `scripts/test-tmpimage44.py` (4177 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 198390 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (9 tree-scoped lane files): `STATUS52-AUDIT.md`, `scripts/test-status52.py`, `RELEASE43-AUDIT.md`, `acpi/HANGSYNTH45-AUDIT.md`, `scripts/test-hangsynth45.py`, `ASSETS54-AUDIT.md`, `scripts/test-assets54.py`, `PITGATE4-AUDIT.md`, `scripts/test-pitgate4.py`.
- TMPIMAGE47: no lane files at STEP0 freeze. Token-checked in tree/diff anyway (as are all excluded lane tokens, regardless of post-freeze disk appearances by parallel lanes).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `8544b4bd45734b124bad122a0ddce7279c72b3f9`
  - Subject: `work: push140 record, status51, release42, health71, assets53, tmpimage44`
  - Parent: `e3180cbcbdeb660c7423fb1886c77937876f5751`
  - Diff: exactly 12 files, 198390 B, 2887 insertions.
- Push: no-force, `e3180cb..8544b4b main -> main`. `git ls-remote origin HEAD` == `8544b4bd45734b124bad122a0ddce7279c72b3f9` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push141.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 198390 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push141.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push141-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push141-pass.log`.
- Scratch `tmp/phase-push141/` removed, verified absent — `logs/phase-push141-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push141-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH141-AUDIT.md` (this file)
- `scripts/test-push141.py`
- `logs/phase-push141-pass.log`, `logs/phase-push141-seed.log`, `logs/phase-push141-postclean.log`, `logs/phase-push141-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
