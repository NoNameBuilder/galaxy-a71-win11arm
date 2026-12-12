# PUSH140 — commit+push since PUSH139

## STEP0
- HEAD (expected, actual): `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 211730 B (12 absent vs HEAD):
  - `PUSH139-AUDIT.md` (3861 B, absent vs HEAD)
  - `scripts/test-push139.py` (10111 B, absent vs HEAD)
  - `STATUS50-AUDIT.md` (44893 B, absent vs HEAD)
  - `scripts/test-status50.py` (16298 B, absent vs HEAD)
  - `RELEASE41-AUDIT.md` (35711 B, absent vs HEAD)
  - `scripts/test-release41.py` (18363 B, absent vs HEAD)
  - `ASSETS51-AUDIT.md` (19037 B, absent vs HEAD)
  - `scripts/test-assets51.py` (12105 B, absent vs HEAD)
  - `ASSETS52-AUDIT.md` (17155 B, absent vs HEAD)
  - `scripts/test-assets52.py` (10714 B, absent vs HEAD)
  - `TMPIMAGE43-AUDIT.md` (18735 B, absent vs HEAD)
  - `scripts/test-tmpimage43.py` (4747 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 211730 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (6 tree-scoped lane files): `STATUS51-AUDIT.md`, `scripts/test-status51.py`, `acpi/HANGSYNTH44-AUDIT.md`, `scripts/test-hangsynth44.py`, `STOCKSESS5-AUDIT.md`, `scripts/test-stocksess5.py`.
- RELEASE42/ASSETS54/TMPIMAGE46: no lane files at STEP0 freeze. Token-checked in tree/diff anyway.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `e3180cbcbdeb660c7423fb1886c77937876f5751`
  - Subject: `work: push139 record, status50, release41, assets51/52, tmpimage43`
  - Parent: `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`
  - Diff: exactly 12 files, 211730 B, 3083 insertions.
- Push: no-force, `81c8971..e3180cb main -> main`. `git ls-remote origin HEAD` == `e3180cbcbdeb660c7423fb1886c77937876f5751` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push140.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 211730 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push140.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push140-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push140-pass.log`.
- Scratch `tmp/phase-push140/` removed, verified absent — `logs/phase-push140-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push140-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH140-AUDIT.md` (this file)
- `scripts/test-push140.py`
- `logs/phase-push140-pass.log`, `logs/phase-push140-seed.log`, `logs/phase-push140-postclean.log`, `logs/phase-push140-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
