# PUSH198 — commit+push since PUSH197

## STEP0
- HEAD (expected, actual): `24df06a69a2937cf9f18dbc8788b46e7671af0f1` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH197-AUDIT.md` (4107 B, absent vs HEAD)
  - `scripts/test-push197.py` (10039 B, absent vs HEAD)
  - `STATUS104-AUDIT.md` (50308 B, absent vs HEAD)
  - `scripts/test-status104.py` (18449 B, absent vs HEAD)
  - `RELEASE98-AUDIT.md` (28264 B, absent vs HEAD)
  - `scripts/test-release98.py` (15588 B, absent vs HEAD)
  - `HEALTH124-AUDIT.md` (17588 B, absent vs HEAD)
  - `scripts/test-health124.py` (3159 B, absent vs HEAD)
  - `ASSETS111-AUDIT.md` (22948 B, absent vs HEAD)
  - `scripts/test-assets111.py` (16085 B, absent vs HEAD)
  - `TMPIMAGE99-AUDIT.md` (20230 B, absent vs HEAD)
  - `scripts/test-tmpimage99.py` (5397 B, absent vs HEAD)
- Candidates checked: 12 expected. Polled 2×12s (poll0 2026-12-12T06:11:08+02:00 through poll1 2026-12-12T06:11:21+02:00, all 12 candidate sizes/hashes unchanged on re-derive poll0-poll1, 212162 B total), so stable list governs. Excluded-lane files changed between polls (RELEASE105 audit and PHOTOREC19 script appeared by poll1; see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 212162 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll1), not staged: `STATUS106-AUDIT.md` (52540 B), `scripts/test-status106.py` (19271 B), `RELEASE105-AUDIT.md` (27107 B, script absent at poll1), `acpi/HANGSYNTH98-AUDIT.md` (47685 B), `scripts/test-hangsynth98.py` (10420 B), `ASSETS124-AUDIT.md` (39033 B), `scripts/test-assets124.py` (18169 B), `PHOTOREC19-AUDIT.md` (11859 B), `scripts/test-photorec19.py` (7025 B, absent at poll0, appeared by poll1). TMPIMAGE128 pair absent on disk at freeze. All excluded lane tokens (`STATUS106`, `RELEASE105`, `HANGSYNTH98`, `ASSETS124`, `TMPIMAGE128`, `PHOTOREC19`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 212162 B).
- Commit: `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
  - Subject: `work: push197 record, status104, release98, health124, assets111, tmpimage99`
  - Parent: `24df06a69a2937cf9f18dbc8788b46e7671af0f1`
  - Diff: exactly 12 files, 212162 B, 2830 insertions, 0 deletions.
- Push: no-force, `24df06a..3a13fea main -> main`. `git ls-remote origin HEAD` == `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push198.py` (stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 212162 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push198.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push198-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push198-run1.log`.
- Scratch `tmp/phase-push198/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push198-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH198-AUDIT.md` (this file)
- `scripts/test-push198.py`
- `logs/phase-push198-probe.log`, `logs/phase-push198-seed.log`, `logs/phase-push198-run1.log`, `logs/phase-push198-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
