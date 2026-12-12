# PUSH172 — commit+push since PUSH171

## STEP0
- HEAD (expected, actual): `d4e3dd061f59b11c9003feb315d0917d55b0ca76` — match at initial STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH171-AUDIT.md` (4423 B, absent vs HEAD)
  - `scripts/test-push171.py` (10563 B, absent vs HEAD)
  - `STATUS78-AUDIT.md` (44977 B, absent vs HEAD)
  - `scripts/test-status78.py` (15138 B, absent vs HEAD)
  - `RELEASE71-AUDIT.md` (28854 B, absent vs HEAD)
  - `scripts/test-release71.py` (15534 B, absent vs HEAD)
  - `HEALTH98-AUDIT.md` (16405 B, absent vs HEAD)
  - `scripts/test-health98.py` (2857 B, absent vs HEAD)
  - `ASSETS85-AUDIT.md` (19275 B, absent vs HEAD)
  - `scripts/test-assets85.py` (12560 B, absent vs HEAD)
  - `TMPIMAGE73-AUDIT.md` (19211 B, absent vs HEAD)
  - `scripts/test-tmpimage73.py` (4798 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0 freeze. Derived whitelist = 12. 4 s stability check, no size change across all candidates. Staged blobs == disk verified before commit. No ambiguity at freeze (HEAD unchanged).
- Total committed blobs 194595 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at STEP0, not staged: `RELEASE72-AUDIT.md` (12506 B), `PITGATE11-AUDIT.md` (8480 B), `scripts/test-pitgate11.py` (7439 B). `STATUS79`, `HANGSYNTH71`, `ASSETS89`, `TMPIMAGE86` lane files absent on disk at STEP0; `scripts/test-release72.py` absent at STEP0. All excluded lane tokens (`STATUS79`, `RELEASE72`, `HANGSYNTH71`, `ASSETS89`, `TMPIMAGE86`, `PITGATE11`) token-checked in tree/diff as scoped.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `d658c63bb6397e1021b272e12fea61d62c19354b`
  - Subject: `work: push171 record, status78, release71, health98, assets85, tmpimage73`
  - Parent: `d4e3dd061f59b11c9003feb315d0917d55b0ca76`
  - Diff: exactly 12 files, 194595 B, 2782 insertions, 0 deletions.
- Push: no-force, `d4e3dd0..d658c63 main -> main`. `git ls-remote origin HEAD` == `d658c63bb6397e1021b272e12fea61d62c19354b` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push172.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 194595 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push172.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push172-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push172-normal.log`.
- Scratch `tmp/phase-push172/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push172-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH172-AUDIT.md` (this file)
- `scripts/test-push172.py`
- `logs/phase-push172-seed.log`, `logs/phase-push172-normal.log`, `logs/phase-push172-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
