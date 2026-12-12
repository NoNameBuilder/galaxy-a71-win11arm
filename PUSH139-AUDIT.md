# PUSH139 — commit+push since PUSH138

## STEP0
- HEAD (expected, actual): `64d04a4d8df5554e151c28472936edb837608dfd` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 181000 B (12 absent vs HEAD):
  - `PUSH138-AUDIT.md` (3868 B, absent vs HEAD)
  - `scripts/test-push138.py` (9753 B, absent vs HEAD)
  - `STATUS49-AUDIT.md` (43577 B, absent vs HEAD)
  - `scripts/test-status49.py` (18509 B, absent vs HEAD)
  - `RELEASE40-AUDIT.md` (35672 B, absent vs HEAD)
  - `scripts/test-release40.py` (18305 B, absent vs HEAD)
  - `HEALTH69-AUDIT.md` (14373 B, absent vs HEAD)
  - `scripts/test-health69.py` (3325 B, absent vs HEAD)
  - `HEALTH70-AUDIT.md` (13778 B, absent vs HEAD)
  - `scripts/test-health70.py` (3164 B, absent vs HEAD)
  - `PHONEREADY5-AUDIT.md` (7678 B, absent vs HEAD)
  - `scripts/test-phoneready5.py` (8998 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 181000 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (8 tree-scoped lane files): `STATUS50-AUDIT.md`, `scripts/test-status50.py`, `RELEASE41-AUDIT.md`, `scripts/test-release41.py`, `TMPIMAGE44-AUDIT.md`, `scripts/test-tmpimage44.py`, `ASSETS52-AUDIT.md`, `scripts/test-assets52.py`.
- HANGSYNTH44: no lane files at STEP0 freeze. Token-checked in tree/diff anyway.
- STOCKREADY3: `STOCKREADY3-AUDIT.md` (modified tracked), `scripts/test-stockready3.py` (tracked) already in HEAD tree, so diff-scoped only, not staged.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), `ASSERTSCANFIX-AUDIT.md` (tracked, ASSERTSCAN-token-covered), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`
  - Subject: `work: push138 record, status49, release40, health69/70, phoneready5 current`
  - Parent: `64d04a4d8df5554e151c28472936edb837608dfd`
  - Diff: exactly 12 files, 181000 B, 2805 insertions.
- Push: no-force, `64d04a4..81c8971 main -> main`. `git ls-remote origin HEAD` == `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push139.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 181000 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push139.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push139-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push139-pass.log`.
- Scratch `tmp/phase-push139/` removed, verified absent — `logs/phase-push139-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push139-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH139-AUDIT.md` (this file)
- `scripts/test-push139.py`
- `logs/phase-push139-pass.log`, `logs/phase-push139-seed.log`, `logs/phase-push139-postclean.log`, `logs/phase-push139-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
