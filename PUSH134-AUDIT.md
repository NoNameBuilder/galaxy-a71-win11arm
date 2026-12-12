# PUSH134 — commit+push since PUSH133

## STEP0
- HEAD (expected, actual): `67ce7cfc66987afd50232f12793205ddcb69a432` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 13 files, 151920 B (11 absent vs HEAD, 2 modified):
  - `PUSH133-AUDIT.md` (4020 B, absent vs HEAD)
  - `scripts/test-push133.py` (10576 B, absent vs HEAD)
  - `SHAFIX54-AUDIT.md` (4785 B, absent vs HEAD)
  - `STATUSRC2-AUDIT.md` (5355 B, absent vs HEAD)
  - `scripts/test-statusrc2.py` (2665 B, absent vs HEAD)
  - `PHONEREADY4-AUDIT.md` (7381 B, absent vs HEAD)
  - `scripts/test-phoneready4.py` (8950 B, absent vs HEAD)
  - `STOCKREADY2-AUDIT.md` (5881 B, modified vs HEAD)
  - `scripts/test-stockready2.py` (8236 B, modified vs HEAD)
  - `STOCKSESS4-AUDIT.md` (9835 B, absent vs HEAD)
  - `scripts/test-stocksess4.py` (8511 B, absent vs HEAD)
  - `acpi/HANGSYNTH40-AUDIT.md` (58416 B, absent vs HEAD)
  - `scripts/test-hangsynth40.py` (17309 B, absent vs HEAD)
- Candidates checked: 13, all derived. No ambiguity in candidate derivation.
- Total 151920 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged (9 lane files): `STATUS46-AUDIT.md`, `scripts/test-status46.py`, `RELEASE36-AUDIT.md`, `scripts/test-release36.py`, `ASSETS46-AUDIT.md`, `scripts/test-assets46.py`, `ASSETS47-AUDIT.md` (no script lane file at STEP0), `TMPIMAGE37-AUDIT.md`, `scripts/test-tmpimage37.py`.
- RELEASE37, HANGSYNTH41, TMPIMAGE38, PITGATE3: no lane files at STEP0. Token-checked in tree/diff anyway. ASSERTSCAN already in HEAD tree, diff-scoped only in harness.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `scripts/test-assertscan.py` (tracked), `ASSERTSCANFIX-AUDIT.md` (present untracked, ASSERTSCAN-token-covered), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env` (present on disk, not in HEAD tree), `vendor/**`, `out/**`, `tmp/**`, `logs/**`.

## Commit + push
- Staged: `git add --sparse -- <13 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB).
- Commit: `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`
  - Subject: `work: push133 record, shafix54 status45 race, statusrc2, phoneready4+stockready2 current, stocksess4, hangsynth40`
  - Parent: `67ce7cfc66987afd50232f12793205ddcb69a432`
  - Diff: exactly 13 files, 151920 B, 2215 insertions, 105 deletions.
- Push: no-force, `67ce7cf..ce99d7d main -> main`. `git ls-remote origin HEAD` == `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push134.py` (stdlib only): whitelist in commit/HEAD tree 13/13, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes in diff), blobs ≤1 MiB total 151920 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push134.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push134-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push134-pass.log`.
- Scratch `tmp/phase-push134/` removed, verified absent — `logs/phase-push134-cleanup.log`; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push134-postclean.log`.

## Deliverables (this lane, uncommitted)
- `PUSH134-AUDIT.md` (this file)
- `scripts/test-push134.py`
- `logs/phase-push134-pass.log`, `logs/phase-push134-seed.log`, `logs/phase-push134-postclean.log`, `logs/phase-push134-cleanup.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
