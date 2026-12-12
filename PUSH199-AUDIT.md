# PUSH199 — commit+push since PUSH198

## STEP0
- HEAD (expected, actual): `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` — match.
- Derived whitelist (present on disk AND absent-or-modified vs HEAD): 12 files (12 absent vs HEAD, 0 modified tracked at stable freeze):
  - `PUSH198-AUDIT.md` (4367 B, absent vs HEAD)
  - `scripts/test-push198.py` (10202 B, absent vs HEAD)
  - `STATUS105-AUDIT.md` (49923 B, absent vs HEAD)
  - `scripts/test-status105.py` (18125 B, absent vs HEAD)
  - `RELEASE99-AUDIT.md` (28418 B, absent vs HEAD)
  - `scripts/test-release99.py` (16038 B, absent vs HEAD)
  - `HEALTH125-AUDIT.md` (19081 B, absent vs HEAD)
  - `scripts/test-health125.py` (3341 B, absent vs HEAD)
  - `ASSETS112-AUDIT.md` (24997 B, absent vs HEAD)
  - `scripts/test-assets112.py` (14085 B, absent vs HEAD)
  - `TMPIMAGE100-AUDIT.md` (19829 B, absent vs HEAD)
  - `scripts/test-tmpimage100.py` (5471 B, absent vs HEAD)
- Candidates checked: 12 expected. Transient probe seen in excluded lanes, so polled: poll0 2026-12-12T06:13:02+02:00, poll1 2026-12-12T06:13:16+02:00, poll2 2026-12-12T06:13:59+02:00 (all 12 candidate sizes/hashes unchanged on re-derive poll0-poll2, 213877 B total), so stable list governs. Excluded-lane files changed between polls (STATUS107 grew poll0→poll1; RELEASE106 appeared by poll1; ASSETS126 pair appeared by poll2, its script size changed before poll2; see Exclusions), but candidate list stable. Actual list governs. No ambiguity.
- Total committed blobs 213877 B < 1 MiB.

## Exclusions (STEP0 actual)
- Present on disk at freeze (poll2), not staged: `STATUS107-AUDIT.md` (47117 B), `scripts/test-status107.py` (16595 B), `RELEASE106-AUDIT.md` (27701 B), `scripts/test-release106.py` (15118 B), `acpi/HANGSYNTH99-AUDIT.md` (49469 B), `scripts/test-hangsynth99.py` (11868 B), `ASSETS126-AUDIT.md` (36114 B), `scripts/test-assets126.py` (18954 B at poll2), `TMPIMAGE128-AUDIT.md` (20853 B), `scripts/test-tmpimage128.py` (5757 B), `PHONEREADY21-AUDIT.md` (9563 B), `scripts/test-phoneready21.py` (10433 B). All excluded lane tokens (`STATUS107`, `RELEASE106`, `HANGSYNTH99`, `ASSETS126`, `TMPIMAGE128`, `PHONEREADY21`) token-checked in tree/diff as scoped. Actual list governs.
- ASSERTSCAN + HOLDs, excluded from commit: `acpi/ASSERTSCAN-AUDIT.md` (18361 B, modified tracked), `scripts/test-assertscan.py` (19798 B), `ASSERTSCANFIX-AUDIT.md` (5083 B), HOLDs `scripts/fd-build-windows9.sh` (13411 B), `scripts/test-winpe-image.py` (13511 B) (modified tracked).
- Also excluded: `config/a71.env` (202 B), `vendor/**`, `out/**`, `tmp/**`, `logs/**` (logs diff only).

## Commit + push
- Staged: `git add --sparse -- <12 derived whitelist>` only. Staged set == STEP0 whitelist (verified before commit; no excluded, <1 MiB, staged blobs == disk at stable freeze, 213877 B).
- Commit: `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`
  - Subject: `work: push198 record, status105, release99, health125, assets112, tmpimage100`
  - Parent: `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
  - Diff: exactly 12 files, 213877 B, 2843 insertions, 0 deletions.
- Push: no-force, `3a13fea..96d31c0 main -> main`. `git ls-remote origin HEAD` == `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` == HEAD.

## Pinned blobs (git show)
- `scripts/check-acpi.py`: `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
- `scripts/stage-drivers.py` (HEAD): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
- `scripts/fd-build-windows11.sh`: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`

## Harness
- `scripts/test-push199.py` (10265 B, stdlib only): whitelist in commit/HEAD tree 12/12, show/diff == whitelist, pinned sha256 (HEAD+commit), exclusions absent (tree-scoped lanes in tree, all excluded lanes + ASSERTSCAN/HOLDs in diff), blobs ≤1 MiB total 213877 B, remote==HEAD, commit parent/subject/ancestor.
- Seed: `python3 scripts/test-push199.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push199-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push199-run1.log`.
- Scratch `tmp/phase-push199/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push199-rerun.log`.

## Deliverables (this lane, uncommitted)
- `PUSH199-AUDIT.md` (this file)
- `scripts/test-push199.py`
- `logs/phase-push199-probe.log`, `logs/phase-push199-seed.log`, `logs/phase-push199-run1.log`, `logs/phase-push199-rerun.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles; harness `nice -n 10`, ≤60 s.
