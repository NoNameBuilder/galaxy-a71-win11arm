# PUSH143 — commit+push since PUSH142

## STEP0
- HEAD (expected, actual): `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 198281 B (12 absent vs HEAD):
  - `PUSH142-AUDIT.md` (3808 B, absent vs HEAD)
  - `scripts/test-push142.py` (9768 B, absent vs HEAD)
  - `STATUS53-AUDIT.md` (47010 B, absent vs HEAD)
  - `scripts/test-status53.py` (17342 B, absent vs HEAD)
  - `RELEASE44-AUDIT.md` (34135 B, absent vs HEAD)
  - `scripts/test-release44.py` (18769 B, absent vs HEAD)
  - `HEALTH73-AUDIT.md` (14370 B, absent vs HEAD)
  - `scripts/test-health73.py` (3329 B, absent vs HEAD)
  - `ASSETS55-AUDIT.md` (16844 B, absent vs HEAD)
  - `scripts/test-assets55.py` (10737 B, absent vs HEAD)
  - `TMPIMAGE46-AUDIT.md` (17883 B, absent vs HEAD)
  - `scripts/test-tmpimage46.py` (4286 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 198281 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (9 audit/script lane files): `ASSETS58-AUDIT.md`, `PITGATE5-AUDIT.md`, `RELEASE46-AUDIT.md`, `STATUS54-AUDIT.md`, `acpi/HANGSYNTH47-AUDIT.md`, `scripts/test-hangsynth47.py`, `scripts/test-pitgate5.py`, `scripts/test-release46.py`, `scripts/test-status54.py`.
- STATUS55/HANGSYNTH48/TMPIMAGE51 lane files and `scripts/test-assets58.py`: absent at STEP0 freeze. Token-checked in tree/diff anyway (as are all excluded lane tokens, regardless of post-freeze disk appearances by parallel lanes).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`
  - Subject: `work: push142 record, status53, release44, health73, assets55, tmpimage46`
  - Parent: `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`
  - Diff: exactly 12 files, 198281 B, 2874 insertions.
- Push: no-force, `a1ac6c9..4b9aa4e main -> main`. `git ls-remote origin HEAD` == `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push143.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 198281 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push143.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push143-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push143-pass.log`.
- Scratch `tmp/phase-push143/` removed, verified absent — `logs/phase-push143-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push143-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH143-AUDIT.md` (this file)
- `scripts/test-push143.py`
- `logs/phase-push143-pass.log`, `logs/phase-push143-seed.log`, `logs/phase-push143-postclean.log`, `logs/phase-push143-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
