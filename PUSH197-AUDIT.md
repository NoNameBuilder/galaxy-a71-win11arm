# PUSH197 — commit+push since PUSH196

## STEP0
- HEAD (expected, actual): `329b31ec857478b29510eb0e336f76d547dc5f0b` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH196-AUDIT.md` (4224 B, absent vs HEAD)
  - `scripts/test-push196.py` (10139 B, absent vs HEAD)
  - `STATUS103-AUDIT.md` (47490 B, absent vs HEAD)
  - `scripts/test-status103.py` (17937 B, absent vs HEAD)
  - `RELEASE97-AUDIT.md` (28660 B, absent vs HEAD)
  - `scripts/test-release97.py` (15707 B, absent vs HEAD)
  - `HEALTH123-AUDIT.md` (16375 B, absent vs HEAD)
  - `scripts/test-health123.py` (2895 B, absent vs HEAD)
  - `ASSETS110-AUDIT.md` (21894 B, absent vs HEAD)
  - `scripts/test-assets110.py` (13467 B, absent vs HEAD)
  - `TMPIMAGE98-AUDIT.md` (19492 B, absent vs HEAD)
  - `scripts/test-tmpimage98.py` (5175 B, absent vs HEAD)
- Candidates checked: 12 expected. No transient probe seen: polled 2×12s (poll0 2026-12-12T06:09:07+02:00 through poll1 2026-12-12T06:09:19+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll1, 203455 B total), so stable list governs. Actual list governs. No ambiguity.
- Total committed blobs 203455 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll1), not staged: `RELEASE104-AUDIT.md` (26530 B), `scripts/test-release104.py` (14763 B), `TMPIMAGE126-AUDIT.md` (20616 B), `scripts/test-tmpimage126.py` (5772 B), `PITGATE19-AUDIT.md` (8670 B), `scripts/test-pitgate19.py` (7511 B). STATUS106 pair, HANGSYNTH98 pair, ASSETS123 pair absent on disk at freeze. All excluded lane tokens (`STATUS106`, `RELEASE104`, `HANGSYNTH98`, `ASSETS123`, `TMPIMAGE126`, `PITGATE19`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 203455 B).
- Commit: `24df06a69a2937cf9f18dbc8788b46e7671af0f1`
  - Subject: `work: push196 record, status103, release97, health123, assets110, tmpimage98`
  - Parent: `329b31ec857478b29510eb0e336f76d547dc5f0b`
  - Diff: exactly 12 files, 203455 B, 2717 insertions, 0 deletions.
- Push: no-force, `329b31e..24df06a main -> main`. `git ls-remote origin HEAD` == `24df06a69a2937cf9f18dbc8788b46e7671af0f1` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push197.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 203455 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push197.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push197-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push197-run1.log`.
- Scratch `tmp/phase-push197/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push197-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH197-AUDIT.md` (this file)
- `scripts/test-push197.py`
- `logs/phase-push197-probe.log`, `logs/phase-push197-seed.log`, `logs/phase-push197-run1.log`, `logs/phase-push197-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
