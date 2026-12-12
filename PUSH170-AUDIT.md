# PUSH170 — commit+push since PUSH169

## STEP0
- HEAD (expected, actual): `093a3aec29c966d0f660da13fcca2df228e27078` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH169-AUDIT.md` (3902 B, absent vs HEAD)
  - `scripts/test-push169.py` (9897 B, absent vs HEAD)
  - `STATUS76-AUDIT.md` (43125 B, absent vs HEAD)
  - `scripts/test-status76.py` (14597 B, absent vs HEAD)
  - `RELEASE67-AUDIT.md` (30125 B, absent vs HEAD)
  - `scripts/test-release67.py` (16534 B, absent vs HEAD)
  - `HEALTH94-AUDIT.md` (14968 B, absent vs HEAD)
  - `scripts/test-health94.py` (2953 B, absent vs HEAD)
  - `ASSETS83-AUDIT.md` (17498 B, absent vs HEAD)
  - `scripts/test-assets83.py` (11047 B, absent vs HEAD)
  - `TMPIMAGE71-AUDIT.md` (18898 B, absent vs HEAD)
  - `scripts/test-tmpimage71.py` (4897 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0 freeze. Derived whitelist = 12. `STATUS76-AUDIT.md` changed once during initial staging (42857→43125 B); monitored stable 10 s, re-froze STEP0, re-staged, staged blobs == disk verified before commit. No ambiguity at final freeze (HEAD unchanged).
- Total committed blobs 188441 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE68-AUDIT.md`, `scripts/test-release68.py`, `acpi/HANGSYNTH68-AUDIT.md` (root `HANGSYNTH68-AUDIT.md` absent), `scripts/test-hangsynth68.py`, `ASSETS84-AUDIT.md`, `scripts/test-assets84.py`, `TMPIMAGE81-AUDIT.md`, `scripts/test-tmpimage81.py`, `DEVSESS12-AUDIT.md`, `scripts/test-devsess12.py`. `STATUS77` pair absent on disk at STEP0. All excluded lane tokens (`STATUS77`, `RELEASE68`, `HANGSYNTH68`, `ASSETS84`, `TMPIMAGE81`, `DEVSESS12`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`
  - Subject: `work: push169 record, status76, release67, health94, assets83, tmpimage71`
  - Parent: `093a3aec29c966d0f660da13fcca2df228e27078`
  - Diff: exactly 12 files, 188441 B, 2681 insertions, 0 deletions.
- Push: no-force, `093a3ae..d608253 main -> main`. `git ls-remote origin HEAD` == `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push170.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 188441 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push170.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push170-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push170-pass.log`.
- Scratch `tmp/phase-push170/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push170-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH170-AUDIT.md` (this file)
- `scripts/test-push170.py`
- `logs/phase-push170-seed.log`, `logs/phase-push170-pass.log`, `logs/phase-push170-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
