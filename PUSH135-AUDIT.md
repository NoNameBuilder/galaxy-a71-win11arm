# PUSH135 — commit+push since PUSH134

## STEP0
- HEAD (expected, actual): `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files, 207578 B (12 absent vs HEAD):
  - `PUSH134-AUDIT.md` (3953 B, absent vs HEAD)
  - `scripts/test-push134.py` (9938 B, absent vs HEAD)
  - `STATUS46-AUDIT.md` (40355 B, absent vs HEAD)
  - `scripts/test-status46.py` (17426 B, absent vs HEAD)
  - `RELEASE36-AUDIT.md` (35236 B, absent vs HEAD)
  - `scripts/test-release36.py` (26297 B, absent vs HEAD)
  - `ASSETS46-AUDIT.md` (16418 B, absent vs HEAD)
  - `scripts/test-assets46.py` (10549 B, absent vs HEAD)
  - `ASSETS47-AUDIT.md` (15474 B, absent vs HEAD)
  - `scripts/test-assets47.py` (10171 B, absent vs HEAD)
  - `TMPIMAGE36-AUDIT.md` (17553 B, absent vs HEAD)
  - `scripts/test-tmpimage36.py` (4208 B, absent vs HEAD)
- Candidates checked: 12, all derived. No ambiguity in candidate derivation.
- Total 207578 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (8 lane files): `RELEASE37-AUDIT.md`, `scripts/test-release37.py`, `acpi/HANGSYNTH41-AUDIT.md`, `scripts/test-hangsynth41.py`, `TMPIMAGE38-AUDIT.md`, `scripts/test-tmpimage38.py`, `PITGATE3-AUDIT.md`, `scripts/test-pitgate3.py`.
- Also present, not a candidate, not staged: `TMPIMAGE37-AUDIT.md`, `scripts/test-tmpimage37.py` (token-checked anyway).
- STATUS47, ASSETS48, TMPIMAGE39, HEALTH65: no root lane files at STEP0. Token-checked in tree/diff anyway. ASSERTSCAN already in HEAD tree, diff-scoped only in harness.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), `ASSERTSCANFIX-AUDIT.md` (present untracked, ASSERTSCAN-token-covered), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `21f52228c47fe68576884334584304d372cc4968`
  - Subject: `work: push134 record, status46, release36, assets46/47, tmpimage36`
  - Parent: `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`
  - Diff: exactly 12 files, 207578 B, 3401 insertions.
- Push: no-force, `ce99d7d..21f5222 main -> main`. `git ls-remote origin HEAD` == `21f52228c47fe68576884334584304d372cc4968` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push135.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 207578 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push135.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push135-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push135-pass.log`.
- Scratch `tmp/phase-push135/` removed, verified absent — `logs/phase-push135-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push135-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH135-AUDIT.md` (this file)
- `scripts/test-push135.py`
- `logs/phase-push135-pass.log`, `logs/phase-push135-seed.log`, `logs/phase-push135-postclean.log`, `logs/phase-push135-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
