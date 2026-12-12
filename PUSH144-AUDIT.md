# PUSH144 — commit+push since PUSH143

## STEP0
- HEAD (expected, actual): `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 190400 B (12 absent vs HEAD):
  - `PUSH143-AUDIT.md` (3824 B, absent vs HEAD)
  - `scripts/test-push143.py` (9817 B, absent vs HEAD)
  - `STATUS54-AUDIT.md` (50870 B, absent vs HEAD)
  - `scripts/test-status54.py` (18566 B, absent vs HEAD)
  - `RELEASE45-AUDIT.md` (35068 B, absent vs HEAD)
  - `scripts/test-release45.py` (18933 B, absent vs HEAD)
  - `HEALTH74-AUDIT.md` (14866 B, absent vs HEAD)
  - `scripts/test-health74.py` (3285 B, absent vs HEAD)
  - `HEALTH75-AUDIT.md` (15058 B, absent vs HEAD)
  - `scripts/test-health75.py` (3408 B, absent vs HEAD)
  - `PHONEREADY6-AUDIT.md` (7707 B, absent vs HEAD)
  - `scripts/test-phoneready6.py` (8998 B, absent vs HEAD)
- Candidates checked: 12, all present on disk and absent vs HEAD, so all 12 derived. No ambiguity.
- Total 190400 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0 freeze, not staged (16 audit/script lane files): `ASSETS59-AUDIT.md`, `DEVSESS7-AUDIT.md`, `RELEASE46-AUDIT.md`, `RELEASE47-AUDIT.md`, `STATUS55-AUDIT.md`, `STATUS56-AUDIT.md`, `TMPIMAGE52-AUDIT.md`, `acpi/HANGSYNTH48-AUDIT.md`, `scripts/test-assets59.py`, `scripts/test-devsess7.py`, `scripts/test-hangsynth48.py`, `scripts/test-release46.py`, `scripts/test-release47.py`, `scripts/test-status55.py`, `scripts/test-status56.py`, `scripts/test-tmpimage52.py`. All excluded lane tokens are also token-checked in tree/diff regardless of post-freeze disk appearances by parallel lanes.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `7d50c6777875c35514fdb660418dac860ac672c1`
  - Subject: `work: push143 record, status54, release45, health74/75, phoneready6 current`
  - Parent: `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`
  - Diff: exactly 12 files, 190400 B, 2681 insertions.
- Push: no-force, `4b9aa4e..7d50c67 main -> main`. `git ls-remote origin HEAD` == `7d50c6777875c35514fdb660418dac860ac672c1` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push144.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 190400 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push144.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push144-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push144-pass.log`.
- Scratch `tmp/phase-push144/` removed, verified absent — `logs/phase-push144-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push144-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH144-AUDIT.md` (this file)
- `scripts/test-push144.py`
- `logs/phase-push144-pass.log`, `logs/phase-push144-seed.log`, `logs/phase-push144-postclean.log`, `logs/phase-push144-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
