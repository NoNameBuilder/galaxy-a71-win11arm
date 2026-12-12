# PUSH171 — commit+push since PUSH170

## STEP0
- HEAD (expected, actual): `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` — match at initial STEP0 and at staging freeze.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at freeze):
  - `PUSH170-AUDIT.md` (4088 B, absent vs HEAD)
  - `scripts/test-push170.py` (10074 B, absent vs HEAD)
  - `STATUS77-AUDIT.md` (46408 B, absent vs HEAD)
  - `scripts/test-status77.py` (15618 B, absent vs HEAD)
  - `RELEASE70-AUDIT.md` (32889 B, absent vs HEAD)
  - `scripts/test-release70.py` (17229 B, absent vs HEAD)
  - `HEALTH97-AUDIT.md` (19460 B, absent vs HEAD)
  - `scripts/test-health97.py` (2928 B, absent vs HEAD)
  - `ASSETS84-AUDIT.md` (18555 B, absent vs HEAD)
  - `scripts/test-assets84.py` (11839 B, absent vs HEAD)
  - `TMPIMAGE72-AUDIT.md` (19641 B, absent vs HEAD)
  - `scripts/test-tmpimage72.py` (4644 B, absent vs HEAD)
- Candidates checked: 12 expected, all 12 present on disk at STEP0 freeze. Derived whitelist = 12. `RELEASE70-AUDIT.md` grew during initial staging (31220→32654→32889 B) and `scripts/test-release70.py` (16672→17229 B); monitored stable 24 s (12×2 s no-change across all candidates), re-froze STEP0, re-staged, staged blobs == disk verified before commit. No ambiguity at final freeze (HEAD unchanged).
- Total committed blobs 203373 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at initial STEP0, not staged: `acpi/HANGSYNTH69-AUDIT.md`, `scripts/test-hangsynth69.py`. `STATUS78`, `RELEASE71`, `ASSETS86`, `TMPIMAGE84`, `STOCKREADY11` lane files absent on disk at initial STEP0. All excluded lane tokens (`STATUS78`, `RELEASE71`, `HANGSYNTH69`, `ASSETS86`, `TMPIMAGE84`, `STOCKREADY11`) token-checked in tree/diff as scoped.
- SHAFIX62/SHAFIX63 audits absent at initial STEP0; appeared mid-freeze (7124 B / 6089 B), both state `Edited: NOTHING` — `scripts/test-release69.py` (16672 B) and `scripts/test-assets85.py` (12560 B) unchanged in size vs initial STEP0, so their edit targets and audits are excluded (actual, not staged; tokens `RELEASE69`, `ASSETS85`, `SHAFIX62`, `SHAFIX63` token-checked in tree/diff).
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (modified tracked), `ASSERTSCANFIX-AUDIT.md` (tracked), `scripts/test-assertscan.py` (tracked), HOLDs `scripts/fd-build-windows9.sh` (modified tracked), `scripts/test-winpe-image.py` (modified tracked).
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; staged blobs == disk, no excluded, <1 MiB).
- Commit: `d4e3dd061f59b11c9003feb315d0917d55b0ca76`
  - Subject: `work: push170 record, status77, release70, health97, assets84, tmpimage72`
  - Parent: `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`
  - Diff: exactly 12 files, 203373 B, 2845 insertions, 0 deletions.
- Push: no-force, `d608253..d4e3dd0 main -> main`. `git ls-remote origin HEAD` == `d4e3dd061f59b11c9003feb315d0917d55b0ca76` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push171.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 203373 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push171.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push171-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push171-normal.log`.
- Scratch `tmp/phase-push171/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push171-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH171-AUDIT.md` (this file)
- `scripts/test-push171.py`
- `logs/phase-push171-seed.log`, `logs/phase-push171-normal.log`, `logs/phase-push171-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
