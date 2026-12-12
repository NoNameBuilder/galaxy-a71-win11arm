# PUSH202 — commit+push since PUSH201

## STEP0
- HEAD (expected, actual): `6231dd3d31c28a9bc84118d822d6ab51a1738b3c` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH201-AUDIT.md` (4677 B, absent vs HEAD)
  - `scripts/test-push201.py` (10462 B, absent vs HEAD)
  - `STATUS108-AUDIT.md` (43976 B, absent vs HEAD)
  - `scripts/test-status108.py` (15848 B, absent vs HEAD)
  - `RELEASE102-AUDIT.md` (28313 B, absent vs HEAD)
  - `scripts/test-release102.py` (16761 B, absent vs HEAD)
  - `HEALTH128-AUDIT.md` (17912 B, absent vs HEAD)
  - `scripts/test-health128.py` (3639 B, absent vs HEAD)
  - `ASSETS115-AUDIT.md` (27334 B, absent vs HEAD)
  - `scripts/test-assets115.py` (16343 B, absent vs HEAD)
  - `TMPIMAGE103-AUDIT.md` (20400 B, absent vs HEAD)
  - `scripts/test-tmpimage103.py` (5154 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded HANGSYNTH102 lane, so polled: poll0 2026-12-12T06:20:51+0200, poll1 2026-12-12T06:21:03+0200, poll2 2026-12-12T06:21:18+0200, poll3 2026-12-12T06:21:30+0200 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll3, 210819 B total), so stable list governs. Excluded-lane `scripts/test-hangsynth102.py` absent poll0, present poll1-poll3 at 10929 B (see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 210819 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll3), not staged: `acpi/HANGSYNTH102-AUDIT.md` (54130 B), `scripts/test-hangsynth102.py` (10929 B at poll3, absent poll0), `TMPIMAGE132-AUDIT.md` (21852 B), `scripts/test-tmpimage132.py` (6255 B), `DEVSESS22-AUDIT.md` (18841 B), `scripts/test-devsess22.py` (4025 B). Tree-scoped tokens are only these present lanes (`HANGSYNTH102`, `TMPIMAGE132`, `DEVSESS22`); actual list governs.
- Absent at poll3, diff-scoped only: `STATUS110-AUDIT.md`, `scripts/test-status110.py`, `RELEASE110-AUDIT.md`, `scripts/test-release110.py`, `ASSETS130-AUDIT.md`, `scripts/test-assets130.py`.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 210819 B).
- Commit: `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`
  - Subject: `work: push201 record, status108, release102, health128, assets115, tmpimage103`
  - Parent: `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`
  - Diff: exactly 12 files, 210819 B, 2848 insertions, 0 deletions.
- Push: no-force, `6231dd3..5fa9171 HEAD -> main`. `git ls-remote origin HEAD` == `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push202.py` (10678 B, stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (present-lane tokens in COMMIT tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 210819 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push202.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push202-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push202-run1.log`.
- Scratch `tmp/phase-push202/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push202-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH202-AUDIT.md` (this file)
- `scripts/test-push202.py`
- `logs/phase-push202-seed.log`, `logs/phase-push202-run1.log`, `logs/phase-push202-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
