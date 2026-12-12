# PUSH218 — commit+push since PUSH217

## STEP0
- HEAD (expected, actual): `e276c21e949809d542cccb3b30e7c306f558fbc9` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH217-AUDIT.md` (4593 B, absent vs HEAD)
  - `scripts/test-push217.py` (10914 B, absent vs HEAD)
  - `STATUS124-AUDIT.md` (54135 B, absent vs HEAD)
  - `scripts/test-status124.py` (18788 B, absent vs HEAD)
  - `RELEASE118-AUDIT.md` (26208 B, absent vs HEAD)
  - `scripts/test-release118.py` (14940 B, absent vs HEAD)
  - `HEALTH144-AUDIT.md` (16006 B, absent vs HEAD)
  - `scripts/test-health144.py` (3328 B, absent vs HEAD)
  - `ASSETS131-AUDIT.md` (40413 B, absent vs HEAD)
  - `scripts/test-assets131.py` (26546 B, absent vs HEAD)
  - `TMPIMAGE119-AUDIT.md` (18398 B, absent vs HEAD)
  - `scripts/test-tmpimage119.py` (4609 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes (poll0 2026-12-12T07:03:50+0200 8 excluded files present, STATUS128/TMPIMAGE159 absent; poll1 2026-12-12T07:04:02+0200 same; poll2 2026-12-12T07:04:14+0200 same; poll3 2026-12-12T07:04:26+0200 `STATUS128-AUDIT.md` and `TMPIMAGE159-AUDIT.md` appeared; poll4 2026-12-12T07:04:38+0200 `scripts/test-tmpimage159.py` appeared), so stable freeze poll4 2026-12-12T07:04:38+0200 governs (all 12 candidate sizes/hashes unchanged across all polls, 238878 B total). Actual list governs. No ambiguity.
- Total committed blobs 238878 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll4 2026-12-12T07:04:38+0200), not staged: `ASSETS153-AUDIT.md` (49616 B), `RELEASE132-AUDIT.md` (29451 B), `STATUS128-AUDIT.md`, `STOCKSESS27-AUDIT.md` (12591 B), `TMPIMAGE159-AUDIT.md`, `acpi/HANGSYNTH116-AUDIT.md` (52697 B), `scripts/test-assets153.py` (39986 B), `scripts/test-hangsynth116.py` (11203 B), `scripts/test-release132.py` (15889 B), `scripts/test-stocksess27.py` (9729 B), `scripts/test-tmpimage159.py` (11 files; `scripts/test-status128.py` absent at poll4). All six lane tokens tree-scoped (`STATUS128`, `RELEASE132`, `HANGSYNTH116`, `ASSETS153`, `TMPIMAGE159`, `STOCKSESS27`). Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md`, `scripts/test-assertscan.py`, `ASSERTSCANFIX-AUDIT.md`, HOLDs `scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`.
- Also excluded: `config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, 238878 B).
- Commit: `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`
  - Subject: `work: push217 record, status124, release118, health144, assets131, tmpimage119`
  - Parent: `e276c21e949809d542cccb3b30e7c306f558fbc9`
  - Diff: exactly 12 files, 238878 B, 2733 insertions, 0 deletions.
- Push: no-force, `e276c21..debe2b9 main`. `git ls-remote origin HEAD` == `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push218.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 238878 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push218.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push218-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push218-run1.log`.
- Scratch `tmp/phase-push218/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push218-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH218-AUDIT.md` (this file)
- `scripts/test-push218.py`
- `logs/phase-push218-step0.log`, `logs/phase-push218-seed.log`, `logs/phase-push218-run1.log`, `logs/phase-push218-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
