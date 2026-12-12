# PUSH165 — commit+push since PUSH164

## STEP0
- HEAD (expected, actual): `36cbb9636f2256aaafe85f37249f2a323549e95e` — match at STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (10 absent vs HEAD, 2 modified tracked):
  - `PUSH164-AUDIT.md` (3784 B, absent vs HEAD)
  - `scripts/test-push164.py` (10168 B, absent vs HEAD)
  - `STATUS71-AUDIT.md` (44685 B, absent vs HEAD)
  - `scripts/test-status71.py` (15024 B, absent vs HEAD)
  - `RELEASE63-AUDIT.md` (29706 B, absent vs HEAD)
  - `scripts/test-release63.py` (16297 B, modified tracked)
  - `HEALTH90-AUDIT.md` (16045 B, modified tracked)
  - `scripts/test-health90.py` (3708 B, absent vs HEAD)
  - `ASSETS78-AUDIT.md` (19099 B, absent vs HEAD)
  - `scripts/test-assets78.py` (12506 B, absent vs HEAD)
  - `TMPIMAGE66-AUDIT.md` (17957 B, absent vs HEAD)
  - `scripts/test-tmpimage66.py` (4339 B, absent vs HEAD)
- Candidates checked: 12 core expected, all 12 present on disk at STEP0 freeze. Derived whitelist = 12. No ambiguity at freeze (all 12 hash-stable over 5 s; HEAD unchanged).
- Total committed blobs 193318 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `STATUS72-AUDIT.md`, `scripts/test-status72.py`, `acpi/HANGSYNTH63-AUDIT.md`, `scripts/test-hangsynth63.py`, `ASSETS79-AUDIT.md`, `scripts/test-assets79.py`, `OUTCOMERC6-AUDIT.md`, `scripts/test-outcomerc6.py`. `RELEASE64` and `TMPIMAGE75` lane audit/script files absent at STEP0. All excluded lane tokens (`STATUS72`, `RELEASE64`, `HANGSYNTH63`, `ASSETS79`, `TMPIMAGE75`, `OUTCOMERC6`) are token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `091054c9523f6d7ae5a0162f50cc8c838f351d98`
  - Subject: `work: push164 record, status71, release63, health90, assets78, tmpimage66`
  - Parent: `36cbb9636f2256aaafe85f37249f2a323549e95e`
  - Diff: exactly 12 files, 193318 B, 2366 insertions, 22 deletions.
- Push: no-force, `36cbb96..091054c main -> main`. `git ls-remote origin HEAD` == `091054c9523f6d7ae5a0162f50cc8c838f351d98` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push165.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 193318 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push165.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push165-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push165-pass.log`.
- Scratch `tmp/phase-push165/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push165-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH165-AUDIT.md` (this file)
- `scripts/test-push165.py`
- `logs/phase-push165-seed.log`, `logs/phase-push165-pass.log`, `logs/phase-push165-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
