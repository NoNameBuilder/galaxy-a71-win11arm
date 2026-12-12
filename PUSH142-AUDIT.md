# PUSH142 — commit+push since PUSH141

## STEP0
- HEAD (expected, actual): `8544b4bd45734b124bad122a0ddce7279c72b3f9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 202928 B (12 absent vs HEAD):
  - `PUSH141-AUDIT.md` (3766 B, absent vs HEAD)
  - `scripts/test-push141.py` (9714 B, absent vs HEAD)
  - `STATUS52-AUDIT.md` (45033 B, absent vs HEAD)
  - `scripts/test-status52.py` (16946 B, absent vs HEAD)
  - `RELEASE43-AUDIT.md` (35762 B, absent vs HEAD)
  - `scripts/test-release43.py` (18997 B, absent vs HEAD)
  - `HEALTH72-AUDIT.md` (14667 B, absent vs HEAD)
  - `scripts/test-health72.py` (3373 B, absent vs HEAD)
  - `ASSETS54-AUDIT.md` (19927 B, absent vs HEAD)
  - `scripts/test-assets54.py` (12517 B, absent vs HEAD)
  - `TMPIMAGE45-AUDIT.md` (18042 B, absent vs HEAD)
  - `scripts/test-tmpimage45.py` (4184 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 202928 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (10 audit/script lane files): `ASSETS57-AUDIT.md`, `RELEASE45-AUDIT.md`, `STATUS54-AUDIT.md`, `STOCKREADY5-AUDIT.md`, `TMPIMAGE49-AUDIT.md`, `acpi/HANGSYNTH47-AUDIT.md`, `scripts/test-hangsynth47.py`, `scripts/test-release45.py`, `scripts/test-stockready5.py`, `scripts/test-tmpimage49.py`.
- STATUS54/ASSETS57 scripts: absent at STEP0 freeze. Token-checked in tree/diff anyway (as are all excluded lane tokens, regardless of post-freeze disk appearances by parallel lanes).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`
  - Subject: `work: push141 record, status52, release43, health72, assets54, tmpimage45`
  - Parent: `8544b4bd45734b124bad122a0ddce7279c72b3f9`
  - Diff: exactly 12 files, 202928 B, 2928 insertions.
- Push: no-force, `8544b4b..a1ac6c9 main -> main`. `git ls-remote origin HEAD` == `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push142.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 202928 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push142.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push142-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push142-pass.log`.
- Scratch `tmp/phase-push142/` removed, verified absent — `logs/phase-push142-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push142-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH142-AUDIT.md` (this file)
- `scripts/test-push142.py`
- `logs/phase-push142-pass.log`, `logs/phase-push142-seed.log`, `logs/phase-push142-postclean.log`, `logs/phase-push142-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
